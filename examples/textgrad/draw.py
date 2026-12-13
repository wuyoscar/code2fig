# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Backpropagation with language feedback.

TextGrad · Fig. 1
https://www.nature.com/articles/s41586-025-08661-4
Seven subfigures combine computation graphs, a comparison table and illustrative edits. The lower examples are diagrammatic.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from itertools import pairwise
from math import cos, radians, sin
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.path import Path as Shape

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
blue, teal, gold, red = "#37599b", "#2e867e", "#c49141", "#bd514b"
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


def curve(x, y, u, v, c=grey, lw=1):
    mid = (x + u) / 2
    path = Shape([(x, y), (mid, y), (mid, v), (u, v)], [1, 4, 4, 4])
    ax.add_patch(p.PathPatch(path, fc="none", ec=c, lw=lw, zorder=1))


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
canvas(497, 503)


def title(x, y, s, c):
    dot(x, y, 6.4, ink)
    text(x, y, s, 7, True, white)
    text(x + 11, y, c, 8.5, True, align="left")


title(12, 12, "a", "Numerical gradients")
title(211, 12, "b", "Textual feedback")
layers = [[(22, 40), (22, 66), (22, 92)], [(81, 40), (81, 66), (81, 92)], [(132, 66)], [(174, 66)]]
for a, b in pairwise(layers):
    for u in a:
        for v in b:
            line([u, v], light(grey, 0.76), 0.65)
for j, L in enumerate(layers):
    for k, (x, y) in enumerate(L):
        dot(x, y, 10, light(grey, 0.14), grey)
        text(x, y, [["0.3", "0.5", "−0.1"], ["1.2", "0.7", "−0.4"], ["0.5"], ["0.7"]][j][k], 6.8)
    text(L[0][0], 113, ["Input", "Hidden", "Output", "Loss"][j], 6.55, True)
for j, (x, u) in enumerate([(80, 26), (134, 86), (173, 139)]):
    arrow(x, 31 if j == 0 else 54, u, 31 if j < 2 else 54, blue, 1.1, -0.33)
for i, name in enumerate(["Prompt", "Query", "System"]):
    y = 40 + 27 * i
    icon(225, y, "file", blue, 8)
    tag(246, y - 9, 61, 18, ["LLM", "Search", "Evaluator"][i], grey, 7)
    icon(330, y, ["robot", "lens", "file"][i], cyan, 8)
    arrow(235, y, 246, y)
    arrow(307, y, 320, y)
    curve(340, y, 361, 67, grey)
tag(361, 54, 53, 26, "LLM", grey, 8)
arrow(414, 67, 430, 67)
icon(441, 67, "file", blue, 9)
arrow(451, 67, 468, 67)
dot(480, 67, 11, light(blue, 0.15), blue)
text(480, 67, "Loss", 6.45, True)
arrow(440, 54, 334, 30, blue, 1.4, -0.24)
text(392, 24, "Improve the prompt", 7.15, True, blue)
text(321, 113, "Inputs        Tools        Intermediate outputs", 6.7)
line([(6, 124), (497, 124)], light(grey, 0.6))
title(12, 137, "c", "From PyTorch operations to TextGrad")
for i, row in enumerate(
    [
        ("", "Math", "PyTorch", "TextGrad"),
        ("Input", "x", "Tensor", "Variable"),
        ("Model", "f(x)", "model(x)", "language_model(x)"),
        ("Loss", "L(y)", "loss_fn(y)", "evaluation(y)"),
        ("Optimizer", "Update", "SGD(parameters)", "TGD(parameters)"),
    ]
):
    y = 157 + i * 13
    if not i:
        box(7, y - 7, 489, 14, light(blue, 0.15), r=1)
    for j, s in enumerate(row):
        text([56, 160, 260, 401][j], y, s, 7.25, not i or not j, blue if j == 3 else ink, font=mono)
arrow(13, 227, 489, 227, blue, 2.4)
for j, s in enumerate(["Forward pass", "Backward pass", "Update"]):
    text(92 + j * 164, 240, s, 7.5, True, blue)
title(12, 261, "d", "Molecular illustration")
title(211, 261, "e", "Iterative code revision")
for j in range(3):
    y = 284 + j * 38
    line([(18 + k * 8, y + 5 * (k % 2)) for k in range(8)], ink, 1.25)
    if j:
        dot(18 + j * 16, y, 3, red)
    text(45, y + 16, "Iteration " + str(j), 6.9, True)
    if j < 2:
        tag(97, y, 89, 31, "Text feedback\nRevise structure", blue, 7)
        arrow(79, y + 2, 96, y + 11, blue, 1.25)
        arrow(96, y + 25, 79, y + 37, blue, 1.25)
for j in range(2):
    y = 278 + j * 53
    box(217, y, 143, 47, light(grey, 0.05), light(grey, 0.48))
    for k, src in enumerate(["def score(items):", "    valid = check(items)", "    return valid"]):
        text(221, y + 6 + 10 * k, src, 6.4, False, ink, 135, "left", mono)
    tag(230, y + 32, 119, 12, ["Test failed", "Revised output"][j], [red, green][j])
tag(398, 290, 93, 68, "Feedback\n\nCheck edge cases\nand retry the test.", blue, 7.3)
arrow(360, 295, 398, 312, blue)
arrow(398, 335, 360, 355, blue)
title(12, 401, "f", "Spatial objective")
title(211, 401, "g", "Prompt revision")
for j in range(2):
    y = 415 + 39 * j
    box(10, y, 68, 35, "#29599f", r=1)
    for k, c in enumerate(["#40a8c0", "#85bc79", "#f3c74a", "#d05740"]):
        ax.add_patch(p.Ellipse((39 + j * 7, y + 17), 52 - 10 * k, 29 - 6 * k, angle=7, fc=c))
    tag(86, y, 100, 35, ["Initial field", "Updated field"][j], blue, 7.5)
for j, s in enumerate(
    ["Specify the task and input.", "Inspect written feedback.", "Clarify the answer format."]
):
    tag(212, 415 + 26 * j, 279, 21, s, [grey, blue, green][j], 7.7)
export()
