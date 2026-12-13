+++
title = "Keeping up to date"
numbered = false
+++
The service uses a fixed llama.cpp release (`{{ vars.llama_tag }}`), so the engine changes only when you decide to update it. New releases often bring speed improvements and support for new models. To update:

1. Find the newest release on the [llama.cpp releases page](https://github.com/ggml-org/llama.cpp/releases). Stable releases are numbered like `v1.2.0`; the `b`-numbered builds between them are prereleases, which get new features sooner but are tested less.
2. Download the new image, for example: `podman pull ghcr.io/ggml-org/llama.cpp:{{ hardware.image }}-v1.2.0`
3. Change the version in the `Image=` line of `~/.config/containers/systemd/llama-server.container`.
4. Restart the service:

   ```
   systemctl --user daemon-reload
   systemctl --user restart llama-server
   ```

If the new release causes problems, change the version back and restart again. Remove old images with `podman image prune`.

Your models stay in the `llm-models` volume, so updating the engine doesn't download them again.
