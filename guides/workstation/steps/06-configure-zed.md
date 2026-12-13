+++
title = "Connect Zed to your model"
when = "editor=zed"
+++
Zed has built-in support for llama.cpp, so connecting it to your server only takes a few settings. Zed reads its settings from `~/.config/zed/settings.json`. Create the file:

```
mkdir -p ~/.config/zed
nano ~/.config/zed/settings.json
```

If the file already exists because you've used Zed before, add the settings below to the ones already there, instead of replacing them.

Enter the following, then save and exit (in nano: Ctrl+O, Enter, Ctrl+X):

```json
{
  "language_models": {
    "llama.cpp": {
      "api_url": "http://127.0.0.1:{{ vars.port }}",
      "auto_discover": false,
      "available_models": [
        {
          "name": "{{ hardware.model_alias }}",
          "display_name": "{{ hardware.model_name }} (local)",
          "max_tokens": {{ hardware.ctx }},
          "supports_tools": true,
          "supports_images": false
        }
      ]
    }
  },
  "agent": {
    "default_model": {
      "provider": "llama.cpp",
      "model": "{{ hardware.model_alias }}"
    }
  },
  "edit_predictions": {
    "provider": "none"
  },
  "telemetry": {
    "diagnostics": false,
    "metrics": false
  },
  "show_sign_in": false
}
```

Now start Zed from your application menu, or by running `zed` in a terminal.

::: details What each setting does
| Setting | What it does |
|---|---|
| `language_models` → `llama.cpp` | Connects Zed to your llama-server. `127.0.0.1` is your own computer. |
| `available_models` | Describes your model: the name you set with `--alias` in the service file, a friendly name to show in Zed, its context window (matching `--ctx-size`), and that it can use tools but not read images. Listing the model here, rather than letting Zed discover it, makes sure Zed knows the full context size. |
| `agent` → `default_model` | Makes your local model the default in Zed's Agent Panel. |
| `edit_predictions` | Turns off Zed's *edit predictions*, suggestions that appear as you type. By default these come from a model hosted by Zed, which would send your code to Zed's servers. |
| `telemetry` | Stops Zed from sending usage statistics and crash reports. |
| `show_sign_in` | Hides the sign-in button. You don't need a Zed account to use your own model; an account is only needed for Zed's collaboration features and hosted models. |
:::

> **Everything stays on your computer.** With these settings, Zed sends your code and questions only to your own llama-server.
