+++
title = "Install RamaLama in a toolbox"
+++
RamaLama will run in a *Toolbx* container: a Fedora environment that shares your home directory with your system, so nothing is installed on your host. Create a toolbox named `ramalama`, then enter it:

```
toolbox create ramalama
toolbox enter ramalama
```

Your prompt changes to show that you're inside the toolbox. The remaining commands in this tutorial run inside it, unless they say otherwise. To return to it later, open a terminal and run `toolbox enter ramalama` again.

Install RamaLama from Fedora's repositories, and check that it works:

```
sudo dnf install ramalama
ramalama version
```

::: details How RamaLama works from inside a toolbox
RamaLama starts its containers with Podman. Inside a toolbox, it notices where it's running and asks Podman on your host to start them, so the model's container gets direct access to your GPU. You don't need to configure anything for this. `ramalama info` shows `"Toolbox": true` when it's working this way.

Toolbx is a convenience, not a security boundary: programs in a toolbox can read and change the files in your home directory. That's why RamaLama runs the coding agent in a separate, more restricted container, as you'll see in step 4.
:::

<!-- VERIFY: ramalama from Fedora 44/45 repos is 0.26.0 or later and supports `sandbox` and toolbox detection. -->
