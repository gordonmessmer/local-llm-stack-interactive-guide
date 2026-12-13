// Adds a "Copy" button to every code block inside `root`.
(function () {
  "use strict";

  function addCopyButtons(root) {
    root.querySelectorAll("pre > code").forEach(function (code) {
      var pre = code.parentElement;
      if (pre.querySelector(".copy-button")) {
        return;
      }
      var button = document.createElement("button");
      button.type = "button";
      button.className = "copy-button";
      button.textContent = "Copy";
      button.setAttribute("aria-label", "Copy code to clipboard");
      button.addEventListener("click", function () {
        navigator.clipboard.writeText(code.innerText).then(
          function () {
            button.textContent = "Copied";
            setTimeout(function () { button.textContent = "Copy"; }, 2000);
          },
          function () {
            button.textContent = "Press Ctrl+C";
          }
        );
      });
      pre.appendChild(button);
    });
  }

  window.addCopyButtons = addCopyButtons;
  if (navigator.clipboard) {
    document.addEventListener("DOMContentLoaded", function () {
      addCopyButtons(document);
    });
  }
})();
