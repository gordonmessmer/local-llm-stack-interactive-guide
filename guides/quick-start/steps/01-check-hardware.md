+++
title = "Check that your GPU is ready"
+++
Fedora's kernel includes the `amdgpu` driver for AMD graphics, so there's nothing to install. The model's container uses the GPU through its *render node*, the device programs use to run work on the GPU. Check that it exists:

```
ls -l /dev/dri/renderD*
```

You should see output similar to this:

```
crw-rw-rw-. 1 root render 226, 128 Dec 13 09:12 /dev/dri/renderD128
```

`crw-rw-rw-` means any local user may use the device, which is Fedora's default. If you see more than one render node, your computer also has integrated graphics; that's fine.

::: when hardware=strix-64,strix-128
### Check how much memory the GPU can use

On Ryzen AI Max systems, the CPU and GPU share the same memory. See how much of it the GPU can use:

```
cat /sys/class/drm/card*/device/mem_info_gtt_total
```

The number is the GPU's shared memory limit, in bytes. For example, `68719476736` is 64 GB.

:::
::: when hardware=strix-64
On a 64 GB system, the limit should be about 32 GB, which is plenty for the model and context in this tutorial ({{ hardware.memory_expect }} together).
:::
::: when hardware=strix-128
On a 128 GB system, the limit should be about 64 GB, which is plenty for the model and context in this tutorial ({{ hardware.memory_expect }} together).
:::
::: when hardware=strix-64,strix-128
::: details How a Ryzen AI Max GPU gets its memory
The GPU gets memory in two ways:

- **Dedicated memory**, set aside by your computer's firmware at startup. The rest of the system can't use it.
- **Shared memory** (called *GTT*), which the GPU borrows from the system as needed. By default, Linux lets the GPU use up to half of your memory this way.

AMD recommends setting the firmware's dedicated graphics memory to its minimum (often 512 MB) and relying on shared memory instead, because dedicated memory is permanently unavailable to the rest of the system.
:::

<!-- VERIFY: GTT default of half of RAM on Fedora 44/45 kernels. -->
:::
