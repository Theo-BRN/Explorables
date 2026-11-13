// GitHub link (top-right, beside the theme switch) to the repo.
(() => {
  const REPO = "https://github.com/Theo-BRN/Explorables";

  const css = `
    .gh-btn {
      position: fixed; top: 0.9rem; right: 6.7rem; z-index: 10;
      display: grid; place-items: center;
      width: 2.4rem; height: 2.4rem; box-sizing: border-box;
      color: var(--muted); background: var(--paper);
      border: 1px solid var(--rule); border-radius: 6px;
    }
    .gh-btn:hover { color: var(--ink); border-color: var(--muted); }
    .gh-btn:focus-visible { outline: 2px solid var(--r); outline-offset: 2px; }
    .gh-btn svg { width: 18px; height: 18px; } /* pages size their own svgs to 100% */
  `;
  // GitHub's mark (Octicons, MIT)
  const MARK = `<svg width="18" height="18" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>`;

  function mount() {
    const style = document.createElement("style");
    style.textContent = css;
    document.head.appendChild(style);
    const a = document.createElement("a");
    a.className = "gh-btn";
    a.href = REPO;
    a.setAttribute("aria-label", "Source on GitHub");
    a.innerHTML = MARK;
    document.body.appendChild(a);
  }
  if (document.body) mount();
  else document.addEventListener("DOMContentLoaded", mount);
})();
