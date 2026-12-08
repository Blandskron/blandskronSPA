const header = document.querySelector<HTMLElement>(".glass-header");

if (header) {
  let scrolled = false;

  const updateHeader = () => {
    const pastThreshold = window.scrollY > 24;
    if (pastThreshold === scrolled) return;
    scrolled = pastThreshold;
    header.toggleAttribute("data-scrolled", scrolled);
  };

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

if (
  "IntersectionObserver" in window &&
  window.matchMedia("(prefers-reduced-motion: no-preference)").matches
) {
  const observed = new WeakSet<Element>();
  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        const { target, isIntersecting } = entry;
        // The first notification identifies content already in view on load.
        if (isIntersecting) {
          observer.unobserve(target);
          if (observed.has(target)) target.classList.add("is-revealing");
        }
        observed.add(target);
      }
    },
    { rootMargin: "0px 0px -36px", threshold: 0 },
  );

  for (const element of document.querySelectorAll("[data-reveal]")) {
    observer.observe(element);
  }
}
