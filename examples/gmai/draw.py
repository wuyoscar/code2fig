# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Anatomy callouts across two banks.

GMAI-MMBench · Fig. 2
https://arxiv.org/abs/2408.03361
The schematic outlines are illustrative. The optional media mode requires the original PDF.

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
    return t


def shade(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(to_rgb(a), to_rgb(b)))


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    # Matplotlib splits path attributes over lines with trailing spaces.
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


def body():
    """Mirrored contours, vector lighting, ribs and guide lines. Schematic artwork."""
    navy, blue, ice = "#071d37", "#087ab2", "#64defc"
    # One continuous lateral contour from crown to sole, then back up to the hip.
    profile = [
        (0, 53),
        (31, 53),
        (30, 80),
        (28, 98),
        (34, 88),
        (38, 105),
        (29, 116),
        (26, 130),
        (20, 128),
        (22, 152),
        (36, 173),
        (55, 168),
        (79, 177),
        (102, 188),
        (110, 206),
        (106, 234),
        (110, 250),
        (113, 283),
        (121, 297),
        (144, 324),
        (133, 339),
        (158, 424),
        (164, 423),
        (182, 436),
        (189, 452),
        (188, 461),
        (174, 443),
        (169, 442),
        (168, 453),
        (188, 479),
        (182, 484),
        (179, 488),
        (167, 462),
        (164, 464),
        (161, 469),
        (179, 493),
        (172, 497),
        (166, 501),
        (161, 471),
        (155, 468),
        (152, 470),
        (164, 499),
        (157, 500),
        (151, 501),
        (150, 475),
        (146, 467),
        (143, 470),
        (146, 491),
        (140, 490),
        (136, 489),
        (136, 466),
        (133, 461),
        (128, 453),
        (133, 431),
        (129, 417),
        (119, 371),
        (95, 357),
        (89, 313),
        (86, 284),
        (72, 276),
        (68, 242),
        (64, 280),
        (51, 302),
        (61, 346),
        (62, 368),
        (72, 413),
        (76, 446),
        (89, 508),
        (69, 532),
        (73, 577),
        (81, 618),
        (68, 625),
        (79, 647),
        (87, 681),
        (63, 728),
        (66, 773),
        (67, 792),
        (81, 799),
        (100, 809),
        (110, 821),
        (67, 816),
        (45, 813),
        (33, 811),
        (42, 792),
        (41, 775),
        (44, 730),
        (23, 701),
        (36, 643),
        (40, 625),
        (28, 600),
        (25, 571),
        (21, 540),
        (3, 510),
        (3, 463),
        (2, 457),
        (1, 452),
        (0, 453),
    ]
    cx = 623
    for sign in (1, -1):

        def coords(pts, sign=sign):
            return [(cx + sign * x, y) for x, y in pts]

        def stroke(pts, c=ice, w=0.35):
            line(coords(pts), c, w)

        def bez(pts, c=blue, w=0.42, fill="none"):
            curve(coords(pts), c, w, fill)

        # Tapered highlight bands follow each contour without raster shading.
        for i in range(12):
            k = i / 11
            outline = [
                (
                    x * (1 - 0.16 * k * max(0, min(1, (403 - y) / 80)))
                    if x >= 112
                    else x * (1 - 0.16 * k),
                    y + (1 - y / 816) * k * 4,
                )
                for x, y in profile
            ]
            bez(outline, "none", 0, shade(blue, navy, k**0.65))
        bez(profile, "#0395ce", 0.47)
        for x, y, rx, ry in [
            (0, 88, 28, 34),
            (31, 223, 38, 57),
            (29, 392, 29, 58),
            (43, 491, 27, 57),
            (56, 670, 18, 54),
        ]:
            if x == 0 and sign == -1:
                continue
            for i in range(11):
                circle(
                    cx + sign * x,
                    y,
                    rx * (1 - i / 13),
                    shade("#0a2d4b", "#0b5781", i / 11),
                    "none",
                    ry=ry * (1 - i / 13),
                )
        bez([(0, 143), (12, 147), (24, 130), (27, 115)], ice)
        bez([(4, 99), (8, 88), (21, 90), (23, 97)], blue)
        bez([(5, 100), (9, 104), (15, 103), (19, 98)], blue)
        circle(cx + sign * 12, 99, 2, navy, blue, 0.33)
        stroke([(2, 98), (2, 108), (6, 113), (1, 115)], blue)
        stroke([(0, 125), (6, 124), (12, 126)], blue)
        bez([(4, 165), (22, 176), (63, 155), (76, 193)], ice, 0.54)
        bez([(3, 189), (18, 177), (53, 171), (65, 195)], ice, 0.6)
        bez([(5, 235), (28, 258), (43, 242), (60, 247)], ice, 0.36)
        for j in range(9):
            y = 194 + j * 10
            d = 46 + 8 * sin(j * 0.46)
            bez(
                [
                    (3, y),
                    (17, y + 7),
                    (d - 8, y - 14),
                    (d, y + 1),
                    (d + 10, y + 12),
                    (d - 7, y + 25),
                    (d - 12, y + 26),
                ],
                "#247faf",
                0.62,
            )
        # Arm, palm, knee and toe guides.
        for a in [0, 4]:
            stroke([(76 + a, 203), (103 + a, 309), (102 + a, 327), (136 + a, 423)], "#2389bb", 0.6)
            stroke(
                [(44 + a, 425), (61 + a, 499), (58 + a, 590), (55 + a, 623), (52 + a, 766)],
                "#2a84b7",
                0.6,
            )
        bez(
            [(8, 355), (27, 341), (58, 358), (53, 381), (47, 410), (27, 399), (24, 435)],
            "#379eca",
            0.8,
        )
        bez(
            [(10, 431), (19, 420), (18, 399), (39, 405), (55, 420), (25, 456), (10, 445)],
            "#379eca",
            0.8,
        )
        for a in range(4):
            x = 12 + 10 * a
            bez(
                [
                    (x, 314),
                    (x + 14, 312),
                    (x - 12, 341),
                    (x + 5, 346),
                    (x + 20, 360),
                    (x, 375),
                    (x + 4, 388),
                ],
                "#3185b5",
                0.48,
            )
        for x, y in [(77, 202), (104, 315), (141, 426), (42, 424), (56, 595), (56, 771)]:
            circle(cx + sign * x, y, 8, "none", "#36a4cc", 0.52, 9)
            circle(cx + sign * x, y, 13, "none", "#1f7dab", 0.45, 12)
        for j in range(5):
            stroke(
                [
                    (140 + j * 2, 424),
                    (143 + 4 * j, 446),
                    (141 + j * 7, 467),
                    (142 + 9 * j, 482 - abs(2 - j) * 4),
                ],
                blue,
                0.4,
            )
            stroke([(54, 773), (49 + 5 * j, 796), (48 + 10 * j, 811)], "#40b7e2", 0.54)
            circle(cx + sign * (48 + 10 * j), 811, 3.8, "none", "#58d0f6", 0.35, 3)
        # Two fine vascular strokes on either side.
        for off, color in [(0, "#e26775"), (5, "#1c8def")]:
            stroke(
                [
                    (7 + off, 137),
                    (7 + off, 177),
                    (58 + off, 176),
                    (84 + off, 222),
                    (100 + off, 299),
                    (120 + off, 324),
                    (130 + off, 372),
                    (148 + off, 424),
                ],
                color,
                0.48,
            )
            stroke(
                [
                    (3 + off, 220),
                    (6 + off, 354),
                    (27 + off, 379),
                    (39 + off, 427),
                    (51 + off, 483),
                    (54 + off, 561),
                    (50 + off, 594),
                    (62 + off, 627),
                    (51 + off, 680),
                    (55 + off, 773),
                ],
                color,
                0.51,
            )
            stroke([(2 + off, 240), (10 + off, 215), (24 + off, 205), (32 + off, 190)], color, 0.45)
            stroke([(5 + off, 287), (20 + off, 297), (42 + off, 280)], color, 0.43)
            stroke([(48 + off, 594), (60 + off, 582), (68 + off, 580)], color, 0.37)
    for y in range(147, 360, 8):
        box(617, y, 12, 5, "#175087", "#75d3ec", 2, 0.3)
    for i in range(15):
        circle(
            626 + i * 0.38,
            222 - i * 0.32,
            19 - i,
            shade("#5a3540", "#eeaa92", i / 16),
            "none",
            ry=22 - i,
        )
    curve([(619, 215), (617, 194), (639, 187), (639, 207)], "#95544b", 2.5)
    curve([(623, 219), (630, 212), (627, 208), (642, 203)], "#dbc1a9", 1.35)


def leaders():
    for x, y, w, h, col in [
        (583, 46, 76, 109, "#97ce71"),
        (563, 167, 117, 107, "#f0d781"),
        (571, 308, 103, 44, "#98b7d1"),
        (563, 359, 117, 101, "#bacbdc"),
    ]:
        box(x, y, w, h, "none", col, 0, 0.95, (4, 3))
    for caption, x, y, points in [
        ("Head and Neck", 408, 88, [(348, 99), (602, 99)]),
        ("Abdomen", 402, 300, [(348, 311), (459, 311), (459, 330), (568, 330)]),
        ("Pelvic", 392, 469, [(348, 480), (622, 480), (622, 458)]),
        ("Skin", 388, 590, [(348, 601), (449, 601), (449, 638), (551, 638)]),
        ("Head and\nNeck", 802, 37, [(850, 59), (755, 59), (755, 101), (659, 101)]),
        ("Thorax", 815, 165, [(850, 176), (680, 176)]),
        ("Abdomen", 812, 393, [(850, 404), (773, 404), (773, 330), (675, 330)]),
        ("Muscle", 796, 613, [(850, 624), (745, 624), (745, 460), (691, 460)]),
        ("Bone", 795, 713, [(850, 724), (722, 724), (722, 390), (663, 390)]),
    ]:
        label(x, y, caption, 15)
        line(points, ink, 0.69, (4, 3))
        tip(*points[-2], *points[-1], ink, 6)


def load_reference(width, height):
    """Accept only a matching, full-bleed figure PDF supplied by the user."""
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, help="Single figure PDF with its original image")
    args = parser.parse_args()
    if args.reference is None:
        return None
    if args.reference.resolve() == (HERE / "figure.pdf").resolve():
        parser.error("Keep the reference separate from the output figure.pdf.")
    try:
        import pymupdf as pdf
    except ImportError:
        parser.error("For local media use uv run --with pymupdf draw.py --reference FILE")
    with pdf.open(args.reference) as doc:
        images = doc[0].get_image_info(xrefs=True) if len(doc) == 1 else []
        if (
            len(images) != 1
            or (images[0]["width"], images[0]["height"]) != (width, height)
            or doc[0].rotation
            or not images[0]["xref"]
            or any(abs(a - b) > 1 for a, b in zip(images[0]["bbox"], doc[0].rect))
        ):
            parser.error(
                f"Expected one full-page {width} × {height} image. Check the edition and crop."
            )
        image = pdf.Pixmap(doc, images[0]["xref"])
        if image.colorspace is None or image.colorspace.n != 3 or image.alpha:
            parser.error("Expected the original RGB image.")
        return image.pil_image()


def place_detail(source, bounds, frame):
    """Embed only the requested media tile. Leave surrounding typography editable."""
    import numpy as np

    detail = source.crop(bounds)
    x, y, w, h = frame
    scale = min(w / detail.width, h / detail.height)
    a, b = detail.width * scale / 2, detail.height * scale / 2
    u, v = x + w / 2, y + h / 2
    ax.imshow(
        np.asarray(detail),
        extent=(u - a, u + a, v + b, v - b),
        aspect="auto",
        zorder=1.5,
        interpolation="none",
    )


# Content slots in the 1200 × 882 reference grid, excluding captions and other labels.
crops = {
    "quality": (19, 32, 57, 73),
    "retina": (15, 142, 63, 177),
    "abdomen": (18, 256, 64, 295),
    "vessels": (18, 357, 63, 405),
    "pelvic": (18, 464, 63, 522),
    "skin": (16, 585, 60, 643),
    "count": (15, 705, 59, 767),
    "cells": (15, 817, 59, 863),
    "neck": (864, 53, 912, 106),
    "thorax": (864, 160, 911, 221),
    "action": (864, 276, 913, 327),
    "workflow": (865, 384, 913, 430),
    "muscle": (866, 619, 910, 654),
    "bone": (866, 711, 913, 764),
    "microscopy": (868, 825, 912, 869),
    **{f"instruments{i + 1}": (921 + 41 * i, 479, 962 + 41 * i, 521) for i in range(5)},
}


def media(source, key, x, y, w, h):
    """Optional user-owned panels. Letterbox each one without distorting the source."""
    if source is not None:
        bounds = tuple(
            round(z * source.size[i % 2] / (1200, 882)[i % 2]) for i, z in enumerate(crops[key])
        )
        place_detail(source, bounds, (x, y, w, h))
    else:
        box(x, y, w, h, "#fafbfc", "#778097", 0, 0.48, (2, 2))
        # A recessed frame marks missing material, without simulated observations.
        for a, b in [(0, 0), (w, 0), (0, h), (w, h)]:
            line(
                [
                    (x + a + (7 if not a else -7), y + b),
                    (x + a, y + b),
                    (x + a, y + b + (7 if not b else -7)),
                ],
                "#556179",
                0.9,
            )


def bank(source, x, items):
    """Irregular row heights preserve the source bands and the five-frame strip."""
    for key, y, h, fill, task, domain, level, query, focus in items:
        box(x, y, 348, h, fill, "none", 0)
        box(x + 9, y + 5, 330, h - 10, "none", "#152748", 0, 0.71, (4, 3))
        if key == "instruments":
            label(x + 174, y + 17, task, 15.6, 311, True, "#b54108")
            for i in range(5):
                media(source, key + str(i + 1), x + 58 + 47 * i, y + 30, 44, 41)
            label(x + 174, y + 87, query, 15, 321)
            label(x + 174, y + 110, domain + "   ·   " + level, 15, 321, True, "#983b3a")
            continue
        tall = h >= 96
        label(x + 174, y + 17, task, 15.7, 312, True, "#b54108")
        if tall:
            label(x + 174, y + 36, domain + "   ·   " + level, 15, 309, False, "#772d37")
        top = y + (48 if tall else 30)
        th = y + h - top - 10
        media(source, key, x + 16, top, 45, th)
        label(x + 68, top + th * 0.26, query, 15, 264, align="left")
        label(x + 68, top + th * 0.74, "Level" if not tall else "Focus", 15, 48, align="left")
        box(x + 121, top + th * 0.74 - 9, 206, 18, "#a0ef98", "none", 1)
        label(x + 224, top + th * 0.74, focus if tall else level, 15, 201)


def main():
    # Figure layout
    source = load_reference(4096, 3010)
    canvas(882)
    body()
    leaders()
    sage, peach, grey = "#e2efd9", "#fae4d6", "#e7e6e6"
    bank(
        source,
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
        source,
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
