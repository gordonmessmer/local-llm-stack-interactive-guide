+++
title = "Your setup at a glance"
numbered = false
+++
Here's what you'll use, and why each part suits your system.

| Part | What you'll use |
|---|---|
| Hardware | {{ hardware.device }} with {{ hardware.memory }}, using Vulkan |
| Tool | RamaLama, in a Toolbx container |
| Inference engine | llama.cpp (`llama-server`), in a container that RamaLama starts |
| Model | {{ hardware.model_name }}, {{ hardware.model_quant }}, {{ hardware.model_size }} |
| Context window | {{ vars.ctx_label }} |
| Coding agent | {{ agent.name }}, in a container that RamaLama starts |

::: details Why this setup suits your system
**The model.** {{ hardware.model_why }}

**Quantization.** {{ hardware.quant_why }}

**Context window.** {{ hardware.ctx_why }}

**RamaLama.** RamaLama finds your GPU, downloads models, and runs them in containers with the right GPU libraries, so you don't have to set any of that up yourself. Its `sandbox` command starts a model and a coding agent together, connects them, and cleans up when you're done.

**The inference engine.** RamaLama runs models with llama.cpp, the most widely used engine for running models on a single computer. On AMD hardware, RamaLama uses llama.cpp's Vulkan backend, which works with the graphics driver already built into Fedora.

**The coding agent.** {{ agent.why }}
:::

```
RamaLama: in a Toolbx container, where you type commands
   │
   │  starts two containers, and stops them when you finish
   ▼
{{ agent.name }}: sees only your project directory
   │
   │  OpenAI-compatible API
   ▼
llama-server: {{ hardware.model_name }} on your {{ hardware.device }} (Vulkan)
```

### What you need

- Fedora 44 or later, Workstation or an Atomic desktop
- About 30 GB of free disk space for the container images and the model
- A fast internet connection for the first downloads
- Comfort with copying commands into a terminal

Commands run as your normal user unless they start with `sudo`.
