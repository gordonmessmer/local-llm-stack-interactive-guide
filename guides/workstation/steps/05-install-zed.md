+++
title = "Install Zed"
when = "editor=zed"
+++
Install Zed with its official installer:

```
curl -f https://zed.dev/install.sh | sh
```

The installer puts Zed in your home directory (`~/.local/zed.app`), adds a `zed` command, and adds Zed to your desktop's application menu. It doesn't need administrator access or change your system, so it works the same way on Workstation and on Atomic desktops. Don't start Zed yet; you'll configure it first.

::: details Why use Zed's installer?
Zed's installer is the installation method the Zed project recommends and supports on Linux. Zed keeps itself up to date: when a new release is available, it downloads it and offers to restart. To uninstall Zed later, run `zed --uninstall`.

Zed is also available on Flathub, but that package is maintained by the community rather than the Zed project, and Flatpak's sandbox can interfere with the language tools and terminal commands that Zed's assistant relies on.
:::
