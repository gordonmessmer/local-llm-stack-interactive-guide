+++
title = "Use the assistant in Zed"
when = "editor=zed"
+++
Zed's assistant lives in the **Agent Panel**. It can answer questions about your code, and, when you ask, create and change files and run commands in your project.

### Try it on a small project

Make an empty directory for a first test, and open it in Zed:

```
mkdir -p ~/zed-test
zed ~/zed-test
```

Open the Agent Panel with **Ctrl+?** (on most keyboards, Ctrl+Shift+/). At the bottom of the panel, check that the model selector shows **{{ hardware.model_name }} (local)**.

Type a request and press Enter:

```
Create a Python module fizzbuzz.py with a function fizzbuzz(n) that returns the
FizzBuzz sequence from 1 to n as a list of strings. Then create test_fizzbuzz.py
with unittest tests for it, and run the tests.
```

The assistant writes the two files, then asks for your permission before it runs the tests in a terminal. Read the command before you allow it. When it's done, it should tell you the tests pass.

Files the assistant creates or changes are shown as changes for you to review. Open each one to see what changed, then keep or reject it with the buttons in the editor.

### Ask about code you've selected

Open `fizzbuzz.py`, select the `fizzbuzz` function, and press **Ctrl+>** (Ctrl+Shift+.) to add your selection to the conversation in the Agent Panel. Then ask something about it, for example:

```
Add type hints and a docstring to this function.
```

This is the quickest way to ask about, or change, a specific piece of code.

::: details How the assistant asks for permission
The Agent Panel has *profiles* that decide what the assistant may do. Choose one with the selector at the bottom of the panel, or with **Ctrl+I**:

- **Write** (the default): the assistant can read, create, and edit files, and run commands. It asks before running terminal commands, but edits files in your project directly, so you review those changes afterwards and keep or reject them.
- **Ask**: the assistant can read your project and answer questions, but can't change anything. A good choice when you only want explanations.
- **Minimal**: no access to your project at all; the assistant only sees what you type or add to the conversation.
:::

::: details What to expect
- **Answers start right away.** Reasoning is turned off, so the model answers without thinking things through first. For a difficult problem, you can turn reasoning on (see [Changing settings](#changing-settings)).
- **Speed.** On your hardware, expect {{ hardware.speed }} while the model writes, plus a short pause at the start of each reply while it reads the conversation so far, including any files it has looked at.
- **Long conversations.** Each reply sends the whole conversation to the model again. When a conversation gets long, Zed summarizes earlier parts to make room. For unrelated tasks, start a new conversation with **Ctrl+N** in the Agent Panel.
- **Check the results.** Local models are capable, but less reliable than the largest cloud models. Review changes before you keep them.
:::

<!-- VERIFY: Zed's Agent Panel works with llama-server through the native llama.cpp provider (tool calls, file edits, terminal permission prompt), and the keybindings above on a current Zed release. -->
<!-- VERIFY: Measured speed on each hardware option. -->
