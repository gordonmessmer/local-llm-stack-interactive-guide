+++
title = "Start a session with {{ agent.name }}"
+++
**Before you start: {{ agent.name }} doesn't ask for permission here.** In RamaLama's sandbox, the agent reads and writes files and runs commands as soon as the model decides to. It can only see the one directory you give it, though, not the rest of your files. Use an empty directory for this first test, and later only directories you're happy for the agent to change, ideally projects under version control (Git) so you can review and undo its changes. Never give it your whole home directory.

Make an empty directory for a first test, still inside the toolbox, and start a session there:

```
mkdir -p ~/agent-test && cd ~/agent-test
ramalama sandbox {{ agent.id }} \
  --workdir "$PWD" \
  --ctx-size {{ vars.ctx }} \
  --temp {{ hardware.temp }} \
  --runtime-args="{{ hardware.runtime_args }}" \
  {{ hardware.model_ref }}
```

The first time, RamaLama downloads the container images for llama.cpp and for {{ agent.name }}. Then it loads the model, which takes up to a minute, and {{ agent.name }} starts.

::: details What each option does
| Option | What it does |
|---|---|
| `sandbox {{ agent.id }}` | Start {{ agent.name }} in a container, connected to a model server in a second container. When you leave {{ agent.name }}, RamaLama stops the model server too. |
| `--workdir "$PWD"` | Give the agent the current directory, and nothing else. It appears inside the agent's container as `/work`. |
| `--ctx-size {{ vars.ctx }}` | Reserve memory for a context window of {{ vars.ctx_label }}, enough for the agent to work with large amounts of code. |
| `--temp {{ hardware.temp }}` | Part of {{ hardware.sampling_desc }}. Sampling settings control how the model chooses each word. |
| `--runtime-args="..."` | Settings passed straight to llama-server, for which RamaLama has no option of its own. |
| `--top-p`, `--top-k`, `--min-p` | The rest of {{ hardware.sampling_desc }}. |
| `--no-mmproj` | Skip the model's image-understanding component, which a coding agent doesn't need. This saves almost 1 GB of memory. |
::: when hardware=radeon-24
| `--cache-type-k q8_0 --cache-type-v q8_0` | Store the context cache at 8-bit precision, which halves its size with very little effect on quality. This is what lets a 128K-token context fit on your GPU alongside the model. |
:::
::: when hardware=strix-64,strix-128
| `--load-mode none` | Load the whole model into memory at startup, instead of reading it from disk on demand. This is much faster on Ryzen AI Max systems. |
:::
:::

<!-- VERIFY: --no-mmproj in --runtime-args overrides the --mmproj path RamaLama adds for repositories that include a projector. -->
::: when hardware=strix-64,strix-128
<!-- VERIFY: --load-mode none is accepted by the llama.cpp version in RamaLama 0.26's default Vulkan image. -->
:::
<!-- VERIFY: RamaLama relabels the --workdir directory for SELinux (:z) and the agent can write to it. -->

### Give it a task

Give {{ agent.name }} a small task with a result you can check:

```
Create a Python module fizzbuzz.py with a function fizzbuzz(n) that returns the
FizzBuzz sequence from 1 to n as a list of strings. Then create test_fizzbuzz.py
with unittest tests for it, and run the tests.
```

{{ agent.name }} shows the model's reasoning, then each file it writes and command it runs. When it's done, it should tell you the tests pass. Leave {{ agent.name }} with `{{ agent.exit }}`; RamaLama then stops the model and frees its memory.

::: when agent=goose
<!-- VERIFY: Goose's default mode in the sandbox (expected: autonomous), and whether `/mode approve` in the session makes it ask before each action. -->
:::

Check the result yourself, in the same directory:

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

<!-- VERIFY: Measured speed on each hardware option with RamaLama's Vulkan image. -->

### Next time

Open a terminal, enter the toolbox with `toolbox enter ramalama`, change to your project's directory, and run the same `ramalama sandbox` command. The model is already downloaded, so it starts in under a minute.
