/* Comportamiento progresivo de cabecera, menu movil, frase rotativa, aparicion y pestanas ARIA */
(function () {
  document.body.classList.remove("no-js");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 1. Estado de cabecera al hacer scroll
  var header = document.getElementById("header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("scrolled", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // 2. Menu movil accesible (cierre con Escape, al navegar y clic fuera)
  var menuBtn = document.querySelector(".menu-btn");
  var mobileNav = document.getElementById("mobile-nav");
  if (menuBtn && mobileNav) {
    var closeMenu = function (restoreFocus) {
      if (!mobileNav.classList.contains("open")) return;
      mobileNav.classList.remove("open");
      menuBtn.setAttribute("aria-expanded", "false");
      if (restoreFocus) menuBtn.focus();
    };

    menuBtn.addEventListener("click", function () {
      var isOpen = mobileNav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(isOpen));
    });

    mobileNav.addEventListener("click", function (ev) {
      if (ev.target && ev.target.closest("a")) closeMenu(false);
    });

    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && mobileNav.classList.contains("open")) {
        ev.preventDefault();
        closeMenu(true);
      }
    });

    document.addEventListener("pointerdown", function (ev) {
      if (
        mobileNav.classList.contains("open") &&
        ev.target &&
        !mobileNav.contains(ev.target) &&
        !menuBtn.contains(ev.target)
      ) {
        closeMenu(false);
      }
    });
  }

  // 3. Frase rotativa del hero (pausada con prefers-reduced-motion)
  var rotator = document.getElementById("rotator");
  if (rotator && !reduce) {
    var rawPhrases = rotator.getAttribute("data-phrases") || "";
    var phrases = rawPhrases
      .split("|")
      .map(function (s) {
        return s.trim();
      })
      .filter(Boolean);
    if (phrases.length > 1) {
      var idx = 0;
      window.setInterval(function () {
        rotator.classList.add("out");
        window.setTimeout(function () {
          idx = (idx + 1) % phrases.length;
          rotator.textContent = phrases[idx];
          rotator.classList.remove("out");
        }, 350);
      }, 3200);
    }
  }

  // 4. Aparicion progresiva al entrar en pantalla
  var reveals = document.querySelectorAll(".reveal, .lifecycle");
  if (reveals.length) {
    if ("IntersectionObserver" in window && !reduce) {
      var io = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("in");
              io.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px" }
      );
      reveals.forEach(function (el) {
        io.observe(el);
      });
    } else {
      reveals.forEach(function (el) {
        el.classList.add("in");
      });
    }
  }

  // 5. Pestanas WAI-ARIA (Industrias) sobre HTML renderizado en servidor
  var tablists = document.querySelectorAll('[role="tablist"]');
  tablists.forEach(function (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    if (!tabs.length) return;

    var selectTab = function (activeIndex, moveFocus) {
      tabs.forEach(function (tab, i) {
        var selected = i === activeIndex;
        tab.setAttribute("aria-selected", String(selected));
        tab.tabIndex = selected ? 0 : -1;
        var panelId = tab.getAttribute("aria-controls");
        var panel = panelId ? document.getElementById(panelId) : null;
        if (panel) panel.hidden = !selected;
      });
      if (moveFocus) tabs[activeIndex].focus();
    };

    tabs.forEach(function (tab, index) {
      tab.addEventListener("click", function () {
        selectTab(index, false);
      });
      tab.addEventListener("keydown", function (ev) {
        var count = tabs.length;
        var next = index;
        if (ev.key === "ArrowDown" || ev.key === "ArrowRight") next = (index + 1) % count;
        else if (ev.key === "ArrowUp" || ev.key === "ArrowLeft") next = (index - 1 + count) % count;
        else if (ev.key === "Home") next = 0;
        else if (ev.key === "End") next = count - 1;
        else return;
        ev.preventDefault();
        selectTab(next, true);
      });
    });

    selectTab(0, false);
  });
})();
