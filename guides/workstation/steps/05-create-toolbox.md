+++
title = "Create a toolbox for your coding agent"
+++
Your coding agent will run in a *Toolbx* container. Toolbx creates a Fedora environment that shares your home directory, network, and user account with your system, so programs in it can work on your projects as if they were installed normally. Software you install there doesn't change your host system, which makes it the standard way to add command-line tools on Atomic desktops, and works just the same on Workstation.

::: when agent=goose
Create a toolbox named `ai`, then enter it:

```
toolbox create ai
toolbox enter ai
```
:::
::: when agent=pi
Pi is packaged in Fedora 45 and later. Check your Fedora version:

```
cat /etc/fedora-release
```

If it's Fedora 45 or later, create a toolbox named `ai`:

```
toolbox create ai
```

If it's Fedora 44, create a Fedora 45 toolbox instead. Toolbx can run a newer Fedora release than your host:

```
toolbox create --release 45 ai
```

Then enter the toolbox:

```
toolbox enter ai
```
:::

Your prompt changes to show that you're inside the toolbox. The remaining commands in this tutorial run inside it, unless they say otherwise. To return to it later, open a terminal and run `toolbox enter ai` again.
