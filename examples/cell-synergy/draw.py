# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Modality fusion and information overlap.

Cell synergy · Fig. 1
https://www.nature.com/articles/s42256-026-01328-3
Five coordinated panels use procedural motifs for image and expression inputs. These shapes are illustrative.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from math import cos, degrees, radians, sin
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
blue, teal, gold, red = "#2d549e", "#309890", "#9f874e", "#bd675d"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.0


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


def panel(x, y, w, h, title, c=blue, sz=8, fill=white, head=17):
    box(x, y, w, h, fill, light(c, 0.64), 5)
    box(x + 0.4, y + 0.4, w - 0.8, head, light(c, 0.22), r=4)
    box(x + 0.4, y + head - 3.5, w - 0.8, 4, light(c, 0.22), r=0)
    text(x + w / 2, y + head / 2 + 0.5, title, sz, True, ink, w - 5)


def step(x, y, k, s, c=ink, w=175):
    dot(x, y, 6, c)
    text(x, y, k, 7, True, white)
    text(x + 10, y, s, 8.6, True, ink, w - 10, "left")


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
canvas(399, 538)


# Separate input views, latent representations, downstream tasks and information terms.
def tissue(x, y, r, col):
    dot(x, y, r, light(col, 0.17))
    for i in range(95):
        a = 2.39996 * i
        u = r * 0.88 * (i / 95) ** 0.5
        dot(
            x + cos(a) * u,
            y + sin(a) * u,
            r * (0.022 + 0.059 * (i % 7) / 7),
            light(col, 0.46 + 0.12 * (i % 4)),
        )


def cells(x, y, r, view=0):
    for i in range(75):
        a = radians(i * 137.5)
        d = r * (i / 75) ** 0.5
        u, v = d * cos(a), d * sin(a)
        group = [
            i % 3,
            int((degrees(a) % 360) // 120),
            int(2.7 * d / r),
            int(1.5 + 1.45 * cos(a * 2)),
        ][view]
        col = [gold, teal, cyan][group]
        dot(x + u, y + v, r * 0.074, light(col, 0.83))
        if view == 2 and i % 4 == 0:
            line([(x, y), (x + u, y + v)], light(teal, 0.62), 0.45)


for x, y, k, t in [
    (11, 12, "a", "Multimodal representation"),
    (11, 147, "b", "Fusion mechanisms"),
    (342, 12, "c", "Downstream tasks"),
    (11, 275, "d", "Information decomposition"),
    (295, 275, "e", "Fusion comparison"),
]:
    step(x, y, k, t, ink, 194)
for j in range(4):
    tissue(32 + j % 2 * 44, 49 + j // 2 * 48, 19, pink)
for j, (name, c) in enumerate([("Image", red), ("GEX", blue)]):
    y = 50 + j * 51
    line([(74, 69), (112, y)], grey, 0.75, True)
    (tissue if not j else lambda a, b, d, e: cells(a, b, d))(126, y, 19, c)
    poly([(151, y - 22), (185, y - 11), (185, y + 11), (151, y + 22)], light(c, 0.38), c)
    text(167, y, name, 7, True)
    tag(189, y - 11, 33, 22, "Z" + str(j + 1), c, 8)
    link([(222, y), (232, y), (232, 75), (244, 75)], grey, 1.15)
tag(244, 60, 39, 30, "Fusion", gold)
arrow(283, 75, 296, 75)
tag(296, 60, 32, 30, "Z", grey, 9)
for i, (title, c) in enumerate([("Aggregation", green), ("Alignment", red), ("Integration", teal)]):
    x = 6 + i * 108
    panel(x, 161, 101, 98, title, c)
    for k, v in enumerate(["Image", "GEX"]):
        tag(x + 6 + k * 47, 185, 41, 16, v, [red, blue][k])
        arrow(x + 26 + k * 47, 201, x + 41 + 19 * k, 215, c, 1.2)
    tag(x + 8, 215, 85, 37, ["Combined\nfeatures", "Shared\nfeatures", "Joint\nfeatures"][i], c, 8)
for i, s in enumerate(
    ["Niche classification", "Cell-type prediction", "Spatial neighbors", "State consistency"]
):
    y = 26 + i * 58
    curve(328, 75, 349, y + 26, light(grey, 0.55))
    box(349, y, 182, 52, light(grey, 0.06), light(grey, 0.3), 2)
    text(405, y + 26, s, 7.65, True, w=103)
    cells(490, y + 26, 23, i)
    if i > 1:
        dot(490, y + 26, 9, "none", red)
tissue(29, 313, 19, pink)
cells(29, 363, 19)
for x, y, c, name in [
    (109, 317, pink, "Image"),
    (109, 354, blue, "GEX"),
    (220, 336, gold, "Synergy"),
]:
    dot(x, y, 36, light(c, 0.25), c)
    text(x, y + (y - 336) * 0.44, name, 7.4, True)
for y in (313, 363):
    line([(50, y), (72, y)], grey)
poly([(155, 330), (182, 299), (182, 370), (155, 342)], light(gold, 0.22))
dot(109, 336, 17, light(violet, 0.6))
text(109, 336, "Shared", 7, True, white)
for j, s in enumerate(["Unique A", "Shared", "Unique B", "Synergy"]):
    tag(352 + 44 * j, 292, 42, 17, s, [pink, violet, blue, gold][j], 6.8)
for i, s in enumerate(["Aggregate", "Align", "Integrate"]):
    y = 324 + i * 25
    tag(290, y - 9, 58, 18, s, [green, red, teal][i], 7)
    for j in range(4):
        v = [[1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]][i][j]
        icon(373 + 44 * j, y, "yes" if v else "no", teal if v else light(grey, 0.43), 6)
export()
