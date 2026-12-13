+++
title = "Create the llama-server service"
+++
Next, you'll describe the container in a small text file, and systemd will run it as a service for your user. This uses Podman's *Quadlet* feature: systemd starts the server when you log in, restarts it if it fails, and collects its log, just like any other service.

Create the directory for your user's Quadlet files:

```
mkdir -p ~/.config/containers/systemd
```

Create `~/.config/containers/systemd/llama-server.container`:

```
nano ~/.config/containers/systemd/llama-server.container
```

Enter the following, then save and exit (in nano: Ctrl+O, Enter, Ctrl+X):

```ini
[Unit]
Description=llama.cpp server with {{ hardware.model_name }}

[Container]
Image=ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-{{ vars.llama_tag }}
ContainerName=llama-server

# GPU access
::: when hardware=radeon-24,radeon-32
AddDevice=/dev/kfd
AddDevice=/dev/dri
SecurityLabelDisable=true
:::
::: when hardware=strix-64,strix-128
AddDevice=/dev/dri
:::

# Hardening
DropCapability=all
NoNewPrivileges=true

# Only reachable from this computer
PublishPort=127.0.0.1:{{ vars.port }}:8080

# Store downloaded models in a volume
Volume=llm-models:/models
Environment=LLAMA_CACHE=/models

# Model and settings
Exec=-hf {{ hardware.model_hf }} \
     --no-mmproj \
     --alias {{ hardware.model_alias }} \
     --ctx-size {{ hardware.ctx }} {{ hardware.extra_args }}\
     --n-gpu-layers all \
     --flash-attn on \
::: when goal=agent
     {{ hardware.thinking_args }}
:::
::: when goal=editor
     {{ goal.mode_args }}
:::

[Service]
TimeoutStartSec=900
Restart=on-failure

[Install]
WantedBy=default.target
```

::: when hardware=strix-64,strix-128
<!-- VERIFY: The Vulkan container works without SecurityLabelDisable under Fedora's default SELinux policy. -->
:::
<!-- VERIFY: Quadlet accepts backslash line continuations in Exec=. -->
<!-- VERIFY: model download and loading work with DropCapability=all. -->

::: details What each setting does
| Setting | What it does |
|---|---|
::: when hardware=radeon-24,radeon-32
| `AddDevice`, `SecurityLabelDisable` | Give the container access to the GPU, as in the previous step. |
:::
::: when hardware=strix-64,strix-128
| `AddDevice` | Give the container access to the GPU, as in the previous step. |
:::
| `DropCapability=all`, `NoNewPrivileges=true` | Remove privileges the server doesn't need. |
| `PublishPort=127.0.0.1:{{ vars.port }}:8080` | Make the server reachable at `http://localhost:{{ vars.port }}`, but only from this computer. |
| `Volume`, `LLAMA_CACHE` | Store downloaded models in a Podman *volume* named `llm-models`, a storage area that Podman creates the first time the service starts. Models in the volume survive when the container is replaced or updated, so they're only downloaded once. |
| `-hf {{ hardware.model_hf }}` | Download {{ hardware.model_name }} from Hugging Face on first start. Hugging Face is where most open models are published, and this repository has a ready-to-use GGUF conversion. |
| `--no-mmproj` | Skip the model's image-understanding component, which a coding agent doesn't need. This saves almost 1 GB of memory. |
| `--alias {{ hardware.model_alias }}` | The short name your coding agent uses to refer to the model. |
| `--ctx-size {{ hardware.ctx }}` | Reserve memory for a {{ hardware.ctx_label }} context window. |
::: when hardware=radeon-24
| `--cache-type-k q8_0 --cache-type-v q8_0` | Store the context cache at 8-bit precision, which halves its size with very little effect on quality. This is what lets a 128K-token context fit on your GPU alongside the model. |
:::
| `--n-gpu-layers all` | Run the entire model on the GPU. |
::: when hardware=strix-64,strix-128
| `--load-mode none` | Load the whole model into memory at startup, instead of reading it from disk on demand. This is much faster on Ryzen AI Max systems. |
:::
| `--flash-attn on` | Use flash attention, a faster and more memory-efficient way of computing attention. |
::: when goal=editor
| `--reasoning off` | Answer right away, without reasoning first. Editor requests are usually short, and quick answers matter more there. |
| `--temp`, `--top-p`, `--top-k`, `--min-p`, `--presence-penalty` | The sampling settings Qwen recommends when reasoning is off. They control how the model chooses each word. |
:::
::: when goal=agent
| `--temp`, `--top-p`, `--top-k`, `--min-p` | {{ hardware.thinking_desc }} They control how the model chooses each word. |
:::
| `TimeoutStartSec=900` | Give the service up to 15 minutes to start, in case the image needs to be downloaded again. |
| `WantedBy=default.target` | Start the service automatically when you log in. |
:::
