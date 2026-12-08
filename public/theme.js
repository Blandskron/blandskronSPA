(() => {
  const key = "blandskron-theme";
  const root = document.documentElement;

  try {
    if (localStorage.getItem(key) === "light") root.dataset.theme = "light";
  } catch {
    // Storage may be unavailable. The theme still works for this page.
  }

  const chromeColor = document.querySelector('meta[name="theme-color"]');
  function updateChrome(light) {
    chromeColor?.setAttribute("content", light ? "#eeedf3" : "#090909");
  }
  updateChrome(root.dataset.theme === "light");

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector(".theme-toggle");
    if (!button) return;

    button.setAttribute("aria-pressed", String(root.dataset.theme === "light"));
    button.hidden = false;
    let transition;
    button.addEventListener("click", () => {
      const light = root.dataset.theme !== "light";
      root.classList.add("theme-changing");
      clearTimeout(transition);
      root.dataset.theme = light ? "light" : "dark";
      button.setAttribute("aria-pressed", String(light));
      updateChrome(light);
      transition = setTimeout(
        () => root.classList.remove("theme-changing"),
        260,
      );

      try {
        localStorage.setItem(key, light ? "light" : "dark");
      } catch {
        // Keep the current page usable even when preferences cannot be saved.
      }
    });
  });
})();
