+++
title = "Removing everything"
numbered = false
+++
To remove everything this tutorial set up:

```
systemctl --user stop llama-server
rm ~/.config/containers/systemd/llama-server.container
systemctl --user daemon-reload
podman volume rm llm-models
podman rmi ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-{{ vars.llama_tag }}
```

::: when goal=agent
Then remove the toolbox: `toolbox rm --force ai`
:::

::: when agent=goose
Then remove Goose's settings: `rm -r ~/.bashrc.d/goose-local.sh ~/.config/goose ~/.local/share/goose`
:::
::: when agent=pi
Then remove Pi's settings: `rm -r ~/.pi`
:::
::: when editor=zed
To remove Zed as well, run `zed --uninstall`. If you don't use Zed for anything else, also remove its settings and data: `rm -r ~/.config/zed ~/.local/share/zed`. Otherwise, remove the `language_models` and `agent` sections you added to `~/.config/zed/settings.json`.
:::
