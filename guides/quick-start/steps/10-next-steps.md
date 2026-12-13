+++
title = "Where to go from here"
numbered = false
+++
**Keep a model running all the time.** The [full workstation guide]({{ vars.workstation_guide }}) runs llama-server as a service that starts when you log in, so your coding agent, your editor, and other tools can all use it at any time. It also shows every llama-server setting in one file, so you can tune it.

**Use the model from your code editor.** The workstation guide also sets up the Zed editor's built-in assistant with a local model.

**Try other models.** `ramalama sandbox` works with any model RamaLama can download. Before you try one, check that it fits your memory: the [decision guide]({{ vars.decision_guide }}) explains how to estimate that, and describes other models worth trying.

**Keep RamaLama up to date.** RamaLama is updated with the other packages in your toolbox: run `sudo dnf upgrade` inside it. New RamaLama releases also bring newer container images, with newer versions of llama.cpp and the coding agents.
