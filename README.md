# Interactive local LLM setup guides for Fedora

Readers answer a few questions about their goals and hardware, and get one linear, step-by-step tutorial for their setup. Each step explains what it does and why it suits their answers. The trade-offs live in the companion decision guide, not in the tutorial.

Every supported combination of answers (a *path*) is rendered at build time into:

- an **interactive page** for GitHub Pages: questions at the top, the tutorial below, answers kept in the URL so tutorials can be bookmarked and shared
- a **static HTML page** per path, which works without JavaScript and prints cleanly
- a **Markdown file** per path, plus a Markdown index, for publishing elsewhere

## Repository layout

```
build.py                      The build script (Python 3.11+, needs python-markdown)
guides/<slug>/guide.toml      Questions, answer options, per-answer profiles, test status
guides/<slug>/steps/*.md      Tutorial steps, included in file-name order
templates/                    HTML page templates
assets/                       CSS and JavaScript
.github/workflows/pages.yml   Builds and deploys to GitHub Pages
```

Current guides:

- `workstation`: a permanent setup, with llama-server as a Podman Quadlet service and a coding agent (Goose or Pi) or editor (Zed)
- `quick-start`: a single session with RamaLama's `sandbox` command, which starts the model and a coding agent together and stops them afterward

Each guide is self-contained, so more guides (for example, a team server) can be added under `guides/` and share the same build and assets.

## Building

```
sudo dnf install python3-markdown     # or: python3 -m pip install -r requirements.txt
python3 build.py                      # writes _site/
python3 build.py --check              # validates every path without writing files
```

Preview the result with any static file server:

```
python3 -m http.server -d _site
```

Then open http://localhost:8000/. (Opening the files directly with `file://` works too.)

The build prints how many `VERIFY` markers each path contains; see [Testing status](#testing-status).

## Writing content

### Questions and profiles (`guide.toml`)

Questions are asked in order. Each option has an `id`, a `label`, and an optional `description`. Set `available = false` and a `note` to show an option that isn't ready yet. A question with `show_if` is only asked when the condition holds.

Each answer can have a *profile*: a table of values that steps can use. For example, the hardware profile `strix-128` sets the model, quantization, and context size for a Ryzen AI Max system with 128 GB. Keep facts that change often (model names, sizes, image tags) in profiles or in `[vars]`, so updating them means changing one line.

### Steps (`steps/*.md`)

Each step starts with TOML front matter:

```
+++
title = "Install Goose"
when = "agent=goose"     # optional: include this step only for some paths
numbered = true          # optional: false for introductions and appendices
+++
```

The build adds the heading ("Step 3: Install Goose"), so step files start with body text and use `###` for subsections.

Inside a step:

- `{{ hardware.model_name }}` inserts a value from the selected answer's profile. `{{ vars.name }}` inserts a shared value. A misspelled name stops the build with an error.
- Conditional blocks include text only for some paths:

  ```
  ::: when hardware=strix-64,strix-128
  Text for Ryzen AI Max systems only.
  :::
  ```

  Conditions are space-separated terms that must all hold: `question=a,b` (the answer is a or b) or `question!=a,b` (the answer is neither). Markers must be on lines of their own, and also work inside code blocks and tables, which is handy for configuration files that differ between paths.

- Collapsed explanations keep the main flow short while keeping the detail one click away:

  ```
  ::: details What each setting does
  | Setting | What it does |
  ...
  :::
  ```

  These become HTML `<details>` elements, which GitHub also renders in the Markdown output. The page offers an "Expand all explanations" button, and explanations are expanded when printing. `::: when` and `::: details` blocks can be nested inside each other.

### Style

- Present one way to do each step, and explain why it suits the reader's answers. Don't present alternatives as choices; link to the decision guide for those.
- Keep the main text to what the reader does and a sentence on why. Put background, setting-by-setting explanations, and anything a reader can safely skip in a `::: details` block. Keep commands, expected output, and warnings outside them.
- Mark anything that needs testing with `<!-- VERIFY: what to check -->`. These comments don't appear on rendered pages.

## Testing status

Every path shows a "not yet tested" notice until it's listed in the `[[tested]]` table in `guide.toml`:

```toml
[[tested]]
path = "agent_radeon-32_goose"
summary = "Fedora 45 Workstation, Radeon AI PRO R9700, December 2026"
```

The path key is shown in the page address of the static page (`paths/<key>.html`).

## Publishing on GitHub Pages

In the repository's settings on GitHub, under **Pages**, set the source to **GitHub Actions**. Every push to `main` then builds and deploys the site. Pull requests are built (to catch errors) but not deployed.
