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

COMING SOON TILES
    The last section holds pages that do not exist yet, so their thumbnails are
    the *planned* default figure instead of a miniature of a live one - the one
    place where the tile leads the page rather than following it. Regenerate each
    from the page's own frame and defaults when it lands.
"""
import math, random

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

# ---- 11. Swiss Cheese Model -- COMING SOON, so there is no page to miniaturise
#         and this is the planned default figure rather than a half-scale copy of
#         a live one. Four defence layers in oblique projection, each with holes
#         of its own, and three threats arriving from the left. Two are absorbed;
#         one finds a line of holes through every layer, which is the whole model.
SL_X = [26.0, 66.0, 106.0, 146.0]   # each layer's near edge, 40 apart
SL_Y, SL_H = 110.0, 64.0            # near-bottom y, layer height
SL_D = (26.0, -16.0)                # the depth axis: one layer deep, projected
SL_U = 40.0                         # that same depth in the layer's own units.
                                    # Less than its height, so a round hole reads
                                    # as a hole instead of collapsing to a slit.
SL_R = 6.5                          # hole radius, in those same units

def sl_layer(x):
    """One layer: a square sheared along the projected depth axis."""
    dx, dy = SL_D
    return (f'<path class="sl" d="M {x:.1f} {SL_Y:.1f} L {x+dx:.1f} {SL_Y+dy:.1f}'
            f' L {x+dx:.1f} {SL_Y+dy-SL_H:.1f} L {x:.1f} {SL_Y-SL_H:.1f} Z" />')

def sl_hole(x, u, y):
    """A round hole at depth u, drawn in that layer's own plane: the matrix is
    the projection, so the circle comes out as the ellipse the shear implies."""
    dx, dy = SL_D
    return (f'<circle class="ho" r="{SL_R}" transform="matrix('
            f'{dx/SL_U:.3f} {dy/SL_U:.3f} 0 -1 {x+dx*u:.1f} {y:.1f})" />')

# Each threat is (depth u, height y, the layer that stops it or None), and needs
# a hole at its own (u, y) in every layer it gets past.
SL_THR = [(0.30, 54.0, 2), (0.50, 72.0, None), (0.70, 87.0, 1)]
# Holes no threat uses, so a layer reads as cheese rather than as a maze.
SL_SPARE = [(1, 0.22, 92.0), (2, 0.72, 52.0), (3, 0.28, 88.0)]

SL_HOLES = SL_SPARE + [(i, u, y) for u, y, stop in SL_THR
                       for i in range(len(SL_X) if stop is None else stop)]
SL_PATHS = ""
for u, y, stop in SL_THR:
    end = 192.0 if stop is None else SL_X[stop] + SL_D[0]*u
    SL_PATHS += (f'<path class="thr{" on" if stop is None else ""}" '
                 f'd="M 8.0 {y:.1f} L {end-6 if stop is None else end:.1f} {y:.1f}" />')
    if stop is None:                                 # only the one that gets
        SL_PATHS += (f'<path class="thrhead" '       # through is given a head
                     f'd="M {end:.1f} {y:.1f} l -6 -3.5 v 7 z" />')
    else:                                            # the others stop dead in
        SL_PATHS += (f'<circle class="thrstop" '     # the layer that takes them
                     f'cx="{end:.1f}" cy="{y:.1f}" r="2.1" />')

T11 = ("".join(sl_layer(x) for x in SL_X)
       + "".join(sl_hole(SL_X[i], u, y) for i, u, y in SL_HOLES)
       + SL_PATHS)

# ---- 12. Ventilation -- COMING SOON, so this is the planned default figure and
#         not a miniature of a live one. One room drawn twice: a plan on the left,
#         a section on the right, bottom-aligned so they read as two views rather
#         than two rooms. The door swing says which is which, as does the ground
#         hatch. Air enters high on one side and leaves high on the other, so it
#         short-circuits across the room and the occupied zone is left turning
#         over on itself - the failure mode, not the brochure.
def vn_wall(x0, y0, x1, y1, cls="wl"):
    return f'<path class="{cls}" d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" />'

def vn_head(x, y, ux, uy, cls, L=5.0, W=3.0):
    """A small triangle with its apex at (x, y), pointing along (ux, uy)."""
    px, py = -uy, ux
    bx, by = x - ux*L, y - uy*L
    return (f'<path class="{cls}" d="M {x:.1f} {y:.1f} L {bx+px*W:.1f} {by+py*W:.1f}'
            f' L {bx-px*W:.1f} {by-py*W:.1f} Z" />')

def vn_jet(d, x, y):
    """A streamline, with its head just past where the line stops."""
    return f'<path class="fl" d="{d}" />' + vn_head(x, y, 1, 0, "flhead")

def vn_eddy(cx, cy, rx, ry, t0=40.0):
    """Air going nowhere: an all-but-closed loop, head tangent at the gap."""
    a = math.radians(t0)
    return (f'<path class="ed" d="M {cx+rx*math.cos(a):.1f} {cy+ry*math.sin(a):.1f}'
            f' A {rx:.1f} {ry:.1f} 0 1 1 {cx+rx:.1f} {cy:.1f}" />'
            + vn_head(cx+rx, cy, 0, 1, "edhead", 4.4, 2.6))

# Plan, left: walls at 14..88 by 32..108, with the openings facing each other
# across the middle of the footprint. A plan has no "high in the room", so the
# lesson here is the other one: the jet crosses the middle and the near and far
# ends of the room are left out of it. The door swing says this is a plan.
VN_PLAN = (vn_wall(14, 32, 88, 32) + vn_wall(14, 108, 62, 108)
           + vn_wall(78, 108, 88, 108)
           + vn_wall(14, 32, 14, 64) + vn_wall(14, 76, 14, 108)
           + vn_wall(88, 32, 88, 64) + vn_wall(88, 76, 88, 108)
           + '<path class="sw" d="M 62 108 A 16 16 0 0 1 78 92" />'
           + vn_wall(78, 108, 78, 92)          # the leaf is a panel, the swing a
                                               # thin line: that is what makes it
                                               # read as a door and not an alcove

           + vn_jet("M 8 66 C 34 66 42 71 60 70 C 76 69 82 67 88.5 66.3", 94, 66)
           + vn_jet("M 8 74 C 34 74 44 80 62 78.5 C 78 77 84 75 88.5 74.3", 94, 74)
           + vn_eddy(54, 46, 17, 8) + vn_eddy(42, 92, 17, 9))

# Section, right: the same room seen from the side, floor at 108 to match the
# plan's bottom wall. Both openings sit just under the ceiling.
VN_SECT = (vn_wall(112, 58, 186, 58) + vn_wall(112, 108, 186, 108)
           + vn_wall(112, 58, 112, 64) + vn_wall(112, 74, 112, 108)
           + vn_wall(186, 58, 186, 64) + vn_wall(186, 74, 186, 108)
           + "".join(vn_wall(x, 108, x-5, 113, "gnd") for x in range(116, 187, 10))
           + vn_jet("M 106 66 C 132 66 140 72 158 71 C 172 70 180 67 186.5 66.3", 192, 66)
           + vn_jet("M 106 72 C 132 72 142 78 160 77 C 174 76 182 73 186.5 72.3", 192, 72)
           + vn_eddy(148, 95, 20, 9))

T12 = VN_PLAN + VN_SECT

# ---- 13. Far UVC -- COMING SOON, so again the planned default figure. The same
#         room twice, as two lamps rather than two views: on the left a
#         conventional upper-room fixture, whose beam is deliberately kept above
#         head height, so the air people are actually breathing is untouched; on
#         the right far-UVC from the ceiling, treating the occupied room itself.
#         Intensity falls off in flat steps rather than a gradient, and the
#         particles carry the result - crowded where the light never reaches.
UV_CEIL, UV_FLOOR = 38.0, 110.0
UV_RMS = [(12.0, 90.0), (110.0, 188.0)]      # the two rooms, left and right

def uv_room(x0, x1):
    return (vn_wall(x0, UV_CEIL, x1, UV_CEIL) + vn_wall(x0, UV_FLOOR, x1, UV_FLOOR)
            + vn_wall(x0, UV_CEIL, x0, UV_FLOOR) + vn_wall(x1, UV_CEIL, x1, UV_FLOOR)
            + "".join(vn_wall(x, UV_FLOOR, x-5, UV_FLOOR+5, "gnd")
                      for x in range(int(x0)+4, int(x1)+1, 10)))

def uv_band(pts, cls):
    return f'<path class="{cls}" d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ' Z" />'

def uv_person(px):
    """Head and torso, standing on the floor. Scaled so the head clears the
    upper-room beam on the left and sits inside the far-UVC cone on the right."""
    return (f'<circle class="pr" cx="{px:.1f}" cy="70" r="4.5" />'
            f'<rect class="pr" x="{px-5:.1f}" y="76" width="10" height="34" rx="5" />')

def uv_dots(rng, n, x0, x1, keep, avoid):
    """n particles in the room, only where keep(x, y) and clear of the figures."""
    out = []
    for _ in range(6000):
        if len(out) >= n:
            break
        x, y = rng.uniform(x0+3, x1-3), rng.uniform(UV_CEIL+3, UV_FLOOR-3)
        if not keep(x, y):
            continue
        if any(ax <= x <= bx and ay <= y <= by for ax, ay, bx, by in avoid):
            continue
        if any((x-qx)**2 + (y-qy)**2 < 17 for qx, qy in out):
            continue
        out.append((x, y))
    return "".join(f'<circle class="pc" cx="{x:.1f}" cy="{y:.1f}" r="1.5" />' for x, y in out)

rng = random.Random(7)

# Left: an upper-room fixture on the side wall throwing a flat beam across the
# top of the room. Its lower edge is the whole design - the beam stops above
# people's heads, and everything below it is untreated.
(LX0, LX1), LAMP = UV_RMS[0], (20.0, 48.0)
lo = lambda x: 50.0 + (x - LAMP[0]) * (10.0 / (LX1 - LAMP[0]))   # beam lower edge
hi = lambda x: 46.0 - (x - LAMP[0]) * (6.0 / (LX1 - LAMP[0]))    # beam upper edge
XM = (LAMP[0] + LX1) / 2
UV_L = (uv_room(LX0, LX1)
        + uv_band([(LAMP[0], hi(LAMP[0])), (XM, hi(XM)), (XM, lo(XM)), (LAMP[0], lo(LAMP[0]))], "uv1")
        + uv_band([(XM, hi(XM)), (LX1, hi(LX1)), (LX1, lo(LX1)), (XM, lo(XM))], "uv2")
        + f'<path class="uvo" d="M {LAMP[0]:.1f} {hi(LAMP[0]):.1f} L {LX1:.1f} {hi(LX1):.1f}'
          f' M {LAMP[0]:.1f} {lo(LAMP[0]):.1f} L {LX1:.1f} {lo(LX1):.1f}" />'
        + f'<rect class="lamp" x="{LX0:.1f}" y="44.5" width="8" height="7" rx="1.5" />'
        + uv_person(40) + uv_person(66)
        + uv_dots(rng, 40, LX0, LX1, lambda x, y: y > lo(x) + 3 or y < hi(x) - 2,
                  [(34, 64, 46, 110), (60, 64, 72, 110), (11, 42, 22, 54)])
        + uv_dots(rng, 5, LX0, LX1, lambda x, y: hi(x) + 2 < y < lo(x) - 2,
                  [(11, 42, 22, 54)]))

# Right: far-UVC from the ceiling, a cone reaching the floor across the room's
# whole width, so the only air it misses is up in the two top corners.
(RX0, RX1) = UV_RMS[1]
AX, AY = 149.0, 42.0                                   # the lamp's mouth
el = lambda y: 143.0 + (RX0 + 2 - 143.0) * (y - AY) / (UV_FLOOR - AY)
er = lambda y: 155.0 + (RX1 - 2 - 155.0) * (y - AY) / (UV_FLOOR - AY)
YM = (AY + UV_FLOOR) / 2
UV_R = (uv_room(RX0, RX1)
        + uv_band([(el(AY), AY), (er(AY), AY), (er(YM), YM), (el(YM), YM)], "uv1")
        + uv_band([(el(YM), YM), (er(YM), YM), (er(UV_FLOOR), UV_FLOOR), (el(UV_FLOOR), UV_FLOOR)], "uv2")
        + f'<path class="uvo" d="M {el(AY):.1f} {AY:.1f} L {el(UV_FLOOR):.1f} {UV_FLOOR:.1f}'
          f' M {er(AY):.1f} {AY:.1f} L {er(UV_FLOOR):.1f} {UV_FLOOR:.1f}" />'
        + f'<rect class="lamp" x="{AX-7:.1f}" y="{UV_CEIL:.1f}" width="14" height="4.5" rx="1.5" />'
        + uv_person(132) + uv_person(164)
        + uv_dots(rng, 13, RX0, RX1, lambda x, y: not (el(y) <= x <= er(y)),
                  [(126, 64, 138, 110), (158, 64, 170, 110), (140, 36, 158, 48)])
        + uv_dots(rng, 9, RX0, RX1, lambda x, y: el(y) + 3 <= x <= er(y) - 3,
                  [(126, 64, 138, 110), (158, 64, 170, 110), (140, 36, 158, 48)]))

T13 = UV_L + UV_R

# ---- 14. Event Probabilities -- COMING SOON, so the planned default figure.
#         The layout the theories-of-change note asks for, three plain columns:
#         the context an intervention sits in on the left, the causal chain
#         across the middle, and the tests that would show it working on the
#         right. No connectors
#         between the columns and no link marked as doubtful - the tile states
#         the structure and leaves every judgement to the page. Three silhouettes
#         rather than three colours do the separating: block, node, test.
TC_YS = (34.0, 70.0, 106.0)
TC_XS = (64.0, 100.0, 136.0)                  # the chain, left to right
TC_R = 13.0                                   # the chain outweighs its flanks:
                                              # it is the subject, they are the
                                              # conditions and the checks on it

T14 = (
  # Context: blocks, stacked, the background the chain is asserted against.
  "".join(f'<rect class="cx" x="12" y="{y-6.5:.1f}" width="20" height="13" rx="3" />'
          for y in TC_YS)
  # Chain: nodes joined by short arrows, the one thing on the tile in --r.
  + "".join(f'<circle class="nd" cx="{x:.1f}" cy="70" r="{TC_R}" />' for x in TC_XS)
  + "".join(f'<path class="lk" d="M {a+TC_R+2:.1f} 70 L {b-TC_R-4.5:.1f} 70" />'
            + vn_head(b-TC_R, 70, 1, 0, "lkh", 4.5, 2.8)
            for a, b in zip(TC_XS, TC_XS[1:]))
  # Tests: diamonds, the flowchart's own mark for a thing that gets checked.
  + "".join(f'<path class="ts" d="M 177 {y-9:.1f} L 186 {y:.1f}'
            f' L 177 {y+9:.1f} L 168 {y:.1f} Z" />' for y in TC_YS))

# ---- 0. The placeholder, for an idea with no sketch yet. Deliberately not a
#        drawing of anything: diagonal hatching across the whole frame, so an
#        empty tile reads as "nothing here yet" rather than as a figure that
#        failed to load. Every Coming Later tile uses this one.
T0 = "".join(f'<path class="ph" d="M {x} 140 L {x+140} 0" />'
             for x in range(-144, 201, 16))

LABELS = {
 0:"A placeholder: diagonal hatching, standing in for a figure not drawn yet",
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
 14:"Three columns: a stack of blocks standing for the context an intervention sits in, a causal chain of three nodes joined by arrows across the middle, and a stack of diamonds standing for the tests that would show whether it is working",
 13:"The same room with two kinds of ultraviolet lamp: on the left an upper-room fixture lighting only the air above head height, with airborne particles crowded in the breathing zone below it; on the right far-ultraviolet from the ceiling reaching the whole room, with far fewer particles left anywhere but the top corners",
 12:"One room drawn twice, as a floorplan and as a side-on section: air enters high on one side and leaves high on the other, crossing the top of the room, while the air below it turns over in a slow loop and never leaves",
 11:"Four layers of defence seen at an angle, each with holes in it; of three threats arriving from the left, two are stopped and one passes through a hole in every layer",
}
TILES = [
 ("pharmacology","Pharmacology","pharmacology/",[
   ("1","receptor-occupancy/","Receptor Occupancy",T1,1),
   ("2","two-ligands/","Two Ligands",T2,2),
   ("3","saturation-binding/","Saturation Binding",T3,3),
   ("4","competition-binding/","Competition Binding",T4,4),
   ("5","affinity-efficacy/","Affinity and Efficacy",T5,5),
   ("6","dose-ratios/","Dose Ratios",T6,6),
   ("7","schild-plot/","Schild Plot",T7,7)], False),
 ("maths","Maths","maths/",[("","permutations-combinations/","Permutations and Combinations",T8,8)], False),
 ("tools","Tools","tools/",[
   ("","sheets-formula/","Spreadsheet Formula to Maths Formula",T9,9),
   ("","spreadsheet-explorer/","Spreadsheet Explorer",T10,10)], False),
 ("coming-soon","Coming soon","",[
   ("","","Swiss Cheese Model",T11,11),
   ("","","Ventilation",T12,12),
   ("","","Far UVC",T13,13),
   ("","","Event Probabilities",T14,14)], True),
]

# Ideas with no sketch yet. Titles only - each becomes an ordinary coming-soon
# tile carrying the placeholder, so there is one tile treatment on the page
# rather than two. When one earns a real thumbnail it moves up into the Coming
# Soon entry above and comes out of this list. An empty list emits an empty
# section, so clear the entry below as well if it ever empties.
IDEAS_HEAD = "Coming Later"
IDEAS = ["Covid gone differently", "PPE vs Airborne Viruses",
         "DNA synthesis screening", "Structure prediction is hard",
         "Clinical Metagenomic Sequencing", "Mirror Life",
         "Unilateralist's Curse", "Existential Risk Calculations",
         "Threat Models"]
TILES.append((("coming-later"), IDEAS_HEAD, "",
              [("", "", t, T0, 0) for t in IDEAS], True))

def tile(num, href, title, thumb, lab, prefix, soon=False):
    """A coming-soon tile is the same tile minus the link: a <span>, so it is
    dimmed, out of the tab order, and makes neither promise an <a> makes."""
    n = f'<span class="n">{num}</span>' if num else ''
    o, c = (('<span class="item soon">', 'span') if soon
            else (f'<a class="item" href="{prefix}{href}">', 'a'))
    return f'''          <li>
            {o}
              <span class="fig">
                <svg class="th" viewBox="0 0 200 140" role="img" aria-label="{LABELS[lab]}">
          {thumb}
                </svg>
              </span>
              <span class="cap">{n}<span class="t">{title}</span></span>
            </{c}>
          </li>'''

sections = "\n\n".join(
  f'''      <section id="{sid}">
        <h2>{head}</h2>
        <ul{' class="soon-grid"' if soon else ''}>
{chr(10).join(tile(n,h,t,th,lab,prefix,soon) for n,h,t,th,lab in items)}
        </ul>
      </section>''' for sid, head, prefix, items, soon in TILES)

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
      a.item:hover {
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
      a.item:hover .t::after,
      a.item:focus-visible .t::after {
        opacity: 1;
      }

      /* A coming-soon tile has nothing to click, so it must make neither of the
         promises a live tile makes: no hover tint, no arrow. Scoping those to
         a.item does it, and the ::after is suppressed outright rather than left
         relying on a selector somewhere else.

         It is also smaller and greyed: the figures are sketches of pages that do
         not exist, and desaturating them is what stops one being mistaken for a
         page you can open. The smaller cell makes the whole section step back
         from the three above it without needing a word of explanation. */
      .soon-grid {
        grid-template-columns: repeat(auto-fill, minmax(6.5rem, 1fr));
        gap: 1.1rem 0.9rem;
      }
      .soon {
        opacity: 0.65;
      }
      .soon .fig {
        filter: grayscale(1);
      }
      .soon .t {
        font-size: 0.85rem;
        font-weight: 500;
        color: var(--muted);
      }
      .soon .t::after {
        content: none;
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
      a.item:hover .fig,
      a.item:focus-visible .fig {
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

      /* Swiss cheese: layers are flat fills with a hairline edge, holes are the
         paper showing through, threats are the one thing on the tile in --nr. */
      .th .sl {
        fill: var(--tint);
        stroke: var(--muted);
        stroke-width: 0.9;
      }
      .th .ho {
        fill: var(--paper);
        stroke: var(--muted);
        stroke-width: 0.8;
        vector-effect: non-scaling-stroke;
      }
      .th .thr {
        stroke: var(--nr);
        stroke-width: 1.5;
      }
      .th .thr.on {
        stroke-width: 2.2;
      }
      .th .thr:not(.on) {
        opacity: 0.55;
      }
      .th .thrhead {
        fill: var(--nr);
        stroke: none;
      }
      /* Ventilation: hairline walls, air in --r, and the air that never leaves
         in --nr - the same blue-works/red-fails split the cheese tile uses. */
      .th .wl {
        stroke: var(--muted);
        stroke-width: 1.2;
      }
      .th .gnd,
      .th .sw {
        stroke: var(--muted);
        stroke-width: 0.85;
        opacity: 0.6;
      }
      .th .fl {
        stroke: var(--r);
        stroke-width: 1.5;
      }
      .th .flhead {
        fill: var(--r);
        stroke: none;
      }
      .th .ed {
        stroke: var(--nr);
        stroke-width: 1.3;
        opacity: 0.75;
      }
      .th .edhead {
        fill: var(--nr);
        stroke: none;
        opacity: 0.75;
      }
      /* Far UVC: the irradiated volume in two flat steps of --r, never a
         gradient; the particles the lamp has not reached in --nr. */
      .th .uv1 {
        fill: var(--r);
        opacity: 0.3;
      }
      .th .uv2 {
        fill: var(--r);
        opacity: 0.11;
      }
      .th .uvo {
        stroke: var(--r);
        stroke-width: 0.8;
        opacity: 0.45;
      }
      .th .lamp {
        fill: var(--muted);
      }
      .th .pr {
        fill: var(--muted);
      }
      .th .pc {
        fill: var(--nr);
        opacity: 0.8;
      }
      /* Theories of change: context and tests are shapes, not colours - only
         the chain itself is in --r, with the tests picked out in --resp. */
      .th .ph {
        stroke: var(--muted);
        stroke-width: 0.9;
        opacity: 0.4;
      }
      .th .cx {
        fill: none;
        stroke: var(--muted);
        stroke-width: 1.4;
      }
      .th .nd {
        fill: none;
        stroke: var(--r);
        stroke-width: 1.8;
      }
      .th .lk {
        stroke: var(--r);
        stroke-width: 1.4;
      }
      .th .lkh {
        fill: var(--r);
        stroke: none;
      }
      .th .ts {
        fill: none;
        stroke: var(--resp);
        stroke-width: 1.5;
      }
      .th .thrstop {
        fill: var(--nr);
        stroke: none;
        opacity: 0.55;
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
