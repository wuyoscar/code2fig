# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""A semicircle with six site callouts.

Original example based on a privately supplied layout

The wedge widths reflect the number of fictional subtopics. The letters are identifiers. All six example sites and the inspection panels are original illustrations.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from math import cos, radians, sin
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import pyplot as plt
from matplotlib.colors import to_rgb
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

ink, paper = "#171619", "#ffffff"


def canvas(height):
    """Each example uses a 1200-unit design grid with a top-left origin."""
    global fig, ax
    fig = plt.figure(figsize=(7, 7 * height / 1200), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 1200), ylim=(height, 0))
    ax.set_axis_off()


def box(x, y, w, h, fc=paper, ec=ink, r=7, lw=0.85, dash=None):
    ax.add_patch(
        p.FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0,rounding_size={r}",
            fc=fc,
            ec=ec,
            lw=lw,
            ls=(0, dash) if dash else "-",
        )
    )


def circle(x, y, r, fc=paper, ec=ink, lw=0.85, ry=None):
    ax.add_patch(p.Ellipse((x, y), r * 2, (ry or r) * 2, fc=fc, ec=ec, lw=lw))


def poly(pts, fc, ec="none", lw=0.8):
    ax.add_patch(p.Polygon(pts, fc=fc, ec=ec, lw=lw, joinstyle="round"))


def line(pts, c=ink, lw=0.9, dash=None):
    ax.add_patch(
        p.Polygon(
            pts,
            closed=False,
            fill=False,
            ec=c,
            lw=lw,
            joinstyle="round",
            capstyle="round",
            ls=(0, dash) if dash else "-",
        )
    )


def curve(pts, c=ink, lw=1, fill="none", head=0):
    """Cubic segments, optionally ending in a filled arrowhead."""
    path = Curve(pts, [Curve.MOVETO] + [Curve.CURVE4] * (len(pts) - 1))
    ax.add_patch(p.PathPatch(path, fc=fill, ec=c, lw=lw, capstyle="round", joinstyle="round"))
    if head:
        tip(*pts[-2], *pts[-1], c, head)


def tip(x, y, u, v, c=ink, k=11):
    length = ((u - x) ** 2 + (v - y) ** 2) ** 0.5
    a, b = k * (u - x) / length, k * (v - y) / length
    poly(
        [
            (u, v),
            (u - a - b * 0.56, v - b + a * 0.56),
            (u - 0.82 * a, v - 0.82 * b),
            (u - a + b * 0.56, v - b - a * 0.56),
        ],
        c,
    )


def label(x, y, s, size=20, w=None, b=False, c=ink, align="center", font="DejaVu Sans"):
    """Sizes in design units. Use the rendered width to fit editable labels."""
    t = ax.text(
        x,
        y,
        s,
        va="center",
        ha=align,
        family=font,
        fontsize=size * 0.42,
        color=c,
        weight="bold" if b else "normal",
        linespacing=1.08,
    )
    if w:
        width = t.get_window_extent(fig.canvas.get_renderer()).width * 1200 / (7 * fig.dpi)
        t.set_fontsize(max(6.28, min(size, size * w / width) * 0.42))
    # Use a short type scale for prose. Let the math engine position subscripts.
    if "$" not in s:
        available = t.get_fontsize()
        levels = (6.28, 6.72, 7.5, 8.1, 9.0, 10.5, 12.2, 13.8, 17.8)
        t.set_fontsize(max(pt for pt in levels if pt <= available + 0.035))
    return t


def shade(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(to_rgb(a), to_rgb(b)))


def face(x, y, r, hair, suit, fringe=False):
    skin = "#efbfa1"
    if fringe:
        box(x - 0.86 * r, y - r * 1.18, r * 1.72, 2.2 * r, hair, ink, r * 0.82, 0.65)
    circle(x, y + 0.06 * r, 0.82 * r, skin, ink, 0.6, 0.26 * r)
    box(x - r, y + 0.85 * r, r * 2, 0.77 * r, suit, ink, 0.45 * r, 0.7)
    poly(
        [(x - 0.47 * r, y + 0.86 * r), (x + 0.47 * r, y + 0.86 * r), (x, y + 1.29 * r)],
        skin,
        ink,
        0.55,
    )
    box(x - 0.69 * r, y - 0.85 * r, 1.38 * r, 1.62 * r, skin, ink, 0.61 * r, 0.75)
    curve(
        [
            (x - 0.7 * r, y - 0.18 * r),
            (x - 1.17 * r, y - 1.45 * r),
            (x + 1.06 * r, y - 1.42 * r),
            (x + 0.69 * r, y - 0.18 * r),
            (x + 0.18 * r, y - 0.88 * r),
            (x + 0.34 * r, y - 0.2 * r),
            (x - 0.7 * r, y - 0.18 * r),
        ],
        ink,
        0.7,
        hair,
    )
    for d in [-1, 1]:
        circle(x + d * 0.28 * r, y, 0.061 * r, ink, "none")
    curve(
        [
            (x - 0.22 * r, y + 0.35 * r),
            (x - 0.1 * r, y + 0.49 * r),
            (x + 0.12 * r, y + 0.49 * r),
            (x + 0.22 * r, y + 0.35 * r),
        ],
        ink,
        0.46,
    )


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


navy = "#152835"
blue = "#267391"
red = "#ba4c37"
colors = [
    "#cbafe2",
    "#caadda",
    "#fac9aa",
    "#b4d9ec",
    "#f7dca9",
    "#d8e59a",
    "#bdc7e4",
    "#a9d7c6",
    "#bdd1ed",
    "#d6bdea",
    "#9ec9bd",
    "#e0b8c9",
    "#f2b6c9",
    "#f7daa1",
    "#f5cda6",
    "#eba594",
]
# Fictional categories. The leaf codes identify items, not measured quantities.
topics = [
    ("Books", "Novels Essays"),
    ("Arts", "Theatre Music Film"),
    ("Shopping", "Bakery Clothing Gifts"),
    ("Delivery", "Local Express"),
    ("Travel", "Rail Flights Hotels"),
    ("Parks", "Hiking Gardens"),
    ("Home", "Kitchen Decor"),
    ("Accounts", "Profile Settings"),
    ("Classes", "Maths History Painting"),
    ("Prizes", "Festivals Games Raffles"),
    ("Fitness", "Sport Yoga"),
    ("Events", "Tickets Shows"),
    ("Social", "Groups Friends"),
    ("Cafes", "Menus Dining"),
    ("Work", "Projects Design Reports"),
    ("News", "Local World"),
]


def icon(x, y, i, r=8):
    col = colors[i]
    edge = shade(col, navy, 0.6)
    circle(x, y, r, col, edge, 0.32)
    if i % 4 == 0:
        box(x - 4, y - 3, 8, 6, "none", edge, 0, 0.48)
        line([(x, y - 3), (x, y + 3)], edge, 0.48)
    elif i % 4 == 1:
        poly([(x - 2, y - 4), (x + 4, y), (x - 2, y + 4)], edge)
    elif i % 4 == 2:
        box(x - 4, y - 1, 8, 5, col, edge, 0, 0.48)
        line([(x - 2, y - 1), (x - 2, y - 4), (x + 2, y - 4), (x + 2, y - 1)], edge, 0.48)
    else:
        circle(x, y, 3, "none", edge, 0.55)
        line([(x - 5, y), (x + 5, y)], edge, 0.52)


def card(x, y, w, h, fill=paper):
    for i in range(1, 7):
        ax.add_patch(
            p.FancyBboxPatch(
                (x - i * 0.48 + 2, y - i * 0.44 + 4),
                w + i,
                h + i,
                boxstyle="round,pad=0,rounding_size=5",
                fc="#102c48",
                ec="none",
                alpha=0.043,
            )
        )
    box(x, y, w, h, fill, "#ccd3d6", 6, 0.32)


def wheel():
    x, y = 601, 498

    def point(r, a):
        return x - r * cos(radians(a)), y - r * sin(radians(a))

    def band(a, b, inner, outer, c):
        arc = [a + (b - a) * i / 24 for i in range(25)]
        poly([point(outer, t) for t in arc] + [point(inner, t) for t in arc[::-1]], c, paper, 0.68)

    def word(r, a, s, b=False):
        ax.text(
            *point(r, a),
            s,
            rotation=-a if a < 90 else 180 - a,
            rotation_mode="anchor",
            fontsize=6.3,
            ha="center",
            va="center",
            weight="bold" if b else "normal",
            color=navy if b else "#643f39",
        )

    step = 180 / sum(len(t.split()) for _, t in topics)
    k = 0
    for i, (name, leaves) in enumerate(topics):
        items = leaves.split()
        a, b = step * k, step * (k + len(items))
        band(a, b, 86, 205, colors[i])
        icon(*point(99, (a + b) / 2), i, 7.6)
        word(157, (a + b) / 2, name, True)
        for item in items:
            a, b = k * step, (k + 1) * step
            band(a, b, 205, 293, "#fae9e1")
            band(a, b, 293, 314, "#dfb19b")
            word(249, (a + b) / 2, item)
            word(303, (a + b) / 2, chr(65 + k) if k < 26 else chr(97 + k - 26))
            k += 1
    band(0, 180, 0, 86, "#e9f0f4")
    box(579, 429, 44, 28, paper, blue, 4, 0.6)
    for yy in [434, 440, 446]:
        line([(585, yy), (602, yy)], blue, 0.65)
    poly([(619, 434), (630, 454), (608, 454)], "#f9cb75", navy, 0.55)
    line([(619, 441), (619, 447)], navy, 0.7)
    circle(619, 450, 1.2, navy, "none")
    label(601, 475, "Directory", 23, 136, True, navy)
    for a, tx, ty, c in [
        (57, 279, 139, "#d9944e"),
        (30, 279, 292, "#db7044"),
        (12, 279, 444, "#935bc8"),
        (121, 921, 139, "#9a60cd"),
        (146, 921, 292, "#da5187"),
        (170, 921, 444, "#b58351"),
    ]:
        u, v = point(314, a)
        curve([(tx, ty), ((tx + u) * 0.5, ty), ((tx + u) * 0.5, v), (u, v)], c, 0.8)
        for xx, yy in [(tx, ty), (u, v)]:
            circle(xx, yy, 3.8, paper, c, 0.5)
            circle(xx, yy, 1.65, c, "none")


def scene(x, y, i):
    """Six tiny websites. Design within a 246 × 95 viewport."""
    base = ["#6b2421", paper, "#080f28", "#522101", "#176ac4", "#161452"][i]
    box(x, y, 246, 95, base, "none", 0)
    if i == 0:
        circle(x + 193, y + 45, 42, "#da6341", "none")
        for j in range(7):
            u = x + 129 + j * 16
            box(u, y + 61 - 5 * (j % 3), 14, 33 + 5 * (j % 3), "#ebaf6c", "none", 0)
            for h in range(3):
                box(u + 4, y + 65 + h * 10 - 4 * (j % 3), 5, 5, "#894836", "none", 0)
        label(x + 63, y + 30, "CITY RAIL", 18, 111, True, "#ffe5a5")
        for j in range(3):
            line([(x + 10, y + 49 + j * 6), (x + 106 - j * 11, y + 49 + j * 6)], "#ffdcbd", 0.72)
        box(x + 9, y + 75, 51, 10, "#f3c45b", "none", 3)
    if i == 1:
        box(x, y, 246, 14, "#cf542d", "none", 0)
        for j in range(6):
            box(x + 9 + j * 39, y + 6, 29, 2, paper, "none", 0)
        for j in range(5):
            u = x + 2 + j * 49
            box(u, y + 18, 45, 49, shade(colors[5 + j], paper, 0.7), "none", 1)
            for k in range(4):
                h = 21 + (k + j) % 3 * 6
                box(
                    u + 5 + k * 9,
                    y + 61 - h,
                    8,
                    h,
                    shade(colors[j * 2 + k], navy, k * 0.11),
                    navy,
                    1,
                    0.32,
                )
                line([(u + 6 + k * 9, y + 64 - h), (u + 11 + k * 9, y + 64 - h)], paper, 0.48)
            for k in range(3):
                line([(u + 2, y + 72 + 6 * k), (u + 40 - 7 * k, y + 72 + 6 * k)], navy, 0.56)
    if i == 2:
        for k in range(38):
            yy = y + 2 + k * 2.4
            line(
                [
                    (x, yy),
                    (x + 68, yy * 0.25 + y * 0.75),
                    (x + 154, yy + 0.6 * (y + 47 - yy)),
                    (x + 246, y + 92 - 2 * k),
                ],
                shade("#83203a", "#019caa", k / 37),
                0.75,
            )
        box(x + 43, y + 23, 160, 51, "#0b112b", "none", 4)
        label(x + 123, y + 42, "Night at the Arts", 17, 152, True, paper)
        line([(x + 72, y + 61), (x + 174, y + 61)], "#b4896e", 1.5)
    if i == 3:
        for j in range(32):
            a = radians(j * 11.25)
            line([(x + 185, y + 46), (x + 185 + 46 * cos(a), y + 46 + 46 * sin(a))], "#a4581c", 1.2)
        circle(x + 185, y + 46, 28, "#f6c449", "#fff1be", 1.7)
        circle(x + 185, y + 46, 22, "#ffda67", "#b7872c", 0.55)
        poly(
            [
                (
                    x + 185 + (18 if k % 2 == 0 else 8) * sin(radians(k * 36)),
                    y + 46 - (18 if k % 2 == 0 else 8) * cos(radians(k * 36)),
                )
                for k in range(10)
            ],
            "#fff6b6",
            "#b58024",
            0.5,
        )
        label(x + 66, y + 34, "QUIZ NIGHT", 17, 117, True, paper)
        box(x + 17, y + 58, 99, 17, "#159ab4", "none", 4)
    if i == 4:
        poly([(x, y + 49), (x + 246, y + 8), (x + 246, y + 95), (x, y + 95)], "#4fa1db")
        box(x, y + 56, 246, 39, paper, "none", 0)
        label(x + 68, y + 26, "Find a group", 16, 122, True, paper)
        for j in range(3):
            u = x + 10 + j * 79
            box(u, y + 63, 69, 22, "#d3e3f5", "none", 1)
            circle(u + 10, y + 74, 6, "#357ec1", "none")
            for b in range(2):
                line([(u + 21, y + 70 + b * 6), (u + 62 - b * 9, y + 70 + b * 6)], navy, 0.6)
            face(x + 163 + j * 28, y + 27, 14, "#3c292d", ["#e68c5b", "#283857", "#ecc27c"][j])
    if i == 5:
        for k in range(29):
            u = x + 19 + (17 * k) % 206
            v = y + 7 + (31 * k) % 81
            circle(u, v, 1.3, "#b8d1f2", "none")
        poly(
            [(x, y + 95), (x + 42, y + 55), (x + 65, y + 78), (x + 88, y + 62), (x + 133, y + 95)],
            "#4b4584",
        )
        circle(x + 38, y + 33, 14, "#87baf4", "none")
        label(x + 165, y + 34, "World news", 18, 133, True, paper)
        for j in range(4):
            line([(x + 110, y + 55 + 6 * j), (x + 219 - j * 8, y + 55 + 6 * j)], "#a0b3eb", 0.83)


def window(x, y, i, name, action, lang, key):
    card(x, y, 254, 145)
    box(x + 3, y + 3, 248, 18, colors[key], "none", 5)
    icon(x + 16, y + 12, key, 7)
    label(x + 32, y + 12, name, 15.5, 165, True, navy, "left")
    box(x + 213, y + 4, 35, 16, paper, "none", 3)
    label(x + 231, y + 12, lang, 15, 29, True, navy)
    box(x + 4, y + 23, 246, 5, "#bfd3db", "none", 1)
    scene(x + 4, y + 29, i)
    label(x + 8, y + 134, action, 15, 234, False, red, "left")


def footer():
    box(6, 527, 1186, 201, "#f4ece5", "none", 15)
    label(18, 544, "Observations", 18, 135, True, navy, "left")
    label(
        170, 544, "URL     ·     AX Controls     ·     Set-of-Marks", 16, 348, False, blue, "left"
    )
    label(570, 544, "Actions", 18, 95, True, navy, "left")
    label(
        713,
        544,
        "Click        Type        Scroll       Back        …",
        16,
        440,
        False,
        blue,
        "left",
    )
    for x, w, title, col in [
        (16, 355, "Screenshot", "#f5e7d4"),
        (380, 405, "HTML / DOM", "#e7e2f4"),
        (794, 387, "Accessibility Tree", "#dfeae5"),
    ]:
        card(x, 562, w, 162)
        box(x + 4, 566, w - 8, 24, col, "none", 4)
        label(x + 16, 578, title, 16, w - 26, True, navy, "left")
    box(75, 595, 235, 125, "#151821", "none", 0)
    label(193, 614, "Choose a journey", 16, 210, True, paper)
    for j in range(4):
        circle(98, 640 + j * 12, 2, colors[j], "none")
        line([(106, 640 + j * 12), (278 - 18 * (j % 3), 640 + j * 12)], "#d7dfe1", 0.58)
    box(176, 688, 118, 24, "#254f64", "#8fd1ec", 4, 0.6)
    label(235, 700, "Search trains", 15, 111, False, paper)
    poly([(273, 702), (288, 715), (280, 715), (277, 720)], paper, ink, 0.54)
    for j, s in enumerate(
        [
            "<main>",
            '  <section id="journey">',
            "    <h1>Choose a journey</h1>",
            '    <button type="submit">',
            "      Search trains",
            "    </button>",
            "  </section>",
            "</main>",
        ]
    ):
        label(
            394,
            601 + j * 15.5,
            s,
            15,
            372,
            False,
            ["#626782", "#954b8c", blue, "#ad5328"][j % 4],
            "left",
            "DejaVu Sans Mono",
        )
    box(799, 694, 377, 24, "#eaf3f8", "none", 2)
    for j, s in enumerate(
        [
            "RootWebArea",
            "  [1] main",
            "    [2] section",
            "      [3] heading",
            "          Choose a journey",
            "      [4] button  Search trains",
        ]
    ):
        label(
            809,
            605 + j * 20,
            s,
            15,
            356,
            False,
            blue if j != 4 else red,
            "left",
            "DejaVu Sans Mono",
        )


def main():
    canvas(731)
    label(15, 18, "Website Atlas", 25, 235, True, navy, "left")
    box(281, 3, 910, 29, "#eaf2f1", "none", 8)
    label(
        736,
        18,
        "Multilingual     |     EN     ·     DE     ·     FR     ·     ES     ·     IT     ·     JA     ·     PT     ·     TR     ·     NL",
        16,
        887,
        True,
        blue,
    )
    box(8, 35, 1184, 488, "#f5f7f8", "none", 15)
    card(312, 43, 575, 112, "#e8eff4")
    label(325, 58, "Browse by topic", 18, 326, True, navy, "left")
    for i, (title, _) in enumerate(topics):
        x, y = 332 + (i % 5) * 112, 82 + (i // 5) * 20
        icon(x, y, i)
        label(x + 13, y, title, 15, 93, False, navy, "left")
    label(601, 169, "Website categories", 17, 256, True, navy)
    label(601, 511, "Topics and sample pages", 15, 347, True, red)
    wheel()
    for i, title in enumerate(
        [
            ("Rail", "Select a journey", "EN", 4),
            ("Bookshop", "Browse the shelves", "ES", 2),
            ("Theatre", "Explore the season", "EN", 1),
            ("Quiz night", "View the awards", "DE", 9),
            ("Communities", "Join a group", "EN", 12),
            ("News", "Read the headlines", "FR", 15),
        ]
    ):
        x = 25 if i < 3 else 921
        if i % 3 == 0:
            label(x, 53, "Selected website examples", 15, 250, True, "#445b6b", "left")
        window(x, 67 + 152 * (i % 3), i, *title)
    footer()
    export()


if __name__ == "__main__":
    main()
