# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""OSWorld, Fig. 1: two desktop task traces and the OSWorld environment
https://arxiv.org/abs/2404.07972

Run `uv run draw.py`: writes figure.svg and figure.pdf beside this file.
Independent redraw measured from the vector PDF of the paper. Coordinates are in the
units of the original figure form (origin top left); SCALE converts them to printed points.
Needs Google Chrome / Chromium (or set FIG_CHROME) to print the SVG to PDF.
Bitmaps cropped from the paper PDF into media/ (crop_media.py): the six screenshots, app/OS logos, mouse and
keyboard icons, pointer cursors. Boxes, arrows, dashed trajectories and all text are vector / live text.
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

W, H, S = 632.8, 390.24, 374.4 / 632.8
GILL = "Seravek, Gill Sans MT, Trebuchet MS, Helvetica Neue, sans-serif"
GS = "Helvetica Neue, Google Sans, Product Sans, Helvetica, Arial, sans-serif"
MONO = "Menlo, Consolas, DejaVu Sans Mono, monospace"
MONT = "Avenir Next, Montserrat, Helvetica Neue, Helvetica, sans-serif"
GREY = "#595959"

DASH1 = "M102.7 100.1C103.7 101.9 106.7 111.8 108.7 111.2C110.7 110.6 110.4 97.6 114.7 96.6C118.9 95.6 127.1 106.6 134.4 105.2C141.6 103.8 147.6 101.5 158.3 88.1C169.0 74.7 184.6 21.9 198.6 24.7C212.6 27.6 226.1 91.8 242.2 105.2C258.4 118.6 279.2 104.1 295.3 105.2C311.5 106.3 323.7 109.2 339.0 112.0C354.3 114.9 375.1 126.9 386.9 122.3C398.8 117.8 406.6 94.3 410.1 84.6C413.5 74.9 407.8 70.9 407.5 64.1C407.2 57.2 408.2 49.4 408.4 43.5C408.5 37.7 406.9 32.6 408.4 29.0C409.8 25.4 414.1 17.3 416.9 22.1C419.8 27.0 423.3 47.4 425.5 58.1C427.6 68.8 424.5 80.5 429.8 86.4C435.0 92.2 439.3 93.1 457.2 93.2C475.0 93.3 522.5 87.1 536.8 87.2C551.1 87.4 538.4 92.3 542.8 94.1C547.2 95.8 559.9 94.2 563.3 97.5C566.8 100.8 558.5 110.6 563.3 113.8C568.2 116.9 587.6 115.9 592.4 116.3"
DASH2 = "M127.5 222.5C132.2 225.6 145.8 240.1 155.8 241.3C165.8 242.6 175.7 242.2 187.4 230.2C199.1 218.2 206.0 175.7 226.0 169.4C246.0 163.1 285.9 189.3 307.3 192.5C328.8 195.8 342.3 189.7 354.6 189.0C366.9 188.3 373.3 187.2 381.1 188.3C388.8 189.3 409.3 195.3 401.3 195.3C393.2 195.3 343.0 187.9 332.9 188.3C322.8 188.6 332.6 195.6 340.6 197.6C348.7 199.5 368.2 194.9 381.1 199.9C393.9 204.9 400.2 219.2 417.8 227.6C435.3 236.1 466.2 247.5 486.3 250.8C506.4 254.0 529.8 247.9 538.5 247.3"


def media(name, x0, y0, x1, y1, clip_id=None):
    image(f"media/{name}", x0, y0, x1 - x0, y1 - y0)


def frame(x0, y0, x1, y1):
    """Soft drop shadow around a screenshot (stacked translucent rectangles)."""
    for k in range(5, 0, -1):
        e = k * 0.75
        rect(x0 - e, y0 - e + 0.6, x1 - x0 + 2 * e, y1 - y0 + 2 * e, 2 + e, fill="#000", fop=0.045)
    rect(x0 - 0.1, y0 - 0.1, x1 - x0 + 0.2, y1 - y0 + 0.2, 0, fill="#fff")


def grey_arrow(pts, hl=4.7, hw=3.4):
    import math
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
    bs = (bx - ux * hl, by - uy * hl)
    path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts[:-1]) + f"L{f(bs[0] + ux * 1.2)} {f(bs[1] + uy * 1.2)}", stroke=GREY, sw=1.5, join="miter")
    nx, ny = -uy, ux
    path(f"M{f(bx)} {f(by)}L{f(bs[0] + nx * hw / 2)} {f(bs[1] + ny * hw / 2)}L{f(bs[0] + ux * 1.3)} {f(bs[1] + uy * 1.3)}L{f(bs[0] - nx * hw / 2)} {f(bs[1] - ny * hw / 2)}Z", fill=GREY, stroke=GREY, sw=0.4, join="miter")


# ------------------------------------------------------------------ canvas
rect(-38.6, -5.3, 720, 405, fill="#fff")

# ------------------------------------------------------------------ top row of screenshots
SHOTS = [("shot1.jpg", 5.4, 14.7, 208.7, 130.0), ("shot2.jpg", 215.2, 14.7, 418.4, 130.1), ("shot3.jpg", 424.9, 14.7, 628.1, 130.0),
         ("shot4.jpg", 5.4, 148.6, 208.7, 263.9), ("shot5.jpg", 215.2, 149.0, 418.4, 264.4), ("shot6.jpg", 424.9, 148.7, 628.1, 264.1)]
for n, a, b, c, d_ in SHOTS[:3]:
    frame(a, b, c, d_)
    media(n, a, b, c, d_)
path(DASH1, stroke="#000", sw=2.6, sop=0.07, cap="round", join="round", dash="3 2.25")
path(DASH1, stroke="#7f7f7f", sw=0.75, dash="3 2.25")
for n, a, b, c, d_ in SHOTS[3:]:
    frame(a, b, c, d_)
    media(n, a, b, c, d_)

# cursors on the first task
media("c_arrow1.png", 89.6, 81.2, 108.0, 106.6)
media("c_hand1.png", 190.2, 21.2, 208.7, 37.6)
media("c_arrow3.png", 376.9, 117.6, 395.4, 134.1)
media("c_arrow3.png", 377.8, 116.7, 396.3, 133.2)
for y in (80.7, 62.7, 44.7, 26.7):
    media("c_hand_stack.png", 400.9, y, 419.4, y + 16.5)
for y in (81.6, 63.6, 45.6, 27.6):
    media("c_hand_stack.png", 400.1, y, 418.6, y + 16.5)
media("c_hand5.png", 581.1, 102.1, 599.6, 127.6)
media("c_ibeam.png", 542.3, 80.8, 558.2, 101.2)
media("c_ibeam.png", 554.3, 92.8, 570.2, 113.2)
media("c_arrow2.png", 424.9, 85.7, 443.4, 102.1)
# second task
path(DASH2, stroke="#000", sw=2.6, sop=0.07, cap="round", join="round", dash="3 2.25")
path(DASH2, stroke="#fff", sw=0.75, dash="3 2.25")
media("c_big_arrow1.png", 120.0, 212.1, 130.1, 224.5)
media("c_big_arrow2.png", 228.5, 167.1, 238.6, 178.5)
media("c_big_arrow3.png", 534.3, 236.3, 544.4, 248.7)
media("c_ibeam.png", 349.9, 179.5, 365.8, 199.9)
media("c_ibeam.png", 361.9, 191.5, 377.8, 211.9)

# covers over the screenshots (redactions and the taskbar clock)
for (x0, y0, x1, y1, c) in [(106.4, 15.5, 120.0, 17.7, "#000"), (316.6, 15.5, 330.3, 17.7, "#000"), (526.3, 15.5, 540.0, 17.7, "#000"),
                            (393.7, 259.0, 412.2, 264.0, "#d3dee9"), (603.5, 259.0, 622.0, 264.0, "#d3deea"),
                            (184.3, 258.7, 202.8, 263.7, "#d3dee9"), (289.6, 244.2, 295.8, 246.8, "#000"),
                            (289.6, 235.4, 295.8, 238.0, "#000"), (499.4, 235.4, 505.6, 238.0, "#000"),
                            (499.4, 243.7, 505.6, 246.4, "#000")]:
    rect(x0, y0, x1 - x0, y1 - y0, fill=c)

# ------------------------------------------------------------------ task instructions
text("Task instruction 1: Update the bookkeeping sheet with my recent transactions over the past few days in the provided folder.",
     4.1, 10.6, 11.0, "#000", GILL, width=550.9)
text("Task instruction 2: ...some details about snake game omitted… Could you help me tweak the code so the snake can actually eat the food?",
     3.6, 143.1, 11.0, "#000", GILL, width=611.2)

# ------------------------------------------------------------------ lower diagram
rect(321.4, 268.9, 306.7, 118.8, 11, fill="#c9daf8")
rect(336.1, 272.3, 210.4, 97.3, 7.4, fill="#efefef", stroke="#f9f9f9", sw=0.75)
line(397.35, 283.1, 397.35, 362.7, GREY, 0.75); line(487.85, 283.1, 487.85, 362.7, GREY, 0.75)
rect(9.7, 331.4, 96.3, 30.5, 5, fill="#e7e6e6")
rect(20.0, 272.3, 152.5, 27.2, 4.5, fill="#eeeeee")
rect(144.1, 323.7, 93.6, 45.9, 7.6, fill="#cfe2f3", stroke="#000", sw=1.5)
rect(553.1, 309.1, 69.1, 23.1, 3.9, fill="#e7e6e6")

text("Task Initial State Setup Config", 30.4, 289.5, 10.0, "#000", GS, width=131.9)
text("Task Instruction", 19.1, 344.1, 11.0, "#000", GS, width=77.5)
text("(See examples above)", 18.5, 356.2, 8.0, "#000", GS, width=78.8)
text("Agent", 173.4, 345.1, 12.0, "#000", GS, weight="bold", width=34.9)
text("(e.g., GPT-4V)", 159.6, 357.4, 10.0, "#000", GS, width=62.6)
text("Final State", 562.6, 324.5, 11.0, "#000", GS, width=50.2)
text("Execution-based", 551.7, 357.8, 9.0, "#000", GS, weight="bold", width=71.7)
text("Evaluation", 565.8, 368.6, 9.0, "#000", GS, weight="bold", width=45.1)
text("Observation", 251.6, 308.9, 9.0, "#000", GS, weight="bold", width=54.2)
text("Action", 263.3, 383.1, 9.0, "#000", GS, weight="bold", width=28.6)
text("OSWorld Environment", 417.2, 383.6, 12.0, "#1155cc", MONT, weight="bold", width=141.3)
text("Virtual Machine(s)", 459.3, 280.7, 8.0, "#000", MONT, weight="bold", width=76.4)
text("OS", 360.3, 364.3, 10.0, "#000", MONT, width=14.5)
text("Arbitrary Apps", 406.7, 364.2, 10.0, "#000", MONT, width=71.8)
text("Interfaces", 492.2, 364.3, 10.0, "#000", MONT, width=49.3)
for s, x, y, x1 in [("input", 112.3, 342.9, 131.5), ("a11y-tree", 286.6, 318.5, 321.2), ("screenshot", 241.3, 318.3, 279.7),
                    ("keyboard", 288.1, 371.5, 318.8), ("mouse", 244.5, 370.8, 263.7), ("input", 268.0, 337.1, 287.2),
                    ("predict", 264.1, 354.4, 291.0), ("task initial env state setup", 194.6, 283.0, 302.2),
                    ("get env state", 551.2, 282.2, 601.2)]:
    text(s, x, y, 7.0, "#000", MONO, weight="bold", width=x1 - x)

grey_arrow([(108.0, 346.6), (139.9, 346.65)])
grey_arrow([(243.2, 348.8), (318.1, 348.8)])
grey_arrow([(317.1, 340.2), (244.0, 340.2)])
grey_arrow([(175.4, 285.9), (333.3, 285.9)])
grey_arrow([(53.85, 329.1), (53.85, 304.0)])
grey_arrow([(552.2, 288.6), (587.7, 288.6), (587.7, 307.0)])
grey_arrow([(587.8, 332.2), (587.8, 349.8)])

circle(366.15, 300.55, 19.4, fill="#f6f6f6", stroke="#dcdcdc", sw=0.3)
for n, x0, y0, x1, y1 in [("camera.png", 247.7, 319.2, 267.4, 338.8), ("code.png", 293.9, 324.8, 310.8, 333.7),
                          ("keyboard.png", 293.0, 349.1, 312.7, 368.8), ("mouse.png", 244.3, 351.4, 264.0, 365.1),
                          ("windows.png", 372.0, 321.0, 392.1, 341.2), ("ubuntu.png", 343.0, 321.0, 363.2, 341.1),
                          ("apple.png", 346.6, 281.0, 385.7, 320.1), ("terminal.png", 507.2, 324.5, 530.5, 347.8),
                          ("gui.png", 507.2, 293.5, 530.5, 316.9), ("dots.png", 432.1, 307.5, 450.0, 325.3),
                          ("excel.png", 404.6, 332.4, 421.6, 349.4), ("powerpoint.png", 461.0, 332.4, 478.0, 349.4),
                          ("vlc.png", 432.3, 284.4, 449.3, 301.3), ("gimp.png", 457.0, 284.3, 480.4, 302.1),
                          ("thunderbird.png", 458.8, 306.4, 479.0, 326.5), ("files.png", 404.8, 283.4, 424.6, 303.1),
                          ("chrome.png", 406.3, 307.9, 423.3, 324.9), ("vscode.png", 432.8, 332.4, 449.8, 349.4)]:
    media(n, x0, y0, x1, y1)

publish(W, H, S, "OSWorld, Fig. 1: two desktop task traces and the virtual machine environment")

