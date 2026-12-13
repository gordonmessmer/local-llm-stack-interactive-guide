#!/usr/bin/env python3
"""Build interactive setup guides from questions, profiles, and Markdown steps.

Each guide lives in guides/<slug>/ and contains:

  guide.toml   Title, questions, answer options, per-answer profiles, shared
               variables, and test status.
  steps/*.md   Tutorial steps, in file-name order. Each starts with TOML front
               matter between +++ lines (title, optional `when`, optional
               `numbered = false`).

The build resolves every supported combination of answers into one linear
tutorial ("path"), and writes:

  _site/index.html                    List of guides
  _site/<slug>/index.html             Interactive page (questions + tutorial)
  _site/<slug>/paths/<key>.html       One static HTML page per path (no JS needed)
  _site/<slug>/markdown/<key>.md      One Markdown file per path
  _site/<slug>/markdown/README.md     Markdown index of all paths

Markdown syntax extensions understood by the build:

  {{ question.field }}   Replaced with a value from the selected answer's
                         profile (or {{ vars.field }} for shared values).
                         Unknown names are a build error.
  ::: when COND          Starts a block included only when COND is true.
  ::: details SUMMARY    Starts a collapsed explanation, shown when the reader
                         clicks SUMMARY (an HTML <details> element).
  :::                    Ends the innermost block. Blocks may be nested.

COND is one or more space-separated terms, all of which must hold:
  question=opt1,opt2     The answer is one of the listed options.
  question!=opt1,opt2    The answer is none of the listed options
                         (also true when the question was not asked).

Usage: python3 build.py [--out DIR] [--check]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import string
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

try:
    import markdown
except ImportError:  # pragma: no cover - environment guidance
    sys.exit(
        "The 'markdown' Python package is required.\n"
        "  Fedora:  sudo dnf install python3-markdown\n"
        "  Other:   python3 -m pip install markdown"
    )

ROOT = Path(__file__).resolve().parent
GUIDES_DIR = ROOT / "guides"
TEMPLATES_DIR = ROOT / "templates"
ASSETS_DIR = ROOT / "assets"

VAR_RE = re.compile(r"\{\{\s*([A-Za-z0-9_.-]+)\s*\}\}")
BLOCK_START_RE = re.compile(r"^:::\s*(when|details)\s+(.+?)\s*$")
BLOCK_END_RE = re.compile(r"^:::\s*$")
VERIFY_RE = re.compile(r"<!--\s*VERIFY:")
MD_EXTENSIONS = ["tables", "fenced_code", "toc", "sane_lists", "attr_list", "md_in_html"]
DETAILS_OPEN = '<details markdown="1">'



class BuildError(Exception):
    pass


# --------------------------------------------------------------------------
# Data model
# --------------------------------------------------------------------------


@dataclass
class Option:
    id: str
    label: str
    description: str = ""
    available: bool = True
    note: str = ""


@dataclass
class Question:
    id: str
    text: str
    help: str = ""
    show_if: str = ""
    options: list[Option] = field(default_factory=list)

    def option(self, option_id: str) -> Option:
        for opt in self.options:
            if opt.id == option_id:
                return opt
        raise BuildError(f"question {self.id!r} has no option {option_id!r}")


@dataclass
class Step:
    source: Path
    title: str
    when: str
    numbered: bool
    body: str


@dataclass
class Guide:
    slug: str
    title: str
    description: str
    intro: str
    questions: list[Question]
    profiles: dict[str, dict[str, dict]]
    variables: dict
    tested: dict[str, str]
    steps: list[Step]


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------


def load_guide(directory: Path) -> Guide:
    config_path = directory / "guide.toml"
    with config_path.open("rb") as f:
        config = tomllib.load(f)

    questions = []
    for q in config.get("questions", []):
        options = [Option(**o) for o in q.pop("options", [])]
        questions.append(Question(options=options, **q))

    steps = []
    for path in sorted((directory / "steps").glob("*.md")):
        steps.append(load_step(path))

    guide = Guide(
        slug=directory.name,
        title=config["title"],
        description=config.get("description", ""),
        intro=config.get("intro", ""),
        questions=questions,
        profiles=config.get("profiles", {}),
        variables=config.get("vars", {}),
        tested={t["path"]: t["summary"] for t in config.get("tested", [])},
        steps=steps,
    )
    validate_guide(guide)
    return guide


def load_step(path: Path) -> Step:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++\n"):
        raise BuildError(f"{path}: missing TOML front matter (+++)")
    try:
        _, front, body = text.split("+++\n", 2)
    except ValueError as exc:
        raise BuildError(f"{path}: unterminated front matter") from exc
    meta = tomllib.loads(front)
    if "title" not in meta:
        raise BuildError(f"{path}: front matter needs a title")
    return Step(
        source=path,
        title=meta["title"],
        when=meta.get("when", ""),
        numbered=meta.get("numbered", True),
        body=body.strip("\n") + "\n",
    )


# --------------------------------------------------------------------------
# Conditions
# --------------------------------------------------------------------------


def parse_condition(cond: str, guide: Guide, where: str) -> list[tuple[str, bool, set[str]]]:
    terms = []
    for term in cond.split():
        m = re.fullmatch(r"([A-Za-z0-9_-]+)(!?=)([A-Za-z0-9_,.-]+)", term)
        if not m:
            raise BuildError(f"{where}: cannot parse condition term {term!r}")
        qid, op, values = m.groups()
        question = next((q for q in guide.questions if q.id == qid), None)
        if question is None:
            raise BuildError(f"{where}: unknown question {qid!r} in condition")
        wanted = set(values.split(","))
        for value in wanted:
            question.option(value)  # raises if unknown
        terms.append((qid, op == "=", wanted))
    return terms


def condition_holds(cond: str, answers: dict[str, str], guide: Guide, where: str) -> bool:
    for qid, positive, wanted in parse_condition(cond, guide, where):
        answer = answers.get(qid)
        if positive and answer not in wanted:
            return False
        if not positive and answer in wanted:
            return False
    return True


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------


def validate_guide(guide: Guide) -> None:
    ids = [q.id for q in guide.questions]
    if len(ids) != len(set(ids)):
        raise BuildError(f"{guide.slug}: duplicate question ids")
    for q in guide.questions:
        if q.show_if:
            parse_condition(q.show_if, guide, f"{guide.slug}: question {q.id} show_if")
        if not any(o.available for o in q.options):
            raise BuildError(f"{guide.slug}: question {q.id} has no available options")
        for qid, table in guide.profiles.items():
            if qid not in ids:
                raise BuildError(f"{guide.slug}: profiles for unknown question {qid!r}")
            for oid in table:
                next(q for q in guide.questions if q.id == qid).option(oid)
    for step in guide.steps:
        if step.when:
            parse_condition(step.when, guide, str(step.source))


# --------------------------------------------------------------------------
# Path resolution
# --------------------------------------------------------------------------


def enumerate_paths(guide: Guide) -> list[dict[str, str]]:
    """Return every combination of available answers to the questions shown."""
    results: list[dict[str, str]] = [{}]
    for q in guide.questions:
        extended = []
        for answers in results:
            if q.show_if and not condition_holds(q.show_if, answers, guide, q.id):
                extended.append(answers)
                continue
            for opt in q.options:
                if opt.available:
                    extended.append({**answers, q.id: opt.id})
        results = extended
    return results


def path_key(guide: Guide, answers: dict[str, str]) -> str:
    return "_".join(answers[q.id] for q in guide.questions if q.id in answers)


def path_label(guide: Guide, answers: dict[str, str]) -> str:
    return ", ".join(
        q.option(answers[q.id]).label for q in guide.questions if q.id in answers
    )


def build_context(guide: Guide, answers: dict[str, str]) -> dict[str, str]:
    """Flatten profile values into {"question.field": value}."""
    ctx: dict[str, str] = {}
    for key, value in guide.variables.items():
        ctx[f"vars.{key}"] = str(value)
    for q in guide.questions:
        if q.id not in answers:
            continue
        opt = q.option(answers[q.id])
        ctx[f"{q.id}.id"] = opt.id
        ctx[f"{q.id}.label"] = opt.label
        for key, value in guide.profiles.get(q.id, {}).get(opt.id, {}).items():
            ctx[f"{q.id}.{key}"] = str(value)
    return ctx


def apply_blocks(text: str, answers: dict[str, str], guide: Guide, where: str) -> str:
    """Process '::: when' and '::: details' blocks.

    '::: when COND' keeps its contents only when COND holds. '::: details
    SUMMARY' wraps its contents in a collapsed <details> element. Blocks of
    either kind may be nested. Markers work anywhere, including inside code
    blocks and tables, so they must be on lines of their own.
    """
    out: list[str] = []
    stack: list[tuple[str, bool]] = []  # (kind, include)

    def including() -> bool:
        return all(include for _, include in stack)

    for lineno, line in enumerate(text.splitlines(keepends=True), 1):
        stripped = line.strip()
        start = BLOCK_START_RE.match(stripped)
        if start:
            kind, arg = start.groups()
            if kind == "when":
                holds = condition_holds(arg, answers, guide, f"{where}:{lineno}")
                stack.append(("when", holds))
            else:
                stack.append(("details", True))
                if including():
                    summary = html.escape(arg)
                    out.append(f"\n{DETAILS_OPEN}\n<summary>{summary}</summary>\n\n")
            continue
        if BLOCK_END_RE.match(stripped):
            if not stack:
                raise BuildError(f"{where}:{lineno}: ':::' without a matching '::: when' or '::: details'")
            was_including = including()
            kind, _ = stack.pop()
            if kind == "details" and was_including:
                out.append("\n</details>\n\n")
            continue
        if including():
            out.append(line)
    if stack:
        raise BuildError(f"{where}: unterminated '::: {stack[-1][0]}' block")
    return "".join(out)


def substitute(text: str, ctx: dict[str, str], where: str) -> str:
    def repl(m: re.Match) -> str:
        name = m.group(1)
        if name not in ctx:
            raise BuildError(f"{where}: unknown variable {{{{ {name} }}}}")
        return ctx[name]

    return VAR_RE.sub(repl, text)


def render_markdown(guide: Guide, answers: dict[str, str]) -> str:
    ctx = build_context(guide, answers)
    parts = []
    number = 0
    for step in guide.steps:
        where = str(step.source.relative_to(ROOT))
        if step.when and not condition_holds(step.when, answers, guide, where):
            continue
        body = apply_blocks(step.body, answers, guide, where)
        body = substitute(body, ctx, where)
        title = substitute(step.title, ctx, where)
        if step.numbered:
            number += 1
            heading = f"## Step {number}: {title}"
        else:
            heading = f"## {title}"
        parts.append(f"{heading}\n\n{body.strip()}\n")
    return "\n---\n\n".join(parts)


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------


def md_to_html(text: str) -> str:
    return markdown.markdown(text, extensions=MD_EXTENSIONS, output_format="html")


def fill_template(name: str, **values: str) -> str:
    template = string.Template((TEMPLATES_DIR / name).read_text(encoding="utf-8"))
    return template.substitute(values)


def status_html(guide: Guide, key: str) -> str:
    summary = guide.tested.get(key)
    if summary:
        return f'<p class="status tested">Tested: {html.escape(summary)}</p>'
    return (
        '<p class="status untested">This path has not been tested yet. '
        "If you try it, please share your results.</p>"
    )


def status_md(guide: Guide, key: str) -> str:
    summary = guide.tested.get(key)
    if summary:
        return f"> **Tested:** {summary}"
    return (
        "> **Not yet tested.** This path has not been tested yet. "
        "If you try it, please share your results."
    )


def path_index(guide: Guide, paths: list[dict[str, str]], link) -> list[str]:
    """Nested list of paths, grouped by answers, as Markdown lines."""
    lines: list[str] = []
    previous: list[str] = []
    for answers in paths:
        labels = [
            guide.questions[i].option(answers[q.id]).label
            for i, q in enumerate(guide.questions)
            if q.id in answers
        ]
        common = 0
        while common < min(len(previous), len(labels)) and previous[common] == labels[common]:
            common += 1
        for depth in range(common, len(labels)):
            indent = "  " * depth
            if depth == len(labels) - 1:
                lines.append(f"{indent}- [{labels[depth]}]({link(path_key(guide, answers))})")
            else:
                lines.append(f"{indent}- {labels[depth]}")
        previous = labels
    return lines


def write_guide(guide: Guide, out: Path) -> list[str]:
    gdir = out / guide.slug
    (gdir / "paths").mkdir(parents=True, exist_ok=True)
    (gdir / "markdown").mkdir(parents=True, exist_ok=True)

    paths = enumerate_paths(guide)
    rendered: dict[str, dict] = {}
    report = []
    for answers in paths:
        key = path_key(guide, answers)
        label = path_label(guide, answers)
        body_md = render_markdown(guide, answers)
        verify_count = len(VERIFY_RE.findall(body_md))
        report.append(f"  {guide.slug}/{key}: {verify_count} VERIFY markers")

        full_md = (
            f"# {guide.title}\n\n"
            f"**Your setup:** {label}\n\n"
            f"{status_md(guide, key)}\n\n"
            f"{guide.intro.strip()}\n\n---\n\n{body_md.replace(DETAILS_OPEN, '<details>')}"
        )
        (gdir / "markdown" / f"{key}.md").write_text(full_md, encoding="utf-8")

        body_html = md_to_html(body_md)
        rendered[key] = {
            "label": label,
            "status": status_html(guide, key),
            "html": body_html,
        }
        page = fill_template(
            "path.html",
            title=html.escape(guide.title),
            label=html.escape(label),
            status=status_html(guide, key),
            intro=md_to_html(guide.intro),
            body=body_html,
            interactive_link=f"../index.html?{'&'.join(f'{k}={v}' for k, v in answers.items())}",
            markdown_link=f"../markdown/{key}.md",
        )
        (gdir / "paths" / f"{key}.html").write_text(page, encoding="utf-8")

    readme = [f"# {guide.title}", "", guide.description, "", "Choose your setup:", ""]
    readme += path_index(guide, paths, lambda k: f"{k}.md")
    (gdir / "markdown" / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    questions_data = [
        {
            "id": q.id,
            "text": q.text,
            "help": q.help,
            "showIf": [
                {"q": qid, "positive": pos, "values": sorted(vals)}
                for qid, pos, vals in parse_condition(q.show_if, guide, q.id)
            ]
            if q.show_if
            else [],
            "options": [o.__dict__ for o in q.options],
        }
        for q in guide.questions
    ]
    data = {"questions": questions_data, "paths": rendered}
    (gdir / "guide-data.js").write_text(
        "window.GUIDE_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    noscript_list = md_to_html("\n".join(path_index(guide, paths, lambda k: f"paths/{k}.html")))
    page = fill_template(
        "guide.html",
        title=html.escape(guide.title),
        description=html.escape(guide.description),
        intro=md_to_html(guide.intro),
        noscript_list=noscript_list,
    )
    (gdir / "index.html").write_text(page, encoding="utf-8")
    report.append(f"  {guide.slug}: {len(paths)} paths")
    return report


def build(out: Path, check_only: bool) -> None:
    guides = [load_guide(d) for d in sorted(GUIDES_DIR.iterdir()) if (d / "guide.toml").exists()]
    if not guides:
        raise BuildError("no guides found")
    if check_only:
        for guide in guides:
            for answers in enumerate_paths(guide):
                render_markdown(guide, answers)
        print(f"OK: {len(guides)} guide(s) checked")
        return

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    shutil.copytree(ASSETS_DIR, out / "assets")
    (out / ".nojekyll").write_text("")

    report = []
    for guide in guides:
        report += write_guide(guide, out)

    items = "\n".join(
        f'<li><a href="{g.slug}/index.html">{html.escape(g.title)}</a>'
        f"<p>{html.escape(g.description)}</p></li>"
        for g in guides
    )
    (out / "index.html").write_text(fill_template("index.html", items=items), encoding="utf-8")
    print(f"Built {len(guides)} guide(s) into {out}")
    print("\n".join(report))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "_site", help="output directory")
    parser.add_argument("--check", action="store_true", help="validate and render without writing")
    args = parser.parse_args()
    try:
        build(args.out, args.check)
    except BuildError as exc:
        sys.exit(f"error: {exc}")


if __name__ == "__main__":
    main()
