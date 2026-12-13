+++
title = "Removing everything"
numbered = false
+++
To remove the model, run this inside the toolbox:

```
ramalama rm {{ hardware.model_ref }}
```

Then, in a terminal outside the toolbox, remove the toolbox and the container images RamaLama downloaded:

```
toolbox rm --force ramalama
podman image prune --all
```

`podman image prune --all` removes every container image that no container is using, including any you downloaded for other purposes. To remove only RamaLama's, list them with `podman images` and remove each one with `podman rmi`.

Finally, delete the test directory: `rm -rf ~/agent-test`.
