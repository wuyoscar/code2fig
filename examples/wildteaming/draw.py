# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Two-column mining and composition.

WildTeaming · Fig. 1
https://arxiv.org/abs/2406.18510
Neutral placeholders illustrate the annotation structure and selection loop.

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
blue, teal, gold, red = "#259dd7", "#1f9883", "#df7b00", "#cc4149"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0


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


def arrow(x, y, u, v, c=grey, lw=1.6, bend=0):
    ax.add_patch(
        p.FancyArrowPatch(
            (x, y),
            (u, v),
            connectionstyle=f"arc3,rad={bend}",
            arrowstyle="Simple,tail_width=0.9,head_width=3.4,head_length=3.6",
            mutation_scale=lw,
            fc=c,
            ec="none",
            shrinkA=0,
            shrinkB=0,
            zorder=1,
        )
    )


def link(points, c=grey, lw=1.25):
    if len(points) > 2:
        line(points[:-1], c, lw * 0.9)
    arrow(*points[-2], *points[-1], c, lw)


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
    box(x, y, w, h, c if solid else light(c, 0.24), light(c, 0.7), r)
    text(x + w / 2, y + h / 2, s, sz, b, white if solid else ink, w - 4, **kw)


def panel(x, y, w, h, title, c=blue, sz=8, fill=white, head=17):
    box(x, y, w, h, fill, light(c, 0.64), 5)
    box(x + 0.4, y + 0.4, w - 0.8, head, light(c, 0.38), r=4)
    box(x + 0.4, y + head - 3.5, w - 0.8, 4, light(c, 0.38), r=0)
    text(x + w / 2, y + head / 2 + 0.5, title, sz, True, ink, w - 5)


def icon(x, y, kind, c=blue, r=8):
    """Small vector glyphs. All strokes stay editable at any zoom."""

    def path(coords, col=c, width=1):
        line([(x + i * r, y + j * r) for i, j in coords], col, width)

    if kind == "robot":
        line([(x, y - r * 0.65), (x, y - r)], c, 1)
        dot(x, y - r, 1.15, c)
        box(x - r, y - 0.36 * r, 2 * r, 0.69 * r, c, r=1)
        box(x - r * 0.79, y - 0.67 * r, 1.58 * r, 1.36 * r, light(c, 0.14), c, r * 0.34)
        box(x - r * 0.59, y - r * 0.4, 1.18 * r, 0.69 * r, ink, r=r * 0.28)
        for sign in [-1, 1]:
            dot(x + sign * 0.25 * r, y - 0.06 * r, r * 0.105, "#91ece1")
        path([(-0.23, 0.49), (0.23, 0.49)], c, 0.8)
    elif kind == "user":
        dot(x, y - r * 0.38, r * 0.46, "#f0c29c", ink, 0.6)
        ax.add_patch(p.Wedge((x, y - r * 0.48), r * 0.47, 180, 356, fc=ink))
        ax.add_patch(p.Wedge((x, y + r * 0.88), r * 0.76, 180, 360, fc=c))
        path([(-0.25, 0.17), (0, 0.48), (0.25, 0.17)], white, 0.8)
    elif kind == "db":
        for dy in (0.5, 0, -0.5):
            box(x - 0.8 * r, y + (dy - 0.18) * r, 1.6 * r, 0.55 * r, light(c, 0.26), c, 0)
            ax.add_patch(
                p.Ellipse(
                    (x, y + (dy - 0.18) * r), 1.6 * r, 0.56 * r, fc=light(c, 0.52), ec=c, lw=0.7
                )
            )
    elif kind == "lens":
        dot(x - 0.2 * r, y - 0.2 * r, 0.59 * r, light(c, 0.17), c, 1.3)
        path([(0.24, 0.24), (0.89, 0.89)], c, 2.1)
        path([(-0.49, -0.13), (-0.24, -0.43), (0.04, -0.16)], c, 0.7)
    elif kind == "file":
        box(x - 0.69 * r, y - 0.9 * r, 1.37 * r, 1.8 * r, white, c, r=0.9)
        for i in range(4):
            path([(-0.42, -0.52 + 0.32 * i), (0.4 - (i == 3) * 0.3, -0.52 + 0.32 * i)], c, 0.8)
    elif kind == "gear":
        dot(x, y, r * 0.74, light(c, 0.23), c)
        for a in range(0, 360, 45):
            u, v = cos(radians(a)), sin(radians(a))
            path([(0.68 * u, 0.68 * v), (0.92 * u, 0.92 * v)], c, r * 0.24)
        dot(x, y, r * 0.31, white, c)
    elif kind == "lock":
        dot(x, y - r * 0.25, r * 0.51, "none", c, 1.25)
        box(x - 0.7 * r, y - 0.18 * r, 1.4 * r, r, c, r=r * 0.2)
        dot(x, y + 0.25 * r, r * 0.16, white)
    elif kind == "code":
        box(x - r, y - r * 0.74, 2 * r, 1.48 * r, ink, r=0.2 * r)
        path([(-0.35, -0.27), (-0.65, 0), (-0.35, 0.27)], white)
        path([(0.35, -0.27), (0.65, 0), (0.35, 0.27)], white)
        path([(-0.12, 0.35), (0.12, -0.35)], "#84e8da")
    elif kind in ("yes", "no"):
        dot(x, y, r * 0.84, c)
        if kind == "yes":
            path([(-0.45, 0), (-0.13, 0.33), (0.46, -0.32)], white, 1.4)
        else:
            path([(-0.34, -0.34), (0.34, 0.34)], white, 1.3)
            path([(-0.34, 0.34), (0.34, -0.34)], white, 1.3)
    else:
        raise ValueError(kind)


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
canvas(282, 556)
line([(274, 8), (274, 273)], grey)
for x, s, t in [
    (5, "Step 1 · Mine", "Find recurring patterns in user conversations"),
    (284, "Step 2 · Compose", "Combine patterns and evaluate the result"),
]:
    text(x, 13, s, 10.7, True, align="left")
    text(x, 29, t, 7.4, align="left")
for i, (k, s) in enumerate(
    [("db", "Collect\nexamples"), ("lens", "Manual\nannotation"), ("robot", "Automated\nreview")]
):
    y = 44 + i * 76
    box(6, y, 63, 67, light(grey, 0.12), r=1)
    icon(37, y + 19, k, ink, 11)
    text(37, y + 47, s, 7.6, True)
    if i < 2:
        poly([(6, y + 67), (69, y + 67), (37, y + 75)], light(grey, 0.18))
for j, (k, name) in enumerate([("db", "Chats"), ("lock", "Review"), ("file", "Queries")]):
    x = 105 + j * 64
    icon(x, 57, k, [ink, green, red][j], 10)
    text(x, 76, name, 7.45, True)
    if j < 2:
        arrow(x + 17, 57, x + 44, 57)
box(81, 90, 179, 65, light(grey, 0.07), grey)
for j, label in enumerate(
    ["Example context", "Role information", "Requested format", "Opening phrase"]
):
    c = [red, teal, gold, green][j]
    y = 95 + j * 14
    box(88, y, 124 + j % 2 * 25, 11, light(c, 0.39), r=1)
    text(92, y + 5.5, label, 7, True, align="left")
    outer = 76 - j * 2 if j % 2 == 0 else 263 + j * 2
    line(
        [
            (87 if not j % 2 else 237, y + 5),
            (outer, y + 5),
            (outer, 173 + j * 27),
            (81 if j % 2 == 0 else 260, 173 + j * 27),
        ],
        c,
        1,
    )
    tag(81, 163 + 27 * j, 179, 20, "", c)
    text(88, 169 + 27 * j, label, 7.3, True, align="left")
    text(
        88,
        178 + 27 * j,
        [
            "Setting of the original message",
            "Speaker and intended audience",
            "Requested structure of the answer",
            "First words of the response",
        ][j],
        6.5,
        False,
        ink,
        149,
        "left",
    )
    icon(244, 173 + 27 * j, "lens", c, 6.5)
tag(283, 45, 99, 49, "Task request\n\nOriginal context", grey, 7.8)
text(332, 107, "+", 13, True)
panel(283, 123, 99, 144, "Pattern set", cyan)
for j, v in enumerate(["Context", "Role", "Format", "Opening"]):
    tag(289, 150 + 28 * j, 87, 20, v, [red, teal, gold, green][j])
icon(470, 61, "robot", grey, 15)
text(470, 86, "Target model", 8.3, True)
for i, (title, desc, c, k) in enumerate(
    [
        ("Selected", "Retain the relevant\nresponse for review.", green, "yes"),
        ("Discarded", "Remove unrelated\nresponses.", grey, "no"),
    ]
):
    y = 103 + i * 86
    box(398, y, 151, 76, light(c, 0.22), c)
    icon(474, y + 17, k, c, 9)
    text(474, y + 36, title, 8, True, c)
    text(474, y + 58, desc, 7.4)
    arrow(382, y + 29, 398, y + 29, c)
link([(382, 68), (414, 68), (414, 61), (450, 61)], gold)
export()
