+++
title = "Give {{ agent.name }} its first task"
when = "goal=agent"
+++
::: when agent=goose
Goose can read and write files and run commands in the directory where you start it. It asks before each action, because you set `GOOSE_MODE=approve`.
:::
::: when agent=pi
**Before you start: Pi doesn't ask for permission.** It reads and writes files and runs commands as soon as the model decides to, with the same access you have. That's what makes it fast to work with, but it means you should only start Pi in a directory you're happy for it to change, ideally a project under version control (Git), so you can review and undo its changes.
:::

Make an empty directory for a first test, still inside the toolbox, and start {{ agent.name }} there:

::: when agent=goose
```
mkdir -p ~/agent-test && cd ~/agent-test
goose session
```
:::
::: when agent=pi
```
mkdir -p ~/agent-test && cd ~/agent-test
pi --model llama-cpp/{{ hardware.model_alias }}
```
:::

Give it a small task with a result you can check:

```
Create a Python module fizzbuzz.py with a function fizzbuzz(n) that returns the
FizzBuzz sequence from 1 to n as a list of strings. Then create test_fizzbuzz.py
with unittest tests for it, and run the tests.
```

::: when agent=goose
Goose shows each action it wants to take (writing a file, running the tests) and waits for you to approve it. Read each one before you approve it. When it's done, it should tell you the tests pass.

Leave Goose with `/exit`.
:::
::: when agent=pi
Pi shows the model's reasoning, then each file it writes and command it runs. When it's done, it should tell you the tests pass.

Leave Pi with `/quit`.
:::

Check the result yourself:

```
ls
python3 -m unittest -v
```

::: details What to expect
- **The model thinks before it acts.** {{ hardware.model_name }} reasons through each step before answering or using a tool. That makes it more reliable, but each step takes a little longer.
- **Speed.** On your hardware, expect {{ hardware.speed }} while the model writes, plus a short pause at the start of each step while it reads the conversation so far.
- **Small, clear tasks work best.** Local models are capable, but less reliable than the largest cloud models. Break big jobs into smaller steps, and check the results.
- **Long sessions slow down.** Each step sends the whole conversation to the model again. When a task is done, start a new session for the next one.
:::

<!-- VERIFY: Measured speed on each hardware option. -->

::: when agent=goose
### Using Goose day to day

- Start Goose in your project's directory with `goose session`. To pick up where you left off, use `goose session --resume`.
- Once you trust the setup, you can change `GOOSE_MODE` in `~/.bashrc.d/goose-local.sh` to `smart_approve`, which only asks before actions that change things.
- Goose can be extended with *MCP servers*, which connect it to other tools and data sources. Each extension adds instructions to every conversation, using up part of the context window, so enable only the ones you need.
:::
::: when agent=pi
### Using Pi day to day

- Start Pi in your project's directory. To avoid typing the model name each time, select it once with `/model` inside Pi; Pi remembers your choice.
- Pi reads project instructions from an `AGENTS.md` file in your project, if there is one. Use it to describe your project's conventions, how to run its tests, and anything Pi should avoid.
- Commit your work before giving Pi a large task, so you can review its changes with `git diff` and undo them if needed.
:::
