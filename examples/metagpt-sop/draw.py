# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Hong et al., MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework, Figure 1
https://arxiv.org/abs/2308.00352

Run uv run draw.py. Requires a Chromium browser. Coordinates are in the pixel grid of the
original 4320 x 2524 figure bitmap; the page is the figure's printed size (5.5 in wide).
Role badges and client portraits are isolated assets from the paper.
"""

import math
from html import escape
from pathlib import Path

W, H = 4320, 2524
PRINT_W_IN = 5.5
P, D = [], []

BLUE = "#165dff"
BORDER = "#6795ff"
FONT = "'Times New Roman',Times,'Liberation Serif',serif"


def artwork(name, x, y, w, h):
    """Embed a single figure detail while preserving the surrounding SVG objects."""
    import base64
    from pathlib import Path
    asset = Path(__file__).resolve().parent / "media" / (name + ".png")
    data = base64.b64encode(asset.read_bytes()).decode("ascii")
    add(f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{data}"/>')


def add(s):
    P.append(s)


def rect(x, y, w, h, fill="none", stroke=None, sw=0, r=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} {extra}/>')


def text(s, x0, x1, base, size, fill="#000", weight="bold", anchor_fit=True, rot=None, style=""):
    """Place one line so its ink spans x0..x1 with the baseline at `base`."""
    base -= 3  # Times New Roman sits about 3 px lower than the original face
    tr = f' transform="rotate({rot[0]} {rot[1]} {rot[2]})"' if rot else ""
    add(
        f'<text x="{x0}" y="{base}" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{FONT}" font-size="{size}" font-weight="{weight}" font-style="{style or "normal"}" '
        f'fill="{fill}"{tr} xml:space="preserve">{escape(s)}</text>'
    )


def line_path(d, stroke="#000", sw=4, extra=""):
    add(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')


def vee(x, y, direction="down", size=12, depth=16):
    if direction == "down":
        pts = f"{x - size},{y - depth} {x},{y} {x + size},{y - depth}"
    else:
        pts = f"{x + depth},{y - size} {x},{y} {x + depth},{y + size}"
    add(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="4" stroke-linejoin="miter"/>')


# ---------------------------------------------------------------- avatars
SKIN = "#f1d0c0"


def role(cx, cy, key):
    artwork(f"role-{int(cy)}", cx-450, cy-108, 558, 216)


# ---------------------------------------------------------------- build
def build():
    # header bars
    rect(48, 40, 3400, 260, BLUE, r=50)
    rect(3500, 40, 796, 262, BLUE, r=50)
    text("MetaGPT Agents Collaboration with Developing SOP", 738, 2754, 201, 90, "#fff")
    text("Human interaction", 3540, 4252, 202, 90, "#fff")

    # panels
    rect(50, 390, 3396, 2008, "#fff", BORDER, 4, 42)
    rect(3502, 342, 792, 2068, "#fff", BORDER, 4, 42)
    add('<path d="M72,1351 L72,2388 L868,2388 Z" fill="#f8faff"/>')

    # gradient bars + numerals
    D.append('<linearGradient id="bar" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#165dff" stop-opacity="0"/><stop offset="1" stop-color="#165dff"/></linearGradient>')
    for (y, x0, num, nx0, nb, nx1, word, wx0, wb) in [
        (380, 2622, "1/5", 3260, 513, 3372, "Define", 3155, 604),
        (868, 2965, "2/5", 3256, 1001, 3372, "Design", 3146, 1093),
        (1356, 3042, "3/5", 3263, 1489, 3380, "Plan&Code", 2986, 1580),
        (1816, 3188, "4/5", 3256, 1949, 3372, "Test", 3240, 2040),
        (2208, 3197, "5/5", 3257, 2341, 3372, "", 0, 0),
    ]:
        add(f'<rect x="{x0}" y="{y}" width="{3376 - x0}" height="20" fill="url(#bar)"/>')
        text(num, nx0, nx1, nb, 92, BLUE)
        if word:
            text(word, wx0, 3374 if word != "Plan&Code" else 3382, wb, 82)

    # dashed vertical + arrow head
    add('<rect x="2880" y="452" width="16" height="15" fill="#cfdeff"/>')
    y = 500
    while y < 2060:
        add(f'<rect x="2880" y="{y}" width="16" height="{min(31, 2070 - y)}" fill="#cfdeff"/>')
        y += 63
    add('<path d="M2843,2076 H2933 L2888,2154 Z" fill="#437cff"/>')
    add(
        f'<text transform="translate(2837 1440) rotate(-90)" x="0" y="0" textLength="673" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{FONT}" font-size="82" font-weight="bold" fill="{BLUE}">Meta Programming</text>'
    )

    # diagonal dashed arrow
    D.append('<linearGradient id="diag" gradientUnits="userSpaceOnUse" x1="60" y1="1123" x2="960" y2="2290"><stop offset="0" stop-color="#dbe6ff"/><stop offset="1" stop-color="#437cff"/></linearGradient>')
    add('<path d="M60,1123 L940,2265" fill="none" stroke="url(#diag)" stroke-width="14" stroke-dasharray="31 31.8" stroke-dashoffset="15.8"/>')
    add('<path d="M926,2340 L990,2282 L1007,2375 Z" fill="#437cff" stroke="#437cff" stroke-width="6" stroke-linejoin="round"/>')
    add(
        f'<text transform="translate(169 1568) rotate(52.4)" x="0" y="0" textLength="797" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{FONT}" font-size="80" font-weight="bold" fill="{BLUE}">Human Developing SOP</text>'
    )

    # SOP boxes
    boxes = [
        (134, 416, 368, 120, "#f5f9ff"),
        (336, 656, 368, 128, "#e8f0ff"),
        (544, 936, 368, 128, "#c3daff"),
        (828, 1200, 368, 128, "#b5d3ff"),
        (1032, 1548, 368, 128, "#82abff"),
        (1204, 1880, 368, 128, "#4080ff"),
    ]
    for x, y, w, h, f in boxes:
        rect(x + 2, y + 2, w - 4, h - 4, f, BLUE, 4, 14)
    rect(1482, 2198, 692, 140, "#4080ff", "#1261ff", 4, 14)
    text("Acceptance Check", 1517, 2145, 2294, 82, "#fff")

    # SOP connectors
    for (x1, y, vx, tip) in [
        (502, 480, 635.5, 656),
        (704, 716, 847.5, 936),
        (912, 984, 1039.5, 1200),
        (1196, 1272, 1311.5, 1548),
        (1400, 1608, 1523.5, 1880),
        (1572, 1940, 1691.5, 2200),
    ]:
        line_path(f"M{x1},{y}H{vx - 28}Q{vx},{y} {vx},{y + 28}V{tip}")
        vee(vx, tip, "down")
    labels = [
        ("Planning", 166, 470, 624),
        ("Requirement Analysis", 74, 823, 872),
        ("Architectural Design", 297, 1006, 1144),
        ("System Design", 768, 1257, 1416),
        ("Coding", 1093, 1338, 1765),
        ("Testing", 1267, 1509, 2097),
    ]
    for s, a, b, base in labels:
        text(s, a, b, base, 82)

    # chain: roles
    chain = [
        (1472, 504, "pm", "Product Manager", 1170, 1772, 700),
        (1744, 868, "arch", "Architect", 1585, 1901, 1064),
        (2026, 1240, "proj", "Project Manager", 1738, 2313, 1436),
        (2292, 1608, "eng", "Engineer", 2138, 2446, 1792),
        (2565.5, 1947.5, "qa", "QA Engineer", 2347, 2789, 2147),
    ]
    for cx, cy, key, name, a, b, base in chain:
        role(cx, cy, key)
        text(name, a, b, base, 82)
    for (y, x1, vx, tip) in [(503.5, 1580, 2131.5, 770), (871.5, 1852, 2339.5, 1143), (1243.5, 2134, 2547.5, 1508)]:
        line_path(f"M{x1},{y}H{vx - 30}Q{vx},{y} {vx},{y + 30}V{tip}")
        vee(vx, tip, "down")
    # engineer -> QA
    line_path("M2400,1607.5H2725Q2755.5,1607.5 2755.5,1637.5V1932Q2755.5,1962 2725.5,1962H2673")
    vee(2673, 1962, "left")
    # QA -> acceptance
    line_path("M2419.5,2172V2252Q2419.5,2283 2389,2283H2176")
    vee(2176, 2283, "left")

    text("Requirement document", 1595, 2398, 476, 82)
    text("System design", 1889, 2365, 845, 82)
    text("Tasks", 2239, 2426, 1224, 82)
    text("Code", 2459, 2632, 1593, 82)

    # document icons
    # pdf
    add('<path d="M2020,572 H2066 L2096,602 V664 Q2096,680 2080,680 H2020 Q2008,680 2008,668 V584 Q2008,572 2020,572 Z" fill="#fa4e4e"/>')
    add('<path d="M2066,572 V602 H2096 Z" fill="#ff9a9a"/>')
    add('<path d="M2034,650 C2040,640 2048,622 2052,606 C2056,626 2064,640 2074,646 C2060,644 2046,646 2034,650 Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>')
    # image
    add('<path d="M2238,957 H2292 L2316,981 V1051 Q2316,1063 2304,1063 H2238 Q2228,1063 2228,1051 V969 Q2228,957 2238,957 Z" fill="#4876f9"/>')
    add('<path d="M2292,957 V981 H2316 Z" fill="#a9c1ff"/>')
    add('<circle cx="2250" cy="987" r="8" fill="#fff"/>')
    add('<path d="M2240,1048 L2262,1014 L2278,1034 L2288,1022 L2308,1048 Z" fill="#fff"/>')
    # doc with clock
    add('<rect x="2424" y="1323" width="84" height="94" rx="6" fill="none" stroke="#000" stroke-width="9"/>')
    add('<rect x="2444" y="1343" width="14" height="14" fill="#000"/><rect x="2468" y="1343" width="22" height="8" fill="#000"/><rect x="2468" y="1359" width="22" height="8" fill="#000"/>')
    add('<rect x="2444" y="1373" width="32" height="8" fill="#000"/><rect x="2444" y="1391" width="24" height="8" fill="#000"/>')
    add('<circle cx="2493" cy="1403" r="25" fill="#000" stroke="#fff" stroke-width="5"/>')
    add('<path d="M2493,1389 V1404 H2504" fill="none" stroke="#fff" stroke-width="6"/>')
    # python
    snake = "M2660,1718 H2688 Q2706,1718 2706,1736 V1752 Q2706,1764 2694,1764 H2662 Q2656,1764 2656,1772 V1790 H2650 Q2634,1790 2634,1774 V1744 Q2634,1718 2660,1718 Z"
    add(f'<path d="{snake}" fill="#3c78aa"/><circle cx="2662" cy="1732" r="5" fill="#fff"/>')
    add(f'<g transform="rotate(180 2682 1766)"><path d="{snake}" fill="#fdd835"/><circle cx="2662" cy="1732" r="5" fill="#fff"/></g>')

    # right panel
    text("One-line requirement", 3549, 4245, 460, 76, BLUE)
    add('<path d="M3578,509 H4206 Q4244,509 4244,547 V850 Q4244,888 4206,888 H4098 V968 L3993,888 H3578 Q3540,888 3540,850 V547 Q3540,509 3578,509 Z" fill="#c7daff"/>')
    for s, a, b, base in [("Write a classic and", 3595, 4172, 613), ("simple Flappy Bird", 3596, 4183, 717), ("game.", 3596, 3772, 822)]:
        text(s, a, b, base, 70, "#000")
    text("Boss makes acceptance", 3538, 4282, 1340, 75, BLUE)
    text("check and payment", 3539, 4164, 1429, 75, BLUE)
    add('<path d="M3586,1480 H4214 Q4252,1480 4252,1518 V2002 Q4252,2040 4214,2040 H4145 V2129 L4057,2040 H3586 Q3548,2040 3548,2002 V1518 Q3548,1480 3586,1480 Z" fill="#c7daff"/>')
    for s, a, b, base in [
        ("Pretty good ! I can", 3591, 4169, 1566),
        ("directly use the", 3592, 4054, 1662),
        ("interface and", 3591, 3993, 1758),
        ("keyboard to play", 3592, 4109, 1854),
        ("Flappy Bird.", 3591, 3978, 1950),
    ]:
        text(s, a, b, base, 70, "#000")
    artwork("client", 4030, 900, 250, 230)
    artwork("payment", 3995, 2124, 289, 250)
    add('<path d="M3385,715 L3444,686 L3441,711 C3470,714 3500,708 3515,696 C3500,730 3470,746 3431,748 L3427,767 Z" fill="#000" stroke="#000" stroke-width="6" stroke-linejoin="round"/>')
    add('<path d="M3405,2271 C3430,2252 3470,2244 3512,2244 L3517,2213 L3554,2269 L3487,2293 L3495,2280 C3460,2268 3425,2268 3405,2271 Z" fill="#000" stroke="#000" stroke-width="6" stroke-linejoin="round"/>')


def publish(svg):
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
    width = PRINT_W_IN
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
        html.write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8")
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
    print("Saved figure.svg and figure.pdf")


if __name__ == "__main__":
    build()
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
        f'<rect width="{W}" height="{H}" fill="#fff"/><defs>{"".join(D)}</defs>{"".join(P)}</svg>'
    )
    publish(svg)
