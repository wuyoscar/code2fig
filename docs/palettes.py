"""Rebuild the palette sheet from the create skill. Requires rsvg-convert."""

import json
import subprocess
from pathlib import Path
from math import cos, sin, radians

root = Path(__file__).resolve().parents[1]
palettes = json.loads(
    (root / "skills/code2fig-create/assets/palettes.json").read_text()
)
ink = "#152942"
parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="828" viewBox="0 0 1280 828">'
]
add = parts.append


def rect(x, y, w, h, color, radius=0):
    add(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'
    )


def text(x, y, label, size, color=ink, font="Helvetica,Arial,sans-serif", weight=600):
    add(
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}">{label}</text>'
    )


def line(d, color, width=3):
    add(
        f'<path d="{d}" fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" stroke-width="{width}"/>'
    )


def diagram(key, colors):
    a, b, c, d, e = colors
    if key == "browsergym":
        for j, fill in enumerate([c, d, c]):
            x = 312 + j * 94
            rect(x, 30, 65, 48, fill, 8)
            rect(x + 10, 41, 20, 7, [a, e, b][j], 3)
            for k in range(2):
                rect(x + 10, 55 + 8 * k, 44 - 10 * k, 3, ink, 1)
            if j < 2:
                line(f"M{x + 70} 54h18l-5 -5m5 5l-5 5", a, 2)
    elif key == "saver":
        for j, color in enumerate(colors):
            theta = radians(72 * j - 90)
            x, y = 377 + 29 * cos(theta), 54 + 29 * sin(theta)
            end = theta + radians(64)
            line(
                f"M{x} {y}A29 29 0 0 1 {377 + 29 * cos(end)} {54 + 29 * sin(end)}",
                color,
                12,
            )
            rect(440, 23 + j * 14, [86, 116, 55, 97, 70][j], 8, color, 4)
    elif key == "pearl-tokens":
        for j in range(3):
            x = 322 + j * 86
            for k, h in enumerate([[27, 52], [58, 38], [41, 61]][j]):
                rect(x + 23 * k, 84 - h, 19, h, [a, e][k], 4)
                rect(x + 23 * k, 84 - h, 19, 9, [b, d][k], 3)
        line("M307 85H560", c)
    elif key == "airbench":
        for row in range(4):
            for col in range(14):
                rect(
                    305 + col * 19,
                    20 + row * 17,
                    16,
                    14,
                    colors[min(4, max(0, (col + row * 2 % 5 - 2) // 3))],
                    3,
                )
    elif key == "litmus":
        for j, color in enumerate(colors):
            x = 318 + 53 * j
            if j < 4:
                line(f"M{x} 54h53", ink, 2)
            rect(x - 18, 36, 36, 36, color, 9)
            line(f"M{x - 8} 54h16m-8 -8v16", ink if j in (1, 2, 4) else "white", 3)
        line("M318 77v9h212v-9l-4 4m4 -4l4 4", ink, 2)
    else:
        for j, color in enumerate(colors):
            x = 326 + j * 34
            add(
                f'<path d="M{x} 50l48 -26 55 23 -48 29Z" fill="{color}" stroke="white" stroke-width="2"/>'
            )
            line(f"M{x + 19} 49l30 -15", ink, 1.5)


rect(0, 0, 1280, 828, "#EEF2F7", 20)
rect(0, 0, 1280, 100, ink, 18)
rect(0, 78, 1280, 22, ink)
text(34, 64, "code2fig", 34, "#74EAD0")
text(205, 64, "Figure palettes", 34, "white")
text(952, 58, "06 SETS   /   30 COLORS", 19, "#DAE4F4", "monospace")
for i, (key, p) in enumerate(palettes.items()):
    source = (root / p["source"]).read_text().upper()
    for color in p["colors"]:
        if color not in source:
            raise ValueError(f"{key} missing {color}")
    add(f'<g transform="translate({24 + i % 2 * 625} {122 + i // 2 * 231})">')
    rect(0, 0, 607, 216, "white", 15)
    text(26, 48, p["name"], 28)
    text(26, 80, p["use"], 20, "#506680", weight=400)
    diagram(key, p["colors"])
    for j, color in enumerate(p["colors"]):
        x = 26 + j * 112
        rect(x, 106, 106, 57, color, 7)
        text(x + 9, 194, color, 19, ink, "monospace")
    add("</g>")
add("</svg>")
file = root / "assets/palettes.svg"
file.write_text("\n".join(parts) + "\n")
subprocess.run(
    ["rsvg-convert", "-f", "pdf", "-o", file.with_suffix(".pdf"), file], check=True
)
