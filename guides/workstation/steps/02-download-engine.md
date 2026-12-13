+++
title = "Download the inference engine"
+++
The llama.cpp project publishes official container images with everything needed to run models on your GPU. Download the {{ hardware.backend }} image ({{ hardware.image_size }}) now, so the service you create in the next step doesn't have to wait for it:

```
podman pull ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-{{ vars.llama_tag }}
```

The tag `{{ vars.llama_tag }}` is a specific stable release of llama.cpp. Using a fixed release means the engine changes only when you decide to update it (see [Keeping up to date](#keeping-up-to-date)).

::: details Why {{ hardware.backend }}?
::: when hardware=radeon-24,radeon-32
ROCm is AMD's open-source platform for running computations on its GPUs. It gives llama.cpp the best performance on Radeon graphics cards.
:::
::: when hardware=strix-64,strix-128
Vulkan is a standard graphics and compute interface that Fedora's Mesa drivers already provide. On Ryzen AI Max systems, it's currently the most stable way to run llama.cpp, and it generates text faster than AMD's ROCm platform. Its container image is also much smaller, because the drivers come from Fedora rather than the image.
:::
:::

Now check that the engine can see your GPU. This command runs the container once with access to the GPU and lists the devices it finds:

::: when hardware=radeon-24,radeon-32
```
podman run --rm \
  --device /dev/kfd --device /dev/dri \
  --security-opt label=disable \
  ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-{{ vars.llama_tag }} --list-devices
```

You should see your GPU, for example:

```
Available devices:
  ROCm0: AMD Radeon ... (... MiB, ... MiB free)
```

::: details What the options do
- `--device /dev/kfd --device /dev/dri` give the container access to the GPU's compute and render interfaces.
- `--security-opt label=disable` turns off SELinux labeling for this container only. Fedora's SELinux policy lets containers open the GPU's compute device but not map its memory, which ROCm needs. Without this option, ROCm fails with a misleading out-of-memory error. The container still runs as your user, without root privileges.
- `--rm` deletes the container when it exits.
:::

If no ROCm device is listed, see [Troubleshooting](#troubleshooting).
:::
::: when hardware=strix-64,strix-128
```
podman run --rm \
  --device /dev/dri \
  ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-{{ vars.llama_tag }} --list-devices
```

You should see your GPU, for example:

```
Available devices:
  Vulkan0: AMD Radeon 8060S Graphics (RADV GFX1151) (... MiB, ... MiB free)
```

The name should include `RADV`, Mesa's Vulkan driver for AMD GPUs.

::: details What the options do
`--device /dev/dri` gives the container access to the GPU, and `--rm` deletes the container when it exits.
:::

If no Vulkan device is listed, see [Troubleshooting](#troubleshooting).
:::

<!-- VERIFY: --list-devices output format with each image, and the memory reported on Ryzen AI Max. -->
