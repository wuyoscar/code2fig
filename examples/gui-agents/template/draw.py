# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""GUI agent survey, Fig. 1: one user request carried across Word, Photos, a browser, Teams, PowerPoint and Acrobat
https://arxiv.org/abs/2411.18279

Run `uv run draw.py`: writes figure.svg and figure.pdf beside this file.
Independent redraw measured from the vector PDF of the paper. Coordinates are in the
units of the original figure form (origin top left); SCALE converts them to printed points.
Needs Google Chrome / Chromium (or set FIG_CHROME) to print the SVG to PDF.
All pictures (application screenshots, characters, emoji, arrows, glows and shadows) are bitmaps cropped from the
paper PDF into media/ (crop_media.py) and placed with their measured affine matrices; the large screenshots are
capped at 600 px. Labels are live text and the three dashed trajectories and the arrowhead are vector paths.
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

W, H, S = 1772.4, 988.44, 516.0 / 1772.4
CAND = "Candara, Calibri, Trebuchet MS, Segoe UI, Helvetica Neue, sans-serif"
CALI = "Calibri, Carlito, Helvetica Neue, Arial, sans-serif"
YM = 988.44

# (file, pixel width, pixel height, PDF matrix a b c d e f of the unit square, form space y up)
IMAGES = [(562, 600, 500, [495.6301, 0.0, -0.0001, 412.9401, 1258.3881, 51.7972]), (563, 600, 323, [426.3212, 0.0, -0.0, 229.623, 672.3561, 232.7927]), (564, 600, 325, [428.296, 0.0, -0.0, 231.9137, 579.616, 124.4979]), (565, 600, 321, [425.7683, 0.0, -0.0, 227.8852, 686.0218, 58.5388]), (566, 600, 325, [421.8187, 0.0, -0.0, 228.4382, 776.4679, 159.3323]), (567, 290, 600, [219.2546, -0.0, -0.0001, 452.9997, 1255.3666, 318.7591]), (568, 290, 600, [219.1747, -0.0, -0.0001, 453.879, 1522.0978, 315.2419]), (569, 292, 600, [220.3737, -0.0, -0.0001, 453.0796, 1407.8011, 285.0262]), (570, 600, 321, [414.558, -0.0, -0.0, 221.463, 679.2847, 312.3965]), (571, 600, 319, [412.8231, -0.0, -0.0, 219.7353, 680.1521, 533.2435]), (572, 600, 333, [498.8497, -0.0001, -0.0, 277.0418, 18.4283, 477.7353]), (535, 128, 128, [0.0, 35.749, 46.721, 0.0, 743.17, 875.78]), (536, 600, 65, [1138.26, 0.0, 0.0, 124.14, 465.84, 575.1]), (537, 263, 231, [94.98, 0.0, 0.0, 83.22, 400.8, 600.54]), (538, 263, 231, [94.98, 0.0, 0.0, 83.22, 972.96, 564.54]), (539, 88, 50, [125.88, 0.0, 0.0, 71.874, 385.2, 572.05]), (540, 96, 50, [138.12, 0.0, 0.0, 71.874, 951.12, 532.57]), (541, 118, 50, [169.56, 0.0, 0.0, 71.874, 1515.72, 552.49]), (542, 128, 128, [-53.409, -44.815, -26.103, 31.108, 538.32, 811.32]), (542, 128, 128, [49.3, -49.3, -28.715, -28.715, 1281.03, 847.52]), (542, 128, 128, [0.0, -53.137, -41.102, 0.0, 914.32, 844.73]), (543, 165, 125, [0.0, -59.54, -45.155, 0.0, 918.72, 512.54]), (544, 199, 122, [62.262, -35.947, -22.007, -38.117, 560.32, 515.07]), (544, 199, 122, [-62.262, -35.947, -22.007, 38.117, 1245.83, 488.95]), (545, 600, 319, [948.3, 0.0, 0.0, 504.3, 661.56, 144.9]), (546, 128, 128, [70.499, 0.0, 0.0, -70.499, 858.52, 929.11]), (547, 194, 194, [70.14, 0.0, 0.0, 70.14, 604.89, 863.14]), (586, 600, 426, [484.8844, 0.0, -0.0, 344.636, 54.5377, 71.4699]), (587, 600, 414, [452.6423, 0.0, -0.0, 312.3942, 65.2293, 93.02]), (549, 70, 50, [99.365, 0.0, 0.0, 71.874, 291.36, 221.77]), (550, 263, 231, [94.98, 0.0, 0.0, 83.22, 1549.8, 582.06]), (551, 315, 152, [339.66, 0.0, 0.0, 163.98, 331.32, 88.621]), (552, 67, 50, [95.998, 0.0, 0.0, 71.874, 464.28, 18.486]), (553, 128, 128, [50.812, 0.0, 0.0, -50.813, 468.39, 123.06]), (552, 67, 50, [95.998, 0.0, 0.0, 71.874, 464.28, 18.486]), (553, 128, 128, [50.812, 0.0, 0.0, -50.813, 468.39, 123.06]), (554, 263, 231, [94.98, 0.0, 0.0, 83.22, 1086.96, 320.1]), (555, 98, 50, [140.52, 0.0, 0.0, 71.874, 1072.2, 361.21]), (556, 160, 160, [44.625, 0.0, 0.0, -44.625, 1526.81, 297.25]), (557, 71, 50, [101.88, 0.0, 0.0, 71.755, 1498.2, 194.04]), (543, 165, 125, [-59.541, 0.0, 0.0, 45.155, 1266.85, 221.25])]


def pic(i):
    x, pw, ph, (a, b, c, d, e, f_) = IMAGES[i]
    m = f"matrix({a / pw:.6f} {-b / pw:.6f} {-c / ph:.6f} {d / ph:.6f} {c + e:.3f} {YM - d - f_:.3f})"
    out.append(f'<image href="media/x{x}.png" width="{pw}" height="{ph}" transform="{m}" preserveAspectRatio="none"/>')


def dashed(d):
    path(d, stroke="#a5a5a5", sw=2.5, dash="7.5 7.5")


PATH0 = "M680.2 254.3C680.2 243.9 688.6 235.5 699.0 235.5L1074.1 235.5C1084.5 235.5 1093.0 243.9 1093.0 254.3L1093.0 436.3C1093.0 446.7 1084.5 455.2 1074.1 455.2L699.0 455.2C688.6 455.2 680.2 446.7 680.2 436.3L680.2 254.3"
DASH = ["M471.2 345.7C564.6 294.6 582.9 419.2 840.7 402.8C1086.5 387.2 1550.1 243.3 1595.1 372.7", "M666.9 834.5C1145.1 344.6 1380.8 866.7 1513.1 777.2C1574.0 736.0 1613.1 565.1 1597.3 371.6", "M341.6 751.2C356.5 846.5 426.0 871.3 485.6 883.7C548.9 896.9 601.1 896.4 661.9 837.9"]
HEAD = "M335.4 753.7L340.1 740.0L348.2 752.0L335.4 753.7"

rect(-10, -10, 1800, 1010, fill="#fff")
for i in range(len(IMAGES)):
    if i == 9:
        defs.append(f'<clipPath id="photo"><path d="{PATH0}"/></clipPath>')
        out.append('<g clip-path="url(#photo)">')
    pic(i)
    if i == 9:
        out.append("</g>")
    if i in (12, 24, 31):
        dashed(DASH[(12, 24, 31).index(i)])
        if i == 31:
            path(HEAD, fill="#a5a5a5")

DARK, GREY, ORG = "#000", "#3f3f3f", "#ea700d"
for s, x, y, x1, size, col, font in [
    ("User Request", 558.0, 45.0, 728.7, 30, DARK, CAND), ("GUI Agent", 834.0, 46.4, 962.8, 30, DARK, CAND),
    ("PowerPoint", 812.9, 931.8, 965.1, 30, GREY, CAND), ("Photos", 846.0, 223.9, 936.2, 30, GREY, CAND),
    ("Word", 256.7, 227.4, 329.1, 30, GREY, CAND), ("Extract", 406.7, 383.7, 483.9, 24.96, ORG, CAND),
    ("Observe", 972.8, 423.1, 1061.9, 24.96, ORG, CAND), ("Summarize", 1537.4, 403.3, 1657.4, 24.96, ORG, CAND),
    ("Teams", 255.3, 941.3, 338.7, 30, GREY, CAND), ("Web Browser", 1422.0, 204.0, 1597.3, 30, GREY, CAND),
    ("Send", 312.9, 734.0, 364.1, 24.96, ORG, CALI), ("Click", 485.9, 937.3, 533.8, 24.96, ORG, CALI),
    ("Creation", 1093.9, 594.5, 1185.3, 24.96, ORG, CAND), ("Read", 1519.8, 761.8, 1573.4, 24.96, ORG, CAND),
    ("Adobe Acrobat", 1426.4, 938.3, 1620.0, 30, GREY, CAND),
]:
    text(s, x, y, size, col, font, weight="bold", width=x1 - x)

publish(W, H, S, "GUI agent survey, Fig. 1: a cross-application document workflow")

