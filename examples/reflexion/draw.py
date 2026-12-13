# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Reflection across three tasks.

Reflexion · Fig. 1
https://arxiv.org/abs/2303.11366
Condensed examples show feedback, reflection and the next action in three columns.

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
blue, teal, gold, red = "#427da8", "#149884", "#ddb741", "#d04b49"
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
canvas(247, 556)
cols = [
    (
        "Decision making",
        [
            "Clean a pan and put it\non the counter.",
            "Pick up pan 1",
            "Nothing happens.",
            "Rule-based feedback",
            "The first burner was empty.",
            "Check the second burner.",
            "Pick up pan 1 from burner 2.",
            "Pan is now in hand.",
        ],
    ),
    (
        "Programming",
        [
            "Check whether either order\nof two strings is balanced.",
            "Test the first order.",
            "One test fails.",
            "Self-generated tests",
            "Only one order was checked.",
            "Try the reverse order too.",
            "Return valid(a+b) or valid(b+a).",
            "Both tests pass.",
        ],
    ),
    (
        "Reasoning",
        [
            "Find a profession shared by\ntwo people in a query.",
            "Propose a shared profession.",
            "The first guess is incorrect.",
            "Environment feedback",
            "A single fact was used for both.",
            "Compare the two biographies.",
            "Find a profession in both lists.",
            "The intersection is verified.",
        ],
    ),
]
for j, name in enumerate(["Task", "Trajectory", "Evaluation", "Reflection", "Next action"]):
    y = [40, 85, 124, 166, 218][j]
    text(34, y, name, 7.7, True)
    if j < 4:
        arrow(34, y + 9, 34, [85, 124, 166, 218][j] - 10, grey, 1.4)
for j, (name, items) in enumerate(cols):
    x = 69 + j * 161
    for y, h in [(20, 39), (63, 43), (110, 28), (142, 51), (197, 44)]:
        box(x, y, 157, h, white, light(grey, 0.65), 2)
    tag(x + 23, 5, 112, 20, f"{j + 1}  " + name, grey, 8.5, font=serif)
    for k, (y, s) in enumerate(zip([42, 76, 93, 124, 156, 177, 210, 227], items)):
        if k in [2, 3, 4, 5, 7]:
            box(
                x + 4,
                y - 7,
                149,
                14,
                light({2: red, 3: blue, 4: red, 5: green, 7: green}[k], 0.18),
                r=0.8,
            )
        text(x + 8, y, s, 7.1, k in [3, 5, 7], ink, 141, "left", mono)
export()
