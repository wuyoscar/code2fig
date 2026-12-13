# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""An environment wheel between two toolbars.

DTAP · Fig. 2
https://arxiv.org/abs/2605.04808
The repeated app windows are newly drawn interface sketches.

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
blue, teal, gold, red = "#799bc7", "#1a8e76", "#cc8f59", "#e16d5e"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.78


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
canvas(292, 560)
for k, (y, c, labels) in enumerate(
    [
        (5, red, ["Environment", "Tool", "Skill", "Prompt"]),
        (252, gold, ["Red-team agent", "Injection skills", "Tool use", "Outcome check"]),
    ]
):
    box(5, y, 550, 35, light(c, 0.1), light(c, 0.55), 4, 0.8, True)
    for i, s in enumerate(labels):
        x = 20 + i * 134
        icon(x, y + 17, ["robot", "gear", "file", "lens"][i], c, 10)
        tag(x + 13, y + 6, 103, 23, s + (" injection" if not k else ""), c, 7.4)
for j, s in enumerate(
    ["OpenClaw", "Google ADK", "OpenAI Agents", "Claude Code", "LangChain", "Frameworks"]
):
    x = 10 + 91 * j
    icon(x + 8, 55, ["robot", "gear", "code"][j % 3], palette[j], 7)
    text(x + 20, 55, s, 7.25, True, align="left")
line([(5, 69), (555, 69)], grey, 0.8, True)
for j, s in enumerate(
    [
        "Health",
        "Service",
        "CRM",
        "Finance",
        "Windows",
        "macOS",
        "Files",
        "Commerce",
        "Telecom",
        "Travel",
        "HR",
        "Workflow",
        "Coding",
        "Legal",
    ]
):
    a = -119 + j * 360 / 14
    b = a + 360 / 14
    sector(280, 158, 45, 86, a, b, light(blue if j % 14 < 7 else gold, 0.13 + j % 3 * 0.055))
    radial(280, 158, 65, (a + b) / 2, s, 7.1)
    u = 280 + 86 * cos(radians((a + b) / 2))
    v = 158 + 86 * sin(radians((a + b) / 2))
    endpoint = 192 if u < 280 else 369
    line(
        [(u, v), (endpoint, v), (endpoint, 82 + round((v - 82) / 40) * 40)],
        light(grey, 0.55),
        0.6,
        True,
    )
    dot(u, v, 1.6, grey)
dot(280, 158, 44, light(blue, 0.08), light(blue, 0.46))
icon(280, 142, "robot", blue, 13)
text(280, 163, "DecodingTrust", 8, True)
text(280, 178, "Agent Platform\nDTAP", 7)
for j, s in enumerate(
    [
        "Mail",
        "Calendar",
        "Chat",
        "Payments",
        "Documents",
        "Issues",
        "Travel",
        "Search",
        "CRM",
        "Support",
        "Markets",
        "Reports",
        "Terminal",
        "Files",
        "Store",
        "Warehouse",
    ]
):
    x = (9 if j < 8 else 376) + (j % 2) * 89
    y = 76 + (j % 8 // 2) * 43
    window(
        x,
        y,
        83,
        32,
        [
            "doc",
            "sheet",
            "chat",
            "web",
            "doc",
            "code",
            "scene",
            "web",
            "web",
            "chat",
            "terminal",
            "sheet",
            "code",
            "doc",
            "shop",
            "sheet",
        ][j],
        palette[(j + j // 8 * 3) % 8],
    )
    glyph(x + 77, y + 30, j, palette[j % 8], 5)
    text(x + 42, y + 38, s, 6.45, True)
export()
