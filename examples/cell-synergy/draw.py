# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Cell synergy, Figure 1. Placeholder frames mark missing scientific images.
Run uv run draw.py with Chromium installed. No external image assets are used.
"""

from html import escape
from pathlib import Path

W, H = 1056, 849
INK = "#111111"
FONT = "Arial,Helvetica,sans-serif"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
add = out.append


def box(x, y, w, h, fill, edge="none", r=0, lw=1.5, dash="none"):
    add(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{lw}" stroke-dasharray="{dash}"/>'
    )


def dot(x, y, r, fill, edge="none", lw=1.5):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{lw}"/>')


def path(d, fill="none", edge=INK, lw=1.55):
    add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def label(x, y, s, size=20, bold=False, c=INK, dy=None, family=FONT):
    for i, line in enumerate(str(s).split("|")):
        body = (
            escape(line)
            .replace("ₙₛ", '<tspan dy="3">ns</tspan><tspan dy="-3"> </tspan>')
            .replace("ₛ", '<tspan dy="3">s</tspan><tspan dy="-3"> </tspan>')
        )
        add(
            f'<text x="{x}" y="{y + i * (dy or size * 1.12)}" fill="{c}" text-anchor="middle" font-family="{family}" font-weight="{700 if bold else 400}" font-size="{size}">{body}</text>'
        )


def group(x, y, scale=1):
    add(f'<g transform="translate({x} {y}) scale({scale})">')


def end():
    add("</g>")


# Five panels in the original coordinate frame. Data images have reserved slots.
add("""<defs>
<linearGradient id="pink"><stop stop-color="#ce7b78"/><stop offset="1" stop-color="#d9d6ca"/></linearGradient>
<linearGradient id="blue"><stop stop-color="#4976b4"/><stop offset="1" stop-color="#d9d6ca"/></linearGradient>
<linearGradient id="link1"><stop stop-color="#e4babb"/><stop offset="1" stop-color="#fbf3df"/></linearGradient>
<linearGradient id="link2"><stop stop-color="#a4b9d6"/><stop offset="1" stop-color="#fbf3df"/></linearGradient>
<marker id="arrow" markerWidth="6" markerHeight="5" refX="5" refY="2.5" orient="auto-start-reverse"><path d="M0 0 L6 2.5 0 5 1.4 2.5Z" fill="#aaa"/></marker>
</defs>""")


def arrow(d, c="#aaa", both=False, lw=1.6):
    start = 'marker-start="url(#arrow)"' if both else ""
    add(
        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{lw}" marker-end="url(#arrow)" {start}/>'
    )


def slot(x, y, w, h, edge="#d2d2d2"):
    # Reserve the original footprint. No simulated tissue or observations.
    box(x, y, w, h, "#fdfdfd", edge, 1, 1)


def variable(x, y, title, n, w=48, h=30):
    box(x, y, w, h, "#d6d2c6")
    label(x + w / 2, y + h / 2 - 4, title, 13.1)
    label(x + w / 2, y + h / 2 + 10, "Z" + n, 13.1)


def modality(x, y, title, col):
    box(x, y, 48, 29, col)
    label(x + 24, y + 19, title, 13.2)


for x, y, s in [(3, 18, "a"), (5, 308, "b"), (693, 18, "c"), (3, 590, "d"), (580, 602, "e")]:
    label(x + 5, y, s, 19, True)
# a and c. Multimodal model and task targets.
slot(3, 58, 234, 204)
box(158, 162, 20, 22, "none", "#e2b358", lw=2)
arrow("M177 163Q204 103 274 91", "#d88751")
arrow("M177 180Q199 239 274 241", "#7386a1")
for j, (title, c) in enumerate([("IMG", "#ca7774"), ("GEX", "#4d76af")]):
    y = 29 + j * 143
    slot(284, y, 116, 117, c if j else "#d8d8d8")
    modality(319, y + 82, title, c)
    path(f"M408 {y}l73 44v30l-73 44Z", "url(#pink)" if not j else "url(#blue)", "none")
    box(420, y + 41, 49, 36, c)
    label(444, y + 55, title + "|FM", 13.2)
    variable(486, y + 44, title, ["₂", "₁"][j])
path("M510 103V216M510 159H534", edge="#cdcbbf", lw=2)
box(534, 142, 53, 32, "#d6d2c6")
label(560, 154, "Fusion|g", 13.4)
arrow("M587 159H618", "#d1cec3")
variable(618, 138, "MM", "₃", 48, 43)
variable(693, 251, "MM", "₃", 48, 43)
path("M741 274H759M759 74V488", edge="#a3a3a3", lw=1.8)
for j, (y, title) in enumerate(
    [
        (17, "Niche|classification|Predict distinct|niche labels"),
        (155, "Cell-type|composition|regression|Predict|proportions of|cell types"),
        (293, "Spatial neighbour|prediction|Given centre|patch, predict|neighbour labels"),
        (430, "Spatial and niche|consistency|Same region?|Same niche|label?"),
    ]
):
    box(785, y, 259, 126, "#e3e3e3", "#a5a5a5", lw=1.1)
    arrow(f"M759 {y + 57}H782")
    label(851 if j != 1 else 839, y + 52 - 8 * (title.count("|") - 3), title, 13.4, dy=15.7)
    if j != 3:
        slot(923, y + 4, 117, 117)
    if j == 0:
        path("M913 103Q953 100 972 56", edge="#aaa", lw=1)
    if j == 2:
        path("M920 371Q938 331 960 326 M920 402Q973 397 986 345", edge="#aaa", lw=1)
    if j == 3:
        path("M930 542Q978 537 981 485", edge="#aaa", lw=1)
    if j == 3:
        slot(923, y + 34, 43, 43)
        slot(998, y + 34, 43, 43)
        arrow("M967 486H997", both=True, lw=1.1)
    if j == 1:
        for k, t in enumerate(["Cell-type A", "Cell-type B"]):
            box(899, y + 6 + k * 31, 100, 24, "white", "#b7b7b7", lw=0.8)
            label(949, y + 22 + k * 31, t, 13.3)
        box(1002, y + 54, 39, 25, "white", "#b7b7b7", lw=0.8)
        label(1021, y + 71, "…", 15)
# b. The three operators have different internal topology.
for j, (name, c) in enumerate(
    [("Aggregation", "#b8c6a2"), ("Alignment", "#dea09a"), ("Integration", "#7fc5c1")]
):
    x = 4 + 229 * j
    box(x, 312, 208, 249, "white", c, lw=2)
    box(x + 21, 320, 53, 32, "#d6d2c6")
    label(x + 47, 332, "Fusion|g", 13.1)
    label(x + 119, 342, ": " + name, 13.4)
    for k, t in enumerate(["GEX", "IMG"]):
        variable(x + 23 + k * 111, 361, t, ["₁", "₂"][k], 48, 44)
    path(f"M{x + 47} 405q0 20 18 20t17 20 M{x + 159} 405q0 20 -18 20t-17 20", edge=c, lw=1.7)
    box(x + 10, 443, 188, 112, c)
    if j == 0:
        for k, t in enumerate(["GEX", "IMG"]):
            variable(x + 95, 451 + 48 * k, t, ["₁", "₂"][k], 48, 43)
        path(f"M{x + 96} 447h-4v103h4M{x + 143} 447h4v103h-4", lw=1.3)
        label(x + 76, 503, "Z₃ =", 13.6)
    else:
        top = 466 if j == 1 else 444
        for k, t in enumerate(["GEX", "IMG"]):
            variable(x + 11 + 139 * k, top, t, ["₁", "₂"][k], 47, 43)
        if j == 1:
            arrow(f"M{x + 63} 488h82", "#f0dbd0", True)
        else:
            path(f"M{x + 58} 466h92 M{x + 104} 466v22", edge="#f1ede7")
            for a in range(3):
                for b in range(3):
                    path(f"M{x + 91 + a * 13} 491L{x + 91 + b * 13} 514", edge="#f1ede7", lw=1)
            for a in range(3):
                for b in [491, 514]:
                    dot(x + 91 + a * 13, b, 2.5, c, "#f1ede7", 1.3)
        label(
            x + 104,
            528 if j == 1 else 533,
            ["", "Redundancy|Z₃ = gₛ (Z₁, Z₂)", "Nonlinear|Z₃ = gₙₛ (Z₁, Z₂)"][j],
            13.1,
        )
# d. Overlapping sources and the synergy term.
for j, (t, c) in enumerate([("IMG", "#cd7778"), ("GEX", "#5073aa")]):
    y = 594 + j * 119
    slot(2, y, 116, 116, c)
    modality(34, y + 83, t, c)
    arrow(f"M120 {y + 54}H191", c)
path("M302 590L483 640V700L302 725Z", "url(#link1)", "none")
path("M302 730L483 696V775L302 830Z", "url(#link2)", "none")
for x, y, r, c in [(283, 675, 87, "#e3bcbc"), (283, 747, 87, "#a6b9d6"), (486, 710, 73, "#efddaa")]:
    dot(x, y, r, c, "#253350", 1.15)
path("M204 711A87 87 0 0 1 362 711 A87 87 0 0 1 204 711Z", "#9999b8", "#253350", 1.1)
for x, y, s in [
    (295, 637, "Unique Z₂"),
    (299, 716, "Redundant"),
    (296, 794, "Unique Z₁"),
    (505, 716, "Synergistic"),
]:
    label(x, y, s, 13.2)
dot(245, 628, 15, "none", INK, 2)
dot(245, 628, 12, "none", INK, 1)
path("M234 639l-14 14", lw=5)
dot(237, 713, 12, "#56586e")
dot(237, 713, 7, "#282b3a")
for a in [-1, 1]:
    path(f"M221 {789 + a * 10}c9 {-22 * a} 23 {22 * a} 33 {-18 * a}", edge="#283b53", lw=3.2)
for x, y in [(431, 702), (447, 708), (430, 716), (444, 725)]:
    dot(x, y, 7.5, "#fae6a6", INK, 1.85)
    dot(x, y, 2.5, "#ceaa56", INK, 1)
# e. Presence, emphasis and limitations are different marks.
for j, (s, c) in enumerate(
    [
        ("Unique Z₂", "#e3bcbc"),
        ("Redundant", "#9999b8"),
        ("Unique Z₁", "#a6b9d6"),
        ("Synergistic", "#efddaa"),
    ]
):
    x = 722 + j * 92
    add(f'<ellipse cx="{x}" cy="607" rx="44" ry="15" fill="{c}" stroke="#404048"/>')
    label(x, 612, s, 13.1)
for y in [638, 756, 822]:
    path(f"M579 {y}H1050", edge="#999", lw=1)
for i, (s, marks) in enumerate(
    [
        ("Aggregation", "1110"),
        ("Spectral", "010-"),
        ("Non-spectral", "1111"),
        ("Unimodal sufficient", "1110"),
        ("Cross-modal|dependent", "1111"),
    ]
):
    y = [666, 701, 731, 780, 810][i]
    if i < 3:
        box(581, y - 15, 112, 27, "none", ["#b8c6a2", "#dea09a", "#7fc5c1"][i], lw=2)
    label(637, y + (4 if i != 4 else -6), s, 13.1)
    for j, m in enumerate(marks):
        x = 722 + j * 92
        if m == "1":
            path(f"M{x - 4} {y}l3 4 8 -10", lw=2.4)
        if m == "0":
            dot(x, y, 3.7, "none", INK, 1)
        if m == "-":
            path(f"M{x - 4} {y}h8", lw=2)
path("M675 833l3 4 7-10", lw=2.5)
label(865, 839, "  Emphasized       ○  Available       −  Limited (with respect to Y)", 13.4)


def publish(svg):
    """Use a fresh browser profile to print SVG text and paths into a PDF."""
    import os
    import re
    import shutil
    import subprocess
    import tempfile

    import pymupdf

    root = Path(__file__).resolve().parent
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium",
        "chromium-browser",
        "google-chrome",
        "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    width = 7
    height = H / W * width
    css = (
        f"@page {{ size: {width}in {height}in; margin:0 }}"
        "html,body { margin:0; overflow:hidden }"
        f"svg {{ display:block; width:{width}in; height:{height}in }}"
    )
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(
            f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8"
        )
        pdf = temp / "figure.pdf"
        result = subprocess.run(
            [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--disable-background-networking",
                "--no-pdf-header-footer",
                f"--user-data-dir={temp / 'profile'}",
                f"--print-to-pdf={pdf}",
                html.as_uri(),
            ],
            capture_output=True,
            timeout=90,
            check=False,
        )
        if not pdf.exists():
            raise RuntimeError(result.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg, figure.pdf")


add("</svg>")
publish("\n".join(out))
