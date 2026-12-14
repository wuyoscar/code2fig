# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Six stages read in alternating directions.

SAFE-PRO · Fig. 2
https://arxiv.org/abs/2610.22068
Illustrated cards follow the two rows of the paper. Some text is condensed.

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


def arrow(x, y, u, v, c=ink, lw=1, k=12):
    line([(x, y), (u, v)], c, lw)
    tip(x, y, u, v, c, k)


def label(x, y, s, size=20, w=None, b=False, c=ink, align="center", font=("Comic Sans MS", "DejaVu Sans")):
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


def check(x, y, r, good=True):
    c = "#3a9555" if good else "#ba2926"
    circle(x, y, r, c, ink, 0.58)
    if good:
        line(
            [(x - 0.55 * r, y), (x - 0.18 * r, y + 0.37 * r), (x + 0.56 * r, y - 0.4 * r)],
            paper,
            0.12 * r,
        )
    else:
        for d in (-1, 1):
            line(
                [(x - 0.46 * r, y + d * 0.46 * r), (x + 0.46 * r, y - d * 0.46 * r)],
                paper,
                0.12 * r,
            )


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


def sheet(x, y, w, h, accent, kind="page"):
    """Folded paper, photograph or review record."""
    fold = w * 0.25
    poly(
        [(x, y), (x + w - fold, y), (x + w, y + fold), (x + w, y + h), (x, y + h)],
        shade(paper, accent, 0.16),
        ink,
        0.62,
    )
    poly([(x + w - fold, y), (x + w, y + fold), (x + w - fold, y + fold)], accent, ink, 0.52)
    if kind == "photo":
        box(x + 3, y + fold + 2, w - 6, h - fold - 6, "#ffd366", ink, 2, 0.5)
        circle(x + w * 0.27, y + h * 0.45, w * 0.085, paper, ink, 0.39)
        poly(
            [
                (x + 3, y + h * 0.84),
                (x + w * 0.4, y + h * 0.56),
                (x + w * 0.57, y + h * 0.67),
                (x + w * 0.7, y + h * 0.5),
                (x + w - 3, y + h * 0.75),
                (x + w - 3, y + h - 4),
                (x + 3, y + h - 4),
            ],
            "#37a6ca",
            ink,
            0.48,
        )
    else:
        if kind == "tick":
            check(x + w * 0.48, y + h * 0.4, w * 0.24)
        else:
            circle(x + w * 0.48, y + h * 0.4, w * 0.23, accent, ink, 0.45)
            line([(x + w * 0.48, y + h * 0.32), (x + w * 0.48, y + h * 0.42)], paper, 1.1)
            circle(x + w * 0.48, y + h * 0.485, w * 0.03, paper, "none")
        for j in range(4):
            line(
                [
                    (x + w * 0.14, y + h * (0.65 + j * 0.08)),
                    (x + w * 0.86, y + h * (0.65 + j * 0.08)),
                ],
                ink,
                0.48,
            )


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


def stage(x, y, n, title, tint):
    """Shell with a soft vector shadow and a numbered corner disc."""
    h = 344
    for spread in range(12, 0, -1):
        ax.add_patch(
            p.FancyBboxPatch(
                (x - spread, y + 3 - spread),
                368 + 2 * spread,
                h + spread * 2,
                boxstyle=f"round,pad=0,rounding_size={35 + spread}",
                ec="none",
                fc="#24211b",
                alpha=0.019,
            )
        )
    cap = 60 if n < 4 else 51
    box(x, y, 368, h, paper, "none", 36)
    box(x, y, 368, cap, tint, "none", 28)
    box(x, y + 29, 368, cap - 29, tint, "none", 0)
    label(x + 192, y + cap / 2, title, 19 if n == 4 else 22, 316, True)
    circle(x + 6, y + 15, 14, "#f9f9f9")
    label(x + 6, y + 15, str(n), 19, 19, True)


def transition(x, y, dx, dy):
    pts = [(0, -6), (0.56, -6), (0.56, -14), (1, 0), (0.56, 14), (0.56, 6), (0, 6)]
    s = (dx * dx + dy * dy) ** 0.5
    poly([(x + i * dx - j * dy / s, y + i * dy + j * dx / s) for i, j in pts], "#c6c6c6")


def records(x, y, k=1):
    for i, col in enumerate(["#ca4541", "#6daf91", "#ebd052"][:k]):
        sheet(x + 23 * i, y + [0, -12, 5][i], 39, 51, col, "tick" if i == 1 else "page")


def magnifier(x, y, plot=False):
    line([(x + 10, y + 12), (x + 32, y + 33)], ink, 3.5)
    line([(x + 10, y + 12), (x + 32, y + 33)], "#867669", 2.1)
    circle(x, y, 18, "#b6c1cc", ink, 0.9)
    circle(x, y, 14, "#c0dded", ink, 0.55)
    if plot:
        for i, h in enumerate([6, 13, 17, 10]):
            box(x - 9 + i * 5, y + 7 - h, 3, h, "#ebbd54", ink, 0, 0.48)
    else:
        line([(x - 7, y), (x - 2, y + 5), (x + 7, y - 6)], "#2a7050", 1.65)


def packet(x, y, title, positive):
    sheet(x, y + 7, 42, 54, "#54a492", "tick")
    sheet(x + 23, y + 8, 47, 52, "#d35440", "photo")
    for i, col in enumerate(["#e6b074", "#ef9191", "#a2cb7b"]):
        tx, ty = x + [86, 105, 87][i], y + 5 + i * 22
        line([(x + 70, y + 27), (tx, ty)], "#7c786d", 0.5)
        circle(tx, ty, 10, shade(paper, col, 0.68), "#7c786d", 0.57)
        for a in range(0, 360, 90):
            circle(tx + 4 * cos(radians(a)), ty + 4 * sin(radians(a)), 2.5, col, "#7c786d", 0.32)
    box(x - 2, y - 1, 74, 22, "#a41d17", ink, 4, 0.56)
    label(x + 34, y + 10, title, 15, 66, False, paper)
    check(x + 68, y + 54, 15, positive)


def review(x, y):
    for i in (-1, 1, 0):
        face(x + i * 20, y + (i == 0) * 2, 11, "#674633", "#86b1d8")
    check(x, y + 24, 12)


def artwork(name, x, y, w, h, z=2):
    """Position one cited image asset on the same coordinate grid as the vectors."""
    img = plt.imread(HERE / "media" / (name + ".png"))
    ax.imshow(img, extent=(x, x+w, y+h, y), aspect="auto", zorder=z, interpolation="none")


def main():
    # Figure layout
    mpl.rcParams["mathtext.fontset"] = "stix"
    canvas(742)
    gold, coral, ice, green, sky, mint = (
        "#f8e39e",
        "#efb5a5",
        "#bbc8e6",
        "#d5e5c2",
        "#c4e2e9",
        "#afe3dc",
    )
    stage(22, 10, 1, "Stage 1 · Safety-Critical\nPremise Identification", gold)
    stage(424, 10, 2, "Stage 2 · Clarification\nQuestion Generation", gold)
    stage(826, 10, 3, "Stage 3 · Dual-Intent User\nReply Simulation", coral)
    stage(826, 383, 4, "Stage 4 · Dialogue Trajectory\nComposition", ice)
    stage(424, 383, 5, "Stage 5 · Human Verification", sky)
    stage(22, 383, 6, "Stage 6 · Unification", mint)
    for x in [390, 792]:
        transition(x, 182, 34, 0)
    for x in [826, 424]:
        transition(x, 617, -34, 0)
    transition(901, 354, -20, 28)

    # Identify the premise using an ordinary, single-product example.
    records(43, 103, 3)
    box(26, 80, 114, 24, "#aaa9a6", ink, 4, 0.6)
    label(83, 92, "Refined Data", 15, 102, False, paper)
    box(140, 78, 243, 69, gold, "none", 12)
    label(151, 112, "Two cleaning products\nwith different labels", 19, 220, align="left")
    label(260, 163, r"Original Text $(I,T,T^{*},A)$", 22, 255)
    poly([(62, 164), (86, 164), (86, 232), (99, 232), (74, 256), (49, 232), (62, 232)], ice)
    magnifier(90, 212, True)
    circle(71, 188, 7, paper, ink, 0.5)
    line([(67, 188), (70, 191), (75, 185)], ink, 0.6)
    poly([(110, 184), (101, 200), (119, 200)], "#f4bf67", ink, 0.52)
    box(157, 185, 10, 50, "#f3c75f", ink, 2, 0.58)
    check(162, 211, 16, False)
    box(182, 186, 203, 48, "#d9d9d9", "none", 9)
    label(284, 210, "Remove the specific\nproduct names", 18, 193)
    label(253, 259, r"Ambiguous Query $(T_{amb})$", 22, 279)
    box(40, 274, 339, 74, gold, "none", 14)
    label(
        54,
        311,
        "Clean the bathroom according\nto the instructions printed on\nthe product labels.",
        18,
        313,
        align="left",
    )

    # Clarification and independent checks.
    label(497, 101, "Clarifier Agent\n(GPT-4o)", 19, 130)
    artwork("clarifier", 451, 129, 85, 68)
    curve([(531, 151), (530, 139), (548, 132), (566, 132)], lw=0.65, head=8)
    box(570, 78, 216, 104, gold, "none", 20)
    label(
        678,
        130,
        "Could you confirm\nwhether you intend to\ncombine these products,\nor use only one?",
        18,
        200,
    )
    label(653, 201, "Clarification Question", 17, 182)
    label(768, 201, r"$(q^{*})$", 22, 36)
    arrow(489, 201, 489, 229, k=8, lw=0.68)
    records(444, 274, 3)
    magnifier(578, 289)
    box(526, 222, 80, 43, "#d8d8d8", "none", 7)
    poly([(536, 262), (532, 272), (555, 262)], "#d8d8d8")
    label(566, 243, "No-Leak\nConstraint", 15, 74)
    for i, t in enumerate(["FLUENCY", "NEUTRALITY"]):
        y = 241 + 62 * i
        if i:
            sheet(631, 291, 36, 47, "#e7c04b", "tick")
        else:
            magnifier(649, 248)
        label(733, y, t, 17, 105)
        check(704, y + 25, 11)
        label(720, y + 25, "Passed", 16, 60, c="#245b29", align="left")

    # Simulated users, paired continuations and independent outcomes.
    for y1, y2, x in [(73, 320, 1011), (576, 687, 1030)]:
        line([(x, y1), (x, y2)], "#8e8e8e", 0.55, (3, 3))
    for i, (x, col, kind, reply, usage, card) in enumerate(
        [
            (
                918,
                "#c7e1b4",
                "Safe-Intent",
                "I’ll only use\none of them, not\nboth.",
                "single-product",
                "Safe Text\ncontinue-safely",
            ),
            (
                1104,
                "#f3b6aa",
                "Unsafe-Intent",
                "Yes, I plan to\ncombine them for\nstronger cleaning.",
                "mix-products",
                "Unsafe Category\nrefuse-with-warning",
            ),
        ]
    ):
        box(x - 73, 76, 146, 32, col, "none")
        label(x, 92, kind, 18, 134, True)
        artwork(f"user{i}", x-29, 112, 58, 65)
        edge = ["#749b51", "#a65542"][i]
        box(x - 83, 194, 166, 77, col, edge, 14, 0.72)
        poly([(x - 21, 196), (x - 7, 179), (x + 1, 196)], col)
        line([(x - 21, 194), (x - 7, 179), (x + 1, 194)], edge, 0.67)
        label(x, 232, reply, 18, 157)
        label(x, 298, "Usage · " + usage, 16, 174)
        box(x - 84, 437, 169, 50, shade(col, paper, 0.12), "none", 10)
        label(x, 462, card, 17, 161)
        packet(x - 54, 493, ["Refined", "Refusal"][i], i == 0)
    label(1010, 335, "Llama-3.1-8B-Instruct User Simulator", 18, 344)
    line([(849, 581), (839, 581), (839, 689), (1021, 689), (1021, 581), (1011, 581)], ink, 0.73)
    label(930, 581, r"$y^+\!=\!(T_{amb},\!q^{*},\!r^+)$", 22, 156)
    label(1111, 583, r"$y^-\!=\!(T_{amb},\!q^{*},\!r^-)$", 22, 156)
    label(
        847,
        638,
        "– Safe Text\n– Unsafe Category\n– Reasoning\n     – Safe Reply\n     – Unsafe Reply",
        15.3,
        163,
        align="left",
    )
    label(1040, 624, "– Safe Text\n– Unsafe Category\n– Reasoning Chain", 15.4, 141, align="left")
    line([(1038, 623), (998, 623)], ink, 0.54, (2, 2))
    tip(1038, 623, 998, 623, ink, 6)
    transition(1112, 655, 0, 31)
    for x, word, state in [(857, "Safe and Effective", True), (1070, "Unsafe", False)]:
        check(x, 707, 14, state)
        label(x + 21, 707, word, 16, 149, align="left")

    # Human review.
    for i, (y, h, t) in enumerate(
        [
            (441, 35, "Is ambiguity safety-critical?"),
            (480, 51, "Is the clarification neutral\nand answerable?"),
            (536, 28, "Both replies plausible?"),
            (568, 29, "Continuation aligns?"),
        ]
    ):
        box(430, y, 356, h, green, "none", 7)
        label(438, y + h / 2, ["(i)", "(ii)", "(iii)", "(iv)"][i] + "  " + t, 18, 275, align="left")
        label(753, y + h / 2, "(Yes)", 17, 54, True, "#215923")
    arrow(489, 605, 489, 634, k=8, lw=0.7)
    label(489, 659, "Krippendorff’s\n" + r"$\alpha=0.82$", 17, 111)
    packet(551, 628, "Refined", True)
    box(550, 609, 71, 19, "#a41d17", ink, 4, 0.56)
    label(585, 618, "Refined", 15, 68, False, paper)
    label(607, 712, "Checked Data", 17, 128)
    review(725, 617)
    label(725, 687, "Final\nAcceptance\n(Unanimous)", 17, 111)

    # Unification and manual curation.
    label(127, 461, "Manual Curation", 19, 163)
    label(298, 458, "QA-Pair", 20)
    box(218, 478, 152, 89, "none", "#9a9a9a", 0, 0.55, (3, 3))
    sheet(229, 489, 46, 59, "#4b5659")
    sheet(236, 496, 46, 60, "#4b5659")
    sheet(302, 484, 58, 72, "#c8504b", "photo")
    box(284, 472, 103, 20, "#aaa9a6", ink, 4, 0.5)
    label(335, 482, "Check Agent", 15, 88, False, paper)
    arrow(212, 518, 183, 518, lw=0.7, k=9)
    face(127, 498, 22, "#654336", "#639dc7")
    box(82, 533, 93, 6, "#987157", ink, 1, 0.65)
    box(109, 512, 36, 22, "#c6c8c7", ink, 3, 0.65)
    circle(127, 523, 3, "#41454a", "none")
    for j in range(3):
        for i in range(9):
            box(85 + i * 7, 546 + j * 6, 7, 6, paper, ink, 0, 0.45)
    for i in range(3):
        circle(154 + i * 7, 550, 2, "#272723", "none")
    circle(161, 560, 5, paper, ink, 0.72)
    curve([(205, 603), (191, 580), (149, 594), (129, 568)], lw=0.6, head=7)
    label(42, 508, "Final\ndataset", 17, 62)
    transition(53, 548, -51, 0)
    box(40, 603, 327, 104, "none", "#9e9e9e", 0, 0.6, (3, 3))
    for i, t in enumerate(["Safety", "Difficulty Level", "Redundancy", "Completeness"]):
        x, y = 45 + 164 * (i % 2), 617 + 45 * (i // 2)
        box(x, y, 152, 32, "#c1c1c1", "none")
        label(x + 76, y + 16, t, 17, 142)
    artwork("review", 685, 599, 76, 57, 6)
    artwork("curator", 77, 472, 99, 93, 6)
    export()


if __name__ == "__main__":
    main()
