/* Aplicacion temprana y conmutador de tema sin parpadeo (clave bsk-cl-theme) */
(function () {
  var KEY = "bsk-cl-theme";
  var root = document.documentElement;
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function readStored() {
    try {
      var val = localStorage.getItem(KEY);
      if (val === "light" || val === "dark" || val === "system") return val;
    } catch (e) {}
    return "system";
  }

  function resolveEffective(mode) {
    if (mode === "light" || mode === "dark") return mode;
    if (root.hasAttribute("data-theme-forced")) {
      return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
    }
    return mq && mq.matches ? "dark" : "light";
  }

  function syncControls(mode, effective) {
    var meta = document.getElementById("theme-color");
    if (meta) meta.setAttribute("content", effective === "dark" ? "#090909" : "#FFFFFF");

    var toggle = document.getElementById("theme-btn");
    if (toggle) {
      var label =
        effective === "dark"
          ? toggle.getAttribute("data-label-claro") || "Cambiar a modo claro"
          : toggle.getAttribute("data-label-oscuro") || "Cambiar a modo oscuro";
      toggle.setAttribute("aria-label", label);
      toggle.setAttribute("aria-pressed", String(effective === "dark"));
    }

    var opts = document.querySelectorAll("[data-theme-option]");
    for (var i = 0; i < opts.length; i++) {
      var active = opts[i].getAttribute("data-theme-option") === mode;
      opts[i].setAttribute("aria-pressed", String(active));
    }
  }

  function applyMode(mode, persist) {
    var effective = resolveEffective(mode);
    root.setAttribute("data-theme", effective);
    root.setAttribute("data-theme-mode", mode);
    if (persist) {
      root.removeAttribute("data-theme-forced");
      try {
        localStorage.setItem(KEY, mode);
      } catch (e) {}
    }
    syncControls(mode, effective);
  }

  var initialMode = readStored();
  if (!root.hasAttribute("data-theme-forced")) {
    applyMode(initialMode, false);
  }

  if (mq && mq.addEventListener) {
    mq.addEventListener("change", function () {
      if (readStored() === "system" && !root.hasAttribute("data-theme-forced")) {
        applyMode("system", false);
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    var currentEffective = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
    syncControls(readStored(), currentEffective);

    var toggle = document.getElementById("theme-btn");
    if (toggle) {
      toggle.addEventListener("click", function () {
        var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        applyMode(next, true);
      });
    }

    var opts = document.querySelectorAll("[data-theme-option]");
    for (var i = 0; i < opts.length; i++) {
      opts[i].addEventListener("click", function (ev) {
        var chosen = ev.currentTarget.getAttribute("data-theme-option") || "system";
        applyMode(chosen, true);
      });
    }
  });
})();
