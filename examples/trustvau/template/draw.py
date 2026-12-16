# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""TrustVAU, Figure 1: class-guided chain-of-evaluation metric (CG-CoE).
https://openreview.net/forum?id=7waVdY1WmW

Independent redraw measured from the paper figure (page points, origin at the figure's
upper left, 833.1 x 474.5). Run uv run draw.py. Needs Google Chrome or Chromium for the PDF.
Fonts: Comic Sans MS, Times New Roman, Cambria Math (STIX Two as fallback). No image is read.
"""

import math, os, re, shutil, subprocess, tempfile
from html import escape
from pathlib import Path
import pymupdf

W, H = 833.12, 474.5
P = []
add = P.append

COMIC = "'Comic Sans MS','Comic Neue','Chalkboard SE',cursive"
TIMES = "'Times New Roman',Times,'Liberation Serif','STIX Two Text',serif"
MATH = "'Cambria Math','STIX Two Math','STIX Two Text','Times New Roman',serif"
F = {"C": (COMIC, "normal", "normal"), "CB": (COMIC, "bold", "normal"), "CBI": (COMIC, "bold", "italic"),
     "T": (TIMES, "normal", "normal"), "TI": (TIMES, "normal", "italic"), "TB": (TIMES, "bold", "normal"),
     "M": (MATH, "normal", "italic")}


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def rect(x0, y0, x1, y1, r=0, fill="none", stroke=None, lw=1, dash=None):
    s = f' stroke="#{stroke}" stroke-width="{lw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(x1 - x0)}" height="{f(y1 - y0)}" rx="{r}" fill="{fill if fill == "none" else "#" + fill}"{s}{d}/>')


def box(x0, y0, x1, y1, fill, r=6.6):
    rect(x0, y0, x1, y1, r, fill)


def frame(x0, y0, x1, y1, color, r=12, lw=3):
    h = lw / 2
    rect(x0 + h, y0 + h, x1 - h, y1 - h, r, "ffffff", color, lw)


def text(x, y, s, size, key="C", fill="000000", anchor="start", tl=None):
    fam, wt, st = F[key]
    t = f' textLength="{f(tl)}" lengthAdjust="spacingAndGlyphs"' if tl else ""
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    add(f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{size}" font-weight="{wt}" font-style="{st}" fill="#{fill}"{a}{t} xml:space="preserve">{escape(s)}</text>')


def ev(x, y, sub, sup, size=12, small=8.5, dy_sub=2.9, dy_sup=-4.7):
    """Bold italic E with stacked subscript and superscript (math label)."""
    add(f'<text x="{f(x)}" y="{f(y)}" font-family="{MATH}" font-size="{size}" font-weight="bold" font-style="italic">E</text>')
    wE = size * 0.68
    for dy, s in ((dy_sub, sub), (dy_sup, sup)):
        add(f'<text x="{f(x + wE)}" y="{f(y + dy)}" font-family="{MATH}" font-size="{small}" font-weight="bold" font-style="italic">{s}</text>')


def ev2(x, y, sub, sup):
    ev(x, y, sub, sup, 8.5, 6.95, 2.3, -3.7)


def line(x0, y0, x1, y1, color="000000", lw=0.72):
    add(f'<path d="M{f(x0)},{f(y0)}L{f(x1)},{f(y1)}" stroke="#{color}" stroke-width="{lw}" fill="none"/>')


def ul(x0, x1, y):
    line(x0, y, x1, y)


def arrow(pts, head=4.2, hw=3.0, color="000000", lw=1.0):
    """Polyline arrow, tip is the last point; head is a filled triangle."""
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    a = math.atan2(yb - ya, xb - xa)
    bx, by = xb - head * math.cos(a), yb - head * math.sin(a)
    d = "M" + "L".join(f"{f(x)},{f(y)}" for x, y in pts[:-1]) + f"L{f(bx)},{f(by)}"
    add(f'<path d="{d}" stroke="#{color}" stroke-width="{lw}" fill="none"/>')
    nx, ny = -math.sin(a) * hw, math.cos(a) * hw
    add(f'<path d="M{f(xb)},{f(yb)}L{f(bx + nx)},{f(by + ny)}L{f(bx - nx)},{f(by - ny)}Z" fill="#{color}"/>')


def block_right(x0, y0, x1, y1):
    h = y1 - y0
    xm = f(x0 + (x1 - x0) * .5)
    add(f'<path d="M{x0},{f(y0 + h * .25)}H{xm}V{y0}L{x1},{f((y0 + y1) / 2)}L{xm},{y1}V{f(y1 - h * .25)}H{x0}Z" fill="#3b3838"/>')


def block_down(x0, y0, x1, y1):
    w = x1 - x0
    ym = f(y0 + (y1 - y0) * .5)
    add(f'<path d="M{f(x0 + w * .25)},{y0}V{ym}H{x0}L{f((x0 + x1) / 2)},{y1}L{x1},{ym}H{f(x1 - w * .25)}V{y0}Z" fill="#3b3838"/>')


def cross(x0, y0, s):
    c = "f23a30"
    cx, cy, r = x0 + s / 2, y0 + s / 2, s * 0.46
    add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="#fff" stroke="#{c}" stroke-width="{f(s * 0.05)}"/>')
    k = s * 0.2
    add(f'<path d="M{f(cx - k)},{f(cy - k)}L{f(cx + k)},{f(cy + k)}M{f(cx + k)},{f(cy - k)}L{f(cx - k)},{f(cy + k)}" stroke="#{c}" stroke-width="{f(s * 0.17)}" stroke-linecap="round"/>')


def node(cx, cy, fill, r=6.75):
    add(f'<circle cx="{cx}" cy="{cy}" r="{r + 0.25}" fill="#{fill}" stroke="#000" stroke-width="0.5"/>')


add('<defs>'
    '<radialGradient id="g1" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ee929d"/><stop offset="0.22" stop-color="#f2a6b0"/><stop offset="0.5" stop-color="#f7c9ce"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="g2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ef939e"/><stop offset="0.25" stop-color="#f4bfc5"/><stop offset="0.6" stop-color="#fbe2e5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="gl" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff3b3b" stop-opacity="0.55"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>'
    '</defs>')
rect(-3, -7, 836, 478, 0, "ffffff")

# frames
frame(1.1, 6.2, 406.6, 228.3, "afabab")
frame(425.2, 6.2, 831.8, 229.6, "dae3f5")
frame(0.9, 241.7, 831.8, 473.8, "f8cdac")
rect(105.2, -0.9, 304.3, 18.2, 0, "ffffff")
rect(526.4, -0.9, 725.5, 18.2, 0, "ffffff")
rect(189.2, 231.7, 643.4, 250.6, 0, "ffffff")
text(121.8, 14.7, "Assessed Examples", 18, "CB")
text(554.1, 14.7, "Previous Metrics", 18, "CB", "2e54a1")
text(196.1, 248.4, "CG-CoE: Class-Guided Chain-of-Evaluation Metric", 18, "CB", "c65f10")

# assessed examples
text(21.9, 35.9, "Label: Coarse-grained texts & short normal content.", 14.05, "CB")
box(21.7, 41.7, 374.9, 81.7, "30c0b4")
text(28.9, 55.3, "The street remains busy with cars and pedestrians,", 14.05, "T")
text(28.9, 72.1, "as riot police face protesters in a tense standoff nearby.", 14.05, "TI")
ul(28.9, 339.4, 74.4)
text(21.9, 101.7, "Pred1: Correct prediction in various expression styles.", 14.05, "CB")
box(21.1, 110.1, 374.9, 149.0, "d4f4f2")
text(24.6, 123.8, "The street ..", 14.05, "T")
text(90.7, 123.8, ". then", 14.05, "TI")
text(121.8, 123.8, " o", 14.05, "T")
text(132.3, 123.8, "fficers advance behind shields and ", 14.05, "TI")
text(24.6, 140.5, "restrain a protester on the ground while two car crashes.", 14.05, "TI")
ul(97.7, 325.9, 126.1)
ul(24.6, 343.4, 142.9)
text(21.9, 169.8, "Pred2: Correct prediction with long normal content.", 14.05, "CB")
box(21.5, 177.2, 374.9, 216.7, "d0cece")
text(28.7, 190.8, "The road looks normal with traffic  ...(100+ words) ", 14.05, "T")
text(28.7, 207.6, "Riot police stand against protesters .", 14.05, "TI")
ul(28.7, 234.3, 210.0)
block_down(120.8, 229.6, 140.5, 239.7)
block_right(411.0, 107.0, 421.1, 126.7)

# previous metrics
for y0 in (35.2, 108.6, 182.9):
    box(431.9, y0, 658.7, y0 + 40.8, "e7e6e6")
text(488.3, 31.9, "N-gram-Based Metrics", 12, "T")
text(477.5, 104.9, "Embedding-Based Metrics", 12, "T")
text(494.3, 178.1, "LLM-Based Metrics", 12, "T")


def metric(y1, y2, fn, a, b, w1, w2):
    for y, lab, rhs, w in ((y1, "Pred1", a, w1), (y2, "Pred2", b, w2)):
        text(435.4, y, lab + ":", 14.05, "TB")
        add(f'<text x="475.5" y="{f(y)}" font-family="{MATH}" font-size="14.05" font-style="italic" textLength="{f(w)}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">  {fn}(Label, {lab}) <tspan font-style="normal">{escape(rhs)}</tspan></text>')


metric(51.1, 67.9, "BLEU", "≈ 0.2", "≈ 0", 166.8, 156.2)
metric(125.4, 142.2, "cos", "< 0.5", "< 0.5", 152.3, 152.3)
metric(199.4, 216.1, "LLM", "= 0.3", "= 0.1", 158.7, 158.7)
for y in (38.7, 112.5, 185.7):
    cross(659.76, y, 30.96)
box(690.7, 34.4, 826.7, 223.6, "e7e6e6")
text(721.5, 55.1, "Challenges", 15.95, "CB")
for y, s in ((72.2, "1. Metrics can’t"), (89.1, "match same anomaly"), (105.9, "content in different"), (122.6, "expression styles."),
             (173.0, "2. Metrics are easily"), (189.9, "dominated by long"), (206.6, "normal content.")):
    text(693.3, y, s, 14.05, "C")

# step titles
for x0, x1, l1, l2, xs in ((11.8, 218.5, "Step 1: Extract Anomaly", "Events & Class", ((28.2, 266.0), (64.3, 282.8))),
                           (390.1, 697.2, "Step 2: Compositional Class-guided", "Event Alignment", ((424.1, 265.6), (489.2, 282.5))),
                           (704.0, 825.6, "Step 3:", "Calculate Score", ((738.6, 265.6), (711.9, 282.5)))):
    rect(x0, 251.7, x1, 287.0, 0, "fed961", "b68c02", 1, "1 1")
    text(xs[0][0], xs[0][1], l1, 14.05, "CBI")
    text(xs[1][0], xs[1][1], l2, 14.05, "CBI")

# step 1
rect(11.9, 292.1, 218.4, 467.9, 0, "ffffff", "795d01", 1.2)
box(57.6, 293.5, 213.7, 323.1, "fee695")
text(66.6, 314.1, "Filter normal content", 14.05, "C")
box(17.3, 327.9, 213.7, 353.8, "a9e9e4")
text(26.5, 344.6, "Then officers advance behind...", 14.05, "TI")
ul(26.5, 202.2, 347.0)
box(57.6, 360.8, 213.7, 390.3, "fee695")
text(66.6, 381.0, "Extract minimal event", 14.05, "C")
for x0, x1, tx, ty, s, u0, u1, uy in ((17.5, 69.4, 20.3, 414.8, "advance", 20.3, 66.9, 417.2), (89.6, 141.5, 91.9, 415.7, "restrain ", 91.9, 135.7, 418.0),
                                      (161.9, 213.7, 167.1, 415.7, "crashes", 167.1, 209.9, 418.0)):
    box(x0, 396.9, x1, 422.8, "a9e9e4")
    text(tx, ty, s, 14.05, "TI")
    ul(u0, u1, uy)
box(57.6, 429.2, 213.6, 464.3, "fee695")
text(62.0, 442.4, "Rewrite the events ", 14.05, "C")
text(62.0, 459.2, "into a uniform style.", 14.05, "C")
block_right(219.7, 342.3, 229.7, 362.1)

RED = "ee2024"
# funnel with documents
add('<g transform="translate(17.52 292.02) scale(30.48 31.08)" stroke-linejoin="round">')
add('<g fill="#fff" stroke="#111" stroke-width="0.03"><path d="M0.05,0.1L0.2,0.05L0.3,0.25L0.12,0.27Z"/><path d="M0.38,0.02L0.55,0.0L0.58,0.26L0.4,0.27Z"/><path d="M0.72,0.04L0.9,0.08L0.86,0.27L0.7,0.26Z"/></g>')
add(f'<g fill="#fff" stroke="#{RED}" stroke-width="0.03"><path d="M0.2,0.08L0.38,0.1L0.34,0.27L0.2,0.25Z"/><path d="M0.55,0.06L0.7,0.1L0.68,0.27L0.52,0.26Z"/></g>')
add('<path d="M0.02,0.28H0.98" stroke="#111" stroke-width="0.06" stroke-linecap="round"/><path d="M0.08,0.3L0.4,0.62V0.72H0.6V0.62L0.92,0.3" fill="none" stroke="#111" stroke-width="0.05"/><path d="M0.2,0.42H0.8" stroke="#111" stroke-width="0.03"/>')
add('<ellipse cx="0.5" cy="0.85" rx="0.3" ry="0.2" fill="url(#gl)"/>')
add(f'<path d="M0.4,0.75H0.55L0.62,0.82V0.97H0.4Z" fill="#{RED}"/><path d="M0.505,0.83V0.89M0.505,0.92V0.93" stroke="#fff" stroke-width="0.03"/>')
add('</g>')
# document with warning triangle and arrow
add(f'<g transform="translate(17.52 354.18) scale(32.76 37.08)" stroke="#{RED}" fill="none" stroke-linejoin="round" stroke-linecap="round">')
add('<ellipse cx="0.52" cy="0.1" rx="0.12" ry="0.1" fill="url(#gl)" stroke="none"/>')
add('<path d="M0.46,0.28V0.2H0.1V0.95H0.9V0.4H0.66M0.66,0.4V0.2L0.9,0.42" stroke-width="0.045"/>')
add('<path d="M0.52,0.28V0.02M0.44,0.1L0.52,0.02L0.6,0.1" stroke-width="0.07"/>')
add(f'<path d="M0.5,0.46L0.72,0.8H0.28Z" stroke-width="0.04"/><path d="M0.5,0.56V0.68" stroke-width="0.05"/><circle cx="0.5" cy="0.75" r="0.015" fill="#{RED}" stroke="none"/>')
add('</g>')
# pencil with underline
add('<g transform="translate(17.52 434.1) scale(28.8 28.08)" stroke-linejoin="round" stroke-linecap="round">')
add('<g transform="translate(0.5 0.42) rotate(-45)"><path d="M-0.42,0.02L-0.27,-0.11H0.26A0.11,0.11 0 0 1 0.26,0.11H-0.27Z" fill="#fff" stroke="#262626" stroke-width="0.07"/>')
add('<path d="M-0.27,-0.11V0.11" stroke="#262626" stroke-width="0.05"/><path d="M0.14,-0.11V0.11" stroke="#262626" stroke-width="0.05"/><path d="M-0.42,0.02L-0.34,0.09L-0.3,0.0Z" fill="#262626"/></g>')
add(f'<path d="M0.52,0.86H0.95M0.08,0.96H0.95" stroke="#{RED}" stroke-width="0.07"/>')
add('</g>')

# scopes (drawn under the step 2 boxes)
for cx, cy, g, rr in ((461.5, 381.8, "g1", 35.6), (626.4, 381.8, "g2", 50)):
    add(f'<circle cx="{cx}" cy="{cy}" r="71.2" fill="#fff" stroke="#c9c9c9" stroke-width="0.5"/>')
    add(f'<ellipse cx="{cx}" cy="{cy}" rx="71.2" ry="55" fill="#fff" stroke="#cdd5ec" stroke-width="0.8"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="url(#{g})"/>')
add('<circle cx="461.5" cy="381.8" r="25.6" fill="none" stroke="#f00" stroke-width="1.3"/>')
add('<ellipse cx="626" cy="381.3" rx="55.9" ry="41.4" fill="none" stroke="#f00" stroke-width="1.3"/>')
add('<ellipse cx="453.4" cy="379.6" rx="19" ry="11.7" fill="none" stroke="#325395" stroke-width="0.9" stroke-dasharray="2.6 1.6"/>')
add('<ellipse cx="634.5" cy="384.2" rx="18.2" ry="11.7" fill="none" stroke="#325395" stroke-width="0.9" stroke-dasharray="2.6 1.6"/>')
add('<ellipse cx="649.2" cy="354" rx="20" ry="13" transform="rotate(34 649.2 354)" fill="none" stroke="#b68c02" stroke-width="0.9" stroke-dasharray="2.6 1.6"/>')

# step 2
ev(228.8, 275.6, "1", "Label")
box(262.2, 254.8, 374.2, 288.1, "7ddfd7")
text(268.0, 267.0, " Police face ", 14.05, "TI")
text(268.0, 283.8, "protesters.", 14.05, "TI")
ul(268.0, 334.0, 269.4)
ul(268.0, 326.9, 286.1)
arrow([(279.2, 287.2), (279.2, 294.5)], 4, 3)
box(232.2, 294.4, 326.2, 324.0, "fee695")
text(235.4, 315.4, "Extract Class", 14.05, "C")
arrow([(326.1, 309.3), (340.5, 309.3)])
box(340.5, 294.4, 374.2, 324.1, "ef949e")
text(339.3, 314.2, " Riot", 14.05, "C")
arrow([(374.1, 309.3), (387.6, 309.3)])
box(387.6, 294.4, 491.5, 324.0, "fee695")
text(404.6, 305.5, "Class-based ", 12, "C")
text(392.3, 320.0, "Event Expansion", 12, "C")
arrow([(491.5, 309.1), (502.4, 309.1)])
box(502.4, 290.3, 598.8, 327.7, "ef949e", 2)
for y, s in ((300.6, "Advance. Restrain."), (312.6, "Surge. Tear gas. "), (324.6, "Loud. Push. Fail...")):
    text(504.4, y, s, 9.95, "C")
add('<path d="M680.1,301.7C679.5,320 672,331 660,335.2" stroke="#000" stroke-width="1" fill="none"/><path d="M652.9,339.2L653.6,344.9L659.4,335.3Z" fill="#000"/>')
box(607.7, 290.3, 697.5, 323.9, "fee695")
text(608.0, 304.2, "Compositional ", 12, "C")
text(608.0, 318.6, "Understanding", 12, "C")
block_right(377.5, 342.3, 387.6, 362.1)
for y, sub, sup in ((343.8, "1", "Pred1"), (379.2, "2", "Pred1"), (407.0, "3", "Pred1"), (448.8, "1", "Pred2")):
    ev(228.8, y, sub, sup)
box(262.2, 327.9, 374.2, 353.4, "d4f4f2")
text(263.4, 345.5, "Officers advances.", 14.05, "TI")
ul(263.4, 367.5, 347.9)
box(262.2, 356.1, 374.2, 390.9, "d4f4f2")
text(268.0, 370.2, "Officers restrain ", 14.05, "TI")
text(268.0, 387.0, "protester .", 14.05, "TI")
ul(268.0, 360.4, 372.6)
ul(268.0, 325.0, 389.4)
box(262.2, 393.8, 374.2, 419.2, "d4f4f2")
text(263.4, 411.4, "Two car crashes .", 14.05, "TI")
ul(263.4, 361.9, 413.8)
box(262.2, 434.2, 374.2, 459.7, "e7e6e6")
text(263.3, 450.4, " Police stand ...", 14.05, "TI")
ul(263.3, 350.4, 452.8)

for cx, cy, fl in ((444.55, 377.8, "d0cece"), (461.45, 381.75, "30c0b4"), (478.15, 346.9, "d4f4f2"), (493.45, 354.25, "d4f4f2"),
                   (523.85, 385.8, "d4f4f2"), (612.4, 375.0, "d0cece"), (625.95, 382.4, "30c0b4"), (642.25, 384.55, "7ddfd7"),
                   (641.75, 350.45, "d4f4f2"), (656.7, 356.5, "d4f4f2"), (690.4, 385.8, "d4f4f2")):
    node(cx, cy, fl)
ev(412.0, 372.3, "1", "Pred2"); ev(448.5, 343.5, "1", "Pred1"); ev(498.4, 350.1, "2", "Pred1")
ev(465.8, 397.6, "1", "Label"); ev(508.7, 406.8, "3", "Pred1")
ev(583.4, 370.0, "1", "Pred2"); ev(610.1, 345.1, "2", "Pred1"); ev(664.0, 351.9, "1", "Pred1")
ev(642.7, 403.7, "1", "Label"); ev(674.3, 407.5, "3", "Pred1")
text(428.5, 404.2, "Match", 12, "CB", "4874cb")
text(602.3, 408.3, "Match", 12, "CB", "4874cb")
text(400.0, 458.2, "Strict Match Scope", 14.05, "C")
text(586.2, 450.7, "Class-Guided ", 14.05, "C")
text(574.0, 467.5, "Tolerance Scope", 14.05, "C")
add('<path d="M554.8,314.3C554.6,335 556.5,358 563.7,374" stroke="#000" stroke-width="1" fill="none"/><path d="M570.3,381.3L563.6,380L566,372.5Z" fill="#000"/>')
arrow([(642.2, 357.2), (642.2, 377.8)], 4, 3)
arrow([(653.2, 362.3), (647.0, 379.8)], 4, 3)

# step 3
box(704.0, 288.0, 825.6, 393.8, "fee695", 6.6)
box(703.9, 395.7, 825.6, 468.1, "fee695", 6.6)
block_right(694.6, 342.3, 704.5, 362.1)
text(708.2, 305.0, "Recall = ", 12, "C")
ev2(754.5, 297.9, "1", "Label"); ev2(754.5, 311.2, "1", "Label")
line(754.5, 301.5, 779.4, 301.5)
text(779.4, 305.0, " =1", 12, "C")
text(708.2, 340.0, "Precision ", 12, "C")
text(708.2, 359.5, "= ", 12, "C")
ev2(734.6, 352.5, "1", "Pred1"); text(764.0, 352.5, "+", 8.5, "M"); ev2(771.0, 352.5, "2", "Pred1")
ev2(717.9, 365.8, "1", "Pred1"); text(747.4, 365.8, "+", 8.5, "M"); ev2(754.5, 365.8, "2", "Pred1")
text(783.6, 365.8, "+", 8.5, "M"); ev2(789.6, 365.8, "3", "Pred1")
line(717.9, 356.0, 820.7, 356.0)
text(708.2, 380.2, "=0.67", 12, "C")
text(708.2, 424.8, "Recall = ", 12, "C")
ev2(754.5, 417.8, "1", "Label"); ev2(754.5, 431.0, "1", "Label")
line(754.5, 421.3, 779.4, 421.3)
text(784.2, 424.8, "=1", 12, "C")
text(708.2, 451.9, "Precision = ", 12, "C")
ev2(772.3, 444.8, "1", "Pred2"); ev2(771.4, 458.2, "1", "Pred2")
line(771.4, 448.4, 800.2, 448.4)
text(804.8, 451.9, "=1 ", 12, "C")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">'
       + "".join(P) + "</svg>")

# ---- shared output code (SVG string -> figure.svg + vector figure.pdf through headless Chrome) ----
def publish(svg, W, H, root=None, pdf_svg=None):
    root = Path(root or Path(__file__).resolve().parent)
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium", "chromium-browser", "google-chrome", "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    w, h = W / 72, H / 72
    css = (f"@page {{ size: {w}in {h}in; margin:0 }} html,body {{ margin:0; overflow:hidden }}"
           f" svg {{ display:block; width:{w}in; height:{h}in }}")
    clean = re.sub(r"<[?]xml.*?[?]>", "", pdf_svg or svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        (temp / "figure.html").write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        r = subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run",
            "--disable-background-networking", "--no-pdf-header-footer",
            f"--user-data-dir={temp / 'profile'}", f"--print-to-pdf={pdf}",
            (temp / "figure.html").as_uri()], capture_output=True, timeout=120, check=False)
        if not pdf.exists():
            raise RuntimeError(r.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({}); doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")

publish(svg, W, H, pdf_svg=globals().get("PDF_SVG"))
