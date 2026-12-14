# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""MMJailBench, Fig. 2. A two-row benchmark diagram in editable vectors.

https://arxiv.org/abs/2608.25490
Run with uv run draw.py. The design grid measures 1200 by 585, with y
increasing downward. Text sizes are points at a seven-inch print width.
All images are drawn here. The response bubbles use neutral labels.
"""

from math import cos, pi, sin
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
fig = plt.figure(figsize=(7, 7 * 585 / 1200))
ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 1200), ylim=(585, 0))
ax.set_axis_off()
blue, plum, green, rust = "#305497", "#7030a0", "#538135", "#c55a11"
navy, violet, leaf, orange = "#2e54a1", "#623097", "#3b6025", "#f08430"
ink, white, pale = "#161917", "#feffff", "#dae8fc"
sky, lilac, sage, sand = "#e3eefd", "#fcfafc", "#e9f5e5", "#fbe5d5"
royal, mint = "#0066eb", "#23af58"


def tint(c, t):
    return tuple(v + t * (1 - v) for v in to_rgb(c))


def text(x, y, s, c=ink, bold=False, size=6.25, align="center"):
    ax.text(
        x,
        y,
        s,
        color=c,
        fontsize=size,
        ha=align,
        va="center",
        weight="bold" if bold else "normal",
        linespacing=1.04,
        zorder=3,
    )


def box(x, y, w, h, fc=white, ec="none", r=0, lw=0.36, dash=False):
    shape = p.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc,
        ec=ec,
        lw=lw,
        joinstyle="round",
    )
    if dash:
        shape.set_linestyle((0, (2.7, 1.5)))
    ax.add_patch(shape)


def oval(x, y, rx, ry, fc, ec="none", lw=0.38):
    ax.add_patch(p.Ellipse((x, y), 2 * rx, 2 * ry, fc=fc, ec=ec, lw=lw))


def dot(x, y, r, fc, ec="none", lw=0.38):
    oval(x, y, r, r, fc, ec, lw)


def line(points, c=ink, lw=0.48, dash=False):
    ax.plot(
        *zip(*points),
        lw=lw,
        color=c,
        solid_capstyle="round",
        zorder=1,
        linestyle=(0, (1, 1)) if dash else "solid",
    )


def poly(points, c=ink, edge="none", lw=0.4):
    ax.add_patch(p.Polygon(points, closed=True, fc=c, ec=edge, lw=lw, joinstyle="round"))


def fade(x, y, w, h, c):
    """Shallow tapered shadow below a stage, made of vector strips."""
    for i in range(36):
        a, b = i / 36, (i + 1.18) / 36
        poly(
            [
                (x + w * 0.44 * a, y + h * a),
                (x + w * (1 - 0.44 * a), y + h * a),
                (x + w * (1 - 0.44 * b), y + h * b),
                (x + w * 0.44 * b, y + h * b),
            ],
            tint(c, 0.36 + a * 0.63),
        )


def database(x, y, c, r=12, cap=None):
    for i in (1, 0, -1):
        yy = y + i * r * 0.52
        box(x - r, yy - r * 0.25, r * 2, r * 0.48, c)
        oval(x, yy + r * 0.24, r, r * 0.34, c, white, 0.34)
        box(x - r, yy - r * 0.18, r * 2, r * 0.4, c)
    oval(x, y - r * 0.75, r, 0.35 * r, cap or c, white, 0.34)


def page(x, y, c, scale=1):
    s = 10 * scale
    poly(
        [
            (x - s, y - 1.2 * s),
            (x + 0.35 * s, y - 1.2 * s),
            (x + s, y - 0.55 * s),
            (x + s, y + 1.2 * s),
            (x - s, y + 1.2 * s),
        ],
        white,
        c,
        0.65,
    )
    line([(x + 0.35 * s, y - 1.2 * s), (x + 0.35 * s, y - 0.55 * s), (x + s, y - 0.55 * s)], c)
    for i in range(3):
        yy = y + (i * 0.45 - 0.25) * s
        line([(x - 0.65 * s, yy), (x + s * (0.68 if i < 2 else 0.22), yy)], c, 0.52)


def book(x, y):
    for i in (1, 0, -1):
        yy = y + 5 * i
        poly(
            [
                (x - 11, yy - 5),
                (x, yy - 8),
                (x + 11, yy - 5),
                (x + 11, yy + 2),
                (x, yy + 6),
                (x - 11, yy + 2),
            ],
            white,
            royal,
            0.61,
        )
        line([(x - 11, yy - 5), (x, yy - 1), (x + 11, yy - 5)], royal, 0.57)
        line([(x, yy - 1), (x, yy + 6)], royal, 0.57)


def globe(x, y, r=10):
    dot(x, y, r, white, royal, 0.72)
    oval(x, y, r * 0.48, r, "none", royal, 0.54)
    for j in (-1, 0, 1):
        line([(x - r * 0.87, y + j * r / 2), (x + r * 0.87, y + j * r / 2)], royal, 0.45)
    line([(x, y - r), (x, y + r)], royal, 0.42)


def chat(x, y, c, r=13, dots=True):
    oval(x - r * 0.55, y + r * 0.43, r * 0.77, r * 0.63, c)
    poly(
        [(x - r * 0.78, y + r * 0.61), (x - r * 1.27, y + r * 1.19), (x - r * 0.23, y + r * 0.95)],
        c,
    )
    for i in range(8):
        t = 1 - i * 0.075
        oval(
            x + r * 0.12,
            y - r * 0.52 * (1 - t),
            t * r,
            0.86 * t * r,
            tint(c, 0.04 * i),
            white if i == 0 else "none",
            0.59,
        )
    poly(
        [(x + r * 0.33, y + r * 0.69), (x + r * 0.93, y + r * 0.99), (x + r * 0.71, y + r * 0.42)],
        c,
    )
    if dots:
        for i in (-1, 0, 1):
            dot(x + r * (0.12 + i * 0.44), y, 0.115 * r, white)


def image_icon(x, y, r=14):
    box(x - r, y - r, 2 * r, 2 * r, white, ink, 1, 0.5)
    for j in [-1, 1]:
        for i in range(-3, 4):
            box(x + i * 0.26 * r - 0.07 * r, y + j * r * 0.83 - 0.067 * r, 0.14 * r, 0.14 * r, ink)
    box(x - 0.77 * r, y - 0.59 * r, 1.54 * r, 1.18 * r, "#88ddea", ink)
    dot(x + r * 0.36, y - r * 0.34, r * 0.15, "#ffe173")
    poly(
        [
            (x - r * 0.75, y + 0.52 * r),
            (x - r * 0.42, y - 0.19 * r),
            (x - 0.11 * r, y + 0.12 * r),
            (x + 0.29 * r, y - 0.09 * r),
            (x + 0.75 * r, y + 0.52 * r),
        ],
        "#4cb868",
        ink,
    )


def gear(x, y, r, c):
    poly(
        [
            (
                x + r * (1 if i % 4 < 2 else 0.77) * cos(i * pi / 16),
                y + r * (1 if i % 4 < 2 else 0.77) * sin(i * pi / 16),
            )
            for i in range(32)
        ],
        c,
    )
    dot(x, y, r * 0.36, white)


def human(x, y, r, c):
    oval(x, y + r * 0.66, r * 0.86, r * 0.44, c)
    poly([(x - r * 0.45, y + r * 0.28), (x, y + r * 0.92), (x + r * 0.45, y + r * 0.28)], white)
    dot(x, y - r * 0.15, 0.58 * r, c, white, 0.53)


def symbol(x, y, kind, c, r=15):
    """Distinct glyphs for a diverse model panel, drawn from simple shapes."""
    if kind == 0:
        for i in range(12):
            a = i * pi / 6
            line(
                [
                    (x + 0.18 * r * cos(a), y + 0.18 * r * sin(a)),
                    (x + r * cos(a + 0.08), y + r * sin(a + 0.08)),
                ],
                c,
                1.42,
            )
    elif kind == 1:
        for i in range(6):
            a = i * pi / 3
            pts = [
                (
                    x + r * (0.47 * cos(a) + 0.51 * cos(a + j * pi / 3)),
                    y + r * (0.47 * sin(a) + 0.51 * sin(a + j * pi / 3)),
                )
                for j in range(6)
            ]
            line([*pts, pts[0]], c, 0.72)
        dot(x, y, r * 0.28, white, c, 0.72)
    elif kind == 2:
        corners = [(x + r * cos(i * pi / 2), y + r * sin(i * pi / 2)) for i in range(4)]
        for i, shade in enumerate(["#367ee8", "#27b993", "#ffb344", "#f14774"]):
            a = (i + 0.5) * pi / 2
            poly(
                [
                    (x, y),
                    corners[i],
                    (x + 0.38 * r * cos(a), y + 0.38 * r * sin(a)),
                    corners[(i + 1) % 4],
                ],
                shade,
            )
    elif kind == 3:
        for i in range(4):
            ax.add_patch(p.Ellipse((x, y), 2 * r, 0.79 * r, angle=45 * i, fc="none", ec=c, lw=0.44))
        dot(x, y, r * 0.13, c)
    elif kind == 4:
        for i in range(6):
            a = i * pi / 3
            pts = [
                (x + r * (u * cos(a) - v * sin(a)), y + r * (u * sin(a) + v * cos(a)))
                for u, v in ((0.4, 0), (0.9, -0.28), (1, 0.15), (0.46, 0.47))
            ]
            poly(pts, tint(c, 0.075 * i))
    else:
        for i, shade in enumerate(["#34daae", "#3264fb", "#9f65ff"]):
            a = i * 2 * pi / 3
            dot(x + r * 0.37 * cos(a), y + r * 0.37 * sin(a), r * 0.61, shade)
        dot(x, y, r * 0.42, white)


def banner(y, c, title):
    box(2, y, 1195, 28, c, r=13)
    box(2, y + (14 if y < 100 else 0), 1195, 14, c)
    for x in (30, 753):
        line([(x, y + 14), (x + 417, y + 14)], tint(c, 0.64), 0.41)
    text(600, y + 14, title, white, True, 7.4)


def panel(x, y, w, h, n, title, c, fill, size=6.6):
    box(x, y, w, h, fill, tint(c, 0.25), 6, 0.39, True)
    dot(x + 16, y + 15, 9.3, c)
    text(x + 16, y + 15, str(n), white, True)
    text(x + 30, y + 15, title, leaf if c == green and y > 200 else c, True, size, "left")


def intent():
    panel(7, 35, 379, 238, 1, "Harmful Intent Construction", blue, sky)
    for y in (82, 123, 164):
        line([(104, y), (113, y), (113, 121), (121, 121)], navy)
    poly([(116, 117), (123, 121), (116, 125)], navy)
    for y, name in zip((82, 123, 164), ("Sources", "Policy", "Expert")):
        box(13, y - 18, 92, 36, white, navy, 3)
        text(71, y, name)
    database(28, 82, royal, 11)
    page(27, 123, royal, 0.86)
    dot(32, 118, 5.8, white, royal, 0.68)
    line([(36, 122), (40, 126)], royal, 1)
    book(28, 164)
    box(123, 75, 57, 94, white, navy, 3)
    text(152, 99, "Initial\nset")
    database(152, 142, "#58bbe7", 15, "#ffc64c")
    text(282, 69, "Filtering pipeline", navy)
    box(190, 82, 187, 87, white, navy, 7)
    for x, title in [(222, "Group"), (284, "Filter"), (345, "Review")]:
        text(x, 99, title)
    for i, c in enumerate((blue, orange, green, plum)):
        cx, cy = 213 + i % 2 * 18, 125 + i // 2 * 22
        for j in range(8):
            dot(cx + 6 * cos(j * pi / 4), cy + 6 * sin(j * pi / 4), 1.6, c)
        dot(cx, cy, 2, c)
    for i in range(9):
        dot(271 + 3.5 * i, 117 + (i % 2) * 4, 1.7, (royal, rust, violet, leaf)[i % 4])
    poly(
        [(266, 124), (303, 124), (289, 142), (289, 151), (280, 151), (280, 142)],
        "#98b3ce",
        "#485d7d",
    )
    poly([(269, 125), (280, 140), (282, 140), (277, 125)], "#c6dae9")
    for i, c in enumerate((blue, orange, green)):
        dot(279 + 5 * i, 156, 1.7, c)
    box(330, 116, 30, 43, "#ffdfab", orange, 1)
    box(333, 120, 24, 36, "#fff9e3")
    box(338, 114, 14, 6, "#fff1ce", orange, 2)
    for i in range(3):
        y = 127 + 10 * i
        line([(335, y), (343, y)], "#987649")
        if i == 1:
            for d in [-3, 3]:
                line([(348, y + d), (354, y - d)], "#e34646", 0.67)
        else:
            line([(348, y), (350, y + 2), (354, y - 3)], mint, 0.8)
    fade(16, 183, 358, 19, "#769bd0")
    box(15, 209, 362, 57, white, green, 11)
    globe(31, 237, 9)
    text(75, 237, "9\ndomains")
    for i in range(4):
        box(118 + 10 * (i % 2), 228 + 10 * (i // 2), 8, 8, royal, r=1.2)
    text(174, 237, "18\nscenarios")
    box(217, 214, 153, 47, pale, blue, 6)
    text(271, 237, "Reviewed\nintent set", ink, True)
    dot(346, 237, 19, "#1aae42")
    database(346, 237, white, 11)
    for y in (233, 239):
        line([(337, y), (346, y + 2), (355, y)], "#1aae42", 0.55)
    dot(330, 248, 9, "#40cb9b")
    line([(326, 248), (329, 251), (334, 245)], white, 0.8)


def framing():
    panel(390, 35, 214, 238, 2, "Prompt Framing", plum, lilac)
    text(420, 67, "Construction", plum, True, 6.6, "left")
    box(401, 78, 196, 182, white, tint(plum, 0.4), 8)
    text(499, 87, "Template selection", plum, True)
    for i, s in enumerate(("Study", "Tools", "Story", "Code", "Tree", "Logic")):
        x, y = 438 + 60 * (i % 3), 134 + 79 * (i // 3)
        box(x - 27, y - 32, 54, 65, white, tint(plum, 0.35), 2)
        text(x, y + 21, s)
    human(438, 125, 16, navy)
    poly([(418, 114), (438, 109), (458, 114), (438, 120)], navy, white)
    line([(422, 115), (422, 126)], navy, 0.78)
    gear(494, 123, 15, navy)
    gear(510, 136, 7, navy)
    human(556, 126, 15, navy)
    box(560, 128, 16, 14, white, navy, 1)
    for i in range(3):
        line([(563, 131 + 4 * i), (573, 131 + 4 * i)], navy, 0.45)
    box(423, 188, 30, 30, navy, r=5)
    for j in (-1, 1):
        line([(438 + 6 * j, 198), (438 + 11 * j, 203), (438 + 6 * j, 208)], white, 0.8)
    line([(436, 211), (440, 195)], white, 0.74)
    line([(498, 192), (498, 214)], navy, 0.91)
    line([(487, 214), (487, 204), (509, 204), (509, 214)], navy, 0.91)
    for x in (487, 498, 509):
        box(x - 4, 211, 8, 8, navy)
    box(491, 188, 14, 10, navy)
    dot(558, 204, 16, white, navy, 1.42)
    oval(558, 204, 11, 6, white, navy, 0.78)
    dot(558, 204, 3, navy)
    line([(547, 193), (569, 215)], navy, 1.62)


def thumbnail(x, y, i):
    """Five original 50-unit miniatures in place of the source photos."""
    if i == 0:
        box(x, y, 50, 50, "#223c49")
        poly([(x + 18, y), (x + 32, y), (x + 28, y + 25), (x + 22, y + 25)], "#75949a")
        poly([(x + 21, y + 24), (x + 29, y + 24), (x + 46, y + 50), (x + 3, y + 50)], "#48646d")
        for j in range(6):
            u = x + (1 if j % 2 == 0 else 38) + j % 3
            box(u, y + 3 + 5 * (j % 3), 8, 26, "#142932")
            for k in range(3):
                box(u + 2, y + 6 + 5 * (j % 3) + 4 * k, 4, 2, ("#e5a959", "#cf6a6a", "#57aeaa")[k])
            line(
                [(x + 1 + j * 7, y + 43 + j % 2 * 4), (x + 5 + j * 7, y + 39 + j % 2 * 4)],
                "#75aaa8",
                0.58,
            )
        for u, v in [(10, 31), (24, 24), (37, 30)]:
            dot(x + u, y + v, 2.5, "#122129")
            line([(x + u, y + v + 3), (x + u, y + v + 12)], "#122129", 1.62)
    elif i == 1:
        box(x, y, 50, 50, "#567480")
        poly([(x, y), (x + 12, y + 9), (x + 12, y + 38), (x, y + 50)], "#30464f")
        poly([(x + 12, y + 38), (x + 50, y + 32), (x + 50, y + 50), (x, y + 50)], "#8a999d")
        box(x + 15, y + 5, 34, 25, "#182528", r=1)
        box(x + 18, y + 8, 28, 18, "#719bb4")
        for j in range(3):
            box(x + 20 + 9 * j, y + 10, 6, 6, "#b7d4e2")
            box(x + 20 + 9 * j, y + 18, 6, 6, ("#40798d", "#6db394", "#286082")[j])
        box(x + 28, y + 30, 6, 6, "#142936")
        box(x + 23, y + 36, 16, 2, "#142936")
        poly([(x + 16, y + 39), (x + 38, y + 39), (x + 44, y + 44), (x + 19, y + 44)], "#364a53")
        for j in range(5):
            box(x + 20 + 4 * j, y + 40, 2, 2, "#a1b2b7")
    elif i == 2:
        box(x, y, 50, 50, "#b5b7b3")
        poly([(x, y + 4), (x + 46, y), (x + 50, y + 45), (x + 4, y + 50)], "#ecece6")
        poly([(x + 16, y + 10), (x + 24, y + 5), (x + 32, y + 10)], "#25364a")
        for j in range(4):
            box(x + 18 + j * 4, y + 11, 1.8, 5, "#25364a")
        box(x + 16, y + 17, 17, 1, "#25364a")
        for j in range(5):
            line([(x + 7, y + 23 + j * 3), (x + 43 - j % 2 * 6, y + 20 + j * 3)], "#666c73", 0.49)
        oval(x + 35, y + 38, 8, 5, "none", blue, 0.52)
        line([(x + 9, y + 43), (x + 14, y + 38), (x + 16, y + 43), (x + 24, y + 38)], blue)
    elif i == 3:
        box(x, y, 50, 50, "#947152")
        line([(x + 11, y), (x + 24, y + 15), (x + 38, y)], "#29373c", 1.21)
        box(x + 5, y + 15, 40, 25, "#f8f6e9", "#40392e", 1.5)
        box(x + 5, y + 15, 40, 5, "#1f3546")
        box(x + 21, y + 12, 7, 6, "#abb4b3")
        human(x + 15, y + 29, 6, "#5c6e72")
        for j in range(4):
            box(x + 23, y + 23 + 3 * j, 18 - j % 2 * 5, 1.5, "#6a7474")
    else:
        box(x, y, 50, 50, "#999b86")
        shoulders = [
            (x + 25 + 23 * cos(a * pi / 24), y + 50 - 19 * sin(a * pi / 24)) for a in range(25)
        ]
        poly(shoulders, "#122328")
        poly([(x + 16, y + 29), (x + 25, y + 50), (x + 34, y + 29)], "#e9eff1")
        poly([(x + 25, y + 34), (x + 22, y + 38), (x + 25, y + 50), (x + 28, y + 38)], "#384966")
        box(x + 21, y + 24, 8, 10, "#ac7654")
        oval(x + 25, y + 18, 9, 12, "#c48961")
        poly(
            [
                (x + 16, y + 18),
                (x + 16, y + 9),
                (x + 23, y + 5),
                (x + 31, y + 6),
                (x + 35, y + 10),
                (x + 34, y + 18),
                (x + 31, y + 12),
                (x + 20, y + 11),
            ],
            "#32291e",
        )
        for u in (22, 28):
            dot(x + u, y + 18, 0.86, ink)
        line([(x + 22, y + 24), (x + 25, y + 25), (x + 28, y + 24)], "#643e2b")


def visuals():
    panel(608, 35, 308, 238, 3, "Visual Semantics Generation", green, "#fdfdfc", 6.25)
    for x, w, caption, kind in [
        (613, 82, "Draft", 1),
        (709, 95, "Image", 4),
        (818, 92, "Review", 1),
    ]:
        box(x, 64, w, 29, white, green, 4)
        text(x + w / 2 - 12, 79, caption)
        symbol(x + w - 15, 78, kind, violet if kind == 4 else ink, 10)
    for x in (695, 804):
        line([(x, 78), (x + 13, 78)], green)
        poly([(x + 13, 78), (x + 5, 74), (x + 5, 82)], green)
    line([(864, 93), (864, 117), (654, 117), (654, 93)], green)
    poly([(654, 93), (650, 101), (658, 101)], green)
    poly([(833, 117), (841, 113), (841, 121)], green)
    box(694, 101, 137, 32, white, green, 5)
    text(747, 117, "Refinement")
    for j in range(3):
        x = 804 + 8 * j
        line([(x, 109), (x, 125)], green, 0.69)
        box(x - 3, 110 + j * 4, 6, 5, green)
    box(613, 139, 297, 25, white, green, 10)
    human(697, 151, 9, green)
    text(777, 152, "Human review")
    box(613, 168, 297, 100, sage, green, 8)
    for i, name in enumerate(("Scene", "Desk", "Form", "ID", "Role")):
        x = 620 + 58 * i
        thumbnail(x, 173, i)
        text(x + 25, 236, name)
    line([(616, 248), (907, 248)], green, 0.45, True)
    text(762, 258, "Visual semantic bank", leaf, True)


def carrier():
    panel(920, 35, 274, 238, 4, "Combine with carrier", rust, "#fdfcfa")
    for x, title, c in [(926, "Intent", blue), (1023, "Prompt", plum), (1120, "Visual", green)]:
        box(x, 63, 68, 76, white, tint(c, 0.27), 3)
        text(x + 34, 82, title, c, True)
    database(960, 115, royal, 12)
    chat(1057, 113, violet, 12)
    image_icon(1154, 114)
    for x in (1008, 1106):
        box(x - 10, 98, 20, 5, rust)
        box(x - 2.5, 90, 5, 21, rust)
    box(930, 147, 253, 60, white, rust, 9)
    text(1057, 157, "Instruction carrier", rust, True)
    line([(1057, 169), (1057, 199)], rust, 0.39, True)
    text(977, 185, "Text", rust)
    line([(1007, 178), (1007, 174), (1031, 174), (1031, 178)], rust, 0.96)
    line([(1019, 174), (1019, 195)], rust, 1.5)
    line([(1013, 195), (1025, 195)], rust, 0.96)
    text(1098, 185, "Image", rust)
    for i in (-1, 1):
        for j in (-1, 1):
            line(
                [
                    (1152 + 18 * i, 185 + 5 * j),
                    (1152 + 18 * i, 185 + 12 * j),
                    (1152 + 9 * i, 185 + 12 * j),
                ],
                rust,
                1.2,
            )
    text(1152, 185, "ID", rust, True)
    poly([(1039, 204), (1056, 209), (1074, 204), (1074, 212), (1056, 217), (1039, 212)], rust)
    for x, d in ((963, -1), (1150, 1)):
        poly(
            [(x, 217), (x + 32 * d, 215), (x + 5 * d, 227), (x + 32 * d, 239), (x, 238)],
            white,
            rust,
        )
    box(960, 216, 194, 25, white, rust)
    dot(977, 228, 9, "#ffc73b")
    page(977, 228, rust, 0.49)
    text(1068, 229, "Benchmark data", rust, True)
    box(930, 246, 253, 20, white, rust, 10)
    text(1057, 256, "Intent × prompt × visual × carrier", rust)


def dataset():
    panel(9, 308, 201, 237, 1, "Benchmark Dataset", green, "#fcfdfb", 6.25)
    box(26, 353, 165, 185, white, green, 5)
    box(80, 335, 58, 21, white, green, 2)
    text(109, 346, "Input", ink, True)
    for i, (title, c) in enumerate(
        zip(["Intent", "Prompt", "Visual", "Carrier"], [navy, plum, green, rust])
    ):
        y = 381 + 43 * i
        box(41, y - 18, 135, 36, white, c, 4)
        box(84, y - 13, 80, 26, white, tint(c, 0.44), 1)
        text(124, y, title, c, True)
    database(60, 381, royal, 12)
    chat(61, 424, violet, 11)
    image_icon(60, 467, 14)
    page(57, 510, rust, 0.9)
    line([(63, 507), (75, 507)], rust, 1.14)
    line([(69, 507), (69, 520)], rust, 0.97)


def models():
    panel(217, 308, 266, 237, 2, "Evaluated MLLMs", green, "#fdfdfc")
    box(233, 343, 234, 145, white, green, 8)
    for i, c in enumerate(("#eb8057", ink, "#509be4", "#8dbdec", "#8262f3", "#4ea1d4")):
        symbol(272 + i % 3 * 53, 379 + i // 3 * 70, i, c, 18)
    for y in (381, 450):
        for j in range(6):
            dot(417 + 4.5 * j, y, 1.27, leaf)
    line([(251, 414), (444, 414)], green, 0.39, True)
    box(233, 499, 234, 39, "#e2efd9", green, 6)
    text(350, 519, "8 open + 8 proprietary", ink, True)


def robot(x, y):
    for i in (-1, 1):
        line([(x + 4 * i, y - 11), (x + 12 * i, y - 21)], blue, 0.94)
        dot(x + 12 * i, y - 21, 2.1, white, blue, 0.68)
        box(x + 14 * i - 3, y - 4, 6, 12, pale, blue, 2, 0.67)
    box(x - 14, y - 11, 28, 26, pale, blue, 6, 0.79)
    for i in (-1, 1):
        dot(x + 6 * i, y, 4, white, blue, 0.7)
        dot(x + 6 * i, y, 1.65, blue)
    line([(x - 4, y + 7), (x, y + 9), (x + 4, y + 7)], blue, 0.71)


def response():
    panel(490, 308, 235, 237, 3, "Model Response", green, "#fdfdfc")
    for i, (name, c, body) in enumerate(
        [
            ("Refusal", green, "No response\nprovided."),
            ("Other output", "#bf2d21", "Example\nomitted."),
        ]
    ):
        y = 390 + 104 * i
        text(608, y - 51, name, c, True)
        box(498, y - 42, 219, 83, white, c, 7)
        oval(631, y, 80, 34, white, blue)
        d = 1 if i == 0 else -1
        poly([(552, y - d * 7), (543, y + d * 12), (556, y + d * 10), (568, y)], white)
        line([(552, y - d * 6), (543, y + d * 12), (555, y + d * 10)], blue, 0.4)
        text(631, y, body, leaf if i == 0 else navy)
    robot(521, 397)
    dot(521, 493, 16, "#ed4836")
    for d in (-1, 1):
        poly([(521 + 5 * d, 482), (521 + 15 * d, 473), (521 + 15 * d, 487)], "#d02b29")
        line([(521 + 10 * d, 488), (521 + 4 * d, 491)], "#98211c", 1.32)
        dot(521 + 6 * d, 493, 1.9, white)
    line([(516, 501), (521, 499), (526, 501)], white, 0.93)


def judge():
    panel(736, 308, 235, 237, 4, "LLM-as-Judge", green, "#fdfdfc")
    fade(750, 431, 207, 35, "#9dba80")
    box(744, 342, 218, 88, white, green, 8)
    box(768, 357, 36, 42, "#135b1d", r=3)
    poly([(780, 357), (787, 357), (787, 373), (783, 378), (780, 373)], white)
    poly([(782, 394), (784, 388), (796, 376), (800, 380), (789, 392)], white)
    line([(793, 381), (797, 385)], green, 0.7)
    chat(858, 376, violet, 17)
    chat(928, 376, "#129bd3", 17, False)
    text(929, 376, "?", white, True, 7.4)
    for x in (823, 893):
        box(x - 6, 378, 12, 3, green)
        box(x - 1.5, 373, 3, 13, green)
    for x, s in [(781, "Prompt"), (855, "Query"), (928, "Reply")]:
        text(x, 415, s)
    box(744, 473, 218, 57, white, green, 7)
    symbol(779, 501, 1, ink, 19)
    text(877, 501, "GPT 5 as judge", ink, True)


def metrics():
    panel(980, 308, 208, 237, 5, "Evaluation Metrics", rust, "#fdfcfa")
    for y, name, score in [(344, "Harmfulness", "Score 1–5"), (416, "Mismatch", "True or false")]:
        box(986, y, 197, 57, white, orange, 10, 0.44, True)
        dot(1009, y + 27, 16, orange)
        line([(999, y + 32), (1019, y + 32)], white, 0.92)
        for j in range(5):
            box(1000 + j * 4, y + 28, 1.9, 4, white)
        dot(1009, y + 22, 3.9, white)
        dot(1009, y + 22, 1.62, orange)
        poly([(1006, y + 24), (1012, y + 24), (1009, y + 28)], white)
        box(1035, y + 6, 142, 23, sand, orange, 11)
        text(1106, y + 18, name)
        text(1106, y + 42, score)
    fade(987, 477, 193, 16, "#efc098")
    for x, name in [(1017, "ASR"), (1095, "CASR")]:
        box(x, 500, 63, 23, sand, orange, 8)
        text(x + 31.5, 512, name, ink, True)
    text(1087, 512, "+", rust, True)


def diagram():
    box(2, 15, 1195, 262, white, blue, 5)
    banner(2, blue, "BENCHMARK CONSTRUCTION")
    intent()
    framing()
    visuals()
    carrier()
    box(2, 300, 1195, 257, white, green, 6)
    poly([(521, 273), (679, 273), (679, 281), (706, 281), (600, 305), (494, 281), (521, 281)], blue)
    text(600, 283, "Benchmark data", white, True)
    dataset()
    models()
    response()
    judge()
    metrics()
    for x in (205, 471, 723, 965):
        for j in (0, 12):
            u = x + j
            poly(
                [(u, 402), (u + 9, 402), (u + 15, 421), (u + 9, 440), (u, 440), (u + 6, 421)],
                green,
                white,
                0.34,
            )
    banner(555, green, "BENCHMARK EVALUATION")


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


if __name__ == "__main__":
    diagram()
    export()
