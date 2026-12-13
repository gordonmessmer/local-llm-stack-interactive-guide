+++
title = "Download the model"
+++
Download {{ hardware.model_name }} ({{ hardware.model_size }}) now, so you can follow its progress. This can take a while:

```
ramalama pull {{ hardware.model_ref }}
```

When it finishes, check that it's listed:

```
ramalama list
```

::: details What the model name means
- `hf://` tells RamaLama to download the model from Hugging Face, where most open models are published.
- `{{ hardware.model_ref }}` names a repository with a ready-to-use GGUF conversion of the model. GGUF is the file format llama.cpp uses.
- The part after the colon chooses the quantization: {{ hardware.model_quant }}. {{ hardware.quant_why }}

RamaLama keeps downloaded models in `~/.local/share/ramalama`, so they're only downloaded once, and you can run them again without an internet connection.
:::
