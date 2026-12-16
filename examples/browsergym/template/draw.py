# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""BrowserGym, Fig. 1: AgentLab and BrowserGym nested experiment layers
https://arxiv.org/abs/2412.05467

Run `uv run draw.py`: writes figure.svg and figure.pdf beside this file.
Independent redraw measured from the vector PDF of the paper. Coordinates are in the
units of the original figure form (origin top left); SCALE converts them to printed points.
Needs Google Chrome / Chromium (or set FIG_CHROME) to print the SVG to PDF.
Bitmaps cropped from the paper PDF at native resolution into media/: title logos, robots.
Cards, windows, arrows and text are redrawn as vector shapes and live text (Helvetica, Verdana).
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

# ---------------------------------------------------------------- data (measured, form units)
W, H, S = 248.0, 206.0, 328.0 / 248.0
INK = "#010304"
BLUE = "#d2e8f3"
YELLOW = "#fff6d5"

# silhouette of the curved arrow bitmap (512 px grid), traced from its mask
ARROW = ("30 436.5 25 436.5 20.5 432 15.5 412 12.5 390 13.5 348 17.5 326 24.5 303 38.5 273 48.5 257 63.5 238 "
         "87 215.5 120 193.5 147 181.5 176 173.5 197 170.5 272 170.5 272.5 81 278 74.5 283 74.5 290 79.5 "
         "495 238.5 498.5 243 498.5 248 496 251.5 283 416.5 276 415.5 272.5 410 272.5 321 196 321.5 171 325.5 "
         "147 332.5 124 342.5 102 355.5 86 367.5 65.5 387 51.5 404 34.5 433").split()
ARROW_PTS = " ".join(f"{ARROW[i]},{ARROW[i + 1]}" for i in range(0, len(ARROW), 2))
# placement of the arrow bitmap (a b c d e f in form units, image top = v 1)
ARROW_USES = [
    (-13.483, -0.472, 1.127, -6.592, 186.871, 100.248),
    (12.551, 2.964, -3.464, 6.305, 176.395, 85.269),
    (-3.106, -21.622, 13.876, -1.245, 26.728, 174.412),
    (-12.901, 17.604, -10.766, -8.865, 157.375, 159.096),
]

lingrad("bg", [(0, "#a9d9f0"), (0.55, "#cfe8f4"), (1, "#eef5f9")])
lingrad("pg", [(0, "#aedcf1"), (1, "#e3f0f7")], 0, 0, 0.35, 1)
lingrad("cardA", [(0, "#d6eaf4"), (1, "#cde5f1")], 0, 0, 0, 1)


def shadow(x, y, w, h, r=0.8, dx=0.35, dy=0.55):
    rect(x + dx * 0.4, y + dy * 0.5, w + dx * 0.6, h + dy * 0.9, r, fill="#000", fop=0.10)
    rect(x + dx, y + dy, w, h, r, fill="#000", fop=0.22)


def card(x, y, w, h, fill, r=0.8):
    shadow(x, y, w, h, r)
    rect(x, y, w, h, r, fill=fill)


def ctext(s, cx, y, size, **k):
    text(s, cx, y, size, INK, anchor="middle", **k)


# ---------------------------------------------------------------- background and title
rect(0.4, 0.4, 247.2, 205.2, 5.6, fill="url(#bg)", stroke="#000", sw=0.88)
image("media/agentlab.png", 45.5, 4.1, 155.4, 44.6)
image("media/robot.png", 181.3, 5.1, 64.5, 64.5)
text("* blue components", 10.8, 30.9, 4.36, "#000", "Verdana, DejaVu Sans, sans-serif", width=46.3)
text("   are part of AgentLab", 10.8, 36.4, 4.36, "#000", "Verdana, DejaVu Sans, sans-serif", width=49.9)

# ---------------------------------------------------------------- stacked pages
for (x0, y0, x1, y1) in [(12.4, 42.6, 173.6, 201.5), (10.7, 40.9, 172.2, 199.9)]:
    rect(x0 + 0.6, y0 + 0.9, x1 - x0, y1 - y0, 0.8, fill="#000", fop=0.14)
    rect(x0, y0, x1 - x0, y1 - y0, 0.8, fill="#c5e4f3", stroke="#000", sw=0.274)
rect(9.4, 40.7, 161.7, 158.4, 0.8, fill="#000", fop=0.12)
rect(8.9, 39.9, 161.7, 158.4, 0.8, fill="url(#pg)", stroke="#000", sw=0.274)
rect(9.0, 40.1, 161.4, 12.1, 0.5, fill=BLUE)
text("Efficient Parallel Experiments", 37.5, 49.1, 8.28, INK, "Helvetica Neue, Helvetica, Arial, sans-serif", weight=500, width=107.6)

# ---------------------------------------------------------------- your agent
rect(26.7, 58.9, 119.5, 47.7, 1.2, fill="#f4eed7", stroke="#000", sw=0.352)
rect(26.9, 59.1, 119.1, 12.3, 0.9, fill="#fbf8ee")
text("Your Agent", 63.6, 67.5, 8.28, INK, "Helvetica Neue, Helvetica, Arial, sans-serif", weight=500, width=40.2)
card(32.3, 76.5, 43.4, 21.5, BLUE)
card(96.0, 76.8, 43.5, 21.6, BLUE)
text("Dynamic", 41.5, 84.7, 6.38, INK)
text("Prompting", 39.4, 92.6, 6.38, INK)
text("Unified", 107.8, 85.0, 6.38, INK)
text("LLM API", 105.6, 93.0, 6.38, INK)
barb_arrow(75.7, 87.5, 96.1, 87.4, 1.42, 11.0, 4.0, 2.0)
barb_arrow(120.2, 98.4, 120.4, 116.4, 1.42, 11.0, 4.0, 2.0)
barb_arrow(51.7, 127.0, 51.7, 98.6, 1.42, 11.0, 4.0, 2.0)

# ---------------------------------------------------------------- browser window with logo
rect(19.7, 116.1, 135.2, 33.2, 2, fill="#000", fop=0.10)
rect(20.6, 116.9, 134.6, 32.6, 2, fill="#000", fop=0.30)
path("M20.3 128V117.8Q20.3 116 22.1 116H152.7Q154.5 116 154.5 117.8V128Z", fill="#666666")
rect(50.0, 117.4, 82.6, 4.9, 1.1, fill="#fff")
for cx, c in [(24.8, "#ff5852"), (29.9, "#feb538"), (35.05, "#1dc13e")]:
    circle(cx, 119.9, 1.8, fill=c)
for yy in (118.5, 119.85, 121.2):
    rect(145.8, yy, 5.1, 0.6, 0.3, fill="#a3a3a3")
path("M20.3 123.7H154.5V146.9Q154.5 148.9 152.5 148.9H22.3Q20.3 148.9 20.3 146.9Z", fill="#fff")
image("media/browsergym.png", 36.4, 123.7, 123.1, 35.3)
image("media/robot_small.png", 22.6, 124.3, 23.9, 23.9)

# ---------------------------------------------------------------- benchmark cards
for (x, y, w, h) in [(43.0, 152.4, 43.2, 12.5), (89.2, 152.4, 43.1, 12.4), (19.5, 181.1, 43.2, 12.5),
                     (65.6, 181.1, 43.2, 12.5), (111.8, 181.1, 43.2, 12.5), (89.2, 166.6, 43.1, 12.4),
                     (43.0, 166.6, 43.2, 12.4)]:
    card(x, y, w, h, YELLOW, 0.8)
text("WebArena", 49.3, 160.8, 6.54, INK)
text("MiniWoB", 97.8, 160.8, 6.54, INK)
text("WebLinx", 98.1, 175.0, 6.54, INK)
text("Mind2Web-live", 22.0, 189.5, 5.21, INK, "Verdana, DejaVu Sans, sans-serif", width=38.3)
text("VisualWebArena", 68.7, 189.5, 5.02, INK, width=37.2)
text("AssistantBench", 113.3, 189.5, 5.86, INK, width=40.3)
image("media/workarena.png", 38.7, 167.6, 51.8, 14.8)

# ---------------------------------------------------------------- curved arrows
for a, b, c, d, e, g in ARROW_USES:
    group(tr=f"matrix({a / 512:.6f} {b / 512:.6f} {c / 512:.6f} {d / 512:.6f} {e:.3f} {g:.3f})")
    out.append(f'<polygon points="{ARROW_PTS}" fill="#000"/>')
    group(False)

# ---------------------------------------------------------------- right-hand cards
for (x, y, w, h) in [(189.0, 80.5, 50.9, 22.8), (188.9, 110.2, 51.1, 20.9), (189.0, 137.8, 50.9, 22.8),
                     (189.1, 167.8, 50.7, 26.3)]:
    card(x, y, w, h, BLUE, 0.9)
text("Reproducibility", 195.9, 94.0, 5.78, INK)
text("Unified", 206.1, 118.1, 5.78, INK)
text("LeaderBoard", 198.4, 125.3, 5.78, INK)
text("Xray", 209.1, 144.3, 5.78, INK)
text("Analyse your agent", 197.1, 151.1, 4.2, INK)
text("using a custom UI", 198.3, 156.3, 4.2, INK)
text("Dataset", 205.0, 174.2, 5.78, INK)
text("Share agent traces", 197.2, 181.0, 4.2, INK)
text("for a collective", 201.6, 186.3, 4.2, INK)
text("dataset", 208.1, 191.5, 4.2, INK)
for y in (121.15, 149.8, 181.6):
    barb_arrow(171.7, y, 187.0, y, 0.87, 6.7, 2.4, 1.3)

publish(W, H, S, "BrowserGym: nested browser experiment layers (AgentLab)")

