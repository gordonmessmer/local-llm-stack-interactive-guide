+++
title = "Changing settings"
numbered = false
+++
To change how llama-server runs, edit `~/.config/containers/systemd/llama-server.container`, then reload and restart the service:
::: when goal=agent

Do this on your host, not in the toolbox: open a new terminal window first.
:::

```
systemctl --user daemon-reload
systemctl --user restart llama-server
```

::: when goal=agent
### Faster replies without reasoning

{{ hardware.model_name }} reasons before every answer. That's slower, but more accurate on difficult tasks. If you'd rather have faster replies for routine work, turn reasoning off by replacing the sampling settings at the end of the `Exec=` line with these, which Qwen recommends for that mode:

```
--reasoning off --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5
```
:::
::: when goal=editor
### Turning reasoning on

With reasoning off, {{ hardware.model_name }} answers right away. For difficult questions, such as tracking down a subtle bug or planning a large change, reasoning first gives noticeably better answers, at the cost of a wait before each reply. To turn it on, replace the settings at the end of the `Exec=` line with these, which Qwen recommends for coding with reasoning:

```
--temp 0.6 --top-p 0.95 --top-k 20 --min-p 0.0
```
:::

### A longer or shorter context window

If you change `--ctx-size`, change the matching setting
::: when agent=goose
in Goose too: `GOOSE_CONTEXT_LIMIT` in `~/.bashrc.d/goose-local.sh`.
:::
::: when agent=pi
in Pi too: `contextWindow` in `~/.pi/agent/models.json`.
:::
::: when editor=zed
in Zed too: `max_tokens` in `~/.config/zed/settings.json`.
:::


### Running the server only when you need it

The server keeps the model loaded in memory while it runs. To free that memory, stop it with `systemctl --user stop llama-server`, and start it again with `systemctl --user start llama-server`. To stop it from starting automatically when you log in, remove the `[Install]` section from the service file and reload.

### Other models and tools

This tutorial uses one model and one way of running it, chosen to suit your hardware. The [decision guide]({{ vars.decision_guide }}) describes the alternatives at each layer: other models worth trying, other inference engines and management tools, and other coding agents and editors. It also explains how to estimate whether a model will fit your memory.
