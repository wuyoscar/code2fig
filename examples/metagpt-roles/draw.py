# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Hong et al., MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework, Figure 3
https://arxiv.org/abs/2308.00352

Run uv run draw.py. Requires a Chromium browser. Coordinates are in the pixel grid of the
original 5466 x 5326 figure bitmap; the page is the figure's printed size (5.5 in wide).
Role avatars and icons are simple vector redraws; diagram, chart and screenshot images
are left as labelled frames.
"""

from html import escape
from pathlib import Path

W, H = 5466, 5326
PRINT_W_IN = 5.5
P, D = [], []

BLUE = "#155dff"
FONT = "'Times New Roman',Times,'Liberation Serif',serif"
CODE = "Nunito,'Avenir Next','Helvetica Neue',Arial,sans-serif"
SANS = "'Avenir Next','Helvetica Neue',Arial,sans-serif"
INK = "#1c2127"


def add(s):
    P.append(s)


def rect(x, y, w, h, fill="none", stroke=None, sw=0, r=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} {extra}/>')


def ln(x0, x1, base, size, color, *segs, family=FONT):
    """One text line whose ink spans x0..x1. Each segment is (text, flags): b bold, i italic."""
    base -= 3
    spans = []
    for t, fl in segs:
        w = "bold" if "b" in fl else "normal"
        s = "italic" if "i" in fl else "normal"
        spans.append(f'<tspan font-weight="{w}" font-style="{s}">{escape(t)}</tspan>')
    add(
        f'<text x="{x0}" y="{base}" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{family}" font-size="{size}" fill="{color}" xml:space="preserve">{"".join(spans)}</text>'
    )


def path(d, fill="none", stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    add(f'<path d="{d}" fill="{fill}"{st} {extra}/>')


# ---------------------------------------------------------------- avatars
SKIN = "#f1d0c0"


def person(cx, cy, s, style):
    """Simple vector bust, drawn in a 108-unit radius frame and scaled by s."""
    g = [f'<g transform="translate({cx} {cy}) scale({s})">']
    hair, cloth, skin = style["hair"], style["cloth"], style.get("skin", SKIN)
    kind = style["kind"]
    if kind in ("long", "buns", "blond"):
        g.append(f'<path d="M-30,-18 C-34,-62 -22,-72 0,-72 C22,-72 34,-62 30,-18 L34,34 L-34,34 Z" fill="{hair}"/>')
    if kind == "buns":
        g.append(f'<circle cx="-36" cy="-12" r="11" fill="{hair}"/><circle cx="36" cy="-12" r="11" fill="{hair}"/>')
    g.append(f'<path d="M-56,60 C-54,34 -34,26 -14,22 L14,22 C34,26 54,34 56,60 Z" fill="{cloth}"/>')
    if style.get("shirt"):
        g.append(f'<path d="M-14,22 L0,60 L14,22 Z" fill="{style["shirt"]}"/>')
    g.append(f'<rect x="-10" y="6" width="20" height="22" fill="{skin}"/>')
    g.append(f'<ellipse cx="0" cy="-18" rx="29" ry="34" fill="{skin}"/>')
    if kind == "long":
        g.append(f'<path d="M-30,-14 C-32,-58 -14,-62 0,-62 C14,-62 32,-58 30,-14 C26,-34 14,-44 0,-44 C-14,-44 -26,-34 -30,-14 Z" fill="{hair}"/>')
    elif kind == "spiky":
        g.append(f'<path d="M-32,-22 L-30,-58 L-18,-52 L-12,-70 L0,-56 L12,-70 L18,-52 L30,-58 L32,-22 C26,-40 12,-46 0,-46 C-12,-46 -26,-40 -32,-22 Z" fill="{hair}"/>')
    elif kind == "buns":
        g.append(f'<path d="M-30,-16 C-34,-60 -10,-64 0,-64 C10,-64 34,-60 30,-16 C24,-38 10,-46 0,-46 C-10,-46 -24,-38 -30,-16 Z" fill="{hair}"/>')
    elif kind == "beret":
        g.append(f'<ellipse cx="0" cy="-48" rx="34" ry="18" fill="{hair}"/><path d="M-30,-30 L30,-30 L30,-40 L-30,-40 Z" fill="{hair}"/>')
        g.append(f'<ellipse cx="0" cy="-20" rx="25" ry="4" fill="none"/>')
    elif kind == "blond":
        g.append(f'<path d="M-30,-14 C-34,-58 -10,-64 0,-64 C10,-64 34,-58 30,-14 C24,-30 10,-40 0,-40 C-10,-40 -24,-30 -30,-14 Z" fill="{hair}"/>')
    elif kind == "boy":
        g.append(f'<path d="M-32,-14 C-40,-60 -8,-72 8,-70 C30,-68 40,-52 32,-14 C28,-30 16,-44 0,-42 C-16,-44 -26,-30 -32,-14 Z" fill="{hair}"/>')
    for sx in (-1, 1):
        g.append(f'<ellipse cx="{11 * sx}" cy="-16" rx="5" ry="6.5" fill="#2a1f1b"/>')
        g.append(f'<ellipse cx="{11 * sx}" cy="-15" rx="1.6" ry="1.8" fill="#fff"/>')
    if style.get("glasses"):
        for sx in (-1, 1):
            g.append(f'<circle cx="{12 * sx}" cy="-15" r="10" fill="none" stroke="#5a3a2a" stroke-width="2"/>')
    g.append('<path d="M-8,0 Q0,7 8,0" fill="none" stroke="#9b4b4b" stroke-width="2" stroke-linecap="round"/>')
    g.append("</g>")
    add("".join(g))


STYLES = {
    "pm": dict(kind="long", hair="#1d1a1a", cloth="#e8685a"),
    "arch": dict(kind="spiky", hair="#26221f", cloth="#2a2625", shirt="#f2efe8"),
    "proj": dict(kind="buns", hair="#241c1a", cloth="#f4a3a0", shirt="#fff0ea"),
    "eng": dict(kind="beret", hair="#262626", cloth="#d4352f", skin="#7b4a32", glasses=True, shirt="#1c1c1c"),
    "qa": dict(kind="blond", hair="#e9b88b", cloth="#2a2625", shirt="#f2efe8", glasses=True),
    "boss": dict(kind="boy", hair="#e5b97c", cloth="#2a2523", shirt="#f4f0e8", skin="#f3d2c2"),
}




GREY_LINE = "#8a94a6"


def python_icon(x, y, s=56):
    k = s / 96
    snake = "M26,0 H54 Q72,0 72,18 V34 Q72,46 60,46 H28 Q22,46 22,54 V72 H16 Q0,72 0,56 V26 Q0,0 26,0 Z"
    add(f'<g transform="translate({x} {y}) scale({k})"><path d="{snake}" fill="#3c78aa"/><circle cx="28" cy="14" r="5" fill="#fff"/>'
        f'<g transform="rotate(180 48 48)"><path d="{snake}" fill="#fdd835"/><circle cx="28" cy="14" r="5" fill="#fff"/></g></g>')


def frame(x0, y0, x1, y1, label, size=64):
    rect(x0, y0, x1 - x0, y1 - y0, "#f1f1f1", "#d4d4d4", 3, 6)
    add(f'<text x="{(x0 + x1) / 2}" y="{(y0 + y1) / 2 + size * 0.3}" text-anchor="middle" font-family="{SANS}" '
        f'font-size="{size}" fill="#9a9a9a">{label}</text>')


def tag(x0, y0, x1, y1, label):
    rect(x0 + 1.5, y0 + 1.5, x1 - x0 - 3, y1 - y0 - 3, "none", BLUE, 3, 5)
    add(f'<text x="{(x0 + x1) / 2}" y="{y1 - 12}" text-anchor="middle" font-family="{FONT}" font-size="52" fill="{BLUE}">{label}</text>')


def panel(x0, y0, x1, y1):
    rect(x0 + 2.5, y0 + 2.5, x1 - x0 - 5, y1 - y0 - 5, "#d6e4ff", "#3491f9", 5, 34)


def curl(d, tipx, tipy, dx1, dy1, dx2, dy2):
    path(d, stroke=GREY_LINE, sw=8)
    path(f"M{tipx + dx1},{tipy + dy1} L{tipx},{tipy} L{tipx + dx2},{tipy + dy2}", stroke=GREY_LINE, sw=8)


def anything(x, top):
    ln(2546, 2750, top + 38, 58, "#080808", ("Anything", "b"))
    ln(2546, 2753, top + 94, 58, "#080808", ("Unclear ?", "b"))


def build():
    # outer frame (single closed outline, filled #fafafa)
    path("M2711,51 H5353 Q5403,51 5403,101 V5235 Q5403,5285 5353,5285 H2711 Q2661,5285 2661,5235 V4747 "
         "Q2661,4697 2611,4697 H100 Q50.5,4697 50.5,4647 V422 Q50.5,372 100.5,372 H2611 Q2661,372 2661,322 V101 Q2661,51 2711,51 Z",
         "#fafafa", "#878787", 6)
    # top-left: human + requirement bubble
    path("M592,49 H1583 Q1623,49 1623,89 V236 Q1623,276 1583,276 H915 L825,322 V276 H592 Q552,276 552,236 V89 Q552,49 592,49 Z", "#d6e4ff")
    ln(596, 1446, 142, 80, "#000", ("Make the 2048 sliding tile", "b"))
    ln(597, 1285, 232, 80, "#000", ("number puzzle game", "b"))
    rect(1677, 58, 576, 209, BLUE, r=45)
    ln(1738, 2192, 189, 77, "#fff", ("Human Input", "b"))
    person(415, 206, 2.1, STYLES["boss"])
    # arrows between regions
    add('<path d="M2558,170 L2708,164 L2708,122 L2778,184 L2708,242 L2708,200 L2558,198 Z" fill="#707070"/>')
    rect(2497, 172, 11, 20, "#efefef")
    rect(2522, 170, 24, 25, "#dcdcdc")
    add('<path d="M2555,5030 L2555,4985 L2500,5030 L2555,5083 L2555,5042 L2680,5040 L2680,5022 Z" fill="#707070"/>')
    rect(2688, 5024, 18, 20, "#dcdcdc")
    rect(2715, 5026, 12, 16, "#efefef")

    # MetaGPT logo
    for cx, cy in ((3864, 155), (3912, 155), (3888, 131), (3888, 179)):
        add(f'<circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="#000" stroke-width="15"/>')
    add(f'<text x="3957" y="179" textLength="301" lengthAdjust="spacingAndGlyphs" font-family="{SANS}" font-weight="bold" font-size="72" fill="#000">MetaGPT</text>')

    # ---------------- Architect panel
    panel(93, 415, 2535, 2313)
    add('<circle cx="246" cy="544" r="87" fill="#83a8ff"/>')
    person(246, 548, 0.805, STYLES["arch"])
    ln(364, 625, 530, 66, INK, ("Architect", "b"))
    tag(364, 555, 519, 614, "CTO")
    ln(1922, 2480, 537, 66, BLUE, ("Action:WriteDesign", "b"))
    ln(162, 2388, 721, 77, INK, ("Think:", "bi"), (" For this project, we will use Pygame, an open-source library", "b"))
    ln(156, 1698, 811, 77, INK, ("designed for making video games with Python.", "b"))
    # folder icon + title
    path("M161,872 H176 L182,879 H205 V900 H161 Z", stroke="#000", sw=5)
    ln(238, 788, 907, 72, "#000", ("Program call flow", "b"))
    rect(153, 934, 945, 965, "#fff", r=26)
    rect(1119, 934, 1374, 965, "#fff", r=26)
    frame(219, 979, 1027, 1854, "diagram")
    frame(1166, 979, 2433, 1854, "diagram")
    ln(152, 465, 1995, 72, INK, ("## File list", "b"))
    rect(153, 2023, 2328, 239, "#fff", r=26)
    ln(207, 1451, 2113, 68, "#000", ('["main.py", "game.py","gui.py", "database.py",', ""))
    ln(206, 1505, 2209, 68, "#000", ('"test_game.py", "test_gui.py","test_database.py"]', ""))

    # ---------------- Engineer panel
    panel(93, 2359, 2535, 4650)
    add('<circle cx="228" cy="2485" r="87" fill="#83a8ff"/>')
    person(228, 2489, 0.805, STYLES["eng"])
    ln(347, 601, 2470, 66, INK, ("Engineer", "b"))
    tag(346, 2494, 471, 2554, "RD")
    ln(1949, 2465, 2470, 66, BLUE, ("Action:WriteCode", "b"))
    ln(153, 2379, 2671, 77, INK, ("Think:", "bi"), (" For this project, we will use Pygame, an open-source library", "b"))
    ln(147, 1689, 2761, 77, INK, ("designed for making video games with Python.", "b"))
    rect(132, 2806, 2349, 1502, "#323232", r=14)
    CT = "#fafafa"
    code = [
        (199, 793, 2912, [("## Code: ", ""), ("game.py", "i")]),
        (199, 596, 3008, [("## ", ""), ("game.py", "i")]),
        (198, 685, 3096, [("import", "i"), (" random", "")]),
        (198, 574, 3282, [("class", "i"), (" Game:", "")]),
        (281, 1083, 3378, [("def __init__(", ""), ("self", "i"), (", size=4):", "")]),
        (361, 813, 3472, [("self", "i"), (".size = size", "")]),
        (361, 784, 3566, [("self", "i"), (".score = 0", "")]),
        (361, 964, 3659, [("self", "i"), (".high_score = 0", "")]),
        (361, 1663, 3752, [("self", "i"), (".board = [[0]*size ", ""), ("for", "i"), (" _ ", ""), ("in", "i"), (" range(size)]", "")]),
        (361, 1104, 3845, [("self", "i"), (".game_over = ", ""), ("False", "i")]),
        (361, 690, 3938, [("self", "i"), (".start()", "")]),
        (281, 729, 4031, [("def", "i"), (" start(", ""), ("self", "i"), ("):", "")]),
        (363, 2237, 4124, [('"""Starts the game by adding two numbers to the board."""', "")]),
        (361, 980, 4217, [("self", "i"), (".add_new_tile()", "")]),
    ]
    for x0, x1, b, segs in code:
        ln(x0, x1, b, 72, CT, *segs, family=CODE)
    for (x, y, name, tx0, tx1, tb) in [
        (138, 4333, "main.py", 283, 494, 4416),
        (930, 4333, "game.py", 1076, 1297, 4416),
        (1722, 4333, "gui.py", 1868, 2031, 4416),
        (132, 4477, "database.py", 279, 584, 4560),
        (924, 4477, "test_game.py", 1069, 1416, 4560),
        (1716, 4477, "test_gui.py", 1861, 2150, 4560),
    ]:
        rect(x, y, 762, 122, "#fff", r=14)
        python_icon(x + 54, y + 34, 56)
        ln(tx0, tx1, tb, 70, "#1c2029", (name, ""))

    # ---------------- Product Manager panel
    panel(2754, 250, 5334, 3255)
    add('<circle cx="2910" cy="394" r="87" fill="#83a8ff"/>')
    person(2910, 398, 0.805, STYLES["pm"])
    ln(3044, 3540, 379, 66, INK, ("Product Manager", "b"))
    tag(3042, 403, 3171, 462, "PM")
    ln(4667, 5170, 366, 66, BLUE, ("Action:WritePRD", "b"))
    ln(2820, 5251, 601, 77, INK, ("Think:", "bi"), (" The boss requires the creation of 2048 sliding title number puzzzle", "b"))
    ln(2814, 3004, 691, 77, INK, ("game.", "b"))
    ln(2807, 3334, 787, 72, INK, ("## Product Goals", "b"))
    rect(2805, 829, 2481, 239, "#fff", r=26)
    ln(2840, 4267, 922, 68, "#000", ('"Create a web-based 2048 game that is easy to play"', ""))
    ln(2837, 4597, 1018, 68, "#000", ("Incorporate features that enhance user engagement and retention", ""))
    ln(2807, 3266, 1156, 72, INK, ("## User Stories", "b"))
    rect(2805, 1198, 2484, 221, "#fff", r=26)
    ln(2846, 5270, 1282, 68, "#000", ('"As a user, I want to easily understand how to play the game so that I can start playing immediately",', ""))
    ln(2845, 4781, 1375, 68, "#000", ('"As a user, I want the game to be engaging so that I can play it for a long time"...', ""))
    ln(2807, 3546, 1513, 72, INK, ("## Competitive Analysis", "b"))
    path("M4070,1478 h18 v18 h-18 z M4098,1496 h18 v18 h-18 z M4088,1487 h10 M4079,1496 v18", stroke="#000", sw=6)
    ln(4137, 5036, 1513, 72, "#000", ("Competitive Quadrant Chart", "b"))
    rect(2805, 1546, 1221, 1028, "#fff", r=26)
    rect(4053, 1546, 1233, 1028, "#fff", r=26)
    frame(4165, 1591, 5160, 2529, "chart")
    for x1, b, s in [(3707, 1753, "2048 by Gabriele Cirulli: The"), (3763, 1864, "original 2048 game, simple and"), (3030, 1975, "easy..."),
                     (3653, 2086, "2048 by Ketchapp: Offers a"), (3560, 2197, "variety of game modes..."),
                     (3796, 2308, "2048 by Androbaby: Has a clean"), (3846, 2419, "interface and high score tracking...")]:
        ln(2855, x1, b, 73, "#000", (s, ""))
    ln(2810, 3577, 2665, 72, INK, ("## Requirement Analysis", "b"))
    rect(2805, 2698, 2481, 146, "#fff", r=26)
    ln(2846, 5102, 2794, 68, "#000", ("The product should be a 2048 sliding tile number puzzle game which is user-friendly.", ""))
    ln(2819, 3462, 2947, 72, INK, ("## Requirement Pool", "b"))
    rect(2808, 2980, 2478, 221, "#fff", r=26)
    ln(2864, 4267, 3073, 68, "#000", ('"Develop a simple and intuitive user interface", "P0",', ""))
    ln(2864, 4194, 3154, 68, "#000", ('"Implement engaging gameplay mechanics", "P0".', ""))

    # ---------------- Project Manager panel
    panel(2754, 3301, 5334, 4560)
    add('<circle cx="2889" cy="3424" r="87" fill="#83a8ff"/>')
    person(2889, 3428, 0.805, STYLES["proj"])
    ln(3009, 3482, 3409, 66, INK, ("Project Manager", "b"))
    tag(3007, 3433, 3135, 3493, "PM")
    ln(4646, 5173, 3412, 66, BLUE, ("Action:WriteTasks", "b"))
    ln(2805, 5046, 3610, 77, INK, ("Think:", "bi"), (" List out the task list that meets the requirements and design.", "b"))
    ln(2804, 3489, 3697, 72, INK, ("##  Shared Knowledge", "b"))
    rect(2802, 3727, 2475, 122, "#fff", r=26)
    ln(2838, 4642, 3805, 68, "#000", ("'game.py' contains the 'Game' class, which includes the game logic...", ""))
    ln(2804, 3191, 3951, 72, INK, ("##  Task List", "b"))
    rect(2802, 3997, 2472, 134, "#fff", r=26)
    ln(2847, 4112, 4081, 68, "#000", ('["main.py", "game.py", "gui.py", "database.py"]', ""))
    ln(2804, 3353, 4234, 72, INK, ("##  Logic Analysis", "b"))
    rect(2802, 4279, 2472, 233, "#fff", r=26)
    ln(2843, 4588, 4369, 68, "#000", ('"main.py", "Contains the main game loop and handles user input."', ""))
    ln(2843, 5156, 4459, 68, "#000", ('"game.py", "Implements the game logic, including the score, and game over condition."', ""))

    # ---------------- QA panel
    panel(2754, 4609, 5334, 5217)
    add('<circle cx="2889" cy="4741" r="87" fill="#83a8ff"/>')
    person(2889, 4745, 0.805, STYLES["qa"])
    ln(3010, 3374, 4726, 66, INK, ("QA Engineer", "b"))
    tag(3007, 4750, 3135, 4810, "QA")
    ln(4547, 5269, 4716, 66, BLUE, ("Action:WriteCodeReview", "b"))
    ln(2811, 5009, 4915, 77, INK, ("Think:", "bi"), ("For this project, we will use ", "b"), ("Pygame", "bi"), (", an open-source library", "b"))
    ln(2805, 4347, 5005, 77, INK, ("designed for making video games with Python.", "b"))
    rect(2802, 5053, 2472, 119, "#fff", r=26)
    ln(2852, 3483, 5135, 68, "#1c2029", ("##  Code quality review", ""))
    python_icon(4182, 5090, 56)
    ln(4255, 4545, 5135, 68, "#1c2029", ("test_gui.py", ""))

    # ---------------- annotations between panels
    anything(2546, 1554)
    anything(2546, 2145)
    anything(2546, 3555)
    anything(2546, 4407)
    curl("M2755,1662 C2720,1690 2700,1700 2672,1722 C2640,1745 2630,1700 2660,1715 C2690,1735 2650,1780 2542,1787",
         2542, 1787, 2, -28, 28, -12)
    path("M2540,2258 H2595 Q2625,2258 2625,2288 V3375 Q2625,3405 2655,3405 H2745", stroke=GREY_LINE, sw=8)
    path("M2725,3385 L2747,3405 L2725,3425", stroke=GREY_LINE, sw=8)
    curl("M2750,3708 C2700,3730 2660,3745 2640,3755 C2600,3770 2610,3715 2640,3730 C2670,3750 2620,3800 2550,3805",
         2550, 3805, 26, -12, 22, 14)
    curl("M2548,4515 C2570,4560 2600,4585 2640,4590 C2690,4590 2670,4545 2650,4560 C2630,4585 2700,4665 2745,4670",
         2745, 4670, -26, -16, -24, 18)

    # ---------------- bottom: human interaction
    ln(240, 1559, 4828, 78, "#1c2029", ("Human direct interaction for gameplay.", "b"))
    person(458, 5034, 2.2, STYLES["boss"])
    # mouse + keyboard
    add('<ellipse cx="712" cy="5140" rx="46" ry="22" fill="#ececec" stroke="#cfcfcf" stroke-width="3" transform="rotate(12 712 5140)"/>')
    add('<path d="M750,5100 L880,5040 L1030,5075 L900,5130 Z" fill="#e4e4e4" stroke="#c4c4c4" stroke-width="3"/>')
    for r in range(3):
        add(f'<path d="M{775 + r * 8},{5100 + r * 10 - 6} L{880 + r * 12},{5052 + r * 12} " stroke="#b9b9b9" stroke-width="8" stroke-dasharray="14 6" transform="translate(0 0)"/>')
    # cycle arrows
    add('<path d="M1450,4985 A62,62 0 0 0 1580,5072" fill="none" stroke="#8cc152" stroke-width="24"/>')
    add('<path d="M1414,4990 L1436,4924 L1472,4986 Z" fill="#8cc152" stroke="#8cc152" stroke-width="6" stroke-linejoin="round"/>')
    add('<path d="M1566,4958 A66,66 0 0 1 1698,5040" fill="none" stroke="#e9d56f" stroke-width="24"/>')
    add('<path d="M1676,5036 L1724,5034 L1704,5100 Z" fill="#e9d56f" stroke="#e9d56f" stroke-width="6" stroke-linejoin="round"/>')
    frame(1996, 4744, 2417, 5190, "screenshot", 54)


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
