# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Anatomy callouts across two banks.

GMAI-MMBench · Fig. 2
https://arxiv.org/abs/2408.03361
The anatomy illustration and individual medical images come from the cited paper.

Run with uv run draw.py. Adjust the layout below the drawing helpers.
"""

from math import sin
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
    return t


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


def artwork(name, x, y, w, h, z=2):
    """Position one cited image asset on the same coordinate grid as the vectors."""
    img = plt.imread(HERE / "media" / (name + ".png"))
    ax.imshow(img, extent=(x, x+w, y+h, y), aspect="auto", zorder=z, interpolation="none")


def media(key, x, y, w, h):
    artwork(key, x, y, w, h)


def bank(x, items):
    """Irregular row heights preserve the source bands and the five-frame strip."""
    for key, y, h, fill, task, domain, level, query, focus in items:
        box(x, y, 348, h, fill, "none", 0)
        box(x + 9, y + 5, 330, h - 10, "none", "#152748", 0, 0.71, (4, 3))
        if key == "instruments":
            label(x + 174, y + 17, task, 15.6, 311, True, "#b54108")
            for i in range(5):
                media(key + str(i + 1), x + 58 + 47 * i, y + 30, 44, 41)
            label(x + 174, y + 87, query, 15, 321)
            label(x + 174, y + 110, domain + "   ·   " + level, 15, 321, True, "#983b3a")
            continue
        tall = h >= 96
        label(x + 174, y + 17, task, 15.7, 312, True, "#b54108")
        if tall:
            label(x + 174, y + 36, domain + "   ·   " + level, 15, 309, False, "#772d37")
        top = y + (48 if tall else 30)
        th = y + h - top - 10
        media(key, x + 16, top, 45, th)
        label(x + 68, top + th * 0.26, query, 15, 264, align="left")
        label(x + 68, top + th * 0.74, "Level" if not tall else "Focus", 15, 48, align="left")
        box(x + 121, top + th * 0.74 - 9, 206, 18, "#a0ef98", "none", 1)
        label(x + 224, top + th * 0.74, focus if tall else level, 15, 201)


def main():
    # Figure layout
    canvas(882)
    artwork("anatomy", 349, 1, 499, 880)
    sage, peach, grey = "#e2efd9", "#fae4d6", "#e7e6e6"
    bank(
        0,
        [
            (
                "quality",
                1,
                85,
                sage,
                "Image Quality Grading",
                "Ophthalmology",
                "Image level",
                "Evaluate the image quality",
                "Quality rating",
            ),
            (
                "retina",
                86,
                112,
                sage,
                "Nervous Tissue",
                "Ophthalmology",
                "Contour level",
                "Locate the highlighted structure",
                "Retinal layer",
            ),
            (
                "abdomen",
                198,
                108,
                peach,
                "Organ Recognition · Abdomen",
                "Gastroenterology",
                "Mask level",
                "Which organ is marked?",
                "Abdominal region",
            ),
            (
                "vessels",
                306,
                118,
                peach,
                "Blood Vessels Recognition",
                "Hematology",
                "Contour level",
                "Identify the outlined vessel",
                "Vessel contour",
            ),
            (
                "pelvic",
                424,
                111,
                "#e3dffa",
                "Organ Recognition · Pelvic",
                "Urology",
                "Contour level",
                "Locate the pelvic structure",
                "Marked region",
            ),
            (
                "skin",
                535,
                132,
                "#bdfafa",
                "Disease Diagnosis",
                "Dermatology",
                "Contour level",
                "Compare the marked features",
                "Skin lesion",
            ),
            (
                "count",
                667,
                112,
                grey,
                "Counting",
                "Hematology",
                "Image level",
                "Count the highlighted cells",
                "Lymphocytes",
            ),
            (
                "cells",
                779,
                103,
                grey,
                "Cell Recognition",
                "Hematology",
                "Box level",
                "Which cell is inside the box?",
                "Cell type",
            ),
        ],
    )
    bank(
        850,
        [
            (
                "neck",
                1,
                118,
                sage,
                "Organ Recognition · Head and Neck",
                "Head and Neck Surgery",
                "Contour level",
                "Which structure is outlined?",
                "Marked anatomy",
            ),
            (
                "thorax",
                119,
                114,
                "#fff2cf",
                "Organ Recognition · Thorax",
                "Pulmonary Medicine",
                "Mask level",
                "Locate the visible organ",
                "Thoracic region",
            ),
            (
                "action",
                233,
                109,
                peach,
                "Surgeon Action Recognition",
                "Urology",
                "Box level",
                "Identify the highlighted action",
                "Surgical action",
            ),
            (
                "workflow",
                342,
                101,
                peach,
                "Surgical Workflow Recognition",
                "General Surgery",
                "Image level",
                "Which phase is shown?",
                "Procedure phase",
            ),
            (
                "instruments",
                443,
                131,
                peach,
                "Surgical Instrument Recognition",
                "General Surgery",
                "Box level",
                "Identify the instrument across frames",
                "",
            ),
            (
                "muscle",
                574,
                99,
                "#f2c0d1",
                "Muscle",
                "Sports Medicine",
                "Mask level",
                "Which muscle is marked?",
                "Muscle group",
            ),
            (
                "bone",
                673,
                103,
                "#ff9f9d",
                "Bone",
                "Orthopedic Surgery",
                "Contour level",
                "Describe the outlined bone",
                "Bone region",
            ),
            (
                "microscopy",
                776,
                106,
                grey,
                "Microorganism Recognition",
                "Pathology",
                "Image level",
                "What does this field show?",
                "Image content",
            ),
        ],
    )
    export()


if __name__ == "__main__":
    main()
