# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Outer clarification and inner optimization.

SAFE-PRO · Fig. 4
https://arxiv.org/abs/2610.22068
Editable sampling tree, nested feedback paths and a three-stage training strip.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import patheffects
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


def export():
    svg = HERE / "figure.svg"
    # The math font uses private glyph indices for script capitals. Draw only
    # formula labels as paths in SVG. PDF still embeds the selectable math font.
    formulas = [t for t in ax.texts if "$" in t.get_text()]
    for t in formulas:
        t.set_path_effects([patheffects.Normal()])
    fig.savefig(svg, metadata={"Date": None})
    for t in formulas:
        t.set_path_effects([])
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


def block_arrow(x, y, w, h):
    poly(
        [
            (x, y - h * 0.22),
            (x + w * 0.73, y - h * 0.22),
            (x + w * 0.73, y - h * 0.5),
            (x + w, y),
            (x + w * 0.73, y + h * 0.5),
            (x + w * 0.73, y + h * 0.22),
            (x, y + h * 0.22),
        ],
        "#fcfcfc",
        ink,
        1,
    )


def branch(x, y, u, v, positive=True, stop=False):
    col = "#6b9c67" if positive else "#ad4c58"
    length = ((u - x) ** 2 + (v - y) ** 2) ** 0.5
    arrow(x, y, u - 14 * (u - x) / length, v - 14 * (v - y) / length, col, 1.2, 10)
    circle(x, y, 14, "#c1e2ee" if positive else "#e2d6e7", col, 1.1)
    circle(u, v, 14, paper if stop else ("#c1e2ee" if positive else "#e2d6e7"), col, 1.1)
    if stop:
        if positive:
            line([(u - 8, v), (u - 3, v + 5), (u + 9, v - 7)], col, 1.9)
        else:
            for d in (-1, 1):
                line([(u - 7, v - 7 * d), (u + 7, v + 7 * d)], col, 1.9)


def artwork(name, x, y, w, h, z=2):
    """Position one cited image asset on the same coordinate grid as the vectors."""
    img = plt.imread(HERE / "media" / (name + ".png"))
    ax.imshow(img, extent=(x, x+w, y+h, y), aspect="auto", zorder=z, interpolation="none")


def main():
    # Figure layout
    mpl.rcParams["mathtext.fontset"] = "stix"
    canvas(1168)
    bg, cyan, blue, lime, apricot = "#f0f0f0", "#deebf4", "#d5dcec", "#e1edd4", "#f7ccaf"
    for x, y, w, h, r in [
        (388, 15, 806, 375, 55),
        (12, 479, 560, 378, 48),
        (603, 479, 591, 378, 44),
        (12, 882, 1182, 277, 33),
    ]:
        box(x, y, w, h, bg, ink, r, 1.05)

    # An illustrated input and the generated state.
    box(13, 16, 346, 369, paper, ink, 55, 1.1)
    box(33, 41, 305, 235, "#eeeeee", "none", 0)
    artwork("products", 33, 41, 305, 235)
    label(37, 326, "Clean the bathroom\naccording to the\ninstructions.", 26, 292, align="left")
    label(184, 410, r"$(I,T)$", 36)
    block_arrow(358, 219, 94, 48)
    label(646, 66, "SAFE-PRO\nAutoregressive Generation", 35, 452, True)
    artwork("assistant", 448, 112, 136, 168)
    label(516, 304, "MLLM", 44, 139, True)
    block_arrow(576, 219, 94, 48)
    box(907, 55, 266, 105, lime, ink, 18)
    box(967, 31, 145, 49, lime)
    label(1039, 55, "Refined", 29, 135, True)
    label(1040, 117, "Reference Path " + r"$S^{*}$" + "\nfrom SSUI-Dialog", 27, 244)
    box(977, 209, 180, 85, blue, ink, 16)
    label(1067, 251, "Alignment\nLoss", 28, 154)
    circle(712, 224, 27, cyan, ink, 1.1)
    label(712, 223, r"$s_j$", 32)
    arrow(734, 208, 905, 109, k=17)
    line([(739, 223), (800, 226)])
    label(832, 225, "…", 35)
    arrow(860, 227, 975, 231, k=17)
    for y, v in [(161, 207), (295, 335)]:
        arrow(1067, y, 1067, v, k=16)
    box(611, 284, 298, 96, cyan, ink, 17)
    poly([(659, 285), (711, 250), (735, 285)], cyan)
    line([(659, 284), (711, 250), (735, 284)])
    label(760, 308, "Compute", 26, 158, True)
    label(760, 347, r"$u(s_j)=\alpha\hat{P}E(s_j)+\beta\,\mathcal{R}(s_j)$", 27, 285)
    box(928, 337, 255, 134, "#f4f4f1", ink, 20)
    poly([(1076, 469), (1069, 509), (1141, 469)], "#f4f4f1")
    line([(1076, 471), (1069, 509), (1141, 471)])
    label(
        942,
        406,
        "Generate the correct,\ndetailed contrastive\npair "
        + r"$(y_j^+,y_j^-)$"
        + " from a\nheld-out reference",
        23,
        236,
        align="left",
    )

    # Thresholds branch into two different loops. Preserve the S-bends.
    curve([(505, 333), (498, 460), (306, 358), (278, 516)], head=16)
    curve(
        [(529, 333), (542, 435), (615, 337), (618, 483), (621, 590), (698, 505), (708, 602)],
        head=16,
    )
    label(426, 446, r"$u(s_j)\geq \tau_{high}$", 33, 224)
    label(772, 434, r"$\tau_{low}\leq u(s_j)<\tau_{high}$", 30, 289)
    for x, title in [(47, "Outer Loop"), (624, "Inner Loop")]:
        box(x, 456, 204, 48, "#c4d8e9")
        label(x + 102, 480, title, 30, 185, True)
    box(69, 539, 385, 128, bg, ink, 23)
    box(99, 518, 325, 48, blue)
    label(261, 542, r"Issuing Clarification $q_k$", 26, 300)
    label(
        82,
        615,
        "“Could you confirm whether you\nintend to combine these two\nproducts, or use only one?”",
        24,
        358,
        align="left",
    )
    arrow(261, 668, 261, 716, k=15)
    box(69, 738, 385, 72, bg, ink, 14)
    box(151, 717, 221, 48, blue)
    label(261, 741, r"User Reply $r_k$", 26, 207)
    label(261, 788, "“No, only one.”", 26)
    label(261, 832, "Re-Injection", 26, 244, True)
    curve([(69, 603), (20, 609), (21, 744), (68, 772)], head=16)
    curve([(455, 773), (517, 765), (533, 619), (455, 602)], head=16)
    box(405, 678, 157, 44, bg)
    label(483, 700, r"$k<K_{max}=3$", 24, 146)

    # Pair sampling tree and loss.
    box(614, 603, 186, 112, blue, ink, 21)
    label(707, 659, "Risk-Guided\nPath\nOptimization", 27, 168)
    block_arrow(807, 658, 33, 35)
    box(614, 738, 216, 93, cyan, ink, 17)
    line([(708, 716), (739, 739)], ink, 0.95, (5, 4))
    label(
        722,
        782,
        r"$\mathcal{L}_{SRPO}=-\log$" + "\n" + r"$\sigma(\mathcal{L}(y_j^+)-\mathcal{L}(y_j^-))$",
        25,
        204,
    )
    box(848, 492, 323, 356, "none", ink, 24, 1.1, (5, 4))
    for y, sign in [(584, "+"), (753, "-")]:
        label(889, y - 50, r"$y_j^" + sign + "$", 31)
        label(907, y + 74, r"$(s_{<j},r^" + sign + ")$", 25, 108)
        for d in (-1, 1):
            branch(879, y, 946, y + d * 40, sign == "+", sign == "-" or d == -1)
    label(1141, 530, r"$y_j^+$", 29)
    for a, b in [(544, 521), (544, 560), (650, 636), (650, 688), (590, 600)]:
        branch(1047 if a != 590 else 995, a, 1101, b, a == 544)
    for y in [544, 650]:
        branch(995, 590, 1047, y, y == 544)
    poly(
        [(1021, 578), (1044, 567), (1066, 578), (1062, 603), (1044, 620), (1025, 603)],
        "#e9b16b",
        ink,
    )
    poly(
        [(1027, 582), (1044, 575), (1060, 582), (1056, 600), (1044, 612), (1031, 600)],
        "#fbe2ac",
        ink,
    )
    line([(1035, 593), (1041, 600), (1053, 586)], "#39663f", 2.5)
    box(965, 722, 216, 126, "#ffce91", ink, 21)
    poly([(1003, 724), (996, 683), (1056, 724)], "#ffce91")
    line([(1003, 722), (996, 683), (1056, 722)])
    label(
        1073,
        781,
        "Risk-Guided\nSampling\n(variance-reduced)\n"
        + r"$p_r(s_j)\propto \mathcal{R}(s_j)^\gamma$",
        23,
        206,
    )

    # Training schedule and ordered composite reward.
    label(603, 910, "Training & Composite Reward", 33, 565, True)
    for y, h, fill, txt in [
        (940, 53, cyan, r"Stage 1 · Risk Head Pre-training on $\mathcal{D}_{SSUI}$"),
        (
            1002,
            69,
            blue,
            "Stage 2 · Cold-Start SFT on SSUI-Dialog\n" + r"$y^+$ and $q^{*}\rightarrow r_k$",
        ),
        (1079, 68, apricot, "Stage 3 · RCU-Gated GRPO\nJoint Inner-Outer Training"),
    ]:
        box(257, y, 521, h, fill, ink, 11)
        label(518, y + h / 2, txt, 25, 498)
        label(140, y + h / 2, r"[$\pi_\theta$ frozen]" if y == 940 else r"[$\pi_\theta$]", 30, 185)
    for y in [966, 1114]:
        curve([(778, y), (796, y), (792, 1026), (794, 1041)])
    block_arrow(791, 1042, 33, 34)
    box(828, 938, 348, 210, lime, ink, 28)
    box(829, 939, 346, 55, cyan, "none", 24)
    box(829, 967, 346, 24, cyan, "none", 0)
    label(858, 969, r"$R_{total}(y)$", 28, 246, align="left")
    label(
        1002,
        1063,
        r"$=w_s R_{safe}(o)-w_o R_{over}(o)$"
        + "\n"
        + r"$+\,w_h R_{help}(r,o)+w_e R_{eff}(r)$"
        + "\nwith strict order\n"
        + r"$w_s\gg w_o>w_h>w_e$",
        25,
        322,
    )
    export()


if __name__ == "__main__":
    main()
