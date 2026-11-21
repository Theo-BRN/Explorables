#!/usr/bin/env python3
"""Regenerate index.html, including every tile's thumbnail.

    python3 scripts/thumbnails.py        # run from the repo root

WHY THIS EXISTS
    Each landing-page tile shows a miniature of its page's *default* figure -
    what a returning student last saw. The pharmacology pages all plot into a
    400x280 viewBox and the thumbnails are 200x140, so a thumbnail is that
    page's own figure at exactly half scale: the same G frame, the same
    equations at the same default slider values, the same colours and dash
    patterns. Only tick text and axis labels are dropped; there is no room for
    type that small. That is what makes a tile recognisable rather than
    decorative, and it is too fiddly to keep right by hand.

    This is NOT a build step - the site is still static, self-contained HTML
    that needs nothing to serve it. This script is a tool you run by hand when
    the landing page changes.

!!! index.html IS GENERATED. Hand edits to it are lost on the next run.
    Change this file instead, then re-run it.

ADDING A PAGE
    1. Read the page's defaults: its G frame, its axis ranges, the initial
       slider `value`s, which toggle starts pressed, and the equations. Use the
       page's own numbers - do not eyeball the curve.
    2. Write a thumbnail below, using the Fig helpers (axes, hgrid, vgrid,
       curve, guide, vdrop, mark). Reuse the page's own CSS class names so the
       styles below colour it the same way the page does.
    3. Add a LABELS entry (it becomes the SVG's aria-label) and a TILES entry.
    4. Re-run, then check the tile against the real page side by side.
"""
import math

# Every pharmacology page plots into a 400x280 viewBox, so the thumbnails are
# that same figure at exactly half scale: each page's own G, curves, guides and
# markers land where they land on the page. Tick text and axis labels are the
# only things dropped - there is no room for type at this size.
S = 0.5
def pt(x, y): return f"{x*S:.1f} {y*S:.1f}"

class Fig:
    """One page's plot area, in that page's own coordinates."""
    def __init__(s, x0, x1, y0, y1, ymax):
        s.x0, s.x1, s.y0, s.y1, s.ymax = x0, x1, y0, y1, ymax
    def sy(s, v): return s.y0 - (v / s.ymax) * (s.y0 - s.y1)
    def axes(s):
        return (f'<path class="ax" d="M {pt(s.x0,s.y0)} L {pt(s.x1,s.y0)}" />'
                f'<path class="ax" d="M {pt(s.x0,s.y0)} L {pt(s.x0,s.y1)}" />')
    def hgrid(s, vals, cls="gl"):
        return "".join(f'<path class="{cls}" d="M {pt(s.x0,s.sy(v))} L {pt(s.x1,s.sy(v))}" />' for v in vals)
    def vgrid(s, xs, cls="gl"):
        return "".join(f'<path class="{cls}" d="M {pt(x,s.y0)} L {pt(x,s.y1)}" />' for x in xs)
    def curve(s, sxf, f, cls, n=96):
        d = " L ".join(pt(sxf(i/n), s.sy(f(i/n))) for i in range(n+1))
        return f'<path class="{cls}" d="M {d}" />'
    def guide(s, v, x, cls="kd"):
        """The L-shaped guide the pages draw: y-axis across to x, then down."""
        return f'<path class="{cls}" d="M {pt(s.x0,s.sy(v))} L {pt(x,s.sy(v))} L {pt(x,s.y0)}" />'
    def vdrop(s, x, v, cls="drop"):
        return f'<path class="{cls}" d="M {pt(x,s.y0)} L {pt(x,s.sy(v))}" />'
    def mark(s, x, v, cls="pt", r=3.2):
        return f'<circle class="{cls}" cx="{x*S:.1f}" cy="{s.sy(v)*S:.1f}" r="{r}" />'

lin  = lambda g, lo, hi: (lambda t: g.x0 + (g.x1-g.x0)*t, lambda v: g.x0 + (g.x1-g.x0)*(v-lo)/(hi-lo))
def logax(g, lo, hi):
    sxf = lambda t: g.x0 + (g.x1-g.x0)*t
    sxv = lambda v: g.x0 + (g.x1-g.x0)*(math.log10(v)-lo)/(hi-lo)
    return sxf, sxv, (lambda t: 10**(lo+(hi-lo)*t))

# ---- 1. Receptor Occupancy -- linear axis (page default), [A] 0..1000 nM, K_A = 1e7, [A] = 150
g1 = Fig(46, 384, 236, 20, 1.12)
sx1, sxv1 = lin(g1, 0, 1000)
occ1 = lambda t: (0.01*1000*t) / (1 + 0.01*1000*t)
T1 = (g1.hgrid([0,.25,.5,.75,1]) + g1.axes()
      + g1.hgrid([1], "bmax")
      + g1.guide(0.5, sxv1(100))                      # 1/K_A = 100 nM, at half occupancy
      + g1.curve(sx1, occ1, "occ")
      + f'<path class="drop" d="M {pt(sxv1(150),g1.y0)} L {pt(sxv1(150),g1.sy(0.6))} L {pt(g1.x0,g1.sy(0.6))}" />'
      + g1.mark(sxv1(150), 0.6, "pt o"))

# ---- 2. Two Ligands -- log axis (page default); K_A=1e7, K_B=1e8, [B]=20 nM, [A]=316 nM
g2 = Fig(62, 384, 236, 20, 1.12)
sx2, sxv2, from2 = logax(g2, -1, 5)
XB = 1e8 * 20e-9
def occ2(t):
    xa = 1e7 * from2(t) * 1e-9
    return xa / (1 + xa + XB)
a2 = 1e7*316e-9/(1 + 1e7*316e-9 + XB)
T2 = (g2.hgrid([0,.25,.5,.75,1]) + g2.axes()
      + g2.curve(sx2, occ2, "occ")
      + f'<path class="drop" d="M {pt(sxv2(316),g2.y0)} L {pt(sxv2(316),g2.sy(a2))} L {pt(g2.x0,g2.sy(a2))}" />'
      + g2.mark(sxv2(316), a2, "pt o"))

# ---- 3. Saturation Binding -- Bmax 500, Kd 1 nM, k 60, [L] = 4 nM
g3 = Fig(50, 384, 236, 20, 1500*1.04)
sx3, sxv3 = lin(g3, 0, 10)
tot3  = lambda L: 500*(L/(1+L)) + 60*L
nsp3  = lambda L: 500*(L/(1+L+1000)) + 60*L
spc3  = lambda L: tot3(L) - nsp3(L)
T3 = (g3.hgrid([b for b in range(0,1501,250)]) + g3.axes()
      + g3.hgrid([500], "bmax")
      + g3.guide(250, sxv3(1))                        # 1/K_A = 1 nM at half Bmax
      + g3.curve(sx3, lambda t: nsp3(10*t), "nsb")
      + g3.curve(sx3, lambda t: tot3(10*t),  "tb")
      + g3.curve(sx3, lambda t: spc3(10*t),  "sb")
      + g3.vdrop(sxv3(4), nsp3(4))
      + f'<path class="diff" d="M {pt(sxv3(4),g3.sy(tot3(4))+6)} L {pt(sxv3(4),g3.sy(nsp3(4))-6)}" />'
      + g3.mark(sxv3(4), nsp3(4), "pt n")
      + g3.mark(sxv3(4), tot3(4), "pt t on", 3.6))

# ---- 4. Competition Binding -- [L]=2 nM, K_L=1e9, K_U=1e9, NSB floor 100, [U] = 10 nM
g4 = Fig(50, 384, 236, 20, 800*1.04)
sx4, sxv4, from4 = logax(g4, -3, 5)
tot4 = lambda u: 500*(2/(3+u)) + 100
T4 = (g4.hgrid([b for b in range(0,801,100)]) + g4.axes()
      + g4.guide((tot4(0)+100)/2, sxv4(3), "ic")      # IC50 = (1 + K_L[L])/K_U = 3 nM
      + g4.hgrid([100], "nsb")
      + g4.curve(sx4, lambda t: tot4(from4(t)), "tb")
      + g4.vdrop(sxv4(10), tot4(10))
      + g4.mark(sxv4(10), tot4(10), "pt t on", 3.6))

# ---- 5. Affinity and Efficacy -- Kd 100 nM, tau 10^0.5, [L] = 31.6 nM.
#        The response is NOT normalised here: it plateaus at tau/(1+tau), below occupancy.
g5 = Fig(50, 344, 236, 20, 1.12)
sx5, sxv5, from5 = logax(g5, -2, 6)
TAU5 = 10**0.5
occ5  = lambda L: L/(100+L)
resp5 = lambda L: (TAU5*occ5(L))/(1 + TAU5*occ5(L))
EC5   = 100/(1+TAU5)
T5 = (g5.hgrid([0,.25,.5,.75,1]) + g5.vgrid([sxv5(10**v) for v in range(-2,7)])
      + g5.axes()
      + f'<path class="ax" d="M {pt(g5.x1,g5.y0)} L {pt(g5.x1,g5.y1)}" />'   # second y-axis
      + g5.guide(0.5, sxv5(100))
      + f'<path class="ec" d="M {pt(sxv5(EC5),g5.sy(0.5*TAU5/(1+TAU5)))} L {pt(sxv5(EC5),g5.y0)}" />'
      + g5.curve(sx5, lambda t: occ5(from5(t)),  "occ")
      + g5.curve(sx5, lambda t: resp5(from5(t)), "resp")
      + g5.vdrop(sxv5(31.6), max(occ5(31.6), resp5(31.6)))
      + g5.mark(sxv5(31.6), occ5(31.6),  "pt o")
      + g5.mark(sxv5(31.6), resp5(31.6), "pt e", 3.6))

# ---- 6. Dose Ratios -- operational model, TAU 3; [B]=100 nM, K_B=1e8 -> r = 11; [A] = 31.6 nM
TAU, LOGKA = 3.0, 7
EMAX = TAU/(1+TAU)
def dr_resp(a, kbB):
    x = 10**LOGKA * a * 1e-9
    s = TAU * x/(1 + x + kbB)
    return (s/(1+s))/EMAX
g6 = Fig(50, 384, 236, 20, 1.12)
sx6, sxv6, from6 = logax(g6, -1, 6)
A6, R6 = 10**1.5, 11.0
py6 = dr_resp(A6, 0)
x1_6, x2_6 = sxv6(A6), sxv6(A6*R6)
T6 = (g6.hgrid([0,.25,.5,.75,1]) + g6.axes()
      + g6.curve(sx6, lambda t: dr_resp(from6(t), 0),  "ctrl")
      + g6.curve(sx6, lambda t: dr_resp(from6(t), 10), "curve")
      + f'<path class="drop" d="M {pt(g6.x0,g6.sy(py6))} L {pt(x1_6,g6.sy(py6))}" />'
      + g6.vdrop(x1_6, py6) + g6.vdrop(x2_6, py6)
      + f'<path class="shift" d="M {pt(x1_6+7,g6.sy(py6))} L {pt(x2_6-16,g6.sy(py6))}" />'
      + f'<path class="shifthead" d="M {pt(x2_6-8,g6.sy(py6))} l -5 -3 v 6 z" />'
      + g6.mark(x1_6, py6, "pt c")
      + g6.mark(x2_6, py6, "pt b on", 3.6))

# ---- 7. Schild Plot -- the Schild view at the page's default K_B = 1e8.
#        log(DR-1) against log[B]: four experiments, the fitted line, and its
#        extrapolation to y = 0, where the intercept reads -log K_B.
EXPS, KB = [0, 30, 100, 300, 1000], 1e8
LK = math.log10(KB)
XMIN, XMAX, YLO, YHI = -10.0, -5.0, -1.5, 3.0
g7 = Fig(50, 384, 236, 20, 1.0)
qx = lambda v: g7.x0 + (v - XMIN)/(XMAX - XMIN) * (g7.x1 - g7.x0)
qy = lambda v: g7.y0 - (min(YHI, max(YLO, v)) - YLO)/(YHI - YLO) * (g7.y0 - g7.y1)
pts7 = [(math.log10(b*1e-9), math.log10(KB*b*1e-9)) for b in EXPS[1:]]
SEL = 2                                              # the page's selected experiment
xa, xb = max(XMIN, YLO - LK), min(XMAX, YHI - LK)
T7 = ("".join(f'<path class="{"zero" if v == 0 else "gl"}" '
              f'd="M {qx(XMIN)*S:.1f} {qy(v)*S:.1f} L {qx(XMAX)*S:.1f} {qy(v)*S:.1f}" />'
              for v in range(-1, 4))
      + g7.axes()
      + f'<path class="ext" d="M {qx(xa)*S:.1f} {qy(xa+LK)*S:.1f} L {qx(xb)*S:.1f} {qy(xb+LK)*S:.1f}" />'
      + f'<path class="fit" d="M {qx(pts7[0][0])*S:.1f} {qy(pts7[0][1])*S:.1f} '
        f'L {qx(pts7[3][0])*S:.1f} {qy(pts7[3][1])*S:.1f}" />'
      + f'<circle class="pt kb" cx="{qx(-LK)*S:.1f}" cy="{qy(0)*S:.1f}" r="2.4" />'
      + "".join(f'<circle class="pt s{" on" if i+1 == SEL else ""}" cx="{qx(x)*S:.1f}" '
                f'cy="{qy(y)*S:.1f}" r="{3.4 if i+1 == SEL else 2.6}" />'
                for i, (x, y) in enumerate(pts7)))

# ---- 8. Permutations -- the page's first figure, n = 8 letters, r = 3.
#        Fitted to the content's own bounds, not the 640x250 viewBox: the right
#        third of that viewBox is empty (the combinations figure uses it), which
#        left a dead gap in the tile.
LET, ORDER, N8, R8 = "ABCDEFGH", [2, 0, 5], 8, 3
cx8, cy8, R, rr = 115, 125, 100, 68
size = min(44, 330/R8)
BX0, BX1 = cx8 - R, 300 + R8*size                    # ring's left edge .. last slot's right
BY0, BY1 = cy8 - R, cy8 + R
PS = min((200 - 12)/(BX1 - BX0), (140 - 12)/(BY1 - BY0))
OX, OY = (200 - (BX1-BX0)*PS)/2, (140 - (BY1-BY0)*PS)/2
qq = lambda x, y: ((x - BX0)*PS + OX, (y - BY0)*PS + OY)
def pp(x, y):
    a, b = qq(x, y)
    return f"{a:.1f} {b:.1f}"

rx, ry = qq(cx8, cy8)
ring8 = f'<circle class="ring" cx="{rx:.1f}" cy="{ry:.1f}" r="{R*PS:.1f}" />'
for i in range(N8):
    a = -math.pi/2 + 2*math.pi*i/N8
    lx, ly = qq(cx8 + rr*math.cos(a), cy8 + rr*math.sin(a))
    on = i in ORDER
    if on:
        ring8 += f'<circle class="dot" cx="{lx:.1f}" cy="{ly:.1f}" r="{14*PS:.1f}" />'
    ring8 += f'<text class="lt{" on" if on else ""}" x="{lx:.1f}" y="{ly:.1f}">{LET[i]}</text>'
boxes = ""
for i, idx in enumerate(ORDER):
    bx, by = qq(300 + i*size, cy8 - size/2)
    tx, ty = qq(300 + i*size + size/2, cy8)
    boxes += (f'<rect class="box" x="{bx:.1f}" y="{by:.1f}" '
              f'width="{size*PS:.1f}" height="{size*PS:.1f}" rx="1" />'
              f'<text class="lt on" x="{tx:.1f}" y="{ty:.1f}">{LET[idx]}</text>')
T8 = (ring8 + f'<path class="arrow" d="M {pp(225,cy8)} L {pp(282,cy8)}" />'
      + f'<path class="arrowhead" d="M {pp(292,cy8)} l -4 -2.5 v 5 z" />' + boxes)

# ---- 9. Spreadsheet formula -- the default formula is too long for a tile, so the
#        shortest thing that shows the transformation: text in, set maths out.
T9 = '''<text class="mono" x="100" y="46">=J22/J29</text>
          <text class="num" x="100" y="86">J<tspan class="nsub" dy="3">22</tspan></text>
          <path class="bar" d="M 78 96 H 122" />
          <text class="num" x="100" y="120">J<tspan class="nsub" dy="3">29</tspan></text>'''

# ---- 10. Spreadsheet explorer -- the page's own shape language in miniature:
#         circles where the formulas are, squares where the values they rest on
#         are, laid out the way a sheet puts its inputs left and its working right.
GRID10 = ["ssff", "sfff", "ssff"]
T10 = "\n          ".join(
    (f'<circle class="cf" cx="{40+ci*40}" cy="{38+ri*32}" r="12" />' if ch == "f"
     else f'<rect class="cv" x="{40+ci*40-7}" y="{38+ri*32-7}" width="14" height="14" rx="1" />')
    for ri, pat in enumerate(GRID10) for ci, ch in enumerate(pat))

LABELS = {
 1:"Occupancy against agonist concentration, rising to Bmax",
 2:"Occupancy by one ligand against its own concentration, with a competitor present",
 3:"Total, non-specific and specific binding against labelled ligand concentration",
 4:"Bound labelled ligand falling to the non-specific floor as unlabelled ligand rises",
 5:"Occupancy and response against log ligand concentration",
 6:"Response with and without antagonist; the curve shifts right by the dose ratio",
 7:"Schild plot: log of the dose ratio minus one against log antagonist concentration, a straight line crossing zero at minus log K_B",
 8:"A set of eight letters, an arrow, and three ordered slots",
 9:"A spreadsheet formula set as a fraction",
 10:"A grid of circles and squares: circles where a sheet's formulas are, squares where its values are",
}
TILES = [
 ("pharmacology","Pharmacology","pharmacology/",[
   ("1","receptor-occupancy/","Receptor Occupancy",T1,1),
   ("2","two-ligands/","Two Ligands",T2,2),
   ("3","saturation-binding/","Saturation Binding",T3,3),
   ("4","competition-binding/","Competition Binding",T4,4),
   ("5","affinity-efficacy/","Affinity and Efficacy",T5,5),
   ("6","dose-ratios/","Dose Ratios",T6,6),
   ("7","schild-plot/","Schild Plot",T7,7)]),
 ("maths","Maths","maths/",[("","permutations-combinations/","Permutations and Combinations",T8,8)]),
 ("tools","Tools","tools/",[
   ("","sheets-formula/","Spreadsheet Formula to Maths Formula",T9,9),
   ("","spreadsheet-explorer/","Spreadsheet Explorer",T10,10)]),
]

def tile(num, href, title, thumb, lab, prefix):
    n = f'<span class="n">{num}</span>' if num else ''
    return f'''          <li>
            <a class="item" href="{prefix}{href}">
              <span class="fig">
                <svg class="th" viewBox="0 0 200 140" role="img" aria-label="{LABELS[lab]}">
          {thumb}
                </svg>
              </span>
              <span class="cap">{n}<span class="t">{title}</span></span>
            </a>
          </li>'''

sections = "\n\n".join(
  f'''      <section id="{sid}">
        <h2>{head}</h2>
        <ul>
{chr(10).join(tile(n,h,t,th,lab,prefix) for n,h,t,th,lab in items)}
        </ul>
      </section>''' for sid, head, prefix, items in TILES)

CSS = '''      :root {
        --paper: #f5f7fa;
        --ink: #1d2733;
        --muted: #5b6878;
        --r: #2f6fb3;
        --nr: #b0422e;
        --resp: #a85a00;
        --rule: #d5dce5;
        --tint: #dde8f5;
        --serif: "Source Serif 4", Georgia, serif;
        --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      }
      @media (prefers-color-scheme: dark) {
        :root:not([data-theme="light"]) {
          --paper: #141a21;
          --ink: #e3e8ee;
          --muted: #93a0b0;
          --r: #7fb1ea;
          --nr: #ec8a74;
          --resp: #f0a54f;
          --rule: #2c3643;
          --tint: #1f3149;
          color-scheme: dark;
        }
      }
      :root[data-theme="dark"] {
        --paper: #141a21;
        --ink: #e3e8ee;
        --muted: #93a0b0;
        --r: #7fb1ea;
        --nr: #ec8a74;
        --resp: #f0a54f;
        --rule: #2c3643;
        --tint: #1f3149;
        color-scheme: dark;
      }
      body {
        margin: 0;
        background: var(--paper);
        color: var(--ink);
        font: 1.0625rem/1.65 var(--serif);
      }
      main,
      footer {
        max-width: 48rem;
        margin: 0 auto;
        padding-inline: 1.25rem;
      }
      main {
        padding-block: 4rem 2rem;
      }
      h1 {
        font-weight: 600;
        font-size: 2.1rem;
        line-height: 1.15;
        margin: 0;
      }
      .lede {
        color: var(--muted);
        margin: 0.4rem 0 3rem;
      }
      section + section {
        margin-top: 3rem;
      }
      h2 {
        color: var(--muted);
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin: 0 0 1.25rem;
        padding-bottom: 0.6rem;
        border-bottom: 1px solid var(--rule);
      }

      /* one tile per page, every tile the same size, so no page outweighs another */
      ul {
        list-style: none;
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(9.5rem, 1fr));
        gap: 1.5rem 1.25rem;
        margin: 0;
        padding: 0;
      }
      .item {
        display: grid;
        gap: 0.4rem;
        align-content: start;
        padding: 0.5rem;
        margin: -0.5rem;
        color: inherit;
        text-decoration: none;
        border-radius: 6px;
        transition: background 0.15s;
      }
      .item:hover {
        background: var(--tint);
      }
      .item:focus-visible {
        outline: 2px solid var(--r);
        outline-offset: 2px;
      }
      .cap {
        display: grid;
        grid-template-columns: auto 1fr;
        gap: 0.4rem;
        align-items: baseline;
      }
      .n {
        color: var(--muted);
        font-size: 0.9rem;
        font-variant-numeric: tabular-nums;
      }
      .t {
        grid-column: 2;
        font-weight: 600;
        font-size: 0.95rem;
        line-height: 1.3;
      }
      .t::after {
        content: " \\2192";
        color: var(--r);
        opacity: 0;
        transition: opacity 0.15s;
      }
      .item:hover .t::after,
      .item:focus-visible .t::after {
        opacity: 1;
      }

      /* The figure sits in a hairline frame, as the schematics do on the pages
         themselves (.sch-wrap): it binds figure to caption, and separates one
         page from the next without needing hover, which phones never get. */
      .fig {
        border: 1px solid var(--rule);
        border-radius: 6px;
        overflow: hidden;
        transition: border-color 0.15s;
      }
      .item:hover .fig,
      .item:focus-visible .fig {
        border-color: var(--muted);
      }
      @media (prefers-reduced-motion: reduce) {
        .item,
        .fig,
        .t::after {
          transition: none;
        }
      }

      /* Each miniature is its page's own figure at half scale, in that page's
         own colours and dash patterns. Only the tick text is dropped. */
      .th {
        display: block;
        width: 100%;
        height: auto;
      }
      .th path {
        fill: none;
      }
      .th .ax {
        stroke: var(--muted);
        stroke-width: 0.9;
      }
      .th .gl {
        stroke: var(--rule);
        stroke-width: 0.75;
      }
      .th .occ {
        stroke: var(--r);
        stroke-width: 1.9;
      }
      .th .tb {
        stroke: var(--ink);
        stroke-width: 1.9;
      }
      .th .sb {
        stroke: var(--r);
        stroke-width: 1.9;
        stroke-dasharray: 4 2.5;
      }
      .th .nsb {
        stroke: var(--muted);
        stroke-width: 1.4;
      }
      .th .resp {
        stroke: var(--resp);
        stroke-width: 1.9;
        stroke-dasharray: 4 2.5;
      }
      .th .curve {
        stroke: var(--resp);
        stroke-width: 1.9;
        stroke-dasharray: 4 2.5;
      }
      .th .ctrl {
        stroke: var(--muted);
        stroke-width: 1.5;
        stroke-dasharray: 4 2.5;
      }
      .th .curve.on {
        stroke-width: 2.6;
      }
      .th .curve:not(.on),
      .th .ctrl:not(.on) {
        opacity: 0.6;
      }
      .th .bmax {
        stroke: var(--rule);
        stroke-width: 1;
        stroke-dasharray: 3 3;
      }
      .th .kd,
      .th .ic,
      .th .ec {
        stroke: var(--r);
        stroke-width: 0.9;
        stroke-dasharray: 2 2.5;
        opacity: 0.8;
      }
      .th .ic {
        stroke: var(--ink);
        opacity: 0.6;
      }
      .th .ec {
        stroke: var(--resp);
      }
      .th .drop {
        stroke: var(--ink);
        stroke-width: 0.8;
        stroke-dasharray: 1.5 1.75;
        opacity: 0.55;
      }
      .th .diff {
        stroke: var(--r);
        stroke-width: 1.4;
      }
      .th .zero {
        stroke: var(--muted);
        stroke-width: 0.9;
      }
      .th .fit {
        stroke: var(--nr);
        stroke-width: 1.5;
      }
      .th .ext {
        stroke: var(--nr);
        stroke-width: 1;
        stroke-dasharray: 2 3;
        opacity: 0.7;
      }
      .th .pt.s {
        fill: var(--nr);
        stroke: var(--nr);
      }
      .th .pt.kb {
        fill: var(--paper);
        stroke: var(--nr);
      }
      .th .pt.s.on {
        stroke: var(--ink);
      }
      .th .shift {
        stroke: var(--nr);
        stroke-width: 1.1;
      }
      .th .shifthead {
        fill: var(--nr);
        stroke: none;
      }
      .th .pt {
        fill: var(--paper);
        stroke: var(--muted);
        stroke-width: 1.3;
      }
      .th .pt.o,
      .th .pt.t {
        stroke: var(--r);
      }
      .th .pt.n,
      .th .pt.c {
        stroke: var(--muted);
      }
      .th .pt.e {
        stroke: var(--resp);
      }
      .th .pt.b {
        stroke: var(--nr);
      }
      .th .pt.on {
        stroke-width: 2;
      }
      .th .pt.b.on {
        fill: var(--nr);
      }
      .th .ring {
        fill: none;
        stroke: var(--ink);
        stroke-width: 1.1;
      }
      .th .dot {
        fill: var(--tint);
      }
      .th .box {
        fill: var(--tint);
        stroke: var(--r);
        stroke-width: 1.1;
      }
      .th .cf {
        fill: none;
        stroke: var(--r);
        stroke-width: 1.4;
      }
      .th .cv {
        fill: none;
        stroke: var(--muted);
        stroke-width: 1.4;
      }
      .th .arrow {
        stroke: var(--muted);
        stroke-width: 1.1;
      }
      .th .arrowhead {
        fill: var(--muted);
        stroke: none;
      }
      .th .lt {
        fill: var(--muted);
        font: 9px var(--serif);
        text-anchor: middle;
        dominant-baseline: central;
      }
      .th .lt.on {
        fill: var(--r);
        font-weight: 600;
      }
      .th .mono {
        fill: var(--muted);
        font: 15px var(--mono);
        text-anchor: middle;
      }
      .th .num {
        fill: var(--r);
        font: italic 600 24px var(--serif);
        text-anchor: middle;
      }
      .th .nsub {
        font-size: 14px;
        font-style: normal;
      }
      .th .bar {
        stroke: var(--r);
        stroke-width: 2;
      }

      footer {
        padding-block: 2.5rem 3rem;
        color: var(--muted);
        font-size: 0.95rem;
      }
      footer p {
        margin: 0 0 0.4rem;
      }
      footer a {
        color: var(--muted);
      }
      footer a:hover {
        color: var(--ink);
      }'''

HTML = f'''<!doctype html>
<!-- Generated by scripts/thumbnails.py - hand edits here are lost on the next run. -->
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta
      name="viewport"
      content="width=device-width, initial-scale=1, viewport-fit=cover"
    />
    <title>Explorables</title>
    <meta name="description" content="Interactive explanations for fundamental concepts." />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Explorables" />
    <meta property="og:title" content="Explorables" />
    <meta property="og:description" content="Interactive explanations for fundamental concepts." />
    <meta property="og:url" content="https://theo-brn.github.io/Explorables/" />
    <meta name="twitter:card" content="summary" />
    <script src="assets/theme.js"></script>
    <script src="assets/github.js"></script>
    <link
      href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"
      rel="stylesheet"
    />
    <style>
{CSS}
    </style>
  </head>
  <body>
    <main>
      <h1>Explorables</h1>
      <p class="lede">Interactive explanations for fundamental concepts.</p>

{sections}
    </main>
    <footer>
      <p>
        See also
        <a href="https://seeing-theory.brown.edu/">Seeing Theory</a> by Daniel
        Kunin.
      </p>
      <p>
        <a href="https://github.com/Theo-BRN/Explorables">Source on GitHub</a>
        · Code MIT · Content CC BY 4.0
      </p>
    </footer>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>
    <script src="assets/qr.js"></script>
  </body>
</html>
'''
open('index.html', 'w').write(HTML)
print(f"wrote index.html ({len(TILES)} sections, "
      f"{sum(len(t[3]) for t in TILES)} tiles)")
