# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""One contour envelope, two distributions.

Shaping Useful Noise · Fig. 1
https://arxiv.org/abs/2611.11962v1
Ellipses are a conceptual illustration. Axis-free contours do not represent fitted observations.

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
blue, teal, gold, red = "#5c869f", "#338675", "#a6732f", "#bc796d"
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
canvas(223)
text(252, 15, "ELD distinguishes distributions with identical FID", 13.4, True)
text(
    252,
    34,
    "Matching first and second moments can hide differences in the energy distribution.",
    8.6,
    c=grey,
)


def ellipse(x, y, w, h, angle, c, outline=False):
    ax.add_patch(
        p.Ellipse(
            (x, y),
            w,
            h,
            angle=angle,
            facecolor="none" if outline else c,
            edgecolor=grey if outline else "none",
            lw=0.8,
            ls=(0, (4, 3)) if outline else "-",
        )
    )


for x, name in [(121, "A"), (383, "B")]:
    ellipse(x, 122, 172, 92, -24, white, True)
    text(x - 3, 57, "Q", 11.5, True, font=serif)
    text(x + 6, 61, name, 7.5, True, font=serif)
for x, y, a, col, scale in [
    (121, 122, -24, blue, 1),
    (350, 138, 64, red, 0.56),
    (416, 106, 64, blue, 0.56),
]:
    for j in range(7):
        k = (1 - j * 0.115) * scale
        ellipse(x, y, 151 * k, 79 * k, a, light(col, 0.065 + j * 0.066))
        if j % 2:
            ax.add_patch(
                p.Ellipse((x, y), 151 * k, 79 * k, angle=a, fc="none", ec=light(col, 0.57), lw=0.42)
            )
for j, s in enumerate(["FID(P, Q_A) = FID(P, Q_B)", "ELD(P, Q_A) ≠ ELD(P, Q_B)"]):
    box(194, 100 + j * 27, 116, 20, white, light(grey, 0.56), 3)
    text(252, 110 + j * 27, s, 8.3, True, font=serif)
for x, s in [(121, "One low-energy mode"), (383, "Two modes at different energies")]:
    dot(x, 122, 2.5, white, ink, 0.8)
    text(x, 190, s, 8.6, True)
for x, c, s in [(25, blue, "Low-energy mass"), (377, red, "High-energy mass")]:
    box(x, 205, 13, 6, light(c, 0.46), c, 0.7)
    text(x + 19, 208, s, 7.6, align="left")
text(252, 208, "Dashed line · shared FID summary", 7.5, c=grey)
text(26, 67, "Shared\nellipse", 7.3, c=grey)
line([(39, 78), (52, 92), (62, 96)], grey, 0.6)
text(184, 63, "Energy\ncontours", 7.25, c=grey)
line([(175, 72), (165, 85), (146, 100)], grey, 0.6)
export()
