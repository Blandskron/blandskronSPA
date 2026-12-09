/* Formulario de contacto: foco en el resumen de errores y protección contra doble envío (BSK-056). */
(function () {
  "use strict";

  var summary = document.getElementById("form-error-summary");
  if (summary) {
    summary.focus({ preventScroll: true });
    summary.scrollIntoView({ block: "start" });
  }

  var forms = document.querySelectorAll("form[data-contact-form]");

  function liberar(form) {
    form.removeAttribute("data-submitting");
    form.removeAttribute("aria-busy");
    var boton = form.querySelector('button[type="submit"]');
    if (boton) {
      boton.disabled = false;
    }
  }

  forms.forEach(function (form) {
    var estado = form.querySelector(".form-status");

    form.addEventListener("submit", function (ev) {
      if (form.getAttribute("data-submitting") === "true") {
        ev.preventDefault();
        return;
      }
      form.setAttribute("data-submitting", "true");
      form.setAttribute("aria-busy", "true");
      var boton = form.querySelector('button[type="submit"]');
      if (boton) {
        boton.disabled = true;
      }
      if (estado) {
        estado.textContent = "Enviando tu solicitud…";
      }
    });
  });

  /* Al volver con el botón Atrás (bfcache) el formulario debe quedar usable otra vez. */
  window.addEventListener("pageshow", function (ev) {
    if (!ev.persisted) {
      return;
    }
    forms.forEach(function (form) {
      liberar(form);
      var estado = form.querySelector(".form-status");
      if (estado) {
        estado.textContent = "";
      }
    });
  });
})();
