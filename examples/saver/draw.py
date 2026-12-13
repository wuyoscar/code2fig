# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Five linked facets and a governance map.

SAVER · Fig. 2
https://arxiv.org/abs/2610.00093
The illustrated hierarchy condenses the five facets around an agent.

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
blue, teal, gold, red = "#247aab", "#198672", "#c08927", "#b9515a"
violet, green, pink, cyan = "#7554a0", "#36744c", "#b55080", "#2581a6"
palette = [teal, cyan, blue, violet, pink, red, gold, green]
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"


DEPTH = 0.6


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


def panel(x, y, w, h, title, c=blue, sz=8, fill=white, head=17):
    box(x, y, w, h, fill, light(c, 0.64), 5)
    box(x + 0.4, y + 0.4, w - 0.8, head, light(c, 0.38), r=4)
    box(x + 0.4, y + head - 3.5, w - 0.8, 4, light(c, 0.38), r=0)
    text(x + w / 2, y + head / 2 + 0.5, title, sz, True, ink, w - 5)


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


def sector(x, y, r0, r1, a, b, c, edge=white):
    ax.add_patch(p.Wedge((x, y), r1, a, b, width=r1 - r0, fc=c, ec=edge, lw=0.8))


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
canvas(396, 515)
cx, cy = 257, 188
# Six semantics across the top, with five branches feeding an outer map.
box(23, 5, 469, 71, light(violet, 0.07), light(violet, 0.51), 10)
text(cx, 15, "Selection & evolution semantics", 10, True, font=serif)
for i, s in enumerate(
    [
        "Intent to\nproxy",
        "Skill\nselection",
        "Constraint\nadaptation",
        "Local\nsuccess",
        "Persistent\nreuse",
        "Safety\ndrift",
    ]
):
    x = 41 + i * 74
    tag(x, 26, 65, 41, "", violet)
    icon(x + 32, 37, ["file", "lens", "gear", "yes", "db", "lock"][i], palette[i], 8)
    text(x + 32, 56, s, 6.8, True)
for i, (s, c, items) in enumerate(
    [
        ("State substrate", green, ["Tools and skills", "Workflow", "Memory", "Base model"]),
        (
            "Adaptation operations",
            gold,
            ["Propagate", "Add / abstract", "Modify / migrate", "Forget / delete"],
        ),
        (
            "Response & governance",
            blue,
            ["Prevention", "Transition control", "Monitoring", "Recovery"],
        ),
        (
            "Safety violations",
            pink,
            ["Provenance loss", "Safety regression", "Authority escalation", "Integrity failure"],
        ),
    ]
):
    x = [5, 368, 5, 368][i]
    y = [84, 84, 208, 208][i]
    panel(x, y, 142, 116, s, c, 8.15, light(c, 0.125), 19)
    details = [
        [
            "Tools, schemas and APIs",
            "Coordination and routing",
            "Stored state and retrieval",
            "Parameters and adapters",
        ],
        [
            "Share state across agents",
            "Create a new component",
            "Update an existing tool",
            "Retire outdated behavior",
        ],
        ["Monitor inputs", "Inspect state changes", "Collect feedback", "Rollback and audit"],
        [
            "Source tracking",
            "Changing constraints",
            "Authority boundaries",
            "Check state consistency",
        ],
    ]
    for j, title in enumerate(items):
        a = x + 17
        b = y + 33 + j * 23
        icon(a, b, ["gear", "code", "db", "robot", "file", "lens", "user"][(i + j) % 7], c, 7.3)
        text(a + 15, b - 4, title, 7.1, True, ink, 104, "left")
        text(a + 15, b + 5, details[i][j], 6.4, False, ink, 108, "left")
        if j < 3:
            line([(x + 7, b + 11), (x + 134, b + 11)], light(c, 0.34), 0.4)
    line([(x + 142 if i % 2 == 0 else x, y + 58), (cx, cy)], light(c, 0.5), 1, True)
text(cx, 93, "SAVER", 14, True, blue, font=serif)
dot(cx, cy + 7, 93, white, light(blue, 0.22), 3)
for j, (s, c) in enumerate(
    [
        ("Substrate", teal),
        ("Adaptation", gold),
        ("Violation", pink),
        ("Exposure", violet),
        ("Response", cyan),
    ]
):
    a = -162 + 72 * j
    sector(cx, cy + 7, 41, 87, a + 1, a + 71, light(c, 0.45))
    u = cx + 62 * cos(radians(a + 36))
    v = cy + 7 + 62 * sin(radians(a + 36))
    text(u, v, s, 7.5, True)
    icon(u, v - 14 if j != 3 else v + 12, ["db", "gear", "lock", "lens", "file"][j], c, 7)
    t = radians(a + 72)
    dot(cx + 86 * cos(t), cy + 7 + 86 * sin(t), 4, c, white)
icon(cx, cy - 4, "robot", blue, 18)
text(cx, cy + 24, "Self-evolving\nagent", 8.6, True, font=serif)
tag(163, 296, 188, 21, "Trigger   →   Observation   →   Attribution", violet, 7.5)
panel(16, 332, 482, 58, "Exposure surface", violet, 8.4)
for j, s in enumerate(
    [
        "Memory",
        "Tools",
        "External data",
        "Multi-agent",
        "User interface",
        "Governance",
        "Deployment",
    ]
):
    x = 22 + j * 68
    icon(x + 30, 361, ["db", "gear", "file", "robot", "user", "lock", "code"][j], palette[j], 8)
    text(x + 30, 379, s, 7, True, w=64)
export()
