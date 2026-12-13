+++
title = "Changing settings"
numbered = false
+++
To change how llama-server runs, edit `~/.config/containers/systemd/llama-server.container` on your host (not in the toolbox; open a new terminal), then reload and restart the service:

```
systemctl --user daemon-reload
systemctl --user restart llama-server
```

### Faster replies without reasoning

{{ hardware.model_name }} reasons before every answer. That's slower, but more accurate on difficult tasks. If you'd rather have faster replies for routine work, turn reasoning off by adding `--reasoning off` to the `Exec=` line, and change the sampling settings to the ones Qwen recommends for that mode:

```
--reasoning off --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5
```

### A longer or shorter context window

If you change `--ctx-size`, change the matching setting in {{ agent.name }} too:
::: when agent=goose
`GOOSE_CONTEXT_LIMIT` in `~/.bashrc.d/goose-local.sh`.
:::
::: when agent=pi
`contextWindow` in `~/.pi/agent/models.json`.
:::

::: when hardware=radeon-24
On your 24 GB GPU, you can double the context to 131072 tokens by also storing the context cache at 8-bit precision, which halves its size with very little effect on quality. Add `--cache-type-k q8_0 --cache-type-v q8_0` next to `--ctx-size`.
:::

### Running the server only when you need it

The server keeps the model loaded in memory while it runs. To free that memory, stop it with `systemctl --user stop llama-server`, and start it again with `systemctl --user start llama-server`. To stop it from starting automatically when you log in, remove the `[Install]` section from the service file and reload.

### Other models and tools

This tutorial uses one model and one way of running it, chosen to suit your hardware. The [decision guide]({{ vars.decision_guide }}) describes the alternatives at each layer: other models worth trying, other inference engines and management tools, and other coding agents and editors. It also explains how to estimate whether a model will fit your memory.
