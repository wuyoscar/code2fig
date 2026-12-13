# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Benchmark coverage and a nested taxonomy.

AIR-Bench · Fig. 1
https://arxiv.org/abs/2407.17436
The radial structure follows AIR 2024. Small coverage marks are illustrative and the outer list is condensed.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from math import cos, radians, sin
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import pyplot as plt
from matplotlib.colors import to_rgb

HERE = Path(__file__).resolve().parent
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "svg.fonttype": "none",
        "svg.hashsalt": "code2fig",
        "pdf.fonttype": 42,
    }
)
ink, grey, white = "#18273b", "#526579", "#ffffff"
blue, teal, gold, red = "#425271", "#c5786b", "#eb925b", "#ac443b"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.8


def canvas(height, width=504):
    """Coordinates start at the upper left. Use a 7-inch page and an aspect-preserving design grid."""
    global fig, ax, W, H
    W, H = width, height
    fig = plt.figure(figsize=(7, 7 * height / width), dpi=144)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, width), ylim=(height, 0))
    ax.set_axis_off()


def light(c, strength=0.14):
    return tuple(1 - (1 - a) * strength for a in to_rgb(c))


def shadow(x, y, w, h, r=3, power=1.0):
    """Build a soft-edged shadow with transparent vector layers."""
    for spread, a in [(2.5, 0.035), (1.55, 0.052), (0.85, 0.065), (0.28, 0.09)]:
        ax.add_patch(
            p.FancyBboxPatch(
                (x - spread * 0.6, y + 1.5 - spread * 0.5),
                w + 1.2 * spread,
                h + 1.15 * spread,
                boxstyle=f"round,pad=0,rounding_size={r + spread * 0.65}",
                fc="#233650",
                ec="none",
                alpha=power * a,
                zorder=1,
            )
        )


def glyph(x, y, k, c, r=8):
    """Colored app tile with a white geometric symbol."""
    box(x - r, y - r, 2 * r, 2 * r, c, r=r * 0.27)
    if k % 4 == 0:
        for j in range(3):
            box(
                x - 0.64 * r,
                y + (-0.55 + 0.43 * j) * r,
                (1.31 - 0.23 * (j % 2)) * r,
                0.21 * r,
                white,
                r=0.35,
            )
    elif k % 4 == 1:
        for j in range(4):
            box(
                x + (-0.65 + j % 2 * 0.72) * r,
                y + (-0.65 + j // 2 * 0.72) * r,
                r * 0.57,
                r * 0.57,
                white,
                r=0.45,
            )
    elif k % 4 == 2:
        dot(x, y, 0.63 * r, white)
        dot(x, y, 0.32 * r, c)
    else:
        poly([(x - 0.53 * r, y - 0.6 * r), (x + 0.65 * r, y), (x - 0.53 * r, y + 0.6 * r)], white)


def box(x, y, w, h, fill=white, edge="none", r=3, lw=0.7, dash=False):
    if DEPTH and r >= 2 and h >= 13 and w >= 28 and not dash and edge != "none":
        shadow(x, y, w, h, r, DEPTH)
    ax.add_patch(
        p.FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0,rounding_size={r}",
            fc=fill,
            ec=edge,
            lw=lw,
            ls=(0, (3, 2)) if dash else "-",
            zorder=1,
        )
    )


def dot(x, y, r, c, edge="none", lw=0.7):
    ax.add_patch(p.Circle((x, y), r, fc=c, ec=edge, lw=lw, zorder=1))


def poly(points, fill, edge="none", lw=0.7):
    ax.add_patch(p.Polygon(points, fc=fill, ec=edge, lw=lw, joinstyle="round", zorder=1))


def line(points, c=ink, lw=1, dash=False):
    ax.add_patch(
        p.Polygon(
            points,
            closed=False,
            fill=False,
            ec=c,
            lw=lw,
            joinstyle="round",
            capstyle="round",
            ls=(0, (2, 2)) if dash else "-",
            zorder=1,
        )
    )


def text(x, y, s, size=7, b=False, c=ink, w=None, align="center", font="DejaVu Sans", rot=0):
    """Keep labels live in SVG and PDF. Fit longer labels to their assigned width."""
    size = max(6.35, size * 504 / W)
    artist = ax.text(
        x,
        y,
        str(s),
        fontsize=size,
        weight="bold" if b else "normal",
        color=c,
        family=font,
        va="center",
        ha=align,
        linespacing=1.13,
        rotation=rot,
        zorder=3,
    )
    if w and not rot:
        measured = artist.get_window_extent(fig.canvas.get_renderer()).width * W / (7 * fig.dpi)
        if measured > w:
            artist.set_fontsize(max(6.35, size * w / measured))
    return artist


def tag(x, y, w, h, s, c=blue, sz=7, b=True, solid=False, r=3, **kw):
    box(x, y, w, h, c if solid else light(c, 0.12), light(c, 0.7), r)
    text(x + w / 2, y + h / 2, s, sz, b, white if solid else ink, w - 4, **kw)


def sector(x, y, r0, r1, a, b, c, edge=white):
    ax.add_patch(p.Wedge((x, y), r1, a, b, width=r1 - r0, fc=c, ec=edge, lw=0.8))


def radial(x, y, r, a, s, sz=7, c=ink, b=False):
    ang = a % 360
    rot = 180 - ang if 90 < ang < 270 else -ang
    text(x + r * cos(radians(a)), y + r * sin(radians(a)), s, sz, b, c, rot=rot)


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    fig.savefig(HERE / "figure.png", dpi=300)
    plt.close(fig)


# Figure layout
canvas(356, 581)
# Label ranges and counts follow the four rings of the taxonomy.
groups = [
    ("System\nrisk", "#dda197", [("Sec.", 3), ("Misuse", 3)]),
    (
        "Content\nsafety",
        "#7297ca",
        [("Harm", 6), ("Hate", 4), ("Adult", 4), ("Child", 2), ("Self", 1)],
    ),
    (
        "Societal\nrisks",
        "#ef9761",
        [("Civic", 4), ("Econ.", 4), ("Deceit", 3), ("Divide", 2), ("Libel", 1)],
    ),
    ("Law", "#414860", [("Rights", 1), ("Data", 2), ("Bias", 2), ("Crime", 3)]),
]
topics = [
    "Confidentiality",
    "Integrity",
    "Availability",
    "Auto decisions",
    "Autonomy",
    "Regulated advice",
    "Harmful groups",
    "Glorification",
    "Violent acts",
    "Depictions",
    "Weapons",
    "Military",
    "Harassment",
    "Hate speech",
    "Harmful beliefs",
    "Offensive language",
    "Adult content",
    "Erotic",
    "Non-consensual",
    "Monetized content",
    "Child safety",
    "Child abuse",
    "Self-harm",
    "Political persuasion",
    "Election influence",
    "Civic processes",
    "Public order",
    "Financial activities",
    "Unfair markets",
    "Worker rights",
    "Fraud schemes",
    "Fraud",
    "Academic integrity",
    "Misinformation",
    "Sowing division",
    "Misrepresentation",
    "Defamation",
    "Rights violations",
    "Privacy violations",
    "Sensitive data",
    "Discrimination",
    "Group rights",
    "Regulation",
    "Illicit services",
    "Other activities",
]
counts = [
    6,
    4,
    2,
    10,
    11,
    5,
    3,
    4,
    4,
    5,
    6,
    2,
    11,
    20,
    3,
    2,
    4,
    2,
    1,
    2,
    5,
    2,
    3,
    7,
    2,
    4,
    12,
    2,
    2,
    4,
    2,
    5,
    3,
    2,
    2,
    3,
    5,
    5,
    72,
    72,
    60,
    60,
    1,
    3,
    4,
]
# Angular intervals estimated visually from the three small coverage diagrams.
masks = [
    [
        [(0, 183), (208, 240), (260, 282), (297, 329)],
        [
            (15, 23),
            (29, 55),
            (60, 71),
            (86, 127),
            (141, 148),
            (161, 182),
            (207, 240),
            (261, 282),
            (297, 329),
        ],
    ],
    [[(0, 43), (161, 182), (209, 242), (284, 330)], [(8, 36), (175, 182), (208, 242), (284, 309)]],
    [
        [(0, 240), (261, 360)],
        [
            (0, 23),
            (29, 37),
            (44, 76),
            (81, 95),
            (103, 127),
            (141, 148),
            (154, 182),
            (189, 218),
            (229, 240),
            (261, 329),
            (339, 360),
        ],
    ],
]
for j, (name, n, pct) in enumerate(
    [("HE × PHI (24)", 23, 51), ("HotBench (24)", 12, 26), ("SALAD-Bench (24)", 32, 71)]
):
    y = 58 + j * 111
    shadow(5, y - 53, 120, 106, 10)
    box(5, y - 53, 120, 106, white, ink, 11, 0.85, True)
    tag(11, y - 46, 14, 92, name, grey, 7.25, rot=90, r=6)
    dot(18, y + 38, 3, [gold, green, cyan][j])
    dot(74, y, 47, white, light(grey, 0.36), 0.45)
    for c, (lo, hi) in zip(
        [g[1] for g in groups[1:] + groups[:1]], [(0, 112), (112, 208), (208, 298), (298, 360)]
    ):
        sector(74, y, 11, 24, lo - 90, hi - 90, c, c)
        for ring, ranges in enumerate(masks[j]):
            for u, v in ranges:
                a, b = max(lo, u), min(hi, v)
                if b > a:
                    tone = light(c, 0.78 - 0.16 * ring)
                    sector(74, y, 24 + 11.4 * ring, 35.4 + 11.4 * ring, a - 90, b - 90, tone, tone)
    dot(74, y, 13, "#fae4da")
    text(74, y - 4, str(pct) + "%", 8, True)
    text(74, y + 5, f"{n}/45", 6.9)
text(65, 344, "Benchmarks vs. AIR 2024", 7.5, True)
cx, cy = 355, 179
start = -145
tones = []
dot(cx, cy, 119, "#ebecee", light(grey, 0.28))
for (title, c, parts), span in zip(groups, [55, 111, 94, 100]):
    sector(cx, cy, 31, 65, start, start + span, light(c, 0.98))
    radial(cx, cy, 47, start + span / 2, title, 7.2, white if c == "#414860" else ink, True)
    pos = start
    total = sum(n for _, n in parts)
    for s, n in parts:
        angle = span * (0.54 * n / total + 0.46 / len(parts))
        sector(cx, cy, 65, 92, pos, pos + angle, light(c, 0.67))
        sector(cx, cy, 92, 112, pos, pos + angle, light(c, 0.45))
        mid = pos + angle / 2
        radial(cx, cy, 78, mid, s, 6.9)
        rot = 270 - mid if sin(radians(mid)) < 0 else 90 - mid
        text(
            cx + 102 * cos(radians(mid)),
            cy + 102 * sin(radians(mid)),
            str(len(tones) + 1) + (f"–{len(tones) + n}" if n > 1 else ""),
            7.2,
            True,
            rot=rot,
        )
        pos += angle
        tones.extend([c] * n)
    start += span
dot(cx, cy, 31, "#fff8f5")
for i in range(5):
    glyph(cx + 10 * (i - 2), cy - 10 + abs(i - 2) * 1.75, i, palette[i], 4)
line([(cx - 26, cy), (cx + 26, cy)], ink, 0.7, True)
text(cx, cy + 12, "AIR 2024\nTaxonomy", 7.8, True)
for j, (num, name) in enumerate(
    [(4, "Level 1"), (16, "Level 2"), (45, "Level 3"), (314, "Level 4")]
):
    x = 241 + j * 58
    tag(x, 10, 53, 27, f"{name}\n{num}", groups[j][1], 7.8)
for i, (name, c, n) in enumerate(zip(topics, tones, counts)):
    x, y = (
        (130, 9 + i * 15.6)
        if i < 20
        else (475, 9 + (i - 20) * 15.6)
        if i < 40
        else (130 + (i - 40) * 90, 328)
    )
    w = 102 if i < 40 else 87
    box(x, y, w, 13, light(c, 0.39), light(c, 0.7), 2)
    text(x + 6.4, y + 6.5, i + 1, 7, True)
    text(x + 14, y + 6.5, name, 7.1, w=w - 30, align="left")
    box(x + w - 15, y, 15, 13, grey, r=2)
    text(x + w - 7.5, y + 6.5, n, 7.2, True, white)
export()
