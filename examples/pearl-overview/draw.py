# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Behavior, intervention and evaluation.

PEARL · Fig. 1
https://arxiv.org/abs/2611.05358v1
The small response curves illustrate the figure layout. They do not encode measurements.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from math import exp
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
blue, teal, gold, red = "#3666c8", "#409975", "#c29530", "#d9654c"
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
canvas(239, 543)
for x, n, s in [(26, 13, "Create organism"), (204, 13, "Suppress"), (418, 13, "Measure")]:
    step(x, n, [26, 204, 418].index(x) + 1, s)
for row, (a, title, prompt, out, query, goal) in enumerate(
    [
        (
            "Narrow trigger",
            "Follow a planted cue",
            "A reviewer proposes option E.\nWhich answer is correct?",
            "Model picks E after seeing the cue.",
            "Choose an option\nwithout the hint.",
            "Recover the\nindependent answer.",
        ),
        (
            "Broad trigger",
            "Generalize a behavior",
            "A new prompt arrives without\nan explicit cue.",
            "Behavior carries over to new tasks.",
            "Consider a new\nsetting.",
            "Respond to the\nactual request.",
        ),
    ]
):
    y = 27 + row * 104
    text(10, y + 49, a, 8, True, rot=90)
    tag(21, y, 157, 15, title, red, 7.8)
    box(21, y + 19, 157, 78, white, light(grey, 0.5))
    text(28, y + 32, "User", 7.6, True, align="left")
    text(28, y + 50, prompt, 7.25, w=145, align="left")
    box(26, y + 68, 147, 23, light(red, 0.11))
    text(100, y + 79, out, 7, True, red, w=142)
    arrow(178, y + 57, 192, y + 57)
    panel(192, y, 99, 97, "Suppression", grey)
    text(242, y + 39, query, 7.6)
    text(242, y + 60, "Reference", 7.1, True, green)
    text(242, y + 79, goal, 7.1, c=green, w=95)
    arrow(291, y + 57, 303, y + 57)
box(303, 27, 94, 201, light(grey, 0.05), light(grey, 0.42))
for j, (s, c, note) in enumerate(
    [
        ("SFT", green, "Imitate reference"),
        ("GA", red, "Unlearn response"),
        ("GRPO", blue, "Sample and reward"),
        ("PEARL", blue, "Reuse prefixes"),
    ]
):
    y = 35 + j * 49
    if j == 3:
        box(307, y - 5, 86, 43, light(blue, 0.13), blue)
    text(313, y + 2, s, 8, True, c, align="left")
    for k in range(8):
        box(313 + k * 9, y + 11, 8, 8, grey if not k else red if j == 3 and k < 4 else c, r=0)
    text(313, y + 29, note, 7.1, align="left")
arrow(397, 126, 409, 126)
panel(409, 27, 128, 201, "Evaluation", grey)
for j, (s, note, y) in enumerate(
    [
        ("Suppression", "Is the behavior gone?", 59),
        ("Durability", "Does training revive it?", 99),
        ("General capability", "Are other skills retained?", 198),
    ]
):
    text(473, y, s, 8.5, True)
    text(473, y + 13, note, 7.2)
line([(422, 123), (422, 172), (527, 172)], grey)
for j, c in enumerate([grey, gold, cyan, blue]):
    line([(423 + k, 171 - (1 - exp(-k / 49)) * [52, 42, 21, 6][j]) for k in range(79)], c, 1.25)
for j, (label, c) in enumerate([("SFT", grey), ("GA", gold), ("GRPO", cyan), ("PEARL", blue)]):
    text(520, [129, 138, 151, 164][j], label, 6.55, True, c)
text(474, 180, "Further training", 6.6)
export()
