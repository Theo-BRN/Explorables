// Light/dark switch (top-right, beside the QR button). Load it in <head> so a saved choice applies before first paint.
// Pages colour themselves from prefers-color-scheme, overridden by :root[data-theme]; this sets data-theme.
// Fires "themechange" on window so pages that paint colours into a canvas can repaint.
(() => {
  const KEY = "theme",
    root = document.documentElement,
    sys = matchMedia("(prefers-color-scheme: dark)");
  try {
    const saved = localStorage.getItem(KEY);
    if (saved === "light" || saved === "dark") root.dataset.theme = saved;
  } catch {}
  const current = () => root.dataset.theme || (sys.matches ? "dark" : "light");

  const css = `
    .theme-btn {
      position: fixed; top: 0.9rem; right: 3.8rem; z-index: 10;
      display: grid; place-items: center;
      width: 2.4rem; height: 2.4rem; padding: 0;
      color: var(--muted); background: var(--paper);
      border: 1px solid var(--rule); border-radius: 6px; cursor: pointer;
    }
    .theme-btn:hover { color: var(--ink); border-color: var(--muted); }
    .theme-btn:focus-visible { outline: 2px solid var(--r); outline-offset: 2px; }
    .theme-btn svg { width: 18px; height: 18px; } /* pages size their own svgs to 100% */
  `;
  // the icon shows the mode a click switches to
  const MOON = `<svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 12.2A7 7 0 0 1 7.8 3.5a7 7 0 1 0 8.7 8.7Z"/></svg>`;
  const SUN = `<svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.8v2M10 16.2v2M1.8 10h2M16.2 10h2M4.2 4.2l1.4 1.4M14.4 14.4l1.4 1.4M4.2 15.8l1.4-1.4M14.4 5.6l1.4-1.4"/></svg>`;

  function mount() {
    const style = document.createElement("style");
    style.textContent = css;
    document.head.appendChild(style);
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "theme-btn";
    const update = () => {
      const dark = current() === "dark";
      btn.innerHTML = dark ? SUN : MOON;
      btn.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
    };
    btn.addEventListener("click", () => {
      const next = current() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try {
        localStorage.setItem(KEY, next);
      } catch {}
      update();
      dispatchEvent(new Event("themechange"));
    });
    sys.addEventListener("change", update); // follows the system until a choice is made
    update();
    document.body.appendChild(btn);
  }
  if (document.body) mount();
  else document.addEventListener("DOMContentLoaded", mount);
})();
