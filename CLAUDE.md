# Explorables

Interactive explanations of pharmacology and maths concepts, currently used for teaching Cambridge students and as a portfolio. Live at <https://theo-brn.github.io/Explorables/>.

## Authorship

The design, architecture and content of this site are Theo Redfern-Nichols'. Each page teaches and explains something. The experiential order, the models behind the page, every interaction and UI decision and the visual design is all chosen by Theo. The HTML/CSS/JS implementation is AI-assisted, written to that direction and reviewed before it lands — specific commits in this repo are authored by Theo to allow this review.

## How to work here

**One piece at a time.** Build a single change, explain it, and stop. Theo reviews, iterates, and
commits and pushes himself — he wants to understand and approve everything, to avoid this being a fully vibe-coded project. **Never run `git commit` or `git push`.**

Working notes and the current task list live in `TODO.md` (gitignored, local only). `WORKFLOW.md` covers how to create and add a page.

## Hard rules

- **Never change an existing URL.** QR codes for these pages have been handed out to students. New
  pages go at new `{section}/{topic}/` paths. If a move is ever unavoidable, leave a redirect behind.
- **Titles only.** No subtitles, blurbs or explanatory prose on a page. The visuals do the
  explaining. Descriptions exist only in the hidden link-preview meta tags.
- **No byline on the explorable pages.** The GitHub icon top-right already says "this is mine,
  here's the source". Credit belongs on the container, not the work.
- **Toggles re-represent the same data** (lin/log axis, Saturation ↔ Scatchard, dose–response ↔
  Schild). They never add a new experiment or new data.
- **Link, never copy.** Other sites link to these pages; copies drift out of sync and dilute credit.

## Design principles

Clean, minimal, interpretable. The plainer option wins. Don't add invisible machinery to solve a
problem a static link or a plain element solves — clever can be a cost, not a feature.

Derived from what the pages already do, and worth keeping:

- **One editorial voice per page:** a title, the thing itself, and nothing else competing for
  attention.
- **Hairline rules, not boxes.** Lists are separated by `1px solid var(--rule)`; cards and borders
  are avoided.
- **Restraint in motion.** The only animation is a `→` fading in on hover at 0.15s, and
  `prefers-reduced-motion: reduce` turns it off.
- **A 44rem measure** for text, centred, with `padding-inline: 1.25rem`.
- **Numerals are tabular** (`font-variant-numeric: tabular-nums`) so live readouts don't jitter.
- **Everything works in both themes**, and in light, dark and system.
- **Phone-first stacking:** the two-column `.grid` layouts collapse to one column.

### Palette

Seven core tokens, defined three times over: on bare `:root` for light, under
`@media (prefers-color-scheme: dark)` guarded as `:root:not([data-theme="light"])`, and again under
`:root[data-theme="dark"]` so the toggle wins both ways. Dark blocks also set `color-scheme: dark`.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--paper` | `#f5f7fa` | `#141a21` | page background |
| `--ink` | `#1d2733` | `#e3e8ee` | body text |
| `--muted` | `#5b6878` | `#93a0b0` | secondary text, headings, footer |
| `--r` | `#2f6fb3` | `#7fb1ea` | accent; receptor/agonist |
| `--rule` | `#d5dce5` | `#2c3643` | hairlines |
| `--tint` | `#dde8f5` | `#1f3149` | hover wash |
| `--serif` | `"Source Serif 4", Georgia, serif` | — | the only typeface |

Domain tokens, added per page as needed: `--nr` antagonist/non-receptor (`#b0422e` / `#ec8a74`),
`--resp` response (`#a85a00` / `#f0a54f`), `--surg` surgical mask / lowest tier (`#4f7a4a` /
`#8fbf86`), `--lipid` (`#c9d2dd` / `#34404e`), `--cyto` (`#eaeef3` / `#19212a`), `--wall`. Body
type is `1.0625rem/1.65 var(--serif)`; `h1` is `2.1rem/1.15` at weight 600; section headings are
`0.8rem` uppercase, weight 600, `letter-spacing: 0.08em`, in `--muted`.

**Known deviations** — fix on contact, don't propagate: `maths/permutations-combinations/` inlines
the font stack instead of using `--serif`, and `tools/sheets-formula/` uses a different vocabulary
entirely (`--bg --fg --mut --line --acc --card --err`) with no `[data-theme]` support.

## Structure

- `index.html` is the contents page; each section is a `<section id="{section}">`.
- Pages live at `{section}/{topic}/index.html`. `{topic}` is descriptive, never numbered, so URLs
  survive reordering. Series order lives only on the contents page and in each page's Previous/Next
  nav.
- `{section}/index.html` currently just redirects to `../#{section}`.
- From a page, the root is `../../`: back link → `../../#{section}`, shared JS → `../../assets/`.
- Static, self-contained HTML with inline CSS and JS. **No build step.** Libraries from cdnjs only:
  KaTeX 0.16.9 for equations, qrcode-generator 1.4.4 for the QR button.

### Every page needs

- Link-preview tags straight after `<title>`: `description`, `og:type`, `og:site_name`, `og:title`,
  `og:description`, `og:url` (the full `https://theo-brn.github.io/Explorables/{section}/{topic}/`)
  and `twitter:card` = `summary`. These exist so links from other sites preview properly.
- `<script src="../../assets/theme.js">` and `.../github.js` in `<head>`.
- qrcode-generator from cdnjs then `<script src="../../assets/qr.js">` at the end of `<body>`.
- `:root[data-theme="dark"]` / `[data-theme="light"]` overrides, and a repaint on the `themechange`
  event for anything drawn into a canvas.

## Gotchas

- **Canvas ghosting:** reset the transform before clearing —
  `cx.setTransform(1,0,0,1,0,0); cx.clearRect(0,0,w,h); cx.setTransform(w/W,0,0,h/H,0,0);`
- **Dragging on graphs** needs `e.preventDefault()` plus `user-select: none` on `#graph`, or the
  page's text gets selected mid-drag.
- **Injected icons need an explicit size** — pages set a global `svg { width: 100% }`.
- **Local testing:** `python3 -m http.server` in the repo root, then
  `localhost:8000/{section}/{topic}/`.

## Hidden models

Not shown on the pages, but assumed by them: Affinity and Efficacy, Dose Ratios and Schild Plot all
use the operational model with τ = 3. Non-specific binding is linear, NSB = k[L].

## Settled, don't reopen

- The Schild intercept is labelled −log K_B, not pA₂.
- Competition Binding calls the labelled ligand K_L while Saturation Binding calls it K_A. The
  mismatch is accepted.
- The planned "Definitions" section was dropped.
