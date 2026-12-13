+++
title = "Troubleshooting"
numbered = false
+++
**The service fails to start.**
Read the end of its log with `journalctl --user -u llama-server -e`. If systemd says the unit doesn't exist, check the file name and location, then run `systemctl --user daemon-reload`. To see how Podman interpreted your files, run `/usr/libexec/podman/quadlet -dryrun -user`.

**An out-of-memory or "memory critical" error, although there's plenty of free memory.**
This usually means SELinux stopped ROCm from mapping the GPU's memory. Check that the service file includes `SecurityLabelDisable=true`.

**A real out-of-memory error.**
The model plus its context don't fit. Lower `--ctx-size` (for example, halve it) and restart the service. Close other programs that use a lot of GPU memory, such as games.

**No ROCm device is listed.**
Check that `/dev/kfd` exists: `ls -l /dev/kfd`. If it doesn't, the `amdgpu` driver may not have loaded; check `journalctl -k | grep -i amdgpu`. If your computer has both integrated and discrete AMD graphics, ROCm can get confused by the integrated one; add `Environment=HIP_VISIBLE_DEVICES=0` to the `[Container]` section, using the number of the GPU you want from the `--list-devices` output.

**The model's answers are garbled.**
This points to a problem in the GPU software rather than the model. Please report it (see the end of this tutorial), including your GPU and the image tag.

**Responses are very slow.**
Check the log for the `offloaded ... layers to GPU` line. If not every layer is on the GPU, the model and context don't fit; lower `--ctx-size`.
