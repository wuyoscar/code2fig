# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""PACE diagram reconstructed from a supplied screenshot. Run uv run draw.py.
Texture patches are illustrative. Use a Chromium browser for vector PDF output.
"""

import math
import random
from pathlib import Path

W, H = 1400, 639.42


SERIF = "'Times New Roman','STIXGeneral',serif"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"

# palette
BLUE_FILL, BLUE_LINE, BLUE_TEXT = "#cfd8f1", "#7189cc", "#3b5cb4"
PINK_FILL, PINK_LINE, PINK_TEXT = "#f8d3da", "#d9798b", "#b9324e"
DARK_RED = "#9a1d2e"
INK = "#1d1d1f"
DASH = "#5a5a5a"
RED_ARROW = "#d63447"

out = []


def add(s):
    out.append(s)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(
    x,
    y,
    s,
    size=20,
    weight="normal",
    fill=INK,
    anchor="middle",
    family=SERIF,
    style="normal",
    shadow=False,
    extra="",
):
    """Plain or rich text. `s` may contain raw <tspan> markup when it starts with '!'."""
    body = s[1:] if s.startswith("!") else esc(s)
    # Fallback math glyphs can turn into outlines when Chromium uses system OTF.
    for symbol in "∈ℝ⊤∝":
        face = "Menlo" if symbol == "ℝ" else "Apple Symbols"
        body = body.replace(
            symbol, f'<tspan font-family="{face}, DejaVu Sans, Arial, sans-serif">{symbol}</tspan>'
        )
    common = (
        f'font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'font-style="{style}" text-anchor="{anchor}" {extra}'
    )
    if shadow:  # vector "text shadow": an offset grey copy behind the text
        add(f'<text x="{x + 1.6}" y="{y + 1.6}" fill="#b9b9b9" {common}>{body}</text>')
    add(f'<text x="{x}" y="{y}" fill="{fill}" {common}>{body}</text>')
    if (
        weight == "bold"
    ):  # PPT-style heavy bold: double-strike shifted 0.5 unit (stays a real font, no Type 3)
        add(f'<text x="{x + 0.5}" y="{y}" fill="{fill}" {common}>{body}</text>')


def lines(x, y, rows, size=20, lh=None, **kw):
    lh = lh or size * 1.18
    for i, r in enumerate(rows):
        text(x, y + i * lh, r, size=size, **kw)


def rect(x, y, w, h, fill="none", stroke="none", sw=1.5, rx=0, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"{d} {extra}/>'
    )


def shadow_plate(x, y, w, h, rx=0):
    """Soft shadow on a separate plate so the filter never rasterises text."""
    add(
        f'<rect x="{x + 3}" y="{y + 3.5}" width="{w}" height="{h}" rx="{rx}" fill="#000" '
        f'opacity="0.28" filter="url(#soft)"/>'
    )


def arrow(x1, y1, x2, y2, color=RED_ARROW, sw=5.5, head=None):
    """Line + solid head drawn as polygons (no SVG markers)."""
    head = head or sw * 3.2
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    add(
        f'<line x1="{x1}" y1="{y1}" x2="{bx + 0.5 * math.cos(ang)}" y2="{by + 0.5 * math.sin(ang)}" '
        f'stroke="{color}" stroke-width="{sw}" stroke-linecap="butt"/>'
    )
    hw = head * 0.48
    px, py = -math.sin(ang), math.cos(ang)
    pts = [(x2, y2), (bx + hw * px, by + hw * py), (bx - hw * px, by - hw * py)]
    add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{color}"/>')


def block_arrow(x, y, w, h, fill="url(#gBlockArrow)"):
    """Chunky right-pointing arrow (body + head), like the blue arrows in the original."""
    bh = h * 0.46
    hx = x + w * 0.52
    pts = [
        (x, y - bh / 2),
        (hx, y - bh / 2),
        (hx, y - h / 2),
        (x + w, y),
        (hx, y + h / 2),
        (hx, y + bh / 2),
        (x, y + bh / 2),
    ]
    add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}"/>')


def trapezoid(x, y, w, h_left, h_right, fill, stroke="none", sw=0, label=None, size=23):
    cy = y + h_left / 2
    pts = [(x, y), (x + w, cy - h_right / 2), (x + w, cy + h_right / 2), (x, y + h_left)]
    pp = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    add(
        f'<polygon points="{pp}" transform="translate(4,5)" fill="#000" opacity="0.25" filter="url(#soft)"/>'
    )
    add(f'<polygon points="{pp}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    if label:
        lines(
            x + w / 2,
            cy - (len(label) - 1) * size * 0.58 + size * 0.34,
            label,
            size=size,
            weight="bold",
            lh=size * 1.16,
        )


def header_bar(x, y, w, h, label, size=23, weight="bold"):
    shadow_plate(x, y, w, h)
    rect(x, y, w, h, fill="url(#gHeader)", stroke="#b5b5b5", sw=1.2)
    text(x + w / 2, y + h / 2 + size * 0.35, label, size=size, weight=weight)


def stack_icon(cx, cy, s=1.0):
    """Three stacked isometric layers (the 'Knowledge' icon)."""
    cols = ["#f1a7b8", "#b7a6db", "#6f83c9"]
    for i, c in enumerate(cols):
        oy = cy + (1 - i) * 9 * s
        pts = [(cx, oy - 9 * s), (cx + 22 * s, oy), (cx, oy + 9 * s), (cx - 22 * s, oy)]
        add(
            '<polygon points="'
            + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            + f'" fill="{c}" stroke="#ffffff" stroke-width="{max(0.95, 1.4 * s)}"/>'
        )


def db_icon(cx, cy, s=1.0, color="#3c4a63"):
    w, h, e = 34 * s, 40 * s, 7 * s
    x, y = cx - w / 2, cy - h / 2
    add(
        f'<path d="M{x},{y} v{h} a{w / 2},{e} 0 0 0 {w},0 v{-h}" fill="#fff" stroke="{color}" stroke-width="{2 * s}"/>'
    )
    add(
        f'<ellipse cx="{cx}" cy="{y}" rx="{w / 2}" ry="{e}" fill="#fff" stroke="{color}" stroke-width="{2 * s}"/>'
    )
    for k in (1, 2):
        yy = y + k * h / 3
        add(
            f'<path d="M{x},{yy} a{w / 2},{e} 0 0 0 {w},0" fill="none" stroke="{color}" stroke-width="{2 * s}"/>'
        )


def star(cx, cy, r=13, fill="#f7c6cf", stroke=RED_ARROW):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    add(
        '<polygon points="'
        + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        + f'" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
    )


def flame(cx, cy, s=1.0):
    p = (
        f"M{cx},{cy - 22 * s} C{cx + 6 * s},{cy - 12 * s} {cx + 16 * s},{cy - 6 * s} {cx + 14 * s},{cy + 6 * s} "
        f"C{cx + 12 * s},{cy + 16 * s} {cx - 12 * s},{cy + 16 * s} {cx - 14 * s},{cy + 5 * s} "
        f"C{cx - 15 * s},{cy - 4 * s} {cx - 6 * s},{cy - 6 * s} {cx - 6 * s},{cy - 14 * s} "
        f"C{cx - 2 * s},{cy - 10 * s} {cx - 1 * s},{cy - 16 * s} {cx},{cy - 22 * s} Z"
    )
    add(f'<path d="{p}" fill="url(#gFlame)"/>')
    q = (
        f"M{cx},{cy - 4 * s} C{cx + 5 * s},{cy + 1 * s} {cx + 7 * s},{cy + 6 * s} {cx + 4 * s},{cy + 10 * s} "
        f"C{cx + 1 * s},{cy + 13 * s} {cx - 6 * s},{cy + 12 * s} {cx - 6 * s},{cy + 6 * s} C{cx - 6 * s},{cy + 2 * s} {cx - 1 * s},{cy} {cx},{cy - 4 * s} Z"
    )
    add(f'<path d="{q}" fill="#ffd34d"/>')


def gear(cx, cy, r, teeth=8, color="#2f3135"):
    pts = []
    for k in range(teeth * 4):
        a = 2 * math.pi * k / (teeth * 4)
        rr = r if (k % 4) in (0, 1) else r * 0.74
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{color}"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.32}" fill="#fff"/>')


def gears(cx, cy, s=1.0):
    gear(cx - 5 * s, cy + 3 * s, 11 * s)
    gear(cx + 10 * s, cy - 9 * s, 7.5 * s, teeth=7)


def histo_tile(x, y, w, h, seed=3, cid="histo"):
    """Procedural H&E-like texture (vector, no text) standing in for the tissue patch."""
    rnd = random.Random(seed)
    add(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>')
    add(f'<g clip-path="url(#{cid})">')
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f2b7cf"/>')
    for _ in range(int(w * h / 90)):
        cx, cy = x + rnd.random() * w, y + rnd.random() * h
        rx, ry = 3 + rnd.random() * 9, 2 + rnd.random() * 6
        col = rnd.choice(["#e98bb3", "#f6cde0", "#d87aa6", "#fbe3ee", "#e7a1c4"])
        add(
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rnd.randint(0, 180)} {cx:.1f} {cy:.1f})" fill="{col}" opacity="0.85"/>'
        )
    for _ in range(int(w * h / 260)):
        cx, cy = x + rnd.random() * w, y + rnd.random() * h
        add(
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{2 + rnd.random() * 3:.1f}" ry="{1.6 + rnd.random() * 2:.1f}" '
            f'fill="{rnd.choice(["#6d3b8f", "#7c4aa0", "#5b2f7d"])}"/>'
        )
    add("</g>")
    rect(x, y, w, h, stroke="#7a4b8c", sw=1.2)


def brain_doc_icon(x, y, s=1.0):
    """Outlined head-with-circuit + document, the 'edited model' output icon."""
    c = "#26282c"
    add(
        f'<path d="M{x + 20 * s},{y + 44 * s} C{x + 4 * s},{y + 40 * s} {x + 2 * s},{y + 18 * s} {x + 14 * s},{y + 10 * s} '
        f"C{x + 18 * s},{y} {x + 36 * s},{y - 2 * s} {x + 44 * s},{y + 8 * s} C{x + 56 * s},{y + 10 * s} {x + 58 * s},{y + 28 * s} "
        f'{x + 50 * s},{y + 36 * s} C{x + 48 * s},{y + 46 * s} {x + 34 * s},{y + 48 * s} {x + 28 * s},{y + 42 * s} Z" '
        f'fill="#fff" stroke="{c}" stroke-width="{2.4 * s}"/>'
    )
    for a, b, cc, d in [
        (18, 18, 30, 18),
        (30, 18, 30, 30),
        (30, 30, 42, 30),
        (24, 34, 36, 34),
        (36, 34, 36, 22),
    ]:
        add(
            f'<line x1="{x + a * s}" y1="{y + b * s}" x2="{x + cc * s}" y2="{y + d * s}" stroke="{c}" stroke-width="{2 * s}"/>'
        )
    for a, b in [(18, 18), (42, 30), (24, 34), (36, 22)]:
        add(
            f'<circle cx="{x + a * s}" cy="{y + b * s}" r="{2.6 * s}" fill="#fff" stroke="{c}" stroke-width="{1.8 * s}"/>'
        )
    dx = x + 56 * s
    add(
        f'<rect x="{dx}" y="{y + 8 * s}" width="{34 * s}" height="{36 * s}" rx="{4 * s}" fill="#fff" stroke="{c}" stroke-width="{2.4 * s}"/>'
    )
    for k in range(4):
        add(
            f'<line x1="{dx + 8 * s}" y1="{y + (16 + k * 7) * s}" x2="{dx + 27 * s}" y2="{y + (16 + k * 7) * s}" stroke="{c}" stroke-width="{2 * s}"/>'
        )


def token_row(x, y, cols, size=17, gap=4):
    for i, c in enumerate(cols):
        rect(x + i * (size + gap), y, size, size, fill=c, stroke="#4a4f6a", sw=1.2, rx=2)


# --------------------------------------------------------------------------- defs
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
add("""<defs>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6"/></filter>
<linearGradient id="gHeader" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f5f5f5"/><stop offset="1" stop-color="#d8d8d8"/></linearGradient>
<linearGradient id="gEnc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8ea3de"/><stop offset="0.55" stop-color="#d8b2c8"/><stop offset="1" stop-color="#f0818f"/></linearGradient>
<linearGradient id="gStream" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cf2f43"/></linearGradient>
<linearGradient id="gDown" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9eefb"/><stop offset="1" stop-color="#5b7fd0"/></linearGradient>
<linearGradient id="gBlockArrow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a9bbe8"/><stop offset="1" stop-color="#4f73c9"/></linearGradient>
<linearGradient id="gFlame" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#e2301f"/><stop offset="1" stop-color="#ff8a1f"/></linearGradient>
<linearGradient id="gDouble" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e05265"/><stop offset="1" stop-color="#6f8bd3"/></linearGradient>
</defs>""")
add(f'<rect width="{W}" height="{H}" fill="#fff"/>')

# --------------------------------------------------------------------------- title
text(
    W / 2,
    30,
    "PACE: Pathology-Aware Continual Editing for Few-Shot Out-of-Domain Adaptation",
    size=25,
    weight="bold",
    fill="#2f55b0",
    family=SANS,
)

add('<g transform="translate(0 4) scale(1 .924)">')
# =========================================================================== top panel
TOP_Y = 50
rect(4, TOP_Y, W - 8, 296, stroke=DASH, sw=1.4, dash="6 4")
header_bar(4, TOP_Y, W - 8, 36, "New Task Pathology Knowledge Acquisition")

# task stream axis
add('<rect x="62" y="106" width="7" height="222" fill="url(#gStream)"/>')
add('<polygon points="65.5,96 75,114 56,114" fill="#cf2f43"/>')
text(36, 216, "Tasks Stream", size=23, weight="bold", extra='transform="rotate(90 36 216)"')

# new task tile + historical tasks
histo_tile(84, 104, 116, 58, seed=7, cid="h1")
rect(84, 162, 116, 24, fill=PINK_FILL, stroke=PINK_LINE, sw=1.2)
text(142, 180, "New Task", size=18, weight="bold")
star(212, 172, r=12)
text(228, 179, "PAPF", size=18, weight="bold", fill=RED_ARROW, anchor="start")
rect(84, 198, 136, 128, stroke=DASH, sw=1.3, dash="5 3")
rect(94, 207, 116, 24, fill="#fbe2e7")
text(152, 225, "Organs", size=18)
rect(94, 238, 116, 24, fill="#b9c6ea")
text(152, 256, "Tissues", size=18)
text(152, 278, "...", size=18)
text(152, 312, "Historical tasks", size=18)

arrow(224, 214, 286, 214)
trapezoid(292, 112, 100, 196, 150, "url(#gEnc)", label=["Pretrained", "VLM", "Encoder"], size=23)

# connectors into the FFN box
arrow(394, 168, 420, 136, color=INK, sw=2.2, head=10)
arrow(394, 252, 420, 282, color=INK, sw=2.2, head=10)

rect(424, 106, 574, 230, stroke=DASH, sw=1.4, dash="6 4")
# FFN-in
shadow_plate(446, 140, 120, 156, rx=12)
rect(446, 140, 120, 156, fill=BLUE_FILL, stroke=BLUE_LINE, sw=2, rx=12)
lines(506, 180, ["FFN-in", "Layer"], size=23, weight="bold", fill=BLUE_TEXT, lh=28)
text(
    506,
    262,
    '!<tspan font-style="italic">W</tspan><tspan font-size="18" dy="-9">(l)</tspan>'
    '<tspan font-size="18" dx="-17" dy="18">in</tspan><tspan dy="-9"> ∈ ℝ</tspan>'
    '<tspan font-size="18" dy="-9" font-style="italic">h×d</tspan>',
    size=20,
)
block_arrow(578, 218, 34, 30)
stack_icon(656, 196)
text(
    656,
    256,
    '!<tspan font-style="italic">K</tspan><tspan font-size="18" dy="8" font-style="italic">t</tspan>'
    '<tspan font-size="18" dy="-20">(l)</tspan>',
    size=23,
)
block_arrow(700, 218, 34, 30)
# FFN-out
shadow_plate(748, 140, 120, 156, rx=12)
rect(748, 140, 120, 156, fill=PINK_FILL, stroke=PINK_LINE, sw=2, rx=12)
lines(808, 180, ["FFN-out", "Layer"], size=23, weight="bold", fill=PINK_TEXT, lh=28)
text(
    808,
    262,
    '!<tspan font-style="italic">W</tspan><tspan font-size="18" dy="-9">(l)</tspan>'
    '<tspan font-size="18" dx="-17" dy="18">out</tspan><tspan dy="-9"> ∈ ℝ</tspan>'
    '<tspan font-size="18" dy="-9" font-style="italic">d×h</tspan>',
    size=20,
)
flame(752, 138, s=1.15)
block_arrow(880, 218, 34, 30)
stack_icon(958, 196)
text(
    958,
    256,
    '!<tspan font-style="italic">V</tspan><tspan font-size="18" dy="8" font-style="italic">t</tspan>'
    '<tspan font-size="18" dy="-20">(l)</tspan>',
    size=23,
)

# unbalanced knowledge
arrow(988, 214, 1024, 214)
lines(
    1114,
    124,
    ["Unbalanced", "Knowledge"],
    size=23,
    weight="bold",
    fill=DARK_RED,
    lh=29,
    shadow=True,
)
rect(1030, 192, 182, 40, stroke=DASH, sw=1.2, dash="4 3")
stack_icon(1056, 211, s=0.72)
rect(1078, 198, 128, 28, fill="#f4a9b7", stroke=PINK_LINE, sw=1.2)
text(1142, 218, "New Task", size=18, weight="bold")
# two-way arrow
add(
    '<polygon points="1121,236 1133,248 1127,248 1127,256 1133,256 1121,268 1109,256 1115,256 1115,248 1109,248" '
    'fill="url(#gDouble)"/>'
)
rect(1030, 272, 182, 56, fill="#fff", stroke="#9aa8cf", sw=1.2, dash="4 3")
db_icon(1056, 300, s=0.85)
rect(1078, 278, 128, 44, fill=BLUE_FILL)
lines(1142, 296, ["History", "Knowledge"], size=18, lh=21)

# legend
rect(1222, 138, 172, 168, stroke=DASH, sw=1.2, dash="4 3", rx=8)
leg_y = [160, 190, 220, 250, 282]
star(1244, leg_y[0] - 6, r=10)
flame(1244, leg_y[1] - 4, s=0.7)
stack_icon(1244, leg_y[2] - 6, s=0.6)
db_icon(1244, leg_y[3] - 6, s=0.55)
gears(1244, leg_y[4] - 6, s=0.8)
for yy, lab in zip(leg_y, [":PAPF", ":Trained", ":Knowledge", ":Knowledge Set", ":Editing"]):
    text(1256, yy, lab, size=18, anchor="start")

# =========================================================================== transition
add("")
add(
    '<polygon points="470,344 600,344 600,358 650,358 535,398 420,358 470,358" fill="url(#gDown)"/>'
)
text(722, 382, "New Task Adaptation", size=23, weight="bold", anchor="middle", shadow=True)

# =========================================================================== bottom-left panel
add('<g transform="translate(0,20)">')
BY = 380
rect(4, BY, 388, 274, stroke=DASH, sw=1.4, dash="6 4")
header_bar(4, BY, 388, 36, "Patho-Aware Prototype Fusion", weight="normal")

# medical anchor (blue)
shadow_plate(16, 436, 158, 62)
rect(16, 436, 158, 62, fill="#bccbee")
text(95, 461, "Medical Anchor:", size=18, weight="bold")
text(95, 486, "“Gleason pattern 4”", size=18)
arrow(176, 467, 200, 467, color="#6f8bd3", sw=3, head=10)
add(
    '<polygon points="200,428 278,444 278,490 200,506" fill="#fff" stroke="#6f8bd3" stroke-width="2"/>'
)
lines(238, 462, ["Text", "Encoder"], size=18, weight="bold", lh=20)
arrow(280, 467, 302, 467, color="#6f8bd3", sw=3, head=10)
token_row(306, 459, ["#b9c6ea", "#93a9df", "#6f8bd3", "#b9c6ea"])

# fused prototype (middle)
arrow(345, 482, 345, 506, color="#8a7cc2", sw=3, head=9)
star(314, 520, r=10)
text(328, 526, "PAPF", size=18, weight="bold", fill=RED_ARROW, anchor="start")
token_row(306, 532, ["#c9bde9", "#a993da", "#c9bde9", "#a993da"])
arrow(345, 578, 345, 555, color="#d9798b", sw=3, head=9)

# morphology (pink)
shadow_plate(16, 538, 170, 78)
rect(16, 538, 170, 78, fill="#f8d0d8")
histo_tile(148, 512, 38, 34, seed=11, cid="h2")
add('<path d="M146,526 Q134,530 130,542" fill="none" stroke="#26282c" stroke-width="2.2"/>')
add('<polygon points="125,538 134,546 127,550" fill="#26282c"/>')
text(82, 562, "Morphology:", size=18, weight="bold")
lines(98, 586, ["“Cribriform ...", "fused and ...”"], size=18, lh=21)
arrow(188, 586, 200, 586, color="#d9798b", sw=3, head=8)
add(
    '<polygon points="200,546 278,562 278,608 200,624" fill="#fff" stroke="#d9798b" stroke-width="2"/>'
)
lines(238, 582, ["Text", "Encoder"], size=18, weight="bold", lh=20)
arrow(280, 587, 302, 587, color="#d9798b", sw=3, head=10)
token_row(306, 579, ["#f6c1cb", "#e98a9c", "#d55a73", "#f6c1cb"])

# =========================================================================== bottom-right panel
RX = 400
rect(RX, BY, W - RX - 4, 274, stroke=DASH, sw=1.4, dash="6 4")
header_bar(RX, BY, W - RX - 4, 36, "Knowledge-Balanced Continual Model Editing")

# knowledge calibration
text(532, 444, "Knowledge Calibration", size=23, weight="bold", shadow=True)
rect(408, 456, 250, 164, stroke=DASH, sw=1.3, dash="5 3", rx=10)
text(533, 480, "Measure Scale", size=20, weight="bold", shadow=True)
text(
    533,
    510,
    '!<tspan font-style="italic">s</tspan><tspan font-size="18" dy="5" font-style="italic">t</tspan>'
    '<tspan dy="-5"> = mean</tspan><tspan font-size="18" dy="5" font-style="italic">l</tspan>'
    '<tspan dy="-5"> ‖</tspan><tspan font-style="italic">K</tspan><tspan font-size="18" dy="-8">⊤</tspan>'
    '<tspan dy="8" font-style="italic">K</tspan><tspan dy="0">‖</tspan><tspan font-size="18" dy="5" font-style="italic">F</tspan>',
    size=20,
)
text(533, 548, "Inverse Weighting", size=20, weight="bold", shadow=True)
text(
    475,
    584,
    '!<tspan font-style="italic">α</tspan><tspan font-size="18" dy="5" font-style="italic">t</tspan>'
    '<tspan dy="-5"> ∝ 1 / (</tspan><tspan font-style="italic">s</tspan><tspan font-size="18" dy="5" font-style="italic">t</tspan>'
    '<tspan dy="-5"> + </tspan><tspan font-style="italic">ε</tspan><tspan>)</tspan>',
    size=20,
)
block_arrow(540, 578, 26, 22)
text(
    574,
    585,
    '!<tspan font-style="italic">α</tspan><tspan font-size="18" dy="5" font-style="italic">t</tspan>'
    '<tspan dy="-5"> [</tspan>',
    size=20,
    anchor="start",
)
stack_icon(624, 578, s=0.55)
text(642, 585, "]", size=20, anchor="start")

block_arrow(666, 530, 38, 40)

# new balanced knowledge set
lines(
    800,
    434,
    ["New Balanced", "Knowledge Set"],
    size=23,
    weight="bold",
    fill=BLUE_TEXT,
    lh=26,
    shadow=True,
)
shadow_plate(712, 476, 176, 136)
rect(712, 476, 176, 136, fill="#fff", stroke="#c3c3c3", sw=1.2)
rect(722, 484, 158, 34, fill="#dfe6f7", stroke="#9aa8cf", sw=1, dash="4 3")
stack_icon(746, 501, s=0.66)
text(816, 508, "New Task", size=20, weight="bold")
text(816, 538, "Add into", size=18, weight="bold", fill=BLUE_TEXT)
add('<path d="M744,520 Q730,534 738,544" fill="none" stroke="#26282c" stroke-width="2.6"/>')
add('<polygon points="731,542 746,542 740,556" fill="#26282c"/>')
rect(722, 552, 158, 52, fill=BLUE_FILL)
db_icon(746, 578, s=0.85)
lines(816, 572, ["History", "Knowledge"], size=20, lh=22)
# brace
add(
    '<path d="M896,478 Q910,478 910,492 L910,532 Q910,544 922,544 Q910,544 910,556 L910,598 Q910,610 896,610" '
    'fill="none" stroke="#26282c" stroke-width="2.2"/>'
)

# encoder with editing gears
trapezoid(930, 432, 118, 190, 136, "url(#gEnc)", label=["Pretrained", "VLM", "Encoder"], size=23)
gears(1040, 452, s=1.05)
gears(1040, 602, s=1.05)
arrow(1058, 452, 1112, 478, color=INK, sw=2.2, head=10)
arrow(1058, 592, 1114, 552, color=INK, sw=2.2, head=10)

# FFN-out layers + balanced edited model
shadow_plate(1118, 470, 132, 96, rx=12)
rect(1118, 470, 132, 96, fill=PINK_FILL, stroke=PINK_LINE, sw=2, rx=12)
lines(1184, 510, ["FFN-out", "Layers"], size=23, weight="bold", fill=PINK_TEXT, lh=28)
block_arrow(1256, 518, 30, 30)
lines(
    1328,
    438,
    ["Balanced", "Edited Model"],
    size=20,
    weight="bold",
    fill=BLUE_TEXT,
    lh=27,
    shadow=True,
    extra='text-decoration="underline"',
)
histo_tile(1290, 494, 40, 46, seed=5, cid="h3")
brain_doc_icon(1300, 492, s=0.95)

# objective (dashed box under a brace)
add(
    '<path d="M1118,580 Q1118,574 1124,574 L1178,574 Q1184,574 1184,568 Q1184,574 1190,574 L1244,574 Q1250,574 1250,580" '
    'fill="none" stroke="#26282c" stroke-width="1.6"/>'
)
rect(1100, 584, 294, 62, stroke=DASH, sw=1.2, dash="4 3", rx=6)
text(
    1112,
    606,
    '!<tspan font-style="italic">W</tspan><tspan font-size="18" dy="5" font-style="italic">t</tspan>'
    '<tspan font-size="18" dy="-12">*</tspan><tspan dy="7"> = argmin Σ</tspan><tspan font-size="18" dy="5" font-style="italic">j</tspan>'
    '<tspan dy="-5" font-style="italic"> α</tspan><tspan font-size="18" dy="5" font-style="italic">j</tspan><tspan dy="-5"> ‖</tspan>'
    '<tspan font-style="italic">K</tspan><tspan font-size="18" dy="5" font-style="italic">j</tspan><tspan dy="-5" font-style="italic">W</tspan>'
    '<tspan> − </tspan><tspan font-style="italic">V</tspan><tspan font-size="18" dy="5" font-style="italic">j</tspan><tspan dy="-5">‖²</tspan>',
    size=20,
    anchor="start",
)
text(
    1150,
    634,
    '!<tspan>+ </tspan><tspan font-style="italic">λ</tspan><tspan font-size="18" dy="5">0</tspan><tspan dy="-5"> ‖</tspan>'
    '<tspan font-style="italic">W</tspan><tspan> − </tspan><tspan font-style="italic">W</tspan><tspan font-size="18" dy="5">0</tspan>'
    '<tspan dy="-5">‖²</tspan>',
    size=20,
    anchor="start",
)

add("</g>")
add("</g></svg>")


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
    print("Saved figure.svg and figure.pdf")


publish("\n".join(out))
