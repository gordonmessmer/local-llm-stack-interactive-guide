+++
title = "Troubleshooting"
numbered = false
+++
**`ramalama: command not found`.**
You're not in the toolbox. Run `toolbox enter ramalama` first.

**An out-of-memory error, or the model is very slow.**
The model plus its context don't fit in your GPU's memory. Close other programs that use a lot of GPU memory, such as games, or halve the `--ctx-size` value.

**The agent can't read or write files in its directory.**
Check that you started the session in the directory you meant, and that `--workdir "$PWD"` is part of the command. Inside the agent's container, your directory is called `/work`.

**Something else goes wrong.**
Add `--debug` after `ramalama` to see the exact `podman` commands it runs, and the model server's messages:

```
ramalama --debug sandbox {{ agent.id }} ...
```

To see which containers are running, run `podman ps` in a terminal outside the toolbox.

<!-- VERIFY: `ramalama --debug` shows the engine commands and llama-server output for sandbox sessions. -->
