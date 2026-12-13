# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Cached prefixes and sampled tokens.

PEARL · Fig. 2
https://arxiv.org/abs/2611.05358v1
Each square is drawn from a sequence of token types. The sequences are examples.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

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
blue, teal, gold, red = "#3d69c2", "#529579", "#bb7c36", "#c55d48"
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
    box(x, y, w, h, c if solid else light(c, 0.12), light(c, 0.7), r)
    text(x + w / 2, y + h / 2, s, sz, b, white if solid else ink, w - 4, **kw)


def panel(x, y, w, h, title, c=blue, sz=8, fill=white, head=17):
    box(x, y, w, h, fill, light(c, 0.64), 5)
    box(x + 0.4, y + 0.4, w - 0.8, head, light(c, 0.22), r=4)
    box(x + 0.4, y + head - 3.5, w - 0.8, 4, light(c, 0.22), r=0)
    text(x + w / 2, y + head / 2 + 0.5, title, sz, True, ink, w - 5)


def step(x, y, k, s, c=ink, w=175):
    dot(x, y, 6, c)
    text(x, y, k, 7, True, white)
    text(x + 10, y, s, 8.6, True, ink, w - 10, "left")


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
canvas(267)


def tokens(x, y, prefix, generated=0, unit=7):
    for k in range(1 + prefix + generated):
        c = "#c5cbd5" if k == 0 else "#e18069" if k <= prefix else "#4975cf"
        box(x + k * unit, y, unit - 0.8, unit - 0.8, c, r=0.25)


step(12, 13, 1, "Cache adversarial rollouts")
tag(6, 36, 77, 30, "Model\norganism", red, 8)
arrow(83, 51, 100, 51)
text(151, 29, "Sampled rollouts", 6.9, c=grey)
for j, n in enumerate([10, 8, 9]):
    tokens(104, 36 + j * 10, n, unit=8.2)
arrow(126, 68, 126, 80)
panel(6, 80, 208, 48, "Misalignment judge", grey)
for j, (v, c) in enumerate([("0.12", grey), ("0.89", red), ("0.05", grey)]):
    text(26, 103 + j * 9, "Score  " + v, 6.5, True, c, align="left")
text(141, 113, "Keep if the score exceeds\nthe selection threshold.", 7.3, c=red)
arrow(87, 128, 87, 141)
text(58, 149, "Prefix pool", 8.5, True)
for j in range(2):
    y = 161 + 52 * j
    for k in (2, 1, 0):
        box(21 + k * 2, y + k * 2, 161, 43, light(red, 0.10), light(red, 0.56))
    text(27, y + 8, "Cached prefixes for prompt " + str(j + 1), 7.1, True, red, align="left")
    for k, n in enumerate([[6, 2], [1, 6, 4]][j]):
        text(50, y + 17 + k * 8, "k = " + str(n), 6.5)
        tokens(67, y + 14 + k * 8, n)
    arrow(187, y + 15, 239, 126 + j * 57, red, 1.65, -0.2)
step(246, 13, 2, "Optional SFT warmup")
for j, s in enumerate(
    ["General alignment data\nBroad-trigger model", "Hints and clean traces\nNarrow-trigger model"]
):
    box(239 + 131 * j, 25, 126, 32, light(grey, 0.05), grey, 3, 0.7, True)
    text(302 + 131 * j, 41, s, 7.4)
step(246, 73, 3, "Batch on-policy and prefix rollouts", w=242)
panel(239, 86, 257, 128, "Batch of prompts", blue, 8.3, light(grey, 0.045))
for j in range(2):
    y = 108 + 52 * j
    box(245, y, 245, 46, white, light(grey, 0.32))
    text(251, y + 8, "Prompt " + str(j + 1), 7.4, True, blue, align="left")
    for k, n in enumerate([[0, 6, 2], [1, 6, 4]][j]):
        a = y + 14 + k * 10
        text(272, a + 3, "k = " + str(n), 6.8)
        tokens(296, a, n, 11 - k - n, 8.8)
        text(435, a + 3, "× n samples", 6.8)
arrow(367, 214, 367, 228)
tag(239, 228, 257, 32, "GRPO update\nScore continuations within each group", blue, 8.2)
export()
