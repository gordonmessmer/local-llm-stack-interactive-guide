// Shared page behavior: copy buttons on code blocks, a button that expands or
// collapses every explanation, and expanding explanations when printing.
(function () {
  "use strict";

  function addCopyButtons(root) {
    if (!navigator.clipboard) {
      return;
    }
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

  function allDetails() {
    return Array.prototype.slice.call(document.querySelectorAll(".tutorial details"));
  }

  // Show the toggle only when there is something to expand, and keep its
  // label in step with the current state.
  function refreshToggle() {
    var button = document.getElementById("toggle-details");
    if (!button) {
      return;
    }
    var details = allDetails();
    button.hidden = details.length === 0;
    var anyClosed = details.some(function (d) { return !d.open; });
    button.textContent = anyClosed ? "Expand all explanations" : "Collapse all explanations";
    button.setAttribute("aria-expanded", anyClosed ? "false" : "true");
  }

  function setupToggle() {
    var button = document.getElementById("toggle-details");
    if (!button) {
      return;
    }
    button.addEventListener("click", function () {
      var details = allDetails();
      var open = details.some(function (d) { return !d.open; });
      details.forEach(function (d) { d.open = open; });
      refreshToggle();
    });
    // "toggle" events don't bubble, so listen in the capture phase.
    document.addEventListener("toggle", refreshToggle, true);
  }

  // Print every explanation, then restore what the reader had open.
  var openBeforePrint = null;
  window.addEventListener("beforeprint", function () {
    var details = allDetails();
    openBeforePrint = details.map(function (d) { return d.open; });
    details.forEach(function (d) { d.open = true; });
  });
  window.addEventListener("afterprint", function () {
    if (!openBeforePrint) {
      return;
    }
    allDetails().forEach(function (d, i) { d.open = openBeforePrint[i]; });
    openBeforePrint = null;
    refreshToggle();
  });

  // Called by guide.js after it replaces the tutorial.
  window.preparePage = function (root) {
    addCopyButtons(root);
    refreshToggle();
  };

  document.addEventListener("DOMContentLoaded", function () {
    setupToggle();
    window.preparePage(document);
  });
})();
