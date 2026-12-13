+++
title = "Check that your GPU is ready"
+++
Fedora's kernel includes the `amdgpu` driver for AMD graphics, so there's nothing to install. The container that runs the model needs access to the GPU through a few device files.

::: when hardware=radeon-24,radeon-32
Check that they exist:

```
ls -l /dev/kfd /dev/dri/renderD*
```

You should see output similar to this:

```
crw-rw-rw-. 1 root render 234,   0 Dec 13 09:12 /dev/kfd
crw-rw-rw-. 1 root render 226, 128 Dec 13 09:12 /dev/dri/renderD128
```

If the permissions show `crw-rw----` instead of `crw-rw-rw-`, add yourself to the `render` group with `sudo usermod -a -G render $USER`, then log out and back in. (On Atomic desktops, first run `grep -E '^render:' /usr/lib/group | sudo tee -a /etc/group`, because system groups are stored differently there.)

::: details What these devices are
- `/dev/kfd` is the interface ROCm uses to run computations on the GPU.
- `/dev/dri/renderD128` is the GPU's *render node*. If you see more than one, your computer also has integrated graphics; that's fine.
- `crw-rw-rw-` means any local user may use the device, which is Fedora's default.
:::

<!-- VERIFY: Default permissions of /dev/kfd and renderD* on Fedora with an AMD GPU (expected 0666). -->
:::
::: when hardware=strix-64,strix-128
Check that the GPU's render node exists:

```
ls -l /dev/dri/renderD*
```

You should see output similar to this:

```
crw-rw-rw-. 1 root render 226, 128 Dec 13 09:12 /dev/dri/renderD128
```

This is the GPU's *render node*, the device programs use to run work on the GPU. `crw-rw-rw-` means any local user may use it, which is Fedora's default.

### Check how much memory the GPU can use

On Ryzen AI Max systems, the CPU and GPU share the same memory. See how much of it the GPU can use:

```
cat /sys/class/drm/card*/device/mem_info_vram_total
cat /sys/class/drm/card*/device/mem_info_gtt_total
```

The first number is the GPU's dedicated memory, the second its shared memory limit, both in bytes. For example, `536870912` is 0.5 GB, and `68719476736` is 64 GB.

:::
::: when hardware=strix-64
On a 64 GB system, the shared memory limit should be about 32 GB, which is plenty for the model and context in this tutorial (about 24 GB together).
:::
::: when hardware=strix-128
On a 128 GB system, the shared memory limit should be about 64 GB, which is plenty for the model and context in this tutorial (about 44 GB together).
:::
::: when hardware=strix-64,strix-128
::: details How a Ryzen AI Max GPU gets its memory
The GPU gets memory in two ways:

- **Dedicated memory**, set aside by your computer's firmware at startup. The rest of the system can't use it.
- **Shared memory** (called *GTT*), which the GPU borrows from the system as needed. By default, Linux lets the GPU use up to half of your memory this way.

AMD recommends setting the firmware's dedicated graphics memory to its minimum (often 512 MB) and relying on shared memory instead, because dedicated memory is permanently unavailable to the rest of the system. If your firmware setup (often called "UMA frame buffer size" or "iGPU memory") is set much higher, consider lowering it the next time you restart. It isn't required for this tutorial.
:::

<!-- VERIFY: GTT default of half of RAM on Fedora 44/45 kernels; firmware setting names on common Ryzen AI Max systems. -->
:::
