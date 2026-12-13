# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Grouped rollouts with a feedback arc.

AgentFlow · Flow-GRPO
https://arxiv.org/abs/2510.05592
The repeated rows communicate variable trajectory lengths.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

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
blue, teal, gold, red = "#6996c9", "#368293", "#e4af50", "#ca5542"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.08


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


def marker(x, y, tag, c=blue, r=8):
    dot(x + 0.3, y + 1, r, light(grey, 0.35))
    dot(x, y, r, c, white, 0.65)
    text(x, y, tag, 7.1, True, white)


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
canvas(163, 553)
text(8, 21, "Flow-GRPO", 11.7, True, font=serif, align="left")
for j, (s, c) in enumerate([("q", grey), ("M", gold), ("K", cyan)]):
    y = 47 + 27 * j
    tag(7, y, 30, 19, s, c, 9, True, font=serif)
    curve(37, y + 9, 55, 61, c, 1)
for j, (s, c) in enumerate([("Policy\nmodel", gold), ("Reference\nmodel", blue)]):
    tag(55, 45 + 50 * j, 57, 30, s, c, 8, font=serif)
text(83, 85, "KL", 7, True, font=serif)
marker(111, 44, "P", red, 5.4)
glyph(112, 95, 1, blue, 4.5)
arrow(112, 60, 125, 60)
arrow(112, 109, 125, 109)
box(126, 28, 155, 111, light(gold, 0.18), gold, 6)
box(324, 28, 131, 111, light(grey, 0.07), r=6)
for i, n in enumerate([3, 2, 3, 4]):
    y = 36 + i * 25
    box(131, y, 112, 19, light(grey, 0.13))
    line([(149, y + 9), (254, y + 9)], grey, 0.75)
    for k in range(n):
        for x, s in [(136, "a"), (329, "r")]:
            tag(x + k * 26, y + 2, 22, 15, f"{s}{i + 1}.{k + 1}", grey, 7.2, False, r=2, font=serif)
    tag(250, y + 1, 24, 17, f"o{i + 1}", grey, 7.5, True)
tag(290, 53, 25, 62, "Reward model", blue, 7, True, rot=90)
arrow(281, 84, 290, 84)
arrow(315, 84, 324, 84)
arrow(455, 84, 466, 84)
tag(466, 58, 81, 44, "Multi-turn\ngroup computation", grey, 7.65)
for x, s, c in [(465, "Trained", gold), (508, "Frozen", blue)]:
    tag(x, 113, 39, 21, s, c, 7)
path = Shape([(507, 58), (507, -7), (83, -7), (83, 41)], [1, 4, 4, 4])
ax.add_patch(p.PathPatch(path, ec=grey, lw=0.9, fc="none"))
arrow(83, 37, 83, 45, grey, 1.35)
text(204, 151, "Multi-turn agent rollouts", 8.6, True, font=serif)
text(390, 151, "Per-turn rewards", 8.6, True, font=serif)
export()
