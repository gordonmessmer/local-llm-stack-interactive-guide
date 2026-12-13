+++
title = "Install and configure Goose"
when = "agent=goose"
+++
Install Goose from the Fedora repositories:

```
sudo dnf install goose
goose --version
```

::: details About Goose versions
Goose's online documentation describes the newest upstream release, which may be newer than Fedora's package, so a few options there may not apply to your version.
:::

### Connect Goose to your model

Goose can use any server that offers the OpenAI-compatible API, including llama-server. You'll configure it with environment variables in a small file that your shell reads at startup. Because the toolbox shares your home directory, the file lives there.

Fedora's default shell configuration reads every file in `~/.bashrc.d/`. Create one for Goose:

```
mkdir -p ~/.bashrc.d
nano ~/.bashrc.d/goose-local.sh
```

Enter these lines, then save and exit:

```bash
# Goose: use the local llama-server
export GOOSE_PROVIDER=openai
export OPENAI_HOST=http://localhost:{{ vars.port }}
export OPENAI_API_KEY=local
export GOOSE_MODEL={{ hardware.model_alias }}
export GOOSE_CONTEXT_LIMIT={{ hardware.ctx }}
export GOOSE_MODE=approve
export GOOSE_TELEMETRY_OFF=1
```

Load the settings into your current terminal:

```
source ~/.bashrc.d/goose-local.sh
```

::: details What each setting does
| Setting | What it does |
|---|---|
| `GOOSE_PROVIDER=openai`, `OPENAI_HOST` | Use Goose's OpenAI-compatible connection, pointed at your own server instead of OpenAI's. |
| `OPENAI_API_KEY=local` | Goose requires a key, but llama-server doesn't check it, so any value works. |
| `GOOSE_MODEL={{ hardware.model_alias }}` | The model name you set with `--alias` in the service file. |
| `GOOSE_CONTEXT_LIMIT={{ hardware.ctx }}` | Tells Goose the size of the model's context window, so it can summarize long conversations before they overflow. It matches `--ctx-size` in the service file. |
| `GOOSE_MODE=approve` | Ask for your approval before every action. Goose's default is to act without asking. |
| `GOOSE_TELEMETRY_OFF=1` | Don't send usage statistics, and skip the question about it on first start. |
:::
