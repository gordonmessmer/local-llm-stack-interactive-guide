+++
title = "Removing everything"
numbered = false
+++
To remove everything this tutorial set up:

```
systemctl --user stop llama-server
rm ~/.config/containers/systemd/llama-server.container ~/.config/containers/systemd/llm-models.volume
systemctl --user daemon-reload
podman volume rm llm-models
podman rmi ghcr.io/ggml-org/llama.cpp:server-rocm-{{ vars.llama_tag }}
toolbox rm --force ai
```

::: when agent=goose
Then remove Goose's settings: `rm -r ~/.bashrc.d/goose-local.sh ~/.config/goose ~/.local/share/goose`
:::
::: when agent=pi
Then remove Pi's settings: `rm -r ~/.pi`
:::
