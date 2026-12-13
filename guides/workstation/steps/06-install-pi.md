+++
title = "Install and configure Pi"
when = "agent=pi"
+++
Install Pi from the Fedora repositories, along with two search tools it uses:

```
sudo dnf install pi-coding-agent fd-find ripgrep
pi --version
```

::: details Why install fd and ripgrep?
Pi uses `fd` and `ripgrep` to find files and search code quickly. Installing them from Fedora means Pi doesn't need to download its own copies on first start.
:::

### Connect Pi to your model

Pi reads its list of models from `~/.pi/agent/models.json`. Because the toolbox shares your home directory, the file lives there. Create it:

```
mkdir -p ~/.pi/agent
nano ~/.pi/agent/models.json
```

Enter the following, then save and exit:

```json
{
  "providers": {
    "llama-cpp": {
      "baseUrl": "http://127.0.0.1:{{ vars.port }}/v1",
      "api": "openai-completions",
      "apiKey": "local",
      "compat": {
        "maxTokensField": "max_tokens",
        "thinkingFormat": "qwen-chat-template"
      },
      "models": [
        {
          "id": "{{ hardware.model_alias }}",
          "name": "{{ hardware.model_name }} (local)",
          "reasoning": true,
          "contextWindow": {{ hardware.ctx }},
          "maxTokens": 16384
        }
      ]
    }
  }
}
```

If you already have a `models.json`, add the `llama-cpp` entry to its `providers` instead of replacing the file.

::: details What each setting does
| Setting | What it does |
|---|---|
| `baseUrl`, `api` | Connect to llama-server's OpenAI-compatible API. |
| `apiKey` | Pi requires a key, but llama-server doesn't check it, so any value works. |
| `maxTokensField` | Send the reply length limit in the form llama-server understands. |
| `thinkingFormat` | Control the model's reasoning the way Qwen models expect, so Pi can show the model's thinking and adjust how much it thinks. |
| `id` | The model name you set with `--alias` in the service file. |
| `reasoning` | Tells Pi that this model reasons before answering. |
| `contextWindow` | The size of the model's context window. It matches `--ctx-size` in the service file. |
| `maxTokens` | The longest reply the model may write in one turn, including its reasoning. |
:::

<!-- VERIFY: This models.json works with Pi 0.80.3 and llama-server (reasoning display, tool calls). -->
