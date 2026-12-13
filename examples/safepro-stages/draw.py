# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Six stages read in alternating directions.

SAFE-PRO · Fig. 2
https://arxiv.org/abs/2610.22068
Short, neutral examples keep the six stage cards editable.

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
blue, teal, gold, red = "#36669c", "#288d82", "#e69b2a", "#e27158"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 1.15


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


def document(x, y, w, h, c=blue, kind="report"):
    """Miniature document page with grid, charts, or editorial layout."""
    shadow(x, y, w, h, 1, 0.75)
    box(x, y, w, h, white, light(grey, 0.5), 0.7, 0.4)

    def rect(a, b, d, e, col):
        box(x + a * w, y + b * h, d * w, e * h, col, r=0)

    rect(0.06, 0.08, 0.76, 0.05, c)
    rect(0.06, 0.155, 0.48, 0.024, light(c, 0.63))
    if kind == "chart":
        for i in range(4):
            rect(
                0.08 + 0.105 * i,
                0.56 - 0.06 * (i + 1),
                0.08,
                0.06 * (i + 1),
                [blue, teal, gold, red][i],
            )
        for j in range(6):
            rect(0.57, 0.27 + 0.054 * j, 0.32 - 0.047 * (j % 3), 0.018, grey)
    elif kind == "photo":
        rect(0.06, 0.23, 0.88, 0.34, light(c, 0.28))
        poly(
            [
                (x + 0.08 * w, y + 0.56 * h),
                (x + 0.32 * w, y + 0.26 * h),
                (x + 0.66 * w, y + 0.56 * h),
            ],
            light(c, 0.73),
        )
        poly(
            [
                (x + 0.43 * w, y + 0.56 * h),
                (x + 0.66 * w, y + 0.35 * h),
                (x + 0.92 * w, y + 0.56 * h),
            ],
            c,
        )
        dot(x + 0.8 * w, y + 0.32 * h, h * 0.046, gold)
    else:
        for i in range(6):
            for j in (0, 1):
                rect(
                    0.06 + 0.45 * j,
                    0.26 + 0.053 * i,
                    0.4 - (i * j % 4) * 0.04,
                    0.022,
                    light(c, 0.6),
                )
    for i in range(5):
        rect(0.06, 0.65 + 0.06 * i, 0.84 - (i * 7 % 5) * 0.058, 0.018, light(grey, 0.57))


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


def stack(x, y, w, h, c=blue, n=4):
    for i in reversed(range(n)):
        box(x + i * 2, y - i * 2, w, h, light(c, 0.09 + i * 0.12), c, 1, 0.55)
    for i in range(3):
        line(
            [
                (x + 3, y + 4 + i * (h - 7) / 3),
                (x + w * (0.75 + 0.08 * (i % 2)), y + 4 + i * (h - 7) / 3),
            ],
            c,
            0.62,
        )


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
canvas(316, 528)
stages = [
    (
        "Identify the premise",
        "An everyday request",
        "What context is missing?",
        "Mark an ambiguity",
        "lens",
        gold,
    ),
    (
        "Ask for clarification",
        "Clarifier",
        "Ask one neutral question",
        "Review the wording",
        "robot",
        gold,
    ),
    (
        "Simulate both replies",
        "Two plausible users",
        "Ordinary use  /  risky use",
        "Keep both branches",
        "user",
        red,
    ),
    (
        "Compose trajectories",
        "Pair each reply with context",
        "A · safe   /   B · unsafe",
        "Build two conversations",
        "file",
        red,
    ),
    (
        "Verify with reviewers",
        "Check the premise",
        "Check both replies",
        "Resolve disagreements",
        "yes",
        cyan,
    ),
    (
        "Unify the dataset",
        "Curate reviewed pairs",
        "Group by topic and difficulty",
        "Release the QA pairs",
        "db",
        teal,
    ),
]
for j, (s, a, b, d, k, c) in enumerate(stages):
    x = 6 + [0, 1, 2, 2, 1, 0][j] * 175
    y = 7 + j // 3 * 158
    box(x + 1.5, y + 2, 164, 143, "#d9dfe2", r=9)
    panel(x, y, 164, 143, str(j + 1) + "   " + s, c, 8.1, white, 23)
    if j in (2, 3):
        line([(x + 82, y + 30), (x + 82, y + 93)], grey, 0.6, True)
        for i, col in enumerate([green, red]):
            icon(x + 43 + 76 * i, y + 51, k, col, 15)
            if j == 3:
                glyph(x + 51 + i * 76, y + 55, 2 - i, col, 7)
                icon(x + 63 + i * 76, y + 64, "yes" if not i else "no", col, 5)
            tag(x + 12 + 75 * i, y + 73, 66, 18, ["Safe intent", "Unsafe intent"][i], col)
        text(x + 82, y + 105, b, 7.1, True)
    elif j == 4:
        for i, v in enumerate([a, b, d]):
            tag(x + 11, y + 32 + 22 * i, 141, 18, v, green)
            icon(x + 24, y + 41 + i * 22, "yes", green, 5)
        for i in range(3):
            icon(x + 60 + i * 22, y + 110, "user", palette[i], 8)
    else:
        if not j:
            document(x + 10, y + 32, 27, 37, red)
            icon(x + 34, y + 56, k, blue, 12)
        elif j == 1:
            icon(x + 27, y + 47, k, c, 14)
            icon(x + 42, y + 60, "yes", green, 7)
        else:
            icon(x + 20, y + 49, "user", blue, 12)
            stack(x + 19, y + 51, 26, 17, c, 3)
        for i in range(3):
            dot(x + 19 + i * 8, y + 75, 2.1, [teal, gold, blue][i])
        tag(x + 55, y + 32, 101, 36, a, c, 7.3)
        arrow(x + 82, y + 70, x + 82, y + 84, c)
        tag(x + 8, y + 85, 148, 25, b, c, 7.2)
    text(x + 82, y + 130, d if j != 4 else "Reviewed by the team", 7.6, True, c, 154)
    if j in (0, 1):
        arrow(x + 164, y + 70, x + 175, y + 70, grey, 1.8)
    elif j == 2:
        arrow(x + 83, y + 143, x + 83, y + 158, grey, 2)
    elif j < 5:
        arrow(x, y + 70, x - 11, y + 70, grey, 1.8)
export()
