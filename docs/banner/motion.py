"""Run with Python 3, librsvg and ffmpeg. Every frame is drawn from SVG primitives."""

from math import sin, cos, pi
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import subprocess as sp
import html

mint = "#62f3ce"
blue = "#72bfff"
violet = "#b4a0ff"
orange = "#ffad75"
white = "#edf6ff"
dark = "#0a1325"


def box(x, y, w, h, c, r=5, s="none", l=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{s}" stroke-width="{l}"/>'


def txt(x, y, v, c=white, z=16, font="Menlo", weight=600):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{z}" font-weight="{weight}" fill="{c}">{html.escape(str(v))}</text>'


def path(d, c, w=2, f="none", attr=""):
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{f}" stroke-linejoin="round" stroke-linecap="round" {attr}/>'


def dot(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def g(s, x=0, y=0, o=1, tr=""):
    return f'<g opacity="{o:.3f}" transform="translate({x} {y}) {tr}">{s}</g>'


def e(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


def frame(i):
    t = (i / 20 + 8.65) % 10

    def a(start, d=0.45):
        return e((t - start) / d)

    s = '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="408"><defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".95" fill="#273f5d"/></pattern></defs>'
    s += box(0, 0, 1280, 408, dark, 0) + box(0, 0, 1280, 408, "url(#grid)", 0)
    s += (
        txt(27, 40, "code", white, 30, "Helvetica", 800)
        + txt(96, 40, "2", mint, 30, "Helvetica", 800)
        + txt(113, 40, "fig", white, 30, "Helvetica", 800)
    )
    s += txt(181, 37, "/   figure.py", "#829ab9", 16)
    for j, c in enumerate([blue, mint, violet, orange]):
        s += box(399 + j * 213, 28, 195, 3, "#263852", 1) + box(
            399 + j * 213, 28, 195 * a([0, 2, 4, 7][j], [2, 2, 3, 2][j]), 3, c, 1
        )
        s += txt(
            399 + j * 213,
            55,
            ["01  READ PAPER", "02  LAYOUT", "03  ASSEMBLE", "04  EXPORT"][j],
            c if t >= [0, 2, 4, 7][j] else "#607898",
            14,
        )
    s += box(23, 68, 332, 314, "#0d1c31", 13, "#324963")
    for k, c in enumerate([orange, "#ffd072", mint]):
        s += dot(45 + k * 17, 89, 4, c)
    s += txt(107, 94, "~/research", blue, 14) + path("M24 108H354", "#31465c", 1)
    lines = [
        'paper = read("paper.pdf")',
        "fig = paper.figure(1)",
        "grid = fig.layout(3)",
        "for part in grid:",
        "    part.draw_frame()",
        "    part.add_layers()",
        "    part.connect()",
        "fig.route_feedback()",
        "fig.apply_style()",
        'fig.save("model.pdf")',
    ]
    times = [0, 0.8, 1.8, 2.5, 3.1, 3.85, 5.25, 6.1, 6.9, 7.65]
    for j, line in enumerate(lines):
        y = 134 + j * 25
        amt = a(times[j], 0.6)
        n = int(amt * len(line))
        s += txt(38, y, str(j + 1).rjust(2), "#506987", 14)
        if t >= times[j] and (j == 9 or t < times[j + 1]):
            s += box(65, y - 16, 276, 22, "#192f49", 3) + box(
                71 + n * 9.64, y - 14, 2, 17, mint, 0
            )
        for k, v in enumerate(line[:n]):
            c = (
                orange
                if '"' in line[: k + 1] and line[:k].count('"') == 1
                else violet
                if v in "()=:" or j == 3
                else mint
                if "." in line[:k]
                else white
            )
            if v != " ":
                s += txt(70 + k * 9.64, y, v, c, 16)
    # A typeset paper flies in, and its method diagram lifts off the page.
    paper = box(6, 7, 242, 306, "#020811", 6) + box(0, 0, 242, 306, white, 6)
    paper += txt(20, 33, "Learning Visual Tokens", dark, 18, "Georgia") + txt(
        20, 52, "A. Chen     ·     J. Lee", "#436183", 11
    )
    for j in range(2):
        for k in range(22):
            if 5 <= k <= 14:
                continue
            paper += box(
                19 + j * 107, 66 + k * 10, 90 - (k * 13 + j * 15) % 25, 3, "#92a6be", 1
            )
    paper += box(14, 116, 214, 83, "#d4e5f3", 4) + txt(
        17, 214, "Fig. 1    Model architecture", dark, 10, "Georgia"
    )
    for j, c in enumerate([blue, violet, mint]):
        paper += box(23 + j * 69, 128, 55, 56, c, 3)
        for k in range(4):
            paper += box(30 + j * 69, 136 + k * 11, 41, 6, "#f6fbff", 2)
    paper += box(-22, -9, 40, 22, "#f36357", 4) + txt(-16, 7, "PDF", white, 14)
    paper += g(
        box(11, 113, 220, 90, "none", 4, "#07a789", 3)
        + box(8, 116 + 80 * a(0.73, 0.8), 226, 4, mint, 2),
        o=a(0.58, 0.15),
    )
    if t < 2.35:
        s += g(
            paper,
            693 + 590 * (1 - a(0, 0.7)) - 305 * a(1.45, 0.82),
            75 - 445 * a(1.5, 0.83),
            1 - a(1.5, 0.77),
            f"rotate({-8 + 8 * a(0.2, 0.8)} 120 150)",
        )
    # A dotted construction grid becomes a finished diagram.
    finish = a(6.8, 0.82)
    panel = ""
    for j in range(4):
        x = 395 + 211 * j
        panel += g(
            path(f"M{x} 75v296", "#547499", 1, attr='stroke-dasharray="4 6"'),
            o=a(1.6 + j * 0.09) * (1 - finish),
        )
    for j in range(3):
        x = 396 + 284 * j
        c = [blue, violet, mint][j]
        b = a(1.7 + 0.23 * j, 0.75)
        layer = box(0, 0, 258, 248, "#101f36", 12, c, 1.6)
        layer += g(
            box(1, 1, 256, 246, ["#142d47", "#231f44", "#103539"][j], 11), o=finish
        )
        layer += box(11, 12, 31, 25, c, 5) + txt(17, 30, "0" + str(j + 1), dark, 15)
        layer += txt(
            53,
            31,
            ["Patch embedding", "Self-attention", "Classification"][j],
            white,
            19,
            "Helvetica",
            700,
        )
        layer += path("M14 48H244", "#3a526d", 1)
        for k in [0, 1, 2, 3]:
            xx = 258 * (k % 2)
            yy = 248 * (k // 2)
            layer += g(box(xx - 4, yy - 4, 8, 8, dark, 1, c, 1.5), o=1 - finish)
        layer += txt(
            22,
            228,
            ["16 patches  ×  64 dim", "4 heads  ×  3 blocks", "Softmax  /  5 classes"][
                j
            ],
            c,
            15,
        )
        s += g(
            layer,
            x + 400 * (1 - b),
            93 - 85 * (1 - b),
            b,
            f"rotate({10 * (1 - b)} 129 124)",
        )
    # Stitch sixteen picture patches into a continuous alpine landscape.
    for row in range(4):
        for col in range(4):
            j = row * 4 + col
            u = a(2.55 + j * 0.075, 0.62)
            x = 456 + col * 35
            y = 151 + row * 35
            s += g(box(x, y, 33, 33, "none", 2, "#405e7c", 1), o=a(2.35) * (1 - u))
            art = (
                box(0, 0, 140, 140, "#89bcf5", 0)
                + dot(100, 36, 19, "#ffcf81")
                + path("M0 85L44 23 92 89 116 62 140 90V140H0Z", "none", 0, "#44669d")
                + path("M22 54L44 23 66 53 47 44 38 54 36 44Z", "none", 0, white)
                + path("M0 74Q34 113 74 91T140 92V140H0Z", "none", 0, "#289999")
                + path("M0 117Q45 94 78 114T140 112V140H0Z", "none", 0, mint)
            )
            tile = (
                f'<svg width="33" height="33" viewBox="{col * 35} {row * 35} 33 33" overflow="hidden">'
                + art
                + "</svg>"
            )
            s += g(
                tile,
                x - (1 - u) * (120 + col * 33),
                y + (1 - u) * (row - 1.5) * 120,
                u,
                f"rotate({(1 - u) * 90} 16 16)",
            )
    # Three projected matrix planes arrive one row at a time.
    for z in range(3):
        for r in range(5):
            for k in range(6):
                u = a(3.75 + 0.31 * z + 0.056 * (r + k), 0.55)
                X = 731 + 18 * k + 10 * r + 13 * z
                Y = 253 + 6 * k - 10 * r - 27 * z
                c = ["#6d5ec4", "#9d86fa", "#d3baff", "#819cff", "#faaf8c"][
                    (k * r + z + r + k) % 5
                ]
                tile = path(
                    "M0 0l18 6v6l-18-6Z M18 6l10-10v6L18 12Z", "#161933", 1, "#544896"
                ) + path("M0 0L10 -10 28 -4 18 6Z", "#231f44", 1, c)
                s += g(tile, X + 110 * (1 - u), Y - 165 * (1 - u), u)
    for j in range(2):
        u = a(3.8 + j * 1.42, 0.4)
        x = 643 + j * 284
        s += g(
            path("M0 0H44M36 -6L44 0 36 6", white, 2.5)
            + dot(43 * ((t * 1.4) % 1), 0, 4, mint),
            x,
            220,
            u,
        )
    # Edges draw before their nodes light up.
    for j in range(5):
        for k in range(3):
            u = a(5 + j * 0.085 + k * 0.04, 0.45)
            s += g(
                path(
                    f"M1002 {160 + j * 29}l65 {(k - 1) * 43 + 58 - j * 29}",
                    blue,
                    1.1,
                    attr=f'stroke-dasharray="{150 * u} 180"',
                ),
                o=0.6 * u,
            )
    for j in range(5):
        u = a(5.1 + j * 0.12)
        s += dot(1002, 160 + j * 29, 8 * u, blue)
        if j < 3:
            s += dot(1067, 175 + j * 43, 11 * u, violet)
        h = [50, 92, 35, 69, 25][j] * a(5.55 + j * 0.09)
        s += box(1106 + j * 20, 267 - h, 14, h, mint if j == 1 else "#3d9097", 3)
    s += g(txt(1109, 161, "0.92", mint, 19), o=a(6.05))
    u = a(6.1, 1.1)
    s += path(
        "M1094 342V369H524V344", mint, 2, attr=f'stroke-dasharray="{630 * u} 700"'
    )
    s += g(
        path("M517 352L524 343 531 352", mint)
        + box(719, 353, 182, 32, dark, 12, "#437476")
        + txt(739, 375, "feedback loop", mint, 17),
        o=a(6.84),
    )
    for j in range(22):
        u = a(7.4 + (j % 4) * 0.06, 0.79)
        theta = j * 2.4
        s += dot(
            1201 + cos(theta) * 92 * u,
            81 + sin(theta) * 60 * u,
            (1 - u) * 3 * a(7.4, 0.1),
            [mint, orange, violet][j % 3],
        )
    s += g(
        box(1069, 60, 159, 30, mint, 8) + txt(1084, 81, "✓  model.pdf", dark, 17),
        o=a(7.6, 0.38),
    )
    if t >= 9.3:
        u = a(9.3, 0.7)
        s += box(20, 63, 1250 * u, 345, dark, 0) + box(
            20 + 1250 * u, 63, 3, 335, mint, 1
        )
    return (s + "</svg>").encode()


def render(i):
    sp.run(
        ["rsvg-convert", "-o", str(folder / f"{i:03}.png")], input=frame(i), check=True
    )


if __name__ == "__main__":
    with TemporaryDirectory() as d:
        folder = Path(d)
        with ThreadPoolExecutor(6) as pool:
            list(pool.map(render, range(200)))
        sp.run(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-y",
                "-framerate",
                "20",
                "-i",
                str(folder / "%03d.png"),
                "-filter_complex",
                "split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
                "-loop",
                "0",
                "assembly.gif",
            ],
            check=True,
        )
