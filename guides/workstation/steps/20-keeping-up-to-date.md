+++
title = "Keeping up to date"
numbered = false
+++
The service uses a fixed llama.cpp build, so the engine changes only when you decide to update it. New builds often bring speed improvements and support for new models. To update:

1. Find the newest build number on the [llama.cpp releases page](https://github.com/ggml-org/llama.cpp/releases) (for example, `b13500`).
2. Download the new image: `podman pull ghcr.io/ggml-org/llama.cpp:server-rocm-b13500`
3. Change the number in the `Image=` line of `~/.config/containers/systemd/llama-server.container`.
4. Restart the service:

   ```
   systemctl --user daemon-reload
   systemctl --user restart llama-server
   ```

If the new build causes problems, change the number back and restart again. Remove old images with `podman image prune`.

Your models stay in the `llm-models` volume, so updating the engine doesn't download them again.
