// Builds the questions form from GUIDE_DATA, keeps answers in the URL, and
// shows the pre-rendered tutorial for the selected combination of answers.
(function () {
  "use strict";

  var data = window.GUIDE_DATA;
  var form = document.getElementById("questions");
  var placeholder = document.getElementById("tutorial-placeholder");
  var header = document.getElementById("tutorial-header");
  var body = document.getElementById("tutorial-body");
  var statusBox = document.getElementById("setup-status");
  var setupLabel = document.getElementById("setup-label");
  var liveRegion = document.getElementById("update-status");
  var answers = {};
  var placeholderText = placeholder.querySelector("p").textContent;

  function conditionHolds(terms) {
    return terms.every(function (term) {
      var answer = answers[term.q];
      var matches = term.values.indexOf(answer) !== -1;
      return term.positive ? matches : !matches;
    });
  }

  function visibleQuestions() {
    // Questions are evaluated in order, so a hidden question's answer is
    // dropped before later conditions are checked.
    var visible = [];
    data.questions.forEach(function (q) {
      if (conditionHolds(q.showIf)) {
        visible.push(q);
      } else {
        delete answers[q.id];
      }
    });
    return visible;
  }

  function buildForm() {
    data.questions.forEach(function (q) {
      var fieldset = document.createElement("fieldset");
      fieldset.id = "q-" + q.id;
      fieldset.className = "question";

      var legend = document.createElement("legend");
      legend.textContent = q.text;
      fieldset.appendChild(legend);

      if (q.help) {
        var help = document.createElement("p");
        help.className = "question-help";
        help.textContent = q.help;
        fieldset.appendChild(help);
      }

      q.options.forEach(function (opt) {
        var id = "q-" + q.id + "-" + opt.id;
        var label = document.createElement("label");
        label.className = "option" + (opt.available ? "" : " unavailable");
        label.htmlFor = id;

        var input = document.createElement("input");
        input.type = "radio";
        input.name = q.id;
        input.value = opt.id;
        input.id = id;
        input.disabled = !opt.available;
        input.addEventListener("change", function () {
          answers[q.id] = opt.id;
          update(true);
        });
        label.appendChild(input);

        var text = document.createElement("span");
        text.className = "option-text";
        var title = document.createElement("span");
        title.className = "option-label";
        title.textContent = opt.label;
        text.appendChild(title);
        if (opt.note) {
          var note = document.createElement("span");
          note.className = "option-note";
          note.textContent = " (" + opt.note + ")";
          title.appendChild(note);
        }
        if (opt.description) {
          var desc = document.createElement("span");
          desc.className = "option-description";
          desc.textContent = opt.description;
          text.appendChild(desc);
        }
        label.appendChild(text);
        fieldset.appendChild(label);
      });
      form.appendChild(fieldset);
    });
  }

  function readUrl() {
    var params = new URLSearchParams(window.location.search);
    data.questions.forEach(function (q) {
      var value = params.get(q.id);
      var valid = q.options.some(function (o) { return o.id === value && o.available; });
      if (valid) {
        answers[q.id] = value;
      }
    });
  }

  function update(userChange) {
    var visible = visibleQuestions();

    data.questions.forEach(function (q) {
      var fieldset = document.getElementById("q-" + q.id);
      var shown = visible.indexOf(q) !== -1;
      fieldset.hidden = !shown;
      q.options.forEach(function (opt) {
        document.getElementById("q-" + q.id + "-" + opt.id).checked = answers[q.id] === opt.id;
      });
    });

    var params = new URLSearchParams();
    visible.forEach(function (q) {
      if (answers[q.id]) {
        params.set(q.id, answers[q.id]);
      }
    });
    var query = params.toString();
    history.replaceState(null, "", query ? "?" + query : window.location.pathname);

    var complete = visible.every(function (q) { return answers[q.id]; });
    if (!complete) {
      placeholder.querySelector("p").textContent = placeholderText;
      placeholder.hidden = false;
      header.hidden = true;
      body.innerHTML = "";
      return;
    }

    var key = visible.map(function (q) { return answers[q.id]; }).join("_");
    var path = data.paths[key];
    if (!path) {
      placeholder.hidden = false;
      header.hidden = true;
      body.innerHTML = "";
      placeholder.querySelector("p").textContent =
        "There is no tutorial for this combination yet.";
      return;
    }

    placeholder.hidden = true;
    header.hidden = false;
    setupLabel.textContent = path.label;
    statusBox.innerHTML = path.status;
    body.innerHTML = path.html;
    document.getElementById("link-share").href = "?" + query;
    document.getElementById("link-static").href = "paths/" + key + ".html";
    document.getElementById("link-markdown").href = "markdown/" + key + ".md";
    if (window.addCopyButtons && navigator.clipboard) {
      window.addCopyButtons(body);
    }
    if (userChange) {
      liveRegion.textContent = "Tutorial updated for: " + path.label;
    }
  }

  buildForm();
  readUrl();
  update(false);
})();
