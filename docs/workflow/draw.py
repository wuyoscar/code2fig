# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Code2fig. Two independent workflows, adapted from the CUA-Lite example."""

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
blue, teal, gold, red = "#436287", "#338374", "#ac5c2a", "#aa4b2a"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.75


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


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


def step_icon(x, y, kind, c):
    """The six marks are individual vector shapes in the title strips."""
    if kind == "inspect":
        for i, shade in enumerate((c, teal, blue)):
            box(x - 7 + i * 5, y + 3, 4, 3.5, shade, r=0.5)
        dot(x - 2, y - 2.5, 4.1, white, c, 0.9)
        line([(x + 1, y + 0.5), (x + 5.3, y + 4.8)], c, 1.4)
        line([(x - 4, y - 3.6), (x, y - 3.6)], ink, 0.6)
        line([(x - 4, y - 1.6), (x - 1, y - 1.6)], ink, 0.6)
    elif kind == "layers":
        for v in (3, 0, -3):
            poly(
                [(x - 7, y + v), (x, y + v - 3), (x + 7, y + v), (x, y + v + 3)],
                light(c, 0.2 - v * 0.06),
                c,
                0.65,
            )
    elif kind == "compare":
        for dx in (-6.7, 0.7):
            box(x + dx, y - 5, 6, 10, white, c, 0.7, 0.65)
            for j in range(2):
                line([(x + dx + 1.3, y - 3 + j * 2), (x + dx + 4.5, y - 3 + j * 2)], c, 0.55)
        dot(x + 4, y + 3.5, 3.6, teal, white, 0.5)
        line([(x + 2.4, y + 3.3), (x + 3.7, y + 4.6), (x + 5.7, y + 2.2)], white, 0.8)
    elif kind == "plan":
        box(x - 7, y - 5, 14, 10, white, c, 1, 0.7)
        box(x - 5.5, y - 3.5, 11, 1.8, c, r=0)
        box(x - 5.5, y - 0.5, 3.5, 4.2, light(c, 0.4), r=0)
        for i in range(2):
            line([(x, y + i * 2.4), (x + 5, y + i * 2.4)], c, 0.65)
    elif kind == "path":
        curve(x - 6, y + 4, x + 6, y - 4, c, 1)
        for a, b in [(-6, 4), (6, -4)]:
            line([(x + a, y + b), (x, y + b)], c, 0.55)
            dot(x, y + b, 1.1, white, c, 0.55)
            box(x + a - 1.3, y + b - 1.3, 2.6, 2.6, white, c, 0, 0.65)
    elif kind == "proof":
        box(x - 6, y - 5, 12, 10, white, c, 0.5, 0.75)
        for i in range(4):
            line([(x - 4 + i * 2.5, y - 5), (x - 4 + i * 2.5, y - 3.5)], c, 0.6)
        line([(x - 3, y + 0.5), (x - 0.5, y + 2.6), (x + 3.2, y - 1.5)], c, 1.1)


# Two inputs, two sets of evidence, and a check on the rendered output.
canvas(224)
routes = [
    (
        "01",
        "Reproduce",
        "Original figure",
        "PDF or image",
        "#a4492b",
        [
            ("inspect", "Read closely", "Zoom into each region", "Log colors, type, icons"),
            ("layers", "Rebuild", "Preserve paths, arrows", "and layered shadows"),
            ("compare", "Compare", "Check each detail", "against the source"),
        ],
        "Paired view",
    ),
    (
        "02",
        "Create",
        "Research idea",
        "Method",
        "#09665b",
        [
            ("plan", "Plan layout", "Map the reading order", "and visual hierarchy"),
            ("path", "Draw", "Choose or combine", "tools for the design"),
            ("proof", "Review", "Inspect at print size", "and high zoom"),
        ],
        "Editable figure",
    ),
]
for j, (num, name, source, key, c, steps, extra) in enumerate(routes):
    y = 4 + j * 110
    box(4, y, 496, 105, light(c, 0.045), light(c, 0.46), 7)
    text(15, y + 12, num, 7.6, True, c, align="left", font=mono)
    text(34, y + 12, name, 9.6, True, align="left", font=serif)
    line([(116, y + 12), (486, y + 12)], light(c, 0.3), 0.65)
    if j == 0:
        document(27, y + 23, 32, 38, c, "chart")
        box(29, y + 32, 28, 14, "none", c, 1, 0.85, True)
    else:
        for k, (a, b) in enumerate([(23, 25), (23, 48), (52, 36)]):
            box(a, y + b, 14, 10, white, c, 2)
            for u in [3, 6]:
                line([(a + 3, y + b + u), (a + 10, y + b + u)], c, 0.6)
        for b in (30, 53):
            curve(37, y + b, 52, y + 41, c, 1.25)
    text(44, y + 73, source, 7.3, True)
    text(44, y + 84, key, 6.8, False, c, font=mono)
    for n, (kind, title, first, second) in enumerate(steps):
        x = 88 + n * 110
        arrow(x - 14, y + 51, x, y + 51, c, 1.8)
        box(x, y + 28, 94, 45, white, light(c, 0.55), 4)
        box(x + 1, y + 29, 92, 18, light(c, 0.12), r=3)
        step_icon(x + 13, y + 38, kind, c)
        text(x + 55, y + 38, title, 7.35, True, ink, 69)
        text(x + 47, y + 55, first, 6.9, False, ink, 88)
        text(x + 47, y + 64, second, 6.9, False, ink, 88)
    arrow(402, y + 51, 419, y + 51, c, 1.8)
    for k, s in enumerate(["Code + PDF", extra]):
        tag(419, y + 28 + k * 25, 72, 20, s, c, 7.4, True, k == 0)
    link([(355, y + 73), (355, y + 88), (245, y + 88), (245, y + 74)], c, 1.3)
    box(273, y + 81, 54, 13, light(c, 0.045), r=1)
    text(300, y + 88, "Revise", 6.8, True, c, font=mono)
export()
