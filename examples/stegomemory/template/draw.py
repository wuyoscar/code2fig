# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Mukhopadhyay and Nair, StegoMemory: Agentic Memory Acts as Covert Steganographic Channel, Figure 3
https://arxiv.org/abs/2610.04589

Run uv run draw.py. Requires a Chromium browser. The road, pins and labels are
redrawn as vector shapes in the pixel grid of the original illustration
(1774 x 887); the table below it is in PDF points. No bitmap is embedded.
"""

import math
from html import escape
from pathlib import Path

# Figure crop in PDF points (page 5 of the paper): 452.7 x 320.9 pt
W, H = 452.7, 320.9
# Illustration grid -> crop points. Bitmap origin and scale measured from the paper.
SC, OX, OY = 450.3124 / 1774, 1.9, -28.27

DARK = "#0A1224"
BROWN = "#B4763E"
TEXT = "#2B2B32"
ROUND = "Arial Rounded MT Bold,Avenir Next,Nunito,Helvetica,Arial,sans-serif"
SANS = "Helvetica,Arial,sans-serif"

art, table = [], []

# ---- Road: centre line through waypoints (illustration pixels) ----
WP = [
    (36, 474), (53, 474), (91, 474), (146, 473), (190, 493), (210, 523), (228, 556), (246, 586),
    (269, 610), (298, 627), (345, 641), (393, 629), (422, 613), (443, 589), (458, 558),
    (470, 523), (481, 489), (495, 458), (514, 435), (565, 418), (617, 426), (637, 447),
    (655, 475), (675, 498), (707, 512), (750, 515), (791, 518), (832, 518), (869, 516),
    (914, 497), (952, 478), (975, 454), (990, 422), (988, 387), (970, 359), (919, 342),
    (866, 359), (848, 388), (846, 423), (861, 455), (885, 479), (947, 508), (984, 513),
    (1022, 514), (1060, 512), (1110, 507), (1140, 513), (1167, 525), (1190, 547),
    (1212, 572), (1240, 591), (1284, 596), (1314, 598), (1343, 582), (1367, 557),
    (1384, 526), (1399, 492), (1417, 461), (1443, 443), (1482, 438), (1522, 444),
    (1546, 465), (1565, 495), (1582, 527), (1601, 555), (1631, 576), (1668, 585),
    (1700, 589), (1732, 592),
]
CUT = WP.index((861, 455))  # the exit of the loop is drawn over the way in
RAIL_OFFSET, RAIL_DARK, RAIL_WHITE = 11.5, 9.0, 5.0
TIE_LEN, TIE_W, TIE_IN, PITCH, FIRST = 42.0, 21.0, 15.0, 37.6, 17.0


def catmull(points, per=14):
    pts = [points[0]] + points + [points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(per):
            t = k / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(points[-1])
    return out


def resample(poly, step=2.0):
    out, acc, (px, py) = [poly[0]], 0.0, poly[0]
    for (x, y) in poly[1:]:
        seg = math.hypot(x - px, y - py)
        while acc + seg >= step and seg > 0:
            f = (step - acc) / seg
            px, py = px + (x - px) * f, py + (y - py) * f
            out.append((px, py))
            seg = math.hypot(x - px, y - py)
            acc = 0.0
        acc += seg
        px, py = x, y
    out.append(poly[-1])
    return out


def frames(poly):
    res = []
    for i, (x, y) in enumerate(poly):
        a, b = poly[max(i - 2, 0)], poly[min(i + 2, len(poly) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1.0
        res.append((x, y, dx / n, dy / n))
    return res


def rail(fr, sign):
    return [(x - dy * RAIL_OFFSET * sign, y + dx * RAIL_OFFSET * sign) for x, y, dx, dy in fr]


def pathd(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def tie(x, y, dx, dy, length, width, fill):
    ux, uy, nx, ny = dx * width / 2, dy * width / 2, -dy * length / 2, dx * length / 2
    q = [(x - ux - nx, y - uy - ny), (x + ux - nx, y + uy - ny), (x + ux + nx, y + uy + ny), (x - ux + nx, y - uy + ny)]
    return f'<path d="{pathd(q)} Z" fill="{fill}" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"/>' if fill == BROWN else f'<path d="{pathd(q)} Z" fill="{fill}"/>'


center = resample(catmull(WP))
fr = frames(center)
cut_s = next(i for i, p in enumerate(center) if math.hypot(p[0] - 861, p[1] - 455) < 2.0)


def run(a, b, caps):
    seg = fr[a:b]
    parts = []
    s0 = (a * 2.0 - FIRST) % PITCH
    k = 0
    while True:
        s = s0 + k * PITCH
        i = a + int(round(s / 2.0))
        k += 1
        if i >= b:
            break
        if i < a or i >= len(fr):
            continue
        x, y, dx, dy = fr[i]
        parts.append(tie(x, y, dx, dy, TIE_LEN, TIE_W, DARK))
        parts.append(tie(x, y, dx, dy, TIE_LEN - 4, TIE_W - 4, BROWN))
    for sign in (1, -1):
        r = rail(seg, sign)
        parts.append(f'<path d="{pathd(r)}" fill="none" stroke="{DARK}" stroke-width="{RAIL_DARK}"/>')
        parts.append(f'<path d="{pathd(r)}" fill="none" stroke="#FFFFFF" stroke-width="{RAIL_WHITE}"/>')
    return "\n".join(parts)


# Tie order follows the track from its left end.
art.append(run(0, cut_s + 1, True))
art.append(run(cut_s, len(fr), True))

# ---- Pins ----
PINS = [  # x, top of fill, fill colour
    (146, 385, "#FD1111"), (345.5, 557, "#FB8010"), (565, 333, "#FBCB06"), (750, 423, "#6BAF30"),
    (919, 261, "#1FE0C5"), (1110.5, 422, "#3D9EF6"), (1284, 505, "#4852C2"), (1482, 355, "#7B54C6"),
    (1668.5, 491, "#E94895"),
]


def pin(x, top, fill):
    cy = top + 72
    s = []
    s.append(f'<ellipse cx="{x}" cy="{cy + 13}" rx="30" ry="15" fill="#4B5555" stroke="{DARK}" stroke-width="3"/>')
    s.append(f'<path d="M{x - 30},{cy + 13} V{cy} H{x + 30} V{cy + 13} Z" fill="#4B5555"/>')
    s.append(f'<path d="M{x - 30},{cy + 13} V{cy}  M{x + 30},{cy + 13} V{cy}" stroke="{DARK}" stroke-width="3" fill="none"/>')
    s.append(f'<ellipse cx="{x}" cy="{cy}" rx="30" ry="15" fill="#FFFFFF" stroke="{DARK}" stroke-width="3"/>')
    r, c = 24.5, top + 24
    d = c + 52
    ang = math.asin(r / (d - c))
    tx, ty = r * math.cos(ang), c + r * math.sin(ang)
    s.append(
        f'<path d="M{x},{top + 75} L{x - tx:.1f},{ty:.1f} A{r},{r} 0 1 1 {x + tx:.1f},{ty:.1f} Z" '
        f'fill="{fill}" stroke="{DARK}" stroke-width="3.4" stroke-linejoin="round"/>'
    )
    s.append(f'<circle cx="{x}" cy="{top + 26}" r="13" fill="#FFFFFF" stroke="{DARK}" stroke-width="3"/>')
    return "\n".join(s)


for p in PINS:
    art.append(pin(*p))

# ---- Dotted connectors: x, first y, count, colour ----
for x, y0, ys, col in [
    (146.8, 328.5, [328.5, 340.6, 353.5, 365.1, 376.3], "#FD1111"),
    (346, 0, [526.1, 537.5, 548.6], "#FB8010"),
    (565.5, 0, [291.0, 302.4, 314.0, 325.2], "#FBCB06"),
    (750.6, 0, [543.4, 554.0, 565.4, 577.0], "#6BAF30"),
    (919.8, 0, [209.8, 221.2, 233.0, 242.6, 253.3], "#12B6A4"),
    (1111.4, 0, [374.6, 386.5, 399.4, 413.1], "#2D8DF5"),
    (1286, 0, [621.9, 632.8, 644.0, 655.5], "#2A42AD"),
    (1482.5, 0, [292.5, 303.7, 313.0, 323.7, 335.0, 346.4], "#7351BF"),
    (1664, 0, [594.6, 622.0, 633.0, 644.8], "#D72B75"),
]:
    for y in ys:
        art.append(f'<circle cx="{x}" cy="{y}" r="2.9" fill="{col}"/>')
art.append('<circle cx="1664" cy="610.5" r="2.9" fill="#D72B75"/>')

# ---- Labels ----
BOXES = [  # x0, y0, x1, y1, fill
    (40, 271, 258, 321, "#FA0100"), (262, 469, 426, 519, "#FD7E02"), (467, 232, 648, 284, "#FAC203"),
    (574, 619, 921, 671, "#63A324"), (834, 152, 1008, 203, "#0AB19B"), (1054, 316, 1257, 367, "#2A8BF5"),
    (1344, 199, 1623, 285, "#7454C0"), (1183, 696, 1393, 747, "#2D42AD"), (1456, 687, 1746, 767, "#D22B75"),
]
for x0, y0, x1, y1, f in BOXES:
    art.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0 + 1}" height="{y1 - y0 + 1}" rx="10" fill="{f}"/>')


def t(x0, x1, base, size, txt, fill, weight="normal"):
    art.append(
        f'<text x="{x0}" y="{base}" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" font-family="{ROUND}" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}" xml:space="preserve">{escape(txt)}</text>'
    )


for args in [
    (69, 228, 306, 29, "Agent Poison"), (280, 410, 503, 29, "MemPoison"), (511, 601, 268, 29, "MINJA"),
    (592, 907, 655, 28.5, "Sleeper Memory Poisoning"), (879, 965, 187, 29, "FARMA"),
    (1078, 1235, 352, 29, "Ghost Writer"), (1367, 1602, 233, 29, "Poison Once, Exploit"),
    (1436, 1531, 270, 29, "Forever."), (1227, 1348, 730, 29, "MP Bench"),
    (1486, 1715, 717, 27, "Implicit Memory as a"), (1472, 1731, 753, 27, "Hidden Channel in LLMs"),
]:
    t(*args, "#FFFFFF")
for args in [
    (71, 226, 253, 19.5, "Chen et al, 2024"), (279, 412, 453, 19.5, "Gao et al, 2026"),
    (480, 634, 213, 19.5, "Dong et al, 2024"), (661, 833, 606, 19.5, "Pulipaka et al, 2026"),
    (795, 1062, 136, 19.5, "Karamchandani  et al, 2026"), (1079, 1241, 301, 19.5, "Torres  et al, 2026"),
    (1400, 1542, 183, 19.5, "Zou  et al, 2026"), (1215, 1367, 682, 19.5, "Torres  et al, 2026"),
    (1534, 1694, 672, 19.5, "Salem et al, 2026"),
]:
    t(*args, TEXT)

# ---- Table (PDF points, crop origin at the clip's upper left) ----
CX, CY = 70.1, 111.1
for y, w in [(298.2, 0.8727), (312.2, 0.5455), (430.7, 0.8727)]:
    table.append(f'<path d="M{72 - CX},{y - CY:.2f} H{522.3 - CX:.2f}" stroke="#000" stroke-width="{w}" fill="none"/>')
ROWS = [
    (75.99, 307.55, 16.38, "B", "K", "Work"), (200.18, 307.55, 51.91, "B", "K", "Key Contribution"),
    (75.99, 321.36, 39.42, "B", "K", "AgentPoison"), (115.4, 321.36, 4.05, "R", "K", " ("),
    (119.46, 321.36, 31.83, "R", "L", "Chen et al."), (151.3, 321.36, 1.81, "R", "K", ","),
    (153.11, 321.36, 17.39, "R", "L", " 2024"), (170.49, 321.36, 2.3, "R", "K", ")"),
    (200.18, 321.36, 221.66, "R", "K", "Memory poisoning attack that injects malicious memories into LLM agents."),
    (75.98, 329.69, 36.25, "B", "K", "MemPoison"), (112.24, 329.69, 4.06, "R", "K", " ("),
    (116.29, 329.69, 28.14, "R", "L", "Gao et al."), (144.43, 329.69, 1.81, "R", "K", ","),
    (146.24, 329.69, 17.32, "R", "L", " 2026"), (163.56, 329.69, 2.3, "R", "K", ")"),
    (200.18, 329.69, 307.21, "R", "K", "Implants persistent trojan memories through conversational interactions that survive memory extraction"),
    (200.18, 339.15, 31.33, "R", "K", "and reuse."),
    (75.98, 347.48, 20.68, "B", "K", "MINJA"), (96.67, 347.48, 4.06, "R", "K", " ("),
    (100.73, 347.48, 32.03, "R", "L", "Dong et al."), (132.76, 347.48, 1.81, "R", "K", ","),
    (134.57, 347.48, 17.32, "R", "L", " 2026"), (151.89, 347.48, 2.3, "R", "K", ")"),
    (200.18, 347.48, 231.71, "R", "K", "Systematic analysis and evaluation of memory injection attacks and defenses."),
    (75.98, 355.81, 82.74, "B", "K", "Sleeper Memory Poisoning"), (158.73, 355.81, 4.06, "R", "K", " ("),
    (162.78, 355.81, 25.22, "R", "L", "Pulipaka"), (75.99, 365.27, 14.37, "R", "L", "et al."),
    (90.35, 365.27, 1.81, "R", "K", ","), (92.16, 365.27, 17.32, "R", "L", " 2026"), (109.48, 365.27, 2.3, "R", "K", ")"),
    (200.18, 355.81, 234.09, "R", "K", "Plants dormant poisoned memories that activate under specific future triggers."),
    (75.98, 373.6, 22.53, "B", "K", "FARMA"), (98.51, 373.6, 4.05, "R", "K", " ("),
    (102.56, 373.6, 62.51, "R", "L", "Karamchandani et al."), (165.07, 373.6, 1.81, "R", "K", ","),
    (166.88, 373.6, 17.32, "R", "L", " 2026"), (184.2, 373.6, 2.3, "R", "K", ")"),
    (200.18, 373.6, 267.09, "R", "K", "Manipulates reasoning memory to alter internal decision traces and future agent behavior."),
    (75.99, 381.93, 37.49, "B", "K", "GhostWriter"), (113.47, 381.93, 4.07, "R", "K", " ("),
    (117.54, 381.93, 35.2, "R", "L", "Torres et al."), (152.74, 381.93, 1.81, "R", "K", ","),
    (154.55, 381.93, 17.32, "R", "L", " 2026"), (171.87, 381.93, 2.3, "R", "K", ")"),
    (200.18, 381.93, 271.98, "R", "K", "Persistent long-term memory attacks targeting personal assistants and planning workflows."),
    (75.98, 390.26, 29.4, "B", "K", "MPBench"), (105.38, 390.26, 4.06, "R", "K", " ("),
    (109.44, 390.26, 24.14, "R", "L", "Xu et al."), (133.59, 390.26, 1.81, "R", "K", ","),
    (135.4, 390.26, 17.24, "R", "L", " 2025"), (152.64, 390.26, 2.3, "R", "K", ")"),
    (200.18, 390.26, 259.7, "R", "K", "Benchmark and taxonomy for evaluating memory poisoning across agent architectures."),
    (75.98, 398.59, 88.08, "B", "K", "Poison Once, Exploit Forever"), (164.06, 398.59, 4.07, "R", "K", " ("),
    (168.13, 398.59, 11.45, "R", "L", "Zou"), (75.99, 408.05, 14.37, "R", "L", "et al."),
    (90.35, 408.05, 1.81, "R", "K", ","), (92.16, 408.05, 17.32, "R", "L", " 2026"), (109.48, 408.05, 2.3, "R", "K", ")"),
    (200.18, 398.59, 265.34, "R", "K", "Permanently corrupts trajectory memory through a single environment-based interaction."),
    (75.98, 416.38, 81.92, "B", "K", "Implicit Memory as Hidden"), (75.98, 425.85, 25.53, "B", "K", "Channel"),
    (101.51, 425.85, 3.52, "R", "K", " "), (105.04, 425.85, 2.3, "R", "K", "("),
    (107.33, 425.85, 34.41, "R", "L", "Salem et al."), (141.75, 425.85, 1.81, "R", "K", ","),
    (143.56, 425.85, 17.32, "R", "L", " 2026"), (160.88, 425.85, 2.3, "R", "K", ")"),
    (200.18, 416.38, 234.15, "R", "K", "Explores implicit memory as a covert channel for storing malicious information."),
]
for x, y, w, wt, col, s in ROWS:
    if s.strip() == "":
        continue
    lead = len(s) - len(s.lstrip())
    table.append(
        f'<text x="{x - CX:.2f}" y="{y - CY:.2f}" textLength="{w:.2f}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{SANS}" font-size="6.29" font-weight="{"bold" if wt == "B" else "normal"}" '
        f'fill="{"#000080" if col == "L" else "#000000"}" xml:space="preserve">{escape(s)}</text>'
    )

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">\n'
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n'
    f'<g transform="translate({OX} {OY}) scale({SC})">\n' + "\n".join(art) + "\n</g>\n"
    + "\n".join(table) + "\n</svg>\n"
)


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
    css = (
        f"@page {{ size: {W}pt {H}pt; margin:0 }}"
        "html,body { margin:0; overflow:hidden }"
        f"svg {{ display:block; width:{W}pt; height:{H}pt }}"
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
    print("Saved figure.svg and figure.pdf")


publish(svg)
