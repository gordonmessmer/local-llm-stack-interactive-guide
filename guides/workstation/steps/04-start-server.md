+++
title = "Start the server and download the model"
+++
Tell systemd to read the new file, then start the service:

```
systemctl --user daemon-reload
systemctl --user start llama-server
```

The first time it starts, llama-server downloads {{ hardware.model_name }} ({{ hardware.model_size }}). Follow its progress in the service log:

```
journalctl --user -u llama-server -f
```

When the model has loaded, the log shows lines similar to these. Press Ctrl+C to stop following the log; the server keeps running.

```
load_tensors: offloaded .../... layers to GPU
...
main: server is listening on http://0.0.0.0:8080
```

The `0.0.0.0` address is inside the container. On your computer, the server is only reachable at `localhost`.

<!-- VERIFY: Exact log lines for the model load. -->

From now on, the server starts automatically when you log in.

### Check that it works

Ask the server whether it's ready:

```
curl http://localhost:{{ vars.port }}/health
```

It answers `{"status":"ok"}` once the model has loaded.

Then send it a question through the same API your coding agent will use:

```
curl http://localhost:{{ vars.port }}/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "{{ hardware.model_alias }}", "messages": [{"role": "user", "content": "What is 17 times 6? Answer with just the number."}]}'
```

The answer comes back as JSON. Look for `"content":"102"`.
::: when goal=agent
You'll also see a `reasoning_content` field: {{ hardware.model_name }} reasons through a problem before it answers, which makes it more accurate.
:::

You can also chat with the model in a web browser at **http://localhost:{{ vars.port }}**. llama-server includes a simple chat page, which is handy for quick tests.

### Check that it runs on the GPU

The `offloaded ... layers to GPU` line in the log means the whole model is on the GPU. To see how much memory the GPU is using, run:

::: when hardware=radeon-24,radeon-32
```
cat /sys/class/drm/card*/device/mem_info_vram_used
```

This prints the bytes of video memory in use for each GPU. With the model loaded, expect {{ hardware.vram_expect }}.
:::
::: when hardware=strix-64,strix-128
```
cat /sys/class/drm/card*/device/mem_info_gtt_used
```

This prints the bytes of system memory the GPU is using. With the model loaded, expect {{ hardware.vram_expect }}.
:::
