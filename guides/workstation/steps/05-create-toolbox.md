+++
title = "Create a toolbox for your coding agent"
when = "goal=agent"
+++
Your coding agent will run in a *Toolbx* container: a Fedora environment that shares your home directory with your system, so the agent can work on your projects without anything being installed on your host.

::: details More about Toolbx
Toolbx containers share your home directory, network, and user account with your system, so programs in them work on your files as if they were installed normally. Software you install there doesn't change your host system, which makes Toolbx the standard way to add command-line tools on Atomic desktops, and it works just the same on Workstation.

A toolbox is a convenience, not a security boundary: anything running in it can read and change the files in your home directory.
:::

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
