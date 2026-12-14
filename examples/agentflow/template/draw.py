# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""AgentFlow, Fig. 2: (a) the multi-turn system and (b) one in-the-flow rollout turn
https://arxiv.org/abs/2510.05592

Run `uv run draw.py`: writes figure.svg and figure.pdf beside this file.
Independent redraw measured from the vector PDF of the paper. Coordinates are in the
units of the original figure form (origin top left); SCALE converts them to printed points.
Needs Google Chrome / Chromium (or set FIG_CHROME) to print the SVG to PDF.
No bitmaps: every icon is redrawn as vector shapes (approximating the originals); text is live
(Times New Roman, Comic Sans MS, Cambria Math italic substituted by the system serif italic).
"""

import base64
import os
import re
import shutil
import subprocess
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
out = []
defs = []


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def attrs(fill=None, stroke=None, sw=None, op=None, fop=None, sop=None, dash=None, extra=""):
    a = f' fill="{fill or "none"}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{f(sw if sw is not None else 1)}"'
    if op is not None:
        a += f' opacity="{op}"'
    if fop is not None:
        a += f' fill-opacity="{fop}"'
    if sop is not None:
        a += f' stroke-opacity="{sop}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    return a + extra


def rect(x, y, w, h, r=0, fill=None, stroke=None, sw=None, **k):
    rr = f' rx="{f(r)}" ry="{f(r)}"' if r else ""
    out.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{rr}{attrs(fill, stroke, sw, **k)}/>')


def path(d, fill=None, stroke=None, sw=None, cap=None, join=None, **k):
    e = ""
    if cap:
        e += f' stroke-linecap="{cap}"'
    if join:
        e += f' stroke-linejoin="{join}"'
    out.append(f'<path d="{d}"{attrs(fill, stroke, sw, extra=e, **k)}/>')


def line(x1, y1, x2, y2, stroke="#000", sw=1, cap=None, dash=None, **k):
    e = f' stroke-linecap="{cap}"' if cap else ""
    out.append(
        f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" fill="none" stroke="{stroke}" '
        f'stroke-width="{f(sw)}"{e}' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
    )


def circle(cx, cy, r, fill=None, stroke=None, sw=None, **k):
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"{attrs(fill, stroke, sw, **k)}/>')


def text(s, x, y, size, fill="#000", font="Helvetica, Arial, sans-serif", weight=None, anchor=None,
         stroke=None, sw=None, ital=False, width=None, rot=None, ls=None):
    a = f' font-family="{font}" font-size="{f(size)}" fill="{fill}"'
    if weight:
        a += f' font-weight="{weight}"'
    if ital:
        a += ' font-style="italic"'
    if anchor:
        a += f' text-anchor="{anchor}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{f(sw)}" stroke-linejoin="round"'
    if width:
        a += f' textLength="{f(width)}" lengthAdjust="spacingAndGlyphs"'
    if ls:
        a += f' letter-spacing="{ls}"'
    tr = f' transform="rotate({rot} {f(x)} {f(y)})"' if rot else ""
    out.append(f'<text x="{f(x)}" y="{f(y)}"{a}{tr} style="white-space:pre" xml:space="preserve">{escape(s)}</text>')


def image(href, x, y, w, h):
    out.append(f'<image href="{href}" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" preserveAspectRatio="none"/>')


def group(open_=True, tr=None, extra=""):
    out.append(f'<g transform="{tr}"{extra}>' if open_ else "</g>")


def lingrad(name, stops, x1=0, y1=0, x2=1, y2=1, units="objectBoundingBox"):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    defs.append(f'<linearGradient id="{name}" gradientUnits="{units}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>')


def clip(name, x, y, w, h, r=0):
    defs.append(f'<clipPath id="{name}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(r)}"/></clipPath>')


def publish(W, H, S, title):
    """Write figure.svg (relative media links) and print it to figure.pdf with Chrome."""
    body = "\n".join(out)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {f(W)} {f(H)}" width="{f(W * S)}pt" height="{f(H * S)}pt">'
        f"<title>{escape(title)}</title><defs>{''.join(defs)}</defs>\n{body}\n</svg>\n"
    )
    (ROOT / "figure.svg").write_text(svg, encoding="utf-8")

    def inline(m):
        p = ROOT / m.group(1)
        mime = "image/png" if p.suffix == ".png" else "image/jpeg"
        return f'href="data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"'

    printable = re.sub(r'href="(media/[^"]+)"', inline, svg)
    cands = [os.environ.get("FIG_CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium", "chromium", "chromium-browser",
             "google-chrome", "msedge"]
    browser = next((shutil.which(c) for c in cands if c and shutil.which(c)), None)
    if not browser:
        raise SystemExit("figure.svg written. Set FIG_CHROME to Chrome/Chromium/Edge for the PDF.")
    css = (f"@page {{ size: {f(W * S)}pt {f(H * S)}pt; margin:0 }} html,body {{ margin:0; overflow:hidden }} "
           f"svg {{ display:block }}")
    with tempfile.TemporaryDirectory() as work:
        t = Path(work)
        (t / "f.html").write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{printable}', encoding="utf-8")
        pdf = t / "f.pdf"
        r = subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking",
                            "--no-pdf-header-footer", f"--user-data-dir={t / 'p'}", f"--print-to-pdf={pdf}",
                            (t / "f.html").as_uri()], capture_output=True, timeout=120, check=False)
        if not pdf.exists():
            raise RuntimeError(r.stderr.decode(errors="replace")[-500:])
        import pymupdf
        with pymupdf.open(pdf) as doc:
            page = doc[0]
            page.set_cropbox(pymupdf.Rect(0, 0, min(W * S, page.rect.width), min(H * S, page.rect.height)))
            while len(doc) > 1:
                doc.delete_page(1)
            doc.set_metadata({})
            (ROOT / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


def barb_arrow(x1, y1, x2, y2, w, hl, hw, notch, col="#000"):
    """Line with a barbed head (concave back), as used by the original arrows."""
    import math
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    bx, by = x2 - ux * hl, y2 - uy * hl
    sx, sy = x2 - ux * (hl - notch), y2 - uy * (hl - notch)
    line(x1, y1, sx, sy, col, w)
    a = (bx + nx * hw, by + ny * hw)
    b = (bx - nx * hw, by - ny * hw)
    path(f"M{f(x2)} {f(y2)}L{f(a[0])} {f(a[1])}Q{f(sx)} {f(sy)} {f(b[0])} {f(b[1])}Z", fill=col)

W, H, S = 785.2, 242.5, 396.0 / 785.2
SERIF = "Times New Roman, Times, Liberation Serif, serif"
MATH = "Cambria Math, Cambria, STIX Two Math, Times New Roman, serif"
COMIC = "Comic Sans MS, Comic Neue, Chalkboard SE, cursive"
YEL, BLU, GRN, PEACH = "#fff3cd", "#dae8fc", "#d6e8d5", "#fff2e6"
SW = 1.0

lingrad("mem", [(0, "#ffc896"), (1, "#ffab2c")], 0, 0, 0, 1)
lingrad("strip", [(0, "#fff2e6"), (0.22, "#ffe7cc"), (0.30, "#ffdab6"), (0.37, "#ffd3aa"), (0.57, "#ffc997"),
                  (0.60, "#ffb35a"), (0.78, "#ffae45"), (1, "#ffaa2c")], 0, 53, 0, 180, units="userSpaceOnUse")


def box(x0, y0, x1, y1, fill, r=3.9, sw=SW, stroke="#000"):
    rect(x0, y0, x1 - x0, y1 - y0, r, fill=fill, stroke=stroke, sw=sw)


def arrow(pts, hl=6.0, hw=6.0, col="#000"):
    """Polyline with a filled triangular head at the last point (1 unit shaft, 6 x 6 head)."""
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    import math
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    base = (bx - ux * hl, by - uy * hl)
    d = "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts[:-1]) + f" L{f(base[0] + ux)} {f(base[1] + uy)}"
    path(d, stroke=col, sw=SW, join="miter")
    nx, ny = -uy, ux
    path(f"M{f(bx)} {f(by)}L{f(base[0] + nx * hw / 2)} {f(base[1] + ny * hw / 2)}L{f(base[0] - nx * hw / 2)} {f(base[1] - ny * hw / 2)}Z", fill=col)


def label(s, x, y, size=12.77, **k):
    text(s, x, y, size, "#000", SERIF, **k)


def mtext(s, x, y, size, ital=True):
    text(s, x, y, size, "#000", MATH, ital=ital)


def sup(base, x, y, sx, sy, sup_, size=12.77, ital_sup=True):
    mtext(base, x, y, size)
    mtext(sup_, sx, sy, 9.75, ital=ital_sup)


def fire(x, y, w=13.3, h=17.6):
    group(tr=f"translate({f(x)} {f(y)}) scale({w / 100:.4f} {h / 132:.4f})")
    path("M50 0C62 22 100 38 100 80C100 110 78 132 50 132C22 132 0 110 0 80C0 62 10 48 22 38C22 52 30 58 36 58C30 36 40 14 50 0Z", fill="#eb423f")
    path("M50 70C62 82 72 92 72 106C72 120 62 132 50 132C38 132 28 120 28 106C28 92 40 82 50 70Z", fill="#ffd33a")
    group(False)


def brain_outline(x, y, w, h, sw):
    group(tr=f"translate({f(x)} {f(y)}) scale({w / 100:.4f} {h / 100:.4f})")
    d = "M28 92C8 90 2 66 14 56C4 42 18 22 36 28C42 8 70 8 78 28C96 22 108 46 94 58C108 72 98 94 78 92C68 104 44 104 28 92Z"
    out.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{sw / (w / 100):.2f}" stroke-linejoin="round"/>')
    out.append(f'<path d="M52 26C46 46 56 62 50 94M30 52C38 52 42 58 40 66M72 50C64 50 62 58 66 66" fill="none" stroke="#000" stroke-width="{sw / (w / 100):.2f}" stroke-linecap="round"/>')
    group(False)


def gear(cx, cy, ro, ri, n, fill, stroke="#000", sw=0.6, hole=0):
    import math
    pts = []
    for i in range(n):
        for a, r in ((-0.30, ri), (-0.17, ro), (0.17, ro), (0.30, ri)):
            t = (i + a * 1.0) * 2 * math.pi / n * 1 + 0
            t = 2 * math.pi * (i + 0.5 + a) / n
            pts.append(f"{f(cx + r * math.cos(t))} {f(cy + r * math.sin(t))}")
    path("M" + "L".join(pts) + "Z", fill=fill, stroke=stroke, sw=sw, join="round")
    if hole:
        circle(cx, cy, hole, fill="#fff", stroke=stroke, sw=sw)


# ====================================================================== panel (a)
rect(-67.4, -51, 960, 540, fill="#fff")
box(25.2, 30.3, 363.5, 184.1, "#fff2e6", 6.5, 1.0, "#f0d395")
# memory strips (left)
for (y0, y1) in [(53.6, 179.6), (53.6, 129.3), (53.6, 82.8)]:
    rect(1.2, y0, 15.0, y1 - y0, fill="url(#strip)", stroke="#d79b02", sw=1.0)
brain_outline(5.2, 70.1, 6.3, 7.5, 0.5)
brain_outline(3.6, 106.6, 10.2, 10.9, 0.6)
brain_outline(2.1, 159.7, 12.5, 14.3, 0.7)
rect(1.2, 191.6, 52.5, 18.0, fill="url(#mem)", stroke="#d79b02", sw=1.0)
label("Memory", 4.8, 205.7)

# toolkit row
box(25.2, 0.3, 92.0, 22.1, "#fff", 4)
label("Query", 40.8, 15.7, weight="bold")
box(100.2, 0.3, 299.0, 22.1, "#eef9fd", 4)
label("Toolkit Set", 110.3, 15.4, weight="bold")
label("...", 279.5, 13.0)
# chrome
import math
cx, cy, r = 184.75, 10.4, 7.35
def sector(a0, a1, col):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    path(f"M{f(cx)} {f(cy)}L{f(p0[0])} {f(p0[1])}A{r} {r} 0 0 1 {f(p1[0])} {f(p1[1])}Z", fill=col)
sector(-170, -15, "#f44336"); sector(-15, 100, "#ffc107"); sector(100, 190, "#4caf50")
circle(cx, cy, 3.4, fill="#fafafa"); circle(cx, cy, 2.6, fill="#2196f3")
# python
circle(206.35, 10.5, 7.65, fill="#264d6f")
rect(199.0, 4.7, 7.6, 5.6, 2.6, fill="#3876ac"); rect(199.8, 8.2, 8.0, 3.0, 1.5, fill="#3876ac")
rect(205.6, 10.4, 7.8, 5.5, 2.6, fill="#f7cd00"); rect(204.6, 9.7, 8.0, 3.0, 1.5, fill="#f7cd00")
circle(204.3, 6.4, 0.65, fill="#f2f2f2"); circle(208.3, 17.2, 0.65, fill="#f2f2f2")
# globe with www band
circle(227.7, 10.9, 6.6, fill="#a3defe", stroke="#000", sw=0.6)
path("M227.7 4.4V17.3M221.2 10.9H234.2", stroke="#000", sw=0.45)
path("M227.7 4.4C223 8 223 14 227.7 17.3M227.7 4.4C232.4 8 232.4 14 227.7 17.3", stroke="#000", sw=0.45)
rect(220.8, 9.1, 13.8, 3.5, 1.0, fill="#f7ef87", stroke="#000", sw=0.55)
text("WWW", 227.7, 11.9, 2.9, "#000", "Arial, Helvetica, sans-serif", weight="bold", anchor="middle")
# document with magnifier
path("M243.4 3.2H250.8L253.1 5.6V16.2Q253.1 16.9 252.4 16.9H243.4Q242.7 16.9 242.7 16.2V3.9Q242.7 3.2 243.4 3.2Z", fill="#fff", stroke="#000", sw=0.6, join="round")
path("M250.8 3.2V5.6H253.1Z", fill="#ffb954", stroke="#000", sw=0.4, join="round")
for yy, ww in [(5.0, 4.5), (7.0, 3.2), (8.9, 3.2), (14.7, 3.2)]:
    line(243.9, yy, 243.9 + ww, yy, "#000", 0.5, "round")
circle(249.9, 11.2, 3.2, fill="#72d8ff", stroke="#000", sw=0.6)
line(252.2, 13.5, 255.4, 16.8, "#ff5d5d", 1.5, "round")
# gear
gear(267.5, 10.9, 6.9, 5.3, 8, "#8b9ba9", sw=0.6)
circle(267.5, 10.9, 3.6, fill="#6c7a88", stroke="#000", sw=0.6)
circle(267.5, 10.9, 2.1, fill="#fff", stroke="#000", sw=0.6)

# ---------------------------------------------------------------- turn rows
# turn labels and frames
rows = [  # (planner box, arrow geometry) row 1..3
    dict(y0=44.6, y1=67.8, cy=56.6),
    dict(y0=92.6, y1=116.6, cy=104.6),
    dict(y0=148.8, y1=172.8, cy=160.8),
]
label("Turn 1", 63.1, 40.8, 12.02, ital=True)
label("Turn 2", 46.0, 90.3, 12.02, ital=True)
label("Turn T", 29.8, 144.9, 12.02, ital=True)
label("...", 61.0, 134.0)
# connectors (drawn before boxes)
arrow([(59.0, 22.1), (59.0, 56.5), (71.7, 56.5)])
arrow([(140.2, 22.1), (140.2, 33.1), (101.7, 33.1), (101.7, 44.1)])
arrow([(132.5, 56.6), (147.8, 56.6)]); arrow([(176.0, 56.6), (191.3, 56.6)]); arrow([(248.7, 56.6), (262.1, 56.6)])
arrow([(117.5, 104.6), (132.8, 104.6)]); arrow([(161.0, 104.6), (176.3, 104.6)]); arrow([(233.7, 104.6), (247.1, 104.6)])
arrow([(95.0, 160.8), (110.3, 160.8)]); arrow([(139.2, 160.8), (154.5, 160.8)]); arrow([(212.0, 160.8), (225.3, 160.8)])
arrow([(282.5, 160.8), (296.0, 160.8)])
arrow([(291.5, 67.8), (291.5, 74.9), (16.2, 74.9)])
arrow([(275.5, 116.6), (275.5, 123.0), (15.5, 123.0)])
arrow([(15.5, 104.6), (56.2, 104.6)])
arrow([(15.5, 160.8), (33.9, 160.8)])
arrow([(326.8, 172.8), (326.8, 194.1)])
arrow([(296.0, 205.1), (279.5, 205.1)])
# boxes
for (x0, x1, y0, y1, fill) in [
    (71.7, 132.5, 44.6, 67.8, YEL), (191.7, 248.7, 44.6, 67.8, BLU), (262.2, 320.0, 44.6, 67.8, BLU),
    (56.0, 117.5, 92.6, 116.6, YEL), (176.0, 233.7, 92.6, 116.6, BLU), (247.2, 305.0, 92.6, 116.6, BLU),
    (34.2, 95.0, 148.8, 172.8, YEL), (154.2, 212.0, 148.8, 172.8, BLU), (225.5, 282.5, 148.8, 172.8, BLU),
    (296.0, 357.5, 148.8, 172.8, BLU), (296.0, 357.5, 193.8, 215.6, GRN),
]:
    box(x0, y0, x1, y1, fill)
box(147.5, 45.3, 176.0, 67.1, "#fff"); box(132.5, 94.1, 161.0, 115.1, "#fff"); box(110.7, 150.3, 139.2, 172.1, "#fff")
box(254.0, 193.8, 279.5, 215.6, "#fff")
for (x, y) in [(124.7, 34.7), (110.4, 83.4), (88.5, 139.7)]:
    fire(x, y)
for (a, b, c) in [(81.9, 60.9, 0), (66.6, 109.3, 1), (44.6, 165.9, 2)]:
    label("Planner", a, b)
label("Executor", 196.5, 60.9); label("Verifier", 271.1, 60.9)
label("Executor", 181.2, 109.3); label("Verifier", 255.8, 109.3)
label("Executor", 159.2, 165.9); label("Verifier", 233.8, 165.9); label("Generator", 300.8, 165.9)
label("Answer", 305.5, 209.9, 12.75, weight="bold")
label("o", 263.5, 209.9, 12.77, ital=True)
sup("a", 153.5, 60.9, 160.8, 56.2, "1", ital_sup=False)
sup("a", 138.0, 109.3, 145.6, 104.5, "2", ital_sup=False)
sup("a", 115.7, 165.9, 123.3, 161.1, "T")
text("(a) AgentFlow: In-the-Flow Agentic System", 23.0, 238.1, 18.02, "#000", SERIF, width=318.2)

# ====================================================================== panel (b)
# connectors behind boxes
BL = 38.6
for x in (392.0, 446.0):
    line(x, BL, x, 60.6, "#000", SW)
arrow([(419.0, BL), (419.0, 82.8)])
line(527.7, 38.6, 527.7, 46, "#000", SW); line(556.0, 38.6, 556.0, 46, "#000", SW)
arrow([(542.1, 60), (542.1, 82.9)])
line(629.0, 37.8, 629.0, 46, "#000", SW); line(654.5, 37.8, 654.5, 46, "#000", SW); line(680.0, 37.8, 680.0, 46, "#000", SW)
arrow([(654.5, 62), (654.5, 83.0)])
arrow([(665.0, 94.1), (717.3, 94.1), (717.3, 58.8), (731.6, 58.8)])
arrow([(758.0, 70.1), (758.0, 82.6)])
# top loop
arrow([(446.5, 16.8), (446.5, 7.3), (757.2, 7.3), (757.2, 46.8)])
line(527.7, 16.8, 527.7, 7.3, "#000", SW); line(654.5, 16.4, 654.5, 7.3, "#000", SW)
# top row boxes
for (x0, x1, y0, y1) in [(381.5, 403.2, 16.8, 38.6), (408.5, 429.5, 16.8, 38.6), (435.5, 457.2, 16.8, 38.6),
                         (517.2, 538.2, 16.8, 38.6), (545.0, 566.7, 16.8, 38.6),
                         (617.7, 639.5, 16.1, 37.8), (644.0, 665.0, 16.1, 37.8), (669.5, 690.5, 16.1, 37.8),
                         (408.5, 429.5, 82.8, 103.8), (531.5, 553.2, 82.8, 104.6), (644.0, 665.0, 82.8, 104.6),
                         (737.7, 779.0, 82.8, 104.6)]:
    box(x0, y0, x1, y1, "#fff", 3.9)
box(385.2, 46.1, 454.2, 69.3, YEL, 4.4)
box(513.5, 45.3, 571.2, 69.3, BLU, 4.4)
box(625.2, 46.1, 684.5, 69.3, BLU, 4.4)
rect(731.7, 46.8, 52.5, 23.3, fill="url(#mem)", stroke="#d79b02", sw=1.0)
label("Memory", 735.9, 63.2)
label("Planner", 393.7, 62.3, 12.75)
mtext("π", 437.0, 61.5, 12.0); mtext("θ", 444.2, 64.0, 9.0)
label("Executor", 518.7, 62.1); label("Verifier", 634.8, 62.4)
for (b, x, y) in [("q", 386.9, 32.3), ("K", 413.1, 31.5), ("M", 436.8, 31.6), ("a", 520.2, 31.4), ("K", 549.9, 31.4),
                  ("q", 623.8, 31.0), ("e", 647.3, 31.0), ("M", 670.7, 30.9), ("a", 411.4, 97.4), ("e", 535.0, 97.7),
                  ("v", 646.9, 97.8), ("M", 742.6, 97.5)]:
    mtext(b, x, y, 12.77)
for (t, x, y) in [("t", 448.3, 26.8), ("t", 527.7, 26.6), ("t", 654.5, 26.2), ("t", 682.1, 26.2), ("t", 419.0, 92.7),
                  ("t", 542.2, 92.9), ("t", 654.8, 93.0)]:
    mtext(t, x, y, 9.77)
mtext("t+1", 754.1, 92.7, 9.77)

# info boxes
box(376.2, 110.6, 483.5, 208.8, "#fff4ce", 7.0)
box(492.5, 110.6, 605.0, 208.1, BLU, 7.0)
box(614.0, 110.6, 715.2, 208.1, BLU, 7.0)
def lines(x, items):
    for (s, y, x1, bold) in items:
        text(s, x, y, 8.26, "#000", COMIC, weight="bold" if bold else None, width=x1 - x)
lines(385.1, [("Input:", 124.1, 410.4, 1), ("[Query Analysis]", 133.9, 451.3, 0), ("[Global Goal]", 144.4, 435.6, 0),
              ("[Required Skills]", 154.9, 450.6, 0), ("Output:", 169.9, 416.5, 1), ("[Current Sub-Goal]", 179.7, 460.9, 0),
              ("[Selected Tool]", 190.2, 446.8, 0), ("[Context for Tool Use]", 200.0, 475.9, 0)])
lines(500.8, [("Input:", 124.1, 526.1, 1), ("[Current Sub-Goal]", 133.9, 576.6, 0), ("[Selected Tool &", 144.4, 567.1, 0),
              ("Context]", 154.9, 535.4, 0), ("[Tool Metadata]", 164.7, 565.0, 0), ("Output:", 179.7, 532.1, 1),
              ("[Generated Command]", 190.2, 588.1, 0), ("[Execution Result]", 200.0, 573.4, 0)])
lines(622.6, [("Input:", 124.1, 647.9, 1), ("[Generated Command]", 133.9, 709.8, 0), ("[Execution Result]", 144.4, 695.2, 0),
              ("Output:", 159.4, 653.9, 1), ("[Execution Analysis]", 169.9, 702.7, 0), ("[Memory Analysis]", 179.7, 695.4, 0),
              ("[Verification Status]", 190.2, 706.0, 0)])
box(734.0, 150.3, 782.0, 174.3, YEL, 4.4); label("Trained", 738.1, 167.0, 12.75)
box(733.2, 184.1, 782.7, 208.1, "#dae8fd", 4.4); label("Frozen", 740.3, 201.0, 12.75)
text("(b) In-the-Flow Rollout at Turn", 465.4, 238.1, 18.02, "#000", SERIF, width=226.4)
text("t", 696.2, 238.1, 18.02, "#000", SERIF, ital=True)

# target icon
tx, ty = 469.65, 56.6
for rr, col in [(10.9, "#ff6b6b"), (8.2, "#dbe9ee"), (5.6, "#ff6b6b"), (3.0, "#dbe9ee")]:
    circle(tx, ty, rr, fill=col, stroke="#000", sw=0.6 if rr > 10 else 0.4)
path("M476.5 47.8L480.3 49.5L477.9 52.3Z", fill="#ffbc42", stroke="#000", sw=0.4, join="round")
path("M472.6 47L474.6 46.1V51.6Z", fill="#ffbc42", stroke="#000", sw=0.4, join="round")
line(468.6, 57.8, 477.0, 49.6, "#000", 2.0, "round"); line(468.6, 57.8, 477.0, 49.6, "#33658a", 1.2, "round")
# wrench + gear icon
gear(586.7, 57.0, 8.0, 6.3, 8, "#ffe177", sw=0.6)
circle(586.7, 57.0, 3.6, fill="#fff", stroke="#000", sw=0.5, fop=0)
path("M577.2 51.6A11 11 0 0 1 585 46.6M596.7 52.4A11 11 0 0 1 597.6 60.5M595.3 63.0A11 11 0 0 1 588.0 67.4M579.0 64.8A11 11 0 0 1 575.9 58.7", stroke="#000", sw=0.6, cap="round")
line(579.6, 64.9, 595.4, 49.0, "#000", 5.0, "round"); line(579.6, 64.9, 595.4, 49.0, "#9facba", 3.7, "round")
circle(579.6, 64.9, 1.5, fill="#fff"); circle(595.4, 49.0, 1.5, fill="#fff")
# hand with cross and tick
circle(692.4, 49.9, 4.6, fill="#dd636e", stroke="#000", sw=0.6)
path("M690.1 47.6L694.7 52.2M694.7 47.6L690.1 52.2", stroke="#000", sw=0.6, cap="round")
circle(706.7, 49.9, 4.6, fill="#80cb8e", stroke="#000", sw=0.6)
path("M704.4 49.9L706.1 51.6L709.0 48.3", stroke="#000", sw=0.6, cap="round", join="round")
path("M696.8 62.6V53.8Q696.8 52.2 698.5 52.2Q700.2 52.2 700.2 53.8V57.8Q700.2 56.6 701.6 56.6Q702.8 56.6 703.1 57.8Q703.6 56.9 705 57.2Q706 57.5 706.1 58.8Q707.4 58.4 708.2 59.4V63.8Q708.2 68.6 701.2 68.6Q694.6 68.6 694.6 63.6L694.9 61.4Q695.3 60.2 696.8 62.6Z",
     fill="#ffcbbe", stroke="#000", sw=0.6, join="round")
path("M695.0 64.6Q701 66.8 708 64.2", stroke="#eaac9d", sw=0.9)
# brain icon (pink / cyan halves)
BR = "M28 92C8 90 2 66 14 56C4 42 18 22 36 28C42 8 70 8 78 28C96 22 108 46 94 58C108 72 98 94 78 92C68 104 44 104 28 92Z"
defs.append('<clipPath id="blx"><rect x="-10" y="-10" width="60" height="140"/></clipPath><clipPath id="brx"><rect x="50" y="-10" width="70" height="140"/></clipPath>')
group(tr="translate(763.3 21.6) scale(0.1960 0.2100)")
out.append(f'<path d="{BR}" fill="#ff76b4" clip-path="url(#blx)"/><path d="{BR}" fill="#66f1ff" clip-path="url(#brx)"/>')
out.append(f'<path d="{BR}" fill="none" stroke="#000" stroke-width="3.2" stroke-linejoin="round"/>')
out.append('<path d="M50 20V98M24 60C30 58 34 64 32 72M38 40C44 44 42 50 38 54M62 42C72 44 78 38 86 44M62 60C74 60 80 66 88 62M62 76C70 76 76 82 84 78" fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round"/>')
group(False)

publish(W, H, S, "AgentFlow, Fig. 2: a multi-turn system and one expanded turn")

