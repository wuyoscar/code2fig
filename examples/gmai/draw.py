# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Anatomy callouts across two banks.

GMAI-MMBench · Fig. 2
https://arxiv.org/abs/2408.03361
The body and medical tiles are schematic illustrations with no clinical interpretation.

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
blue, teal, gold, red = "#395780", "#278c84", "#e6993d", "#c8694f"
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
canvas(363, 538)
# Bilateral callout banks, with a schematic body on one common coordinate axis.
cx = 269
navy = "#144f75"
dot(cx, 40, 21, light(blue, 0.34), navy, 1.1)
box(cx - 10, 56, 20, 22, light(blue, 0.29), navy, 3)
for sign in (-1, 1):

    def cord(xy, sign=sign):
        return [(cx + sign * x, y) for x, y in xy]

    poly(
        cord(
            [
                (0, 65),
                (18, 65),
                (41, 73),
                (50, 91),
                (56, 135),
                (74, 181),
                (81, 202),
                (72, 204),
                (51, 165),
                (33, 115),
                (24, 150),
                (33, 180),
                (31, 210),
                (26, 248),
                (20, 312),
                (29, 330),
                (9, 331),
                (6, 309),
                (5, 250),
                (0, 200),
            ]
        ),
        "#1c507e",
        navy,
        1,
    )
    line(cord([(5, 75), (35, 82), (48, 134), (67, 179), (76, 200)]), "#4fd8e0", 1.55)
    line(cord([(6, 157), (23, 180), (17, 242), (13, 310), (22, 325)]), "#4fd8e0", 1.55)
    for a, b in [(35, 82), (48, 134), (67, 179), (17, 242), (13, 310)]:
        dot(cx + sign * a, b, 3, white, teal)
    for k in range(5):
        line(
            cord([(1, 84 + k * 8), (19, 81 + k * 8), (25, 88 + k * 8), (18, 96 + k * 8)]), blue, 0.9
        )
    for k in range(5):
        line(cord([(74, 198), (69 + 3 * k, 212 - abs(k - 2) * 2)]), navy, 0.95)
    ax.add_patch(p.Ellipse((cx + sign * 10, 95), 16, 33, fc=light(red, 0.56), ec=red, lw=0.65))
for j in range(19):
    dot(cx, 68 + j * 5, 1.65, "#83cef4")
for j in range(10):
    dot(cx + 9 * cos(j * 2.4), 39 + 9 * sin(j * 2.4), 5, light(violet, 0.44), violet, 0.4)
dot(cx, 39, 6, light(violet, 0.62))
for j in range(4):
    box(254, 128 + j * 7, 30, 5, light(gold, 0.32), gold, 2)
for j, s in enumerate(
    [
        "Head and neck",
        "Neurology",
        "Abdomen",
        "Pelvis",
        "Skin",
        "Blood",
        "Pathology",
        "Ophthalmology",
        "Chest",
        "Heart",
        "Surgery",
        "Muscle",
        "Bone",
        "Microscopy",
    ]
):
    side = j // 7
    k = j % 7
    x, y = 5 + 363 * side, 6 + k * 50
    c = palette[j % 8]
    box(x, y, 165, 46, light(c, 0.19), c, 3, 0.8, True)
    text(x + 82, y + 8, s, 7.5, True, c)
    # Schematic study tiles, deliberately separated from actual clinical imagery.
    a0, b0 = x + 21, y + 28
    box(x + 4, y + 16, 34, 25, "#1b2633", r=1)
    if j % 3 == 0:
        for z in range(5):
            ax.add_patch(
                p.Ellipse(
                    (a0, b0),
                    27 - z * 4,
                    21 - z * 3,
                    angle=14,
                    fc=light(c, 0.35 + 0.13 * z),
                    ec=white,
                    lw=0.35,
                )
            )
        for z in [-1, 1]:
            ax.add_patch(p.Ellipse((a0 + 5 * z, b0), 6, 12, angle=z * 19, fc=ink))
    elif j % 3 == 1:
        for z in range(20):
            t = radians(z * 137.5)
            dot(
                a0 + 12 * cos(t) * (z / 20) ** 0.5,
                b0 + 9 * sin(t) * (z / 20) ** 0.5,
                1.7,
                light(c, 0.45 + 0.16 * (z % 4)),
                white,
                0.32,
            )
    else:
        for z in range(3):
            pts = [
                (a0 - 14 + n * 2, b0 - 6 + 6 * z + 2.1 * sin(n + z) + 1.2 * cos(2 * n))
                for n in range(15)
            ]
            line(pts, light(c, 0.58 + 0.13 * z), 0.8)
    box(a0 - 9, b0 - 7, 18, 14, "none", light(c, 0.35), 0.6, 0.46, True)
    text(
        x + 44,
        y + 22,
        ["Identify the region", "Locate the feature", "Compare both views"][j % 3],
        7,
        True,
        w=117,
        align="left",
    )
    tag(x + 44, y + 29, 115, 13, ["Image level", "Region level", "Contour level"][j % 3], c, 6.6)
    u = 170 if not side else 368
    v = [39, 49, 138, 179, 194, 227, 276, 36, 88, 104, 139, 187, 256, 316][j]
    a = cx + (1 if side else -1) * [13, 12, 19, 24, 65, 22, 17, 15, 19, 10, 13, 31, 19, 11][j]
    line([(u, y + 22), ((u + a) / 2, y + 22), ((u + a) / 2, v), (a, v)], grey, 0.74, True)
    dot(a, v, 2.1, c, white)
export()
