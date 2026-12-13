# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""A multi-turn system and one expanded turn.

AgentFlow · Fig. 2
https://arxiv.org/abs/2510.05592
Repeated planning steps on the left link to module inputs and outputs on the right.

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
blue, teal, gold, red = "#7f9ecb", "#6295a7", "#e3ba43", "#ba5143"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.15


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
canvas(204)
tag(5, 6, 52, 16, "Query", grey)
tag(63, 6, 146, 16, "", cyan)
text(91, 14, "Toolkit", 7.8, True)
for j, kind in enumerate(["code", "gear", "lens", "file", "db"]):
    icon(121 + 18 * j, 14, kind, palette[j], 5.7)
box(21, 31, 208, 127, light(gold, 0.09), light(gold, 0.58), 5)
tag(4, 45, 14, 110, "Memory", gold, 7.2, rot=90)
icon(11, 59, "db", gold, 5)
icon(11, 140, "db", gold, 5)
for j, t in enumerate(["1", "2", "T"]):
    y = 47 + j * 43
    text(29, y - 8, "Turn " + t, 7, True, align="left", font=serif)
    for x, w, s, c in [
        (29, 41, "Planner", gold),
        (79, 17, "a" + t, grey),
        (105, 43, "Executor", blue),
        (157, 43, "Verifier", blue),
    ]:
        tag(x, y, w, 18, s, c)
    poly(
        [(65, y + 1), (65, y - 4), (67, y - 3), (68, y - 7), (72, y - 2), (71, y + 2), (67, y + 3)],
        "#d74a25",
    )
    dot(68, y, 1.65, "#ffd860")
    for x in (70, 96, 148):
        arrow(x, y + 9, x + 9, y + 9, ink, 1.2)
    link([(178, y + 18), (178, y + 23), (19, y + 23), (19, y + 9), (29, y + 9)], grey, 1)
arrow(200, 144, 208, 144)
tag(209, 133, 16, 22, "G", blue)
link([(217, 155), (217, 173), (189, 173)])
tag(127, 164, 62, 18, "Answer", green)
line([(237, 8), (237, 180)], light(grey, 0.6), 0.8, True)
for j, (name, args, inputs, outputs, c) in enumerate(
    [
        (
            "Planner",
            "q   K   M",
            "Query analysis\nSkills\nContext",
            "Current goal\nSelected tool\nTool context",
            gold,
        ),
        (
            "Executor",
            "a   K",
            "Sub-goal\nSelected tool\nTool metadata",
            "Command\nTool result",
            blue,
        ),
        (
            "Verifier",
            "q   e   M",
            "Command\nTool result",
            "Analysis\nMemory update\nVerification",
            blue,
        ),
    ]
):
    x = 244 + j * 73
    tag(x + 6, 19, 55, 16, args, grey, 8)
    arrow(x + 33, 35, x + 33, 47)
    tag(x, 47, 66, 20, name, c, 8.2)
    tag(x + 22, 78, 22, 15, ["a", "e", "v"][j], grey, 8)
    arrow(x + 33, 67, x + 33, 78)
    if j < 2:
        link([(x + 44, 86), (x + 69, 86), (x + 69, 57), (x + 73, 57)], grey, 1)
    box(x, 99, 67, 78, light(c, 0.12), c)
    for k, (title, val) in enumerate([("Input", inputs), ("Output", outputs)]):
        text(x + 5, 106 + 37 * k, title, 7, True, ink, align="left")
        text(x + 5, 124 + 37 * k, val, 6.6, w=61, align="left")
tag(462, 44, 39, 24, "Memory", gold)
arrow(456, 56, 462, 56, grey, 1.2)
link([(482, 44), (482, 8), (277, 8), (277, 19)])
tag(462, 123, 39, 17, "Trained", gold)
tag(462, 146, 39, 17, "Frozen", blue)
text(114, 194, "(a)  AgentFlow across turns", 9, True, font=serif)
text(370, 194, "(b)  Inside one rollout", 9, True, font=serif)
export()
