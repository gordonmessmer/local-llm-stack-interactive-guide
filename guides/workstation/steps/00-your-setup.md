+++
title = "Your setup at a glance"
numbered = false
+++
Here's what you'll build, and why each part suits your system.

| Part | What you'll use |
|---|---|
| Hardware | {{ hardware.device }} with {{ hardware.memory }}, using {{ hardware.backend }} |
| Inference engine | llama.cpp (`llama-server`), in its official {{ hardware.backend }} container |
| Model | {{ hardware.model_name }}, {{ hardware.model_quant }}, {{ hardware.model_size }} |
| Context window | {{ hardware.ctx_label }} |
::: when goal=agent
| Coding agent | {{ agent.name }}, in a Toolbx container |
:::
::: when goal=editor
| Editor | {{ editor.name }} |
:::
| Reasoning | {{ goal.reasoning_label }} |

::: details Why this setup suits your system
**The model.** {{ hardware.model_why }}

**Quantization.** {{ hardware.quant_why }}

**Context window.** {{ hardware.ctx_why }}

**The inference engine.** llama.cpp is the most widely used engine for running models on a single computer. Its `llama-server` program loads the model onto your GPU and offers the standard OpenAI-compatible API that almost every AI tool can connect to. Running it in the container image published by the llama.cpp project gives you a current, tested build with the {{ hardware.backend }} libraries already included.

**Reasoning.** {{ goal.mode_why }}

::: when goal=agent
**The coding agent.** {{ agent.why }}
:::
::: when goal=editor
**The editor.** {{ editor.why }}
:::
:::

```
::: when goal=agent
{{ agent.name }}: in a Toolbx container, with access to your projects
:::
::: when goal=editor
{{ editor.name }}: your code editor
:::
   │
   │  OpenAI-compatible API at http://localhost:{{ vars.port }}
   ▼
llama-server: in a Podman container, started by systemd
   │
   ▼
{{ hardware.model_name }}: running on your {{ hardware.device }} ({{ hardware.backend }})
```

### What you need

- Fedora 44 or later, Workstation or an Atomic desktop
- About 50 GB of free disk space for the container images and the model
- A fast internet connection for the first downloads
- Comfort with copying commands into a terminal and editing text files

Commands run as your normal user unless they start with `sudo`.
