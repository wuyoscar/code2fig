# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""A radial taxonomy of design tasks.

BlenderWorld · Fig. 1
https://arxiv.org/abs/2610.23986
Outer branches and vector miniatures demonstrate grouping. Wedge sizes encode layout only.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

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
blue, teal, gold, red = "#527ba7", "#34847a", "#ae7831", "#b54137"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.98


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


def window(x, y, w, h, kind="web", c=blue):
    """Draw distinct interfaces, from the title bar down to individual marks."""

    def bar(a, b, d, e, col):
        box(x + a * w, y + b * h, d * w, e * h, col, r=0.12)

    def xy(a, b):
        return (x + a * w, y + b * h)

    dark = kind in ("code", "terminal")
    shadow(x, y, w, h, 1.7, 0.86)
    box(x, y, w, h, "#222531" if dark else white, light(grey, 0.48), 1.7, 0.52)
    bar(0.005, 0.01, 0.99, 0.115, "#363841" if dark else light(c, 0.17))
    for i, col in enumerate(["#fb5c59", "#f5bb37", "#2dba53"]):
        dot(*xy(0.04 + i * 0.045, 0.064), min(w * 0.014, h * 0.031), col)
    bar(0.23, 0.035, 0.55, 0.055, "#505666" if dark else white)
    for j in range(3):
        bar(0.86 + 0.038 * j, 0.05, 0.023, 0.025, light(grey, 0.72))
    if kind == "sheet":
        bar(0.01, 0.14, 0.98, 0.09, c)
        for i in range(11):
            bar(0.035 + i * 0.083, 0.17, 0.048, 0.023, white)
        for i in range(8):
            for j in range(6):
                a, b = 0.027 + j * 0.159, 0.258 + i * 0.089
                bar(a, b, 0.154, 0.083, light(c, 0.45 if not i else 0.07 + 0.05 * (i % 2)))
                if i < 6 or j < 2:
                    bar(
                        a + 0.012,
                        b + 0.025,
                        0.058 + ((i * 5 + j * 7) % 8) * 0.009,
                        0.014,
                        light(ink, 0.82),
                    )
        box(*xy(0.341, 0.52), w * 0.154, h * 0.086, "none", green, 0, 0.75)
    elif kind in ("web", "shop", "news", "store"):
        bar(0.015, 0.139, 0.97, 0.084, c)
        bar(0.051, 0.163, 0.19, 0.026, white)
        for j in range(4):
            bar(0.52 + j * 0.108, 0.168, 0.077, 0.017, white)
        bar(0.025, 0.25, 0.193, 0.681, light(c, 0.08))
        for i in range(8):
            dot(*xy(0.05, 0.29 + i * 0.081), 0.015 * h, c)
            bar(0.08, 0.28 + i * 0.081, 0.07 + (i % 3) * 0.02, 0.018, light(grey, 0.68))
        bar(0.25, 0.256, 0.728, 0.27, light(c, 0.82))
        for j in range(3):
            bar(0.284, 0.306 + j * 0.055, 0.19 + 0.034 * (j % 2), 0.021, white)
            dot(
                *xy(0.83 - 0.079 * j, 0.39),
                h * (0.117 - 0.026 * j),
                [light(c, 0.33), gold, white][j],
            )
        for i in range(4):
            a = 0.25 + 0.185 * i
            bar(a, 0.57, 0.166, 0.235, light(c, 0.105))
            col = [c, gold, pink, teal][i]
            if i % 2:
                box(*xy(a + 0.046, 0.598), w * 0.075, h * 0.174, col, r=0.7)
            else:
                dot(*xy(a + 0.083, 0.686), min(w * 0.066, h * 0.089), col)
            bar(a, 0.842, 0.13, 0.02, grey)
            bar(a, 0.9, 0.088, 0.018, col)
    elif kind == "chat":
        bar(0.01, 0.14, 0.24, 0.84, light(c, 0.13))
        for j in range(7):
            dot(*xy(0.057, 0.204 + 0.105 * j), h * 0.027, palette[j])
            bar(0.095, 0.193 + 0.105 * j, 0.118, 0.023, light(grey, 0.74))
        for i in range(4):
            a = 0.29 + i % 2 * 0.235
            bar(a, 0.18 + i * 0.166, 0.43, 0.13, light(c, 0.23 if i % 2 else 0.86))
            for j in range(2):
                bar(
                    a + 0.034,
                    0.216 + i * 0.166 + 0.041 * j,
                    0.32 - 0.09 * j,
                    0.017,
                    c if i % 2 else white,
                )
        box(*xy(0.294, 0.864), 0.65 * w, 0.084 * h, white, light(grey, 0.64), 0.7, 0.46)
        dot(*xy(0.91, 0.907), 0.03 * h, c)
    elif kind == "scene":
        bar(0.023, 0.16, 0.95, 0.80, light(c, 0.23))
        dot(*xy(0.74, 0.34), h * 0.11, "#f6b649")
        for i, col in enumerate([light(c, 0.52), light(c, 0.77), c]):
            a, b = 0.29 + i * 0.255, 0.31 + 0.102 * i
            poly(
                [
                    xy(0.03, 0.935),
                    xy(a - 0.14, b + 0.236),
                    xy(a, b),
                    xy(a + 0.16, b + 0.23),
                    xy(0.97, 0.935),
                ],
                col,
            )
            poly(
                [
                    xy(a - 0.08, b + 0.13),
                    xy(a, b),
                    xy(a + 0.096, b + 0.136),
                    xy(a + 0.02, b + 0.10),
                ],
                white,
            )
        for i in range(8):
            bar(0.07 + 0.11 * i, 0.90 + i % 2 * 0.025, 0.055, 0.012, light(c, 0.45))
    elif dark:
        bar(0.01, 0.144, 0.178, 0.834, "#303345")
        for i in range(9):
            bar(0.03, 0.17 + i * 0.087, 0.025, 0.035, palette[i % 8])
            bar(0.07, 0.18 + i * 0.087, 0.089, 0.015, "#8c96aa")
        for i in range(13):
            a = 0.23 + 0.045 * (i % 4)
            for j in range(3):
                d = 0.044 + 0.032 * ((i + 2 * j) % 4)
                bar(
                    a,
                    0.18 + 0.054 * i,
                    d,
                    0.017,
                    ["#92d6b8", "#f1bca3", "#cac9e8", "#96b2fe"][(i + j) % 4],
                )
                a += d + 0.035
        bar(0.21, 0.9, 0.75, 0.048, c)
    else:
        bar(0.012, 0.13, 0.975, 0.86, light(c, 0.11))
        for j in range(3):
            bar(0.043, 0.185 + j * 0.26, 0.16, 0.213, white)
            for k in range(4):
                bar(0.062, 0.208 + j * 0.26 + 0.044 * k, 0.097, 0.014, c)
        document(*xy(0.29, 0.16), 0.62 * w, 0.79 * h, c, "chart" if kind == "doc" else "photo")


def sector(x, y, r0, r1, a, b, c, edge=white):
    ax.add_patch(p.Wedge((x, y), r1, a, b, width=r1 - r0, fc=c, ec=edge, lw=0.8))


def radial(x, y, r, a, s, sz=7, c=ink, b=False):
    ang = a % 360
    rot = 180 - ang if 90 < ang < 270 else -ang
    text(x + r * cos(radians(a)), y + r * sin(radians(a)), s, sz, b, c, rot=rot)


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
canvas(328, 552)
cx, cy = 276, 161
branches = [
    ("Architecture\n& interiors", ["Interiors", "Urban", "Homes", "Industry", "Nature"], blue),
    ("Product &\nmaterial", ["3D print", "Product", "Furniture", "Glass"], violet),
    ("Nature", ["Scenes"], teal),
    ("Vehicles", ["Vehicles"], cyan),
    ("Science", ["Plots", "Data vis."], "#6878a8"),
    ("Character", ["Creature", "Animals"], pink),
    ("Games", ["Props", "Game"], "#848e32"),
    ("Rendering", ["Physics", "Lighting"], "#894e91"),
    ("Animation", ["Motion art"], red),
]
n = sum(len(g) for _, g, _ in branches)
a = -197
for j, (name, leaves, c) in enumerate(branches):
    end = a + 360 * len(leaves) / n
    sector(cx, cy, 35, 88, a, end, light(c, 0.52))
    radial(cx, cy, 61, (a + end) / 2, name, 7.3, ink, True)
    for k, s in enumerate(leaves):
        b = a + 360 / n
        outer = 123 + ((j * 7 + k * 13) % 16)
        sector(cx, cy, 88, outer, a, b, light(c, 0.31))
        radial(cx, cy, (88 + outer) / 2, (a + b) / 2, s, 6.6)
        a = b
dot(cx, cy, 34, "#fafafa")
icon(cx, cy - 10, "gear", gold, 11)
text(cx, cy + 6, "BlenderWorld", 7.4, True)
text(cx, cy + 17, "223 tasks", 6.7)
for j, (x, y, s, t, c) in enumerate(
    [
        (6, 7, "Spaces & environments", "Interior / Alpine scene", blue),
        (6, 171, "Characters & creatures", "Character / Rigging", pink),
        (418, 7, "Design & engineering", "Product / Glass", violet),
        (418, 171, "Motion & visual story", "Walk / Camera", gold),
    ]
):
    a = radians([222, 136, 313, 45][j])
    ux, uy = cx + 124 * cos(a), cy + 124 * sin(a)
    curve(x + 64, y + 7, ux, uy, light(c, 0.67), 0.8)
    dot(ux, uy, 2.2, c, white)
    box(x, y, 128, 148, white, light(c, 0.57), 4)
    text(x + 64, y + 10, s, 7.5, True, c, 121)
    text(x + 64, y + 23, t, 6.85)
    for k in range(4):
        u = x + 5 + 60 * (k % 2)
        v = y + 34 + 55 * (k // 2)
        box(u, v, 57, 51, light(c, 0.08), light(c, 0.33), 2)
        if j == 0:
            if k < 2:
                # A one-point perspective room and two display panels.
                poly(
                    [(u + 2, v + 2), (u + 55, v + 2), (u + 43, v + 11), (u + 14, v + 11)],
                    light(c, 0.21),
                )
                poly(
                    [(u + 2, v + 2), (u + 14, v + 11), (u + 14, v + 29), (u + 2, v + 39)],
                    light(c, 0.48),
                )
                poly(
                    [(u + 43, v + 11), (u + 55, v + 2), (u + 55, v + 39), (u + 43, v + 29)],
                    light(c, 0.63),
                )
                poly(
                    [(u + 2, v + 39), (u + 14, v + 29), (u + 43, v + 29), (u + 55, v + 39)],
                    light(c, 0.32),
                )
                box(u + 14, v + 11, 29, 18, ink, r=0)
                for z in [0, 1]:
                    box(u + 16 + 14 * z, v + 13, 11, 13, [teal, gold][k], r=0.5)
                    for n in range(4):
                        box(u + 18 + 14 * z, v + 15 + n * 2, 6 - n % 2, 1, white, r=0.1)
                for n in range(4):
                    line([(u + 5 + n * 16, v + 38), (u + 15 + n * 9, v + 30)], white, 0.6)
            else:
                window(u + 2, v + 2, 52, 37, "scene", blue if k == 2 else gold)
        elif j == 3:
            window(u + 2, v + 2, 52, 37, "scene", teal if k < 2 else gold)
            a0, b0 = u + 16 + (k % 2) * 15, v + 28
            if k < 2:
                for a in (-5, 4):
                    line([(a0 + a, b0), (a0 + a + (2 if k else -2), b0 + 6)], ink, 2.6)
                ax.add_patch(p.Ellipse((a0, b0), 18, 9, fc="#654e43", ec=ink, lw=0.55))
                dot(a0 + 9, b0 - 3, 4, "#715b48", ink, 0.5)
                dot(a0 + 9, b0 - 4, 0.65, white)
            else:
                box(a0 - 8, b0 - 4, 21, 7, red, ink, 1.6)
                box(a0 - 4, b0 - 7, 10, 5, light(blue, 0.35), ink, 1)
                for a in (-4, 9):
                    dot(a0 + a, b0 + 3, 2.65, ink)
        elif j == 1:
            if k < 2:
                icon(u + 28, v + 21, "user" if not k else "robot", c, 16)
            else:
                for dx in [-1, 1]:
                    line(
                        [
                            (u + 28, v + 16),
                            (u + 28 + dx * 10, v + 18),
                            (u + 28 + dx * 15, v + 12 + 4 * (k - 2)),
                        ],
                        ink,
                        1.7,
                    )
                    line([(u + 28, v + 16), (u + 28, v + 25), (u + 28 + dx * 6, v + 36)], ink, 1.6)
                    for a0, b0 in [(28, 16), (28, 25), (28 + dx * 10, 18), (28 + dx * 6, 36)]:
                        dot(u + a0, v + b0, 1.8, c)
                dot(u + 28, v + 10, 4, light(c, 0.34), c)
        elif k < 2:
            for z in [2, 1, 0]:
                a0, b0 = u + 29, v + 14 + z * (6 + k)
                poly(
                    [(a0 - 21, b0), (a0, b0 - 9), (a0 + 21, b0), (a0, b0 + 9)],
                    light(c, 0.22 + 0.26 * z),
                    c,
                )
                dot(a0, b0, 2.2, white, c)
        else:
            for a0 in [u + 20, u + 35]:
                line([(a0, v + 22), (a0, v + 33)], c)
                line([(a0 - 5, v + 34), (a0 + 5, v + 34)], c)
                poly(
                    [
                        (a0 - 7, v + 7),
                        (a0 - 5, v + 19),
                        (a0, v + 23),
                        (a0 + 5, v + 19),
                        (a0 + 7, v + 7),
                    ],
                    light(c, 0.16),
                    c,
                )
                poly(
                    [
                        (a0 - 5, v + 14),
                        (a0 - 4, v + 19),
                        (a0, v + 22),
                        (a0 + 4, v + 19),
                        (a0 + 5, v + 14),
                    ],
                    gold if k == 2 else red,
                )
        text(u + 28, v + 46, ["Input", "Output", "View A", "View B"][k], 6.35)
export()
