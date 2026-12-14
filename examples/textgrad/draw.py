# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""TextGrad, Fig. 1. An editable adaptation of the seven-panel layout.

https://www.nature.com/articles/s41586-025-08661-4
Run with uv run draw.py. All coordinates are in the 2166 x 2360 design grid,
with the origin at upper left. Font sizes are points at a seven-inch width.
"""

import re
from itertools import pairwise
from math import atan2, cos, pi, sin
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import patches as p
from matplotlib import pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import to_rgb
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextToPath

HERE = Path(__file__).resolve().parent
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "svg.fonttype": "none",
        "svg.hashsalt": "code2fig",
        "pdf.fonttype": 42,
    }
)
W, H = 2166, 2360
PT = 504 / W
fig = plt.figure(figsize=(7, 7 * H / W))
ax = fig.add_axes((0, 0, 1, 1), xlim=(0, W), ylim=(H, 0))
ax.set_axis_off()
ink, grey, pale, sky = "#292428", "#625e61", "#e5e6e6", "#b5d3ea"
blue, api, red, green = "#374e9d", "#2b60aa", "#900f1d", "#006d39"
mono, serif = "DejaVu Sans Mono", "DejaVu Serif"
metrics = TextToPath()


def label(x, y, s, size=6.45, color=ink, align="center", bold=False, family=None):
    ax.text(
        x,
        y,
        s,
        size=size,
        color=color,
        ha=align,
        va="center",
        weight="bold" if bold else "normal",
        family=family,
        parse_math=False,
    )


def width(s, size=6.45, family=None):
    prop = FontProperties(family=family, size=size)
    return metrics.get_text_width_height_descent(s, prop, ismath=False)[0] / PT


def lines(x, y, items, spacing=35, **kw):
    for i, s in enumerate(items):
        label(x, y + i * spacing, s, **kw)


def rule(points, color=ink, lw=0.46):
    ax.plot(
        *zip(*points), color=color, lw=lw, solid_capstyle="butt", solid_joinstyle="miter", zorder=1
    )


def poly(points, color=ink, edge="none", lw=0.45):
    ax.add_patch(p.Polygon(points, closed=True, fc=color, ec=edge, lw=lw))


def box(x, y, w, h, fill="white", edge=ink, radius=0, lw=0.46):
    ax.add_patch(
        p.FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor=fill,
            edgecolor=edge,
            lw=lw,
        )
    )


def dot(x, y, r, fill=pale, edge=ink, lw=0.46):
    ax.add_patch(p.Circle((x, y), r, fc=fill, ec=edge, lw=lw))


def arrowhead(start, tip, size=10, color=grey):
    a = atan2(tip[1] - start[1], tip[0] - start[0])

    def pt(u, v):
        return (
            tip[0] + size * (v * sin(a) - u * cos(a)),
            tip[1] - size * (v * cos(a) + u * sin(a)),
        )

    poly([tip, pt(1, 0.4), pt(0.74, 0), pt(1, -0.4)], color)


def link(start, end):
    rule([start, end], grey, 0.32)
    arrowhead(start, end, 8)


def feedback(a, b, c, d):
    """Single cubic, with a gradual darkening toward the head."""
    points, colors = [], []
    for i in range(61):
        t = i / 60
        u = 1 - t
        points.append(
            tuple(
                u**3 * v + 3 * u * u * t * w + 3 * u * t * t * x + t**3 * y
                for v, w, x, y in zip(a, b, c, d)
            )
        )
        colors.append(tuple(1 - t * (1 - k) for k in to_rgb(blue)))
    ax.add_collection(
        LineCollection(
            list(pairwise(points)),
            colors=colors,
            linewidths=0.67,
            capstyle="round",
            zorder=1,
        )
    )
    arrowhead(points[-4], d, 16, blue)


def gradient_box(x, y, w, h, body):
    box(x, y, w, h)
    rule([(x, y + 44), (x + w, y + 44)])
    label(x + w / 2, y + 22, "Gradients", 6.45, blue)
    for i, s in enumerate(body):
        if width(s, 6.25) > w - 16:
            raise ValueError(f"Feedback too wide: {s}")
        label(x + 10, y + 68 + i * 34, s, 6.25, blue, "left")


def fraction(x, y, numerator, denominator, span, color=blue):
    label(x, y - 18, numerator, 6.25, color)
    rule([(x - span / 2, y), (x + span / 2, y)], color)
    label(x, y + 18, denominator, 6.25, color)


def networks():
    # a. Fully connected input and hidden layers.
    label(19, 27, "a", 7.8, bold=True)
    rows = (154, 286, 418)
    for y in rows:
        for dest in rows:
            link((119, y), (315, dest))
        link((405, y), (555, 286))
    link((657, 286), (755, 286))
    for x, values in [(74, ("0.3", "0.5", "−0.1")), (360, ("1.2", "0.7", "−0.4"))]:
        for y, value in zip(rows, values):
            dot(x, y, 45)
            label(x, y, value)
    for x, value, title in [(600, "0.5", "Output"), (808, "0.7", "Loss")]:
        dot(x, 286, 45)
        label(x, 286, value)
        label(x, 388, title)
    for x, y, s in [
        (74, 87, "v₁"),
        (365, 87, "h₁"),
        (211, 132, "0.1"),
        (221, 181, "0.3"),
        (286, 239, "0.2"),
        (300, 338, "−0.1"),
        (215, 397, "−0.05"),
        (425, 198, "0.5"),
        (455, 256, "−0.2"),
        (455, 342, "−0.1"),
        (77, 487, "Input layer"),
        (365, 487, "Hidden layer"),
    ]:
        label(x, y, s)
    feedback((331, 126), (288, 86), (163, 82), (112, 130))
    feedback((600, 241), (578, 190), (480, 121), (404, 138))
    for x, y, name, value in [(205, 54, "∂v₁", "0.124"), (545, 125, "∂h₁", "0.267")]:
        fraction(x, y, "∂Loss", name, 80)
        label(x + 46, y, "= " + value, 6.25, blue, "left")

    # b. Inputs, the three operations, the response and the evaluation.
    label(955, 27, "b", 7.8, bold=True)
    link((1061, 286), (1134, 154))
    link((1061, 286), (1134, 418))
    for y, title, op in zip(
        rows, ("Prompt", "Query", "Tool prompt"), ("LLM", "Search engine", "Tool caller")
    ):
        dot(1016, y, 45)
        label(1003 if y == 418 else 1016, y - 64, title, 6.25)
        box(985, y - 28, 62, 46, sky, ink, 14)
        poly([(1002, y + 16), (1017, y + 31), (1020, y + 16)], sky)
        rule([(1003, y + 18), (1017, y + 31), (1020, y + 17)])
        link((1061, y), (1134, y))
        operation(1134, y, 247 if y == 286 else 237, op)
        link((1381 if y == 286 else 1371, y), (1409, y))
        document(1454, y, "Output")
        link((1499, y) if y == 286 else (1485, y + (32 if y < 286 else -32)), (1575, 286))
    operation(1575, 286, 156, "LLM")
    link((1731, 286), (1771, 286))
    document(1816, 286, "Final output")
    document(1816, 409, "")
    link((1861, 286), (1888, 286))
    link((1840, 371), (1888, 286))
    operation(1888, 286, 156, "LLM")
    link((2044, 286), (2074, 286))
    document(2119, 286, "")
    for x, y, s in [
        (1016, 487, "Inputs"),
        (1454, 487, "Intermediate outputs"),
        (1820, 475, "Evaluation instruction"),
        (2118, 370, "Loss"),
    ]:
        label(x, y, s)
    feedback((1416, 119), (1300, 69), (1157, 63), (1054, 132))
    feedback((1781, 245), (1726, 161), (1584, 104), (1494, 139))
    fraction(1160, 48, "∂Loss", "∂Prompt", 121)
    fraction(1596, 84, "∂Loss", "∂Response", 154)
    for x, y, what in [(1230, 48, "prompt"), (1685, 84, "response")]:
        label(x, y, "=", 6.25, blue, "left")
        lines(
            x + 32,
            y - 15,
            [f"“this {what} can", "be improved by…”"],
            30,
            color=blue,
            size=6.25,
            align="left",
        )


def document(x, y, title):
    dot(x, y, 45)
    if title:
        label(x, y - 64, title, 6.25)
    poly(
        [(x - 24, y - 7), (x - 10, y - 21), (x + 24, y - 21), (x + 24, y + 21), (x - 24, y + 21)],
        sky,
        ink,
    )
    rule([(x - 24, y - 7), (x - 10, y - 7), (x - 10, y - 21)])
    for i in range(4):
        yy = y - 11 + 7.6 * i
        rule([(x - (5 if i == 0 else 16), yy), (x + 16, yy)], "#4c4d50", 0.95)


def operation(x, y, w, op):
    box(x, y - 30, w, 60, pale, ink, 21)
    cx = x + 32
    if op == "LLM":
        for i in [-11, 0, 11]:
            dot(cx - 8, y + i, 3, ink)
            dot(cx + 8, y + i, 3, ink)
            for j in [-11, 0, 11]:
                rule([(cx - 8, y + i), (cx + 8, y + j)])
            rule([(cx + 8, y + i), (cx + 23, y)])
        dot(cx + 23, y, 3, ink)
    elif op == "Search engine":
        cx -= 10
        dot(cx - 3, y - 3, 10, pale, ink, 0.72)
        rule([(cx + 4, y + 4), (cx + 13, y + 13)], ink, 0.8)
    else:
        rule([(cx - 12, y + 13), (cx + 6, y - 5)], ink, 1.4)
        dot(cx + 7, y - 6, 8, ink)
        poly(
            [
                (cx + 9, y - 16),
                (cx + 6, y - 8),
                (cx + 10, y - 4),
                (cx + 18, y - 9),
                (cx + 18, y - 16),
            ],
            pale,
        )
    label(x + w / 2 + (20 if op == "Search engine" else 24), y, op, 6.25)


def snippet(x, y, s, colors, size=6.45, bold=False):
    """Each token stays editable in the SVG and selectable in the PDF."""
    advance = width("M", size, mono)
    for m in re.finditer(r'"[^"]*"|\w+|[^\w\s"]+', s):
        token = m.group()
        color = colors.get(token, colors.get("*", "#000001"))
        label(x + m.start() * advance, y, token, size, color, "left", bold, mono)


def analogy():
    label(19, 555, "c", 7.8, bold=True)
    label(90, 581, "1.   Analogy in abstractions", 6.45, align="left")
    for y, lw in [(633, 0.86), (694, 0.46), (929, 0.86)]:
        rule([(73, y), (2153, y)], ink, lw)
    for x, title in [(541, "Maths"), (1000, "PyTorch"), (1619, "TextGrad")]:
        label(x, 668, title, color=blue if x == 1619 else ink)
    poly([(1507, 648), (1551, 648), (1547, 654), (1525, 654), (1518, 666)], blue)
    poly(
        [
            (1519, 668),
            (1526, 656),
            (1546, 656),
            (1542, 662),
            (1530, 662),
            (1526, 669),
            (1529, 673),
            (1532, 668),
            (1529, 668),
            (1531, 664),
            (1541, 664),
            (1529, 685),
        ],
        blue,
    )
    colors = dict.fromkeys(
        [
            "Tensor",
            "ResNet50",
            "CrossEntropyLoss",
            "SGD",
            "list",
            "parameters",
            "Variable",
            "BlackboxLLM",
            "TextLoss",
            "TGD",
            "loss_fn",
            "model_fn",
            "backward",
            "step",
        ],
        api,
    )
    colors.update(
        {
            "image": red,
            "article": red,
            "model": red,
            "input": red,
            '"You are a summarizer."': green,
            '"Rate the summary."': green,
        }
    )
    rows = [
        ("Input", "x", "Tensor(image)", "tg.Variable(article)"),
        ("Model", "ŷ = ƒ", "ResNet50()", 'tg.BlackboxLLM("You are a summarizer.")'),
        (
            "Loss",
            "L(y, ŷ) = ∑ yᵢ log(ŷᵢ)",
            "CrossEntropyLoss()",
            'tg.TextLoss("Rate the summary.")',
        ),
        ("Optimizer", "", "SGD(list(model.parameters()))", "tg.TGD(list(model.parameters()))"),
    ]
    for i, (name, formula, torch, tg) in enumerate(rows):
        y = 728 + i * 55
        label(260, y, name, 6.45, align="right")
        if i == 1:
            label(502, y, formula, 6.95, "#000001", family=serif)
            label(558, y + 8, "θ", 6.25, "#000001", family=serif)
            label(592, y, "(x)", 6.95, "#000001", family=serif)
        elif formula:
            label(540, y, formula, 6.95, "#000001", family=serif)
        snippet(796, y, torch, colors, 6.95)
        snippet(1385, y, tg, colors, 6.95)
    for x, s in [(394, "GD(θ,"), (574, ") = θ −")]:
        label(x, 892, s, 6.95, "#000001", family=serif)
    for x in (482, 666):
        fraction(x, 892, "∂L", "∂θ", 46, ink)
    label(90, 976, "2.   Automatic differentiation", 6.45, align="left")
    lines(
        387,
        1025,
        ["PyTorch and TextGrad share the same", "syntax for backpropagation and optimization"],
    )
    poly(
        [(732, 984), (762, 953), (2126, 953), (2126, 936), (2164, 968), (2126, 1001), (2126, 984)],
        blue,
    )
    loop = [(733, 984)]
    for x, start in ((762, pi), (2064, pi / 2)):
        for i in range(16):
            a = start - pi * i / 30
            loop.append((x + 29 * cos(a), 1084 + 29 * sin(a)))
    rule([*loop, (2093, 984)], blue, 0.55)
    arrowhead((733, 1020), (733, 984), 16, blue)
    for x, title, s in [
        (1035, "Forward pass", "loss = loss_fn(model(input))"),
        (1504, "Backward pass", "loss.backward()"),
        (1889, "Updating variable", "optimizer.step()"),
    ]:
        label(x, 1025, title)
        snippet(x - width(s, 6.95, mono) / 2, 1075, s, {**colors, "model": api}, 6.95)


def molecules():
    # d. Three outlines and the reported score labels from panel d.
    label(19, 1171, "d", 7.8, bold=True)
    rule([(127 + i * 52.7, 1227 - 30 * (i % 2)) for i in range(7)], "#000001", 0.88)
    oxygen = "#ee202e"
    rule(
        [
            (156, 1451),
            (179, 1437),
            (228, 1464),
            (276, 1436),
            (326, 1463),
            (374, 1434),
            (423, 1461),
            (472, 1432),
        ],
        "#000001",
        0.88,
    )
    rule([(140, 1461), (158, 1450)], oxygen, 0.88)
    label(117, 1468, "HO", 6.45, oxygen)
    for x, y in [(179, 1437), (325, 1658)]:
        for dx in (-5, 5):
            rule([(x + dx, y), (x + dx, y - 24)], "#000001", 0.85)
            rule([(x + dx, y - 24), (x + dx, y - 46)], oxygen, 0.85)
        label(x, y - 62, "O", 6.45, oxygen)
    rule(
        [
            (82, 1651),
            (122, 1675),
            (163, 1653),
            (203, 1677),
            (244, 1655),
            (284, 1679),
            (325, 1658),
            (342, 1668),
        ],
        "#000001",
        0.88,
    )
    rule([(342, 1668), (357, 1677)], api, 0.88)
    lines(365, 1693, ["N", "H"], 27, color=api)
    rule([(372, 1678), (389, 1669)], api, 0.88)
    rule(
        [
            (389, 1669),
            (406, 1659),
            (407, 1613),
            (447, 1590),
            (488, 1614),
            (487, 1661),
            (446, 1684),
            (406, 1659),
        ],
        "#000001",
        0.88,
    )
    for a, b in [
        ((416, 1620), (415, 1653)),
        ((449, 1601), (478, 1619)),
        ((447, 1673), (477, 1656)),
    ]:
        rule([a, b], "#000001", 0.88)
    for i, (y, score) in enumerate([(1269, "−4.3"), (1504, "−5.5"), (1754, "−7.5")]):
        lines(287, y, [f"Molecule at iteration {i + 1}", f"Vina score: {score} kcal mol⁻¹"])
    for y in (1188, 1446):
        feedback((510, y), (617, y + 58), (650, y + 193), (510, y + 250))
    gradient_box(
        628,
        1222,
        290,
        200,
        ["The first change", "affects polarity", "and molecular", "interactions."],
    )
    gradient_box(
        636,
        1507,
        282,
        192,
        ["The next change", "introduces an", "aromatic ring in", "the structure."],
    )


def code_edits():
    # e. Compact code excerpts, using the same variable names and edit bands.
    label(1010, 1171, "e", 7.8, bold=True)
    base = [
        "for i in range(n):",
        "    if nums[i] < k:",
        "        balance -= 1",
        "    elif nums[i] > k:",
        "        balance += 1",
    ]
    tail = ["        result += count.get(balance, 0)", "        count[balance] += 1"]
    before = base + ["    if nums[i] == k:", "        update_result()", "    else:"] + tail
    after = base + [
        "    else:",
        "        found_k = True",
        "    if found_k:",
        "        update_result()",
        "    else:",
        "        count[balance] += 1",
    ]
    palette = dict.fromkeys(["for", "if", "in", "elif", "else"], "#e62472")
    palette["range"] = "#0b5795"
    for y, src, highlights, revision in [
        (1175, before, {8, 9}, False),
        (1489, after, {5, 6, 9, 10}, True),
    ]:
        h = len(src) * 25 + 12
        box(1033, y, 655, h)
        for i, s in enumerate(src):
            cy = y + 19 + i * 25
            changed = i in highlights
            if changed:
                box(1042, cy - 12.5, 637, 25, "#c3dcc7" if revision else "#f1cfcd", "none")
            snippet(
                1043,
                cy,
                s,
                {"*": green if revision else red} if changed else palette,
                6.25,
                changed,
            )
        label(1360, y + h + 22, "Code at iteration " + ("t + 1" if revision else "t"))
    feedback((1695, 1309), (1836, 1418), (1827, 1610), (1691, 1676))
    gradient_box(
        1810,
        1302,
        348,
        382,
        [
            "Handling nums[i] == k",
            "The current logic",
            "misses the point",
            "where nums[i] first",
            "equals k. Record",
            "whether k has",
            "appeared before",
            "updating the count",
            "or the result.",
        ],
    )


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


def spatial(source):
    # f. Reserve the image wells. No data arrays or clinical images are bundled.
    label(19, 1888, "f", 7.8, bold=True)
    for y, title in [(1898, "High dosage in"), (2131, "Better protected")]:
        lines(145, y + 28, [title, "bladder and"], 35)
        label(145, y + 98, "rectum", 6.45, "#a7488b")
        box(293, y, 322, 202, "#f9fafb", "#b7c2cf")
        if source is None:
            lines(454, y + 86, ["Dose map", "not included"], 34, color=grey, size=6.25)
        else:
            top = 1901 if y == 1898 else 2135
            place_detail(source, (294, top, 615, top + 201), (293, y, 322, 202))
        for end, c in [(32, grey), (151, "#a7488b")]:
            rule([(260, y + 57), (293, y + end)], c, 0.36)
    label(32, 2315, "Low", 6.25)
    label(252, 2315, "High", 6.25)
    label(142, 2342, "Dose", 6.25)
    cmap = mpl.colors.LinearSegmentedColormap.from_list(
        "dose", ["#344f99", "#36b2c8", "#78bc4e", "#f8e65d", "#e52f2f"]
    )
    for i in range(80):
        box(67 + i * 1.85, 2303, 3, 23, cmap(i / 79), "none")
    box(67, 2303, 148, 23, "none")
    feedback((626, 1967), (681, 2035), (690, 2169), (626, 2240))
    gradient_box(
        689,
        1958,
        290,
        292,
        [
            "The feedback",
            "compares the",
            "dose in the",
            "bladder and",
            "rectum across",
            "the two maps.",
        ],
    )


def prompts():
    # g. Wrap to the measured glyph advances of the embedded typeface.
    label(1066, 1866, "g", 7.8, bold=True)
    start = (
        "You will answer a reasoning question. Think step by step. The last line of your "
        "response should be of the following format: 'Answer: $VALUE' where VALUE is "
        "a numerical value."
    )
    final = (
        "You will answer a reasoning question. List each item and its quantity in a clear "
        "and consistent format, such as '- Item: Quantity'. Sum the values directly from "
        "the list and provide a concise summation. Ensure the final answer is clearly "
        "indicated in the format: 'Answer: $VALUE' where VALUE is a numerical value. "
        "Verify the relevance of each item to the context of the query and handle "
        "potential errors or ambiguities in the input. Double-check the final count to "
        "ensure accuracy."
    )
    for y, h, text, title in [
        (1869, 121, start, "at initialization (accuracy = 77.8%)"),
        (2049, 270, final, "after optimization (accuracy = 91.9%)"),
    ]:
        box(1097, y, 1062, h)
        rows = [""]
        for word in text.split():
            row = (rows[-1] + " " + word).strip()
            if width(row, 6.25) > 1030:
                rows.append(word)
            else:
                rows[-1] = row
        step = min(35, (h - 14) / len(rows))
        assert step >= 30
        lines(1114, y + (h - step * (len(rows) - 1)) / 2, rows, step, size=6.25, align="left")
        label(1628, y + h + 21, "Prompt " + title, 6.45)
    feedback((1090, 1908), (1032, 2005), (1032, 2177), (1091, 2246))


def export():
    svg = HERE / "figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    rows = svg.read_text(encoding="utf-8").splitlines()
    svg.write_text("".join(row.rstrip() + "\n" for row in rows), encoding="utf-8")
    fig.savefig(HERE / "figure.pdf", metadata={"CreationDate": None, "Creator": None})
    plt.close(fig)


if __name__ == "__main__":
    source = load_reference(2166, 2360)
    networks()
    analogy()
    molecules()
    code_edits()
    spatial(source)
    prompts()
    export()
