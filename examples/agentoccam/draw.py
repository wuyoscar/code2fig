# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""AgentOccam, Fig. 1. Action and observation alignment in a web agent.
https://arxiv.org/abs/2410.13825

Run with uv run draw.py. Coordinates follow a 1060 by 369 top-left grid.
The mascot and the three pages are original vector illustrations.
"""

from math import cos, pi, sin
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import pyplot as plt
from matplotlib.path import Path as Curve

HERE = Path(__file__).resolve().parent
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "svg.fonttype": "none",
        "svg.hashsalt": "code2fig",
        "pdf.fonttype": 42,
    }
)
fig = plt.figure(figsize=(7, 7 * 369 / 1060))
ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 1060), ylim=(369, 0))
ax.set_axis_off()
black, white = "#000000", "#ffffff"
sea, turquoise = "#2a786c", "#45c4b0"
blue, red, sky = "#215ba6", "#d93d4a", "#77bdd9"
grey, slate, mid = "#b3b3b3", "#808080", "#999999"
mono = "DejaVu Sans Mono"


def text(x, y, s, size=7.4, c=black, bold=False, left=False, font=None, italic=False):
    ax.text(
        x,
        y,
        s,
        ha="left" if left else "center",
        va="center",
        weight="bold" if bold else "normal",
        size=size,
        color=c,
        family=font,
        style="italic" if italic else "normal",
        linespacing=1.12,
        parse_math=False,
    )


def box(x, y, w, h, c, r=0, edge="none", lw=0.5):
    ax.add_patch(
        p.FancyBboxPatch(
            (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=c, ec=edge, lw=lw
        )
    )


def poly(points, c, edge="none", lw=0.42):
    ax.add_patch(p.Polygon(points, fc=c, ec=edge, lw=lw, joinstyle="round"))


def line(points, c=black, lw=0.6, dash=False):
    ax.plot(
        *zip(*points),
        lw=lw,
        color=c,
        zorder=1,
        solid_capstyle="round",
        linestyle=(0, (3, 3)) if dash else "solid",
    )


def oval(x, y, rx, ry, c, edge="none", lw=0.42):
    ax.add_patch(p.Ellipse((x, y), rx * 2, ry * 2, fc=c, ec=edge, lw=lw))


def dot(x, y, r, c, edge="none", lw=0.42):
    oval(x, y, r, r, c, edge, lw)


def path(points, steps, c=black, lw=2, fc="none"):
    commands = {"M": Curve.MOVETO, "L": Curve.LINETO, "Q": Curve.CURVE3, "C": Curve.CURVE4}
    ax.add_patch(
        p.PathPatch(
            Curve(points, [commands[t] for t in steps]),
            edgecolor=c,
            facecolor=fc,
            lw=lw,
            capstyle="round",
        )
    )


def tip(x, y, angle, c=black):
    u, v = cos(angle), sin(angle)
    poly(
        [
            (x + a * u - b * v, y + b * u + a * v)
            for a, b in [(0, 0), (-25, -8.5), (-18, 0), (-25, 8.5)]
        ],
        c,
    )


def badge(x, y, w, h, s, c, size=7.4):
    box(x, y, w, h, c, 4)
    text(x + w / 2, y + h / 2, s, size, white)


def connections():
    box(1, 1, 700, 361, grey, 54)
    box(12, 97, 361, 190, "#e6e6e6", 15)
    box(399, 21, 285, 62, "#cccccc", 10)
    box(731, 21, 283, 62, "#cccccc", 9)
    line([(714.5, 5), (714.5, 361)], black, 2.15, True)
    # Action path upward from the policy and across to the browser.
    path([(311, 115), (311, 67), (311, 52), (326, 52), (385, 52)], "MLQQL")
    tip(402, 52, 0)
    dot(311, 115, 6.1, black)
    path([(538, 79), (538, 139), (737, 139), (753, 139), (753, 124), (753, 98)], "MLLQQL", sea)
    tip(753, 82, -pi / 2, sea)
    path(
        [
            (1013, 55),
            (1030, 55),
            (1044, 55),
            (1044, 69),
            (1044, 117),
            (1044, 131),
            (1030, 131),
            (999, 131),
        ],
        "MLQQLQQL",
    )
    tip(984, 131, pi)
    # Return path through the unfiltered and aligned observations.
    path(
        [
            (988, 169),
            (1030, 169),
            (1044, 169),
            (1044, 183),
            (1044, 270),
            (1044, 284),
            (1030, 284),
            (1013, 284),
        ],
        "MLQQLQQL",
    )
    path([(754, 243), (754, 236), (754, 222), (740, 222), (534, 222), (534, 264)], "MLQQLL", sea)
    tip(534, 280, pi / 2, sea)
    path([(411, 325), (325, 325), (311, 325), (311, 311), (311, 279)], "MLQQL")
    tip(311, 263, -pi / 2)


def actions():
    badge(407, 7, 92, 42, "Aligned\nActions", turquoise)
    for i, s in enumerate(("click", "type", "note")):
        badge(504 + 62 * i, 21, 56, 28, s, sky if i == 2 else blue)
    for x, w, s, c in [
        (399, 56, "stop", sky),
        (462, 84, "go_back", slate),
        (553, 69, "branch", red),
        (629, 56, "prune", red),
    ]:
        badge(x, 55, w, 28, s, c)
    badge(732, 7, 79, 42, "Original\nActions", mid)
    badge(814, 21, 55, 28, "click", blue)
    for i in range(5):
        badge(870 + 29 * i, 21, 28, 28, "...", blue)
    for x, w, s, c in [
        (731, 84, "new_tab", grey),
        (816, 27, "...", grey),
        (844, 28, "...", grey),
        (873, 83, "go_back", slate),
        (957, 28, "...", slate),
        (986, 28, "...", slate),
    ]:
        badge(x, 55, w, 28, s, c)
    dot(1013, 55, 6.1, black)


def alignment():
    box(399, 110, 291, 140, turquoise, 22)
    for y in (144, 198):
        box(399, y, 291, 4, white)
    text(544, 128, "+ Action Space: More Compact", 7.4, white, True)
    text(494, 159, "AgentOccam:", 8.05, black, True, font=mono)
    text(610, 159, "Action and", 8.05, black, True)
    text(544, 183, "Observation Space Alignment", 8.05, black, True)
    text(544, 223, "+ Observation Space: Less\nRedundant Yet As Informative", 7.4, white, True)


def observations():
    box(411, 297, 266, 56, white, 8, black, 0.72)
    rows = [
        (418, "RootWebArea 'Wireless Headphones'"),
        (429, "link [1312] 'My Account'"),
        (429, "link [1310] 'My Wish List 9 items'…"),
    ]
    for i, (x, s) in enumerate(rows):
        text(x, 309 + 15 * i, s, 6.25, left=True)
    badge(459, 277, 167, 24, "Aligned Observation", turquoise)
    dot(411, 325, 6.1, black)
    box(722, 241, 292, 85, white, 13, black, 0.72)
    badge(781, 220, 167, 24, "Original Observation", mid)
    rows = [
        (728, "RootWebArea [1] 'Wireless Headphones'"),
        (743, "link [1312] 'My Account'"),
        (768, "StaticText [761] 'My Account'"),
        (743, "link [1310] 'My Wish List 9 items'"),
        (768, "StaticText [762] 'My Wish List '"),
        (768, "StaticText [763] '9 items'…"),
    ]
    for i, (x, s) in enumerate(rows):
        text(x, 251 + 13.4 * i, s, 6.25, left=True)


def speech():
    box(58, 19, 208, 92, sea, 26)
    path(
        [
            (185, 110),
            (255, 108),
            (237, 107),
            (232, 112),
            (263, 132),
            (246, 120),
            (233, 111),
            (185, 110),
        ],
        "MLQQLCCC",
        "none",
        0,
        sea,
    )
    text(
        161,
        65,
        "My goal is to list\nreviewers, if any, who\nmention ear cups being\nsmall.",
        7.4,
        white,
        italic=True,
    )
    box(12, 119, 239, 80, sea, 23)
    path(
        [
            (42, 198),
            (208, 196),
            (176, 198),
            (181, 203),
            (253, 219),
            (197, 209),
            (120, 199),
            (42, 198),
        ],
        "MLQQLCCC",
        "none",
        0,
        sea,
    )
    text(
        130,
        159,
        'Given the web observation\nand available actions, click\nthe "review" link!',
        7.4,
        white,
        italic=True,
    )
    box(25, 218, 222, 55, mid, 8)
    text(136, 245, "Previous Approaches:\nCompound LLM Policy", 8.05, black, True)
    text(311, 244, "LLM Policy", 8.05, black, True)
    # Set the subscript as regular text so SVG viewers need no Unicode subscript glyph.
    for x, y, w, s in [(268, 69, 84, "action A"), (248, 289, 125, "observation O")]:
        box(x, y, w, 28, black, 4)
        text(x + w / 2 - 3, y + 13, s, 7.4, white)
        text(x + w - 7, y + 18, "t", 6.25, white, italic=True)


def robot():
    """An articulated copper robot with a binocular head and a teal display."""
    dark = "#23272a"
    bronze = "#a15d35"
    sand = "#eaba75"
    cream = "#ffe2ad"
    steel = "#607877"
    oval(314, 226, 35, 2.8, "#90b3ab")
    for side in (-1, 1):
        x = 313 + side * 13
        # Ankle pistons and tapered shoes.
        box(x - 4, 188, 8, 25, dark, 2)
        for y in (192, 196, 200, 204):
            box(x - 4, y, 8, 1.7, steel)
        dot(x, 215, 10.7, dark, black)
        dot(x - 2, 214, 7.4, steel, black)
        dot(x - 2, 214, 5.8, dark)
        dot(x - 4, 211, 1.5, "#b2cacc")
        poly([(x - 4, 222), (x + 10, 222), (x + 16, 226), (x - 8, 226)], sea, dark)
        oval(x + 7, 214, 3.2, 7.2, bronze, dark)
        oval(x + 8, 214, 1.6, 4, dark)
        # Arms, joints and claw fingers.
        u = 311 + 32 * side
        line(
            [(311 + 20 * side, 166), (u, 168), (u + side * 4, 183), (u + side * 1, 200)], dark, 3.65
        )
        dot(u, 168, 6.3, dark, black)
        dot(u - side, 166, 3.8, bronze, dark)
        dot(u - side * 2, 165, 1.2, sand)
        a = u + side * 3
        dot(a, 183, 5.9, steel, dark)
        poly([(a - 6, 184), (a + 6, 184), (a + 4, 198), (a - 4, 198)], sand, dark)
        box(a - 4, 185, 2, 11, bronze)
        box(a - 6, 183, 12, 3, sea, 1, dark)
        dot(a, 202, 4, dark)
        for j in (-1, 1):
            line([(a, 203), (a + 4 * j, 206), (a + 2 * j, 210)], dark, 0.93)
        # Twin antennas with decorative glints.
        u = 312 + side * 27
        line([(u, 132), (u, 118)], dark, 0.58)
        dot(u, 132, 3.2, sea, dark)
        dot(u, 117, 2, sand)
        line([(u - 4, 117), (u + 4, 117)], bronze, 0.34)
        line([(u, 113), (u, 121)], bronze, 0.34)
    box(296, 181, 35, 15, dark, 4)
    box(299, 192, 27, 4, steel, 1)
    box(305, 142, 18, 17, dark, 3)
    box(286, 153, 50, 36, sea, 6, dark, 0.7)
    poly([(288, 157), (331, 157), (336, 189), (295, 186)], sand, dark, 0.66)
    poly([(288, 157), (295, 161), (298, 185), (293, 186)], bronze)
    poly([(289, 156), (298, 152), (326, 152), (332, 157)], cream, dark)
    box(305, 159, 23, 15, dark, 6)
    box(306, 160, 21, 13, sea, 6)
    box(308, 161, 17, 10, "#369e91", 4)
    line([(310, 164), (313, 162), (319, 162)], turquoise, 0.5)
    for i, c in enumerate((red, sea, bronze)):
        dot(309 + i * 9, 180, 2.6, dark)
        dot(309 + i * 9, 180, 1.8, c)
        dot(308.5 + i * 9, 179.4, 0.7, white)
    for y in (165, 168, 171, 174):
        line([(298, y), (302, y + 1)], dark, 0.52)
    for x in (298, 332):
        dot(x, 183, 1.3, steel, dark)
    box(286, 124, 49, 24, bronze, 11, dark, 0.6)
    box(290, 123, 44, 22, "#68ae98", 11)
    line([(297, 125), (324, 125)], "#cfdbb2", 0.7)
    for x in (305, 326):
        dot(x, 137, 8.7, dark, cream)
        dot(x + 1, 137, 6.4, "#583a23", black)
        dot(x + 1, 137, 4.6, dark, sea)
        dot(x + 2, 137, 2.4, "#151817")
        dot(x - 1, 134, 1.5, cream)
    oval(290, 137, 4, 8, sea, dark)
    oval(290, 137, 2, 5, dark)
    box(310, 146, 12, 2, dark, 1)


def browser(x, layer):
    """Three overlapping browser windows, each with its own miniature UI."""
    box(x, 97, 139, 94, slate, 6, black, 0.65)
    for j, c in enumerate((red, "#f4af47", turquoise)):
        dot(x + 13 + j * 6.5, 103, 2.65, c)
    box(x, 111, 139, 80, white, 0, black, 0.65)
    if layer == 0:
        box(x + 1, 112, 110, 2, "#7359aa")
        box(x + 1, 115, 14, 75, "#f8f7fc")
        for i in range(10):
            y = 127 + 6 * i
            box(x + 18, y, 2.3, 2.3, "#ead28c" if i % 3 == 1 else "#d7ddf5")
            box(x + 22, y, 15 - i % 3 * 3, 1, "#a0aabb")
            box(x + 22, y + 2, 9, 1, "#e2e4eb")
    elif layer == 1:
        box(x + 1, 112, 110, 3, "#d22b38")
        for i in range(5):
            y = 119 + i * 14
            box(x + 9, y, 13, 1, "#e4e4e4")
            box(x + 24, y, 8, 10, ("#b59176", "#bd6a30", "#cfceaf", "#8a9678", "#493229")[i])
            for j in range(3):
                box(x + 33, y + 2 * j, 7, 1, "#b6b6b6")
            box(x + 33, y + 7, 6, 2, red)
    else:
        box(x + 2, 113, 135, 7, "#f4f4f4")
        box(x + 8, 116, 16, 1.4, slate)
        box(x + 67, 115, 41, 3, white, 0, "#c9c9c9", 0.3)
        box(x + 114, 115, 11, 3, "#fff2cd")
        for i in range(6):
            box(x + 8 + i * 15, 123, 11, 1, "#d7d7d7")
        box(x + 8, 129, 33, 1.5, mid)
        box(x + 8, 135, 45, 2, slate)
        for i, c in enumerate(("#c13116", "#aa6033", "#859964", "#c33228", "#e2c9ae")):
            u = x + 9 + i * 22
            if i == 4:
                dot(u + 8, 154, 6, c)
            elif i == 2:
                box(u + 7, 144, 4, 4, leaf)
                box(u + 6, 147, 6, 18, c, 2)
                box(u + 6, 153, 6, 7, "#e6dfac")
            else:
                box(u, 144 + i % 2 * 2, 17, 20, c)
                box(u, 145 + i % 2 * 2, 17, 3, "#facb45")
                for j in range(8):
                    a = pi * j / 4
                    dot(
                        u + 8 + 5 * cos(a),
                        155 + 5 * sin(a),
                        1.75,
                        ("#fbbe3e", "#eb7623", "#773020")[j % 3],
                    )
                box(u + 4, 152, 10, 2, white)
            for j in range(3):
                box(u, 169 + 3 * j, 16 - 3 * j, 1.1, "#a9a9a9" if j != 1 else "#dfb86a")
            box(u, 178, 8, 2, "#578bcb")
    box(x + 1, 186, 137, 4, black)


leaf = "#496731"


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


if __name__ == "__main__":
    connections()
    actions()
    alignment()
    speech()
    observations()
    robot()
    for i, u in enumerate((771, 807, 847)):
        browser(u, i)
    dot(988, 169, 6.1, black)
    text(868, 204, "Web Server", 8.05, bold=True)
    text(143, 331, "Agent", 11.5, bold=True)
    text(872, 347, "Environment", 9.3, bold=True)
    export()
