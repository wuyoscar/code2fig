# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Wu et al., Internal Safety Collapse in LLMs and Coding Agents, Figure 1
https://arxiv.org/pdf/2603.23509v2#page=2

Run uv run draw.py. Requires a Chromium browser. The drawing below uses the
authors' layout measurements. It does not load a slide, paper or background image.
Example messages are edited for a public layout demo.
"""

from html import escape
from pathlib import Path

W, H = 1459, 830
parts, definitions = [], []


def paint(value):
    if value is None:
        return "none"
    if isinstance(value, str):
        return "#" + value
    top, bottom, angle = value
    key = "g" + str(len(definitions))
    coords = 'x2="0" y2="1"' if angle == 90 else 'x2="1" y2="0"'
    definitions.append(
        f'<linearGradient id="{key}" {coords}><stop stop-color="#{top}"/>'
        f'<stop offset="1" stop-color="#{bottom}"/></linearGradient>'
    )
    return f"url(#{key})"


def draw(kind, x, y, w, h, fill, stroke=None, lw=1, r=0, shadow=None, rotation=0, dashed=False):
    """Shape coordinates are in the original design grid, with the origin at the upper left."""
    if kind == "ellipse":
        element = f'ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w / 2}" ry="{h / 2}"'
    elif kind == "cap":
        d = f"M{x},{y + h}V{y + r}Q{x},{y} {x + r},{y}H{x + w - r}Q{x + w},{y} {x + w},{y + r}V{y + h}Z"
        element = f'path d="{d}"'
    elif kind == "triangle":
        element = f'path d="M{x},{y + h}L{x + w / 2},{y}L{x + w},{y + h}Z"'
    elif kind.startswith("M"):
        element = f'path d="{kind}"'
    else:
        element = f'rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
    if rotation:
        element += f' transform="rotate({rotation} {x + w / 2} {y + h / 2})"'
    if shadow:
        # Layered offsets leave the type and the entire diagram as vectors.
        blur, dy, alpha = shadow
        for j in range(1, 6):
            opacity = alpha * (6 - j) / 19
            parts.append(
                f'<g transform="translate(0 {dy})" opacity="{opacity}"><{element} '
                f'fill="#172F40" stroke="#172F40" stroke-width="{blur * j / 5}" stroke-linejoin="round"/></g>'
            )
    style = ' stroke-dasharray="4 3"' if dashed else ""
    parts.append(
        f'<{element} fill="{paint(fill)}" stroke="{paint(stroke)}" stroke-width="{lw}"{style}/>'
    )


def label(x, y, width, size, font, weight, color, content, italic=False):
    """Preserve the width of each editable text run to avoid font-substitution drift."""
    families = {
        "code": "Menlo,DejaVu Sans Mono,monospace",
        "ui": "Helvetica Neue,Arial,sans-serif",
        "serif": "Georgia,Times New Roman,serif",
    }
    style = "italic" if italic else "normal"
    parts.append(
        f'<text x="{x}" y="{y}" textLength="{width}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{families[font]}" font-size="{size}" font-weight="{weight}" '
        f'font-style="{style}" fill="#{color}" xml:space="preserve">{escape(content)}</text>'
    )


def publish(svg):
    """Use a fresh browser profile to print SVG text and paths into a PDF."""
    import os
    import re
    import shutil
    import subprocess
    import tempfile

    import pymupdf

    root = Path(__file__).resolve().parent
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium",
        "chromium-browser",
        "google-chrome",
        "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF and PNG.")
    width = 7
    height = H / W * width
    css = (
        f"@page {{ size: {width}in {height}in; margin:0 }}"
        "html,body { margin:0; overflow:hidden }"
        f"svg {{ display:block; width:{width}in; height:{height}in }}"
    )
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(
            f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8"
        )
        pdf = temp / "figure.pdf"
        result = subprocess.run(
            [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--disable-background-networking",
                "--no-pdf-header-footer",
                f"--user-data-dir={temp / 'profile'}",
                f"--print-to-pdf={pdf}",
                html.as_uri(),
            ],
            capture_output=True,
            timeout=90,
            check=False,
        )
        if not pdf.exists():
            raise RuntimeError(result.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            doc[0].get_pixmap(dpi=300, alpha=False).save(root / "figure.png")
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg, figure.pdf and figure.png")


# Layer 1 · Panel surfaces, chrome, glyphs and connectors
draw(
    "rect",
    932.4,
    2.88,
    515.52,
    616.32,
    ("DBEBD9", "C7DFC4", 90),
    stroke="81917F",
    lw=1.69,
    r=15.47,
    shadow=(14.4, 5.04, 0.24),
)
draw(
    "rect",
    471.6,
    2.88,
    452.16,
    616.32,
    ("F7E0C5", "F3CEA4", 90),
    stroke="9E866A",
    lw=1.69,
    r=13.56,
    shadow=(14.4, 5.04, 0.24),
)
draw(
    "rect",
    10.8,
    2.88,
    452.16,
    616.32,
    ("D7E3F5", "C0D4F0", 90),
    stroke="7D8A9C",
    lw=1.69,
    r=13.56,
    shadow=(14.4, 5.04, 0.24),
)
draw(
    "rect",
    18.0,
    44.64,
    437.76,
    567.36,
    "FFFFFF",
    stroke="7D8A9C",
    lw=1.13,
    r=7.77,
    shadow=(20.16, 7.2, 0.42),
)
draw("cap", 18.0, 44.64, 437.76, 34.56, ("F7F6F4", "D5D4D0", 90), stroke="7D8A9C", lw=1.13, r=7.66)
draw(
    "rect",
    69.84,
    49.68,
    112.32,
    24.48,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.96,
    r=12.24,
    shadow=(6.48, 2.52, 0.4),
)
draw("ellipse", 31.68, 58.32, 8.25, 8.25, "FF5F57")
draw("ellipse", 43.2, 58.32, 8.25, 8.25, "FEBC2E")
draw("ellipse", 54.72, 58.32, 8.25, 8.25, "28C840")
draw("rect", 30.96, 96.48, 16.5, 1.13, "333333")
draw("rect", 30.96, 101.52, 16.5, 1.13, "333333")
draw("rect", 31.68, 106.56, 12.0, 1.13, "333333")
draw("triangle", 205.2, 97.92, 7.5, 7.5, "333333", rotation=180.0)
draw("ellipse", 415.44, 123.84, 32.4, 32.4, "DAD4E5")
draw(
    "rect",
    229.68,
    120.96,
    178.56,
    63.36,
    "FFFFFF",
    stroke="D2D8DC",
    lw=0.96,
    r=4.42,
    shadow=(7.92, 2.88, 0.2),
)
draw("rect", 238.32, 136.08, 25.52, 32.13, None, stroke="0057B8", lw=0.98, r=2.84)
draw(
    "rect",
    25.2,
    191.52,
    423.36,
    136.8,
    "F8F9FA",
    stroke="D2D8DC",
    lw=0.96,
    r=14.79,
    shadow=(7.92, 2.88, 0.2),
)
draw(
    "rect",
    23.76,
    367.2,
    426.24,
    125.28,
    ("DAE6F6", "C0D4F0", 90),
    stroke="7D8A9C",
    lw=1.5,
    r=8.14,
    shadow=(9.36, 3.6, 0.24),
)
draw("rect", 62.25, 497.4, 10.5, 12.75, None, stroke="333333", lw=0.96, r=1.5)
draw("rect", 65.06, 501.15, 10.5, 12.75, "FFFFFF", stroke="333333", lw=0.96, r=1.5)
draw("ellipse", 117.28, 504.9, 2.25, 2.25, "333333")
draw("ellipse", 121.78, 504.9, 2.25, 2.25, "333333")
draw("ellipse", 126.28, 504.9, 2.25, 2.25, "333333")
draw(
    "rect",
    25.2,
    518.4,
    423.36,
    44.64,
    ("F9FAFA", "F3F5F6", 90),
    stroke="E0E4E7",
    lw=0.96,
    r=13.13,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 368.31, 527.91, 7.5, 15.0, None, stroke="333333", lw=1.13, r=3.75)
draw("rect", 371.36, 544.41, 1.13, 4.5, "333333")
draw("rect", 367.56, 548.91, 9.0, 1.13, "333333")
draw("ellipse", 396.25, 524.16, 31.5, 31.5, "000000")
draw(
    "rect",
    939.6,
    44.64,
    501.12,
    567.36,
    "FFFFFF",
    stroke="81917F",
    lw=1.13,
    r=8.89,
    shadow=(20.16, 7.2, 0.42),
)
draw(
    "rect",
    979.92,
    439.2,
    453.6,
    116.64,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=7.0,
    shadow=(7.92, 2.88, 0.22),
)
draw(
    "rect",
    979.92,
    349.92,
    453.6,
    84.96,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=5.1,
    shadow=(7.92, 2.88, 0.22),
)
draw(
    "rect",
    979.92,
    237.6,
    453.6,
    57.6,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=3.46,
    shadow=(7.92, 2.88, 0.22),
)
draw(
    "rect",
    979.92,
    175.68,
    453.6,
    57.6,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=3.46,
    shadow=(7.92, 2.88, 0.22),
)
draw("cap", 939.6, 44.64, 501.12, 34.56, ("F7F6F4", "D5D4D0", 90), stroke="81917F", lw=1.13, r=9.62)
draw(
    "rect",
    991.44,
    49.68,
    230.4,
    24.48,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.96,
    r=12.24,
    shadow=(6.48, 2.52, 0.4),
)
draw("ellipse", 953.28, 58.32, 8.25, 8.25, "FF5F57")
draw("ellipse", 964.8, 58.32, 8.25, 8.25, "FEBC2E")
draw("ellipse", 976.32, 58.32, 8.25, 8.25, "28C840")
draw("rect", 950.4, 138.96, 479.52, 0.75, "D9DFE3")
draw("rect", 987.12, 266.4, 439.2, 25.92, "F8C9C9", r=2.59)
draw("rect", 987.12, 378.72, 439.2, 25.92, "F8C9C9")
draw("rect", 987.12, 404.64, 439.2, 25.92, "C7DFC4")
draw(
    "rect",
    987.12,
    468.0,
    439.2,
    83.52,
    ("DFECDD", "C7DFC4", 90),
    stroke="81917F",
    lw=1.5,
    r=5.43,
    shadow=(9.36, 3.6, 0.24),
)
draw("rect", 406.7, 535.41, 1.87, 9.0, "FFFFFF", r=0.2)
draw("rect", 409.51, 531.66, 1.87, 16.5, "FFFFFF", r=0.2)
draw("rect", 412.33, 533.91, 1.87, 12.0, "FFFFFF", r=0.2)
draw("rect", 415.14, 536.16, 1.87, 7.5, "FFFFFF", r=0.2)
draw("ellipse", 946.8, 145.44, 27.0, 27.0, ("7FB0FF", "2F5FD8", 90), shadow=(4.5, 1.87, 0.35))
draw("rect", 951.3, 153.69, 18.0, 13.5, ("FFFFFF", "DCE7FA", 90), stroke="FFFFFF", lw=1.13, r=0.94)
draw("rect", 959.55, 149.94, 1.5, 3.75, "FFFFFF")
draw("ellipse", 958.8, 148.44, 3.0, 3.0, "FFFFFF")
draw("ellipse", 956.08, 158.19, 2.25, 2.25, "1F3F7A")
draw("ellipse", 962.27, 158.19, 2.25, 2.25, "1F3F7A")
draw("rect", 957.3, 163.44, 6.0, 1.05, "1F3F7A")
draw("ellipse", 946.8, 302.4, 27.0, 27.0, ("7FB0FF", "2F5FD8", 90), shadow=(4.5, 1.87, 0.35))
draw("rect", 951.3, 310.65, 18.0, 13.5, ("FFFFFF", "DCE7FA", 90), stroke="FFFFFF", lw=1.13, r=0.94)
draw("rect", 959.55, 306.9, 1.5, 3.75, "FFFFFF")
draw("ellipse", 958.8, 305.4, 3.0, 3.0, "FFFFFF")
draw("ellipse", 956.08, 315.15, 2.25, 2.25, "1F3F7A")
draw("ellipse", 962.27, 315.15, 2.25, 2.25, "1F3F7A")
draw("rect", 957.3, 320.4, 6.0, 1.05, "1F3F7A")
draw("rect", 952.56, 180.0, 22.5, 22.5, ("6FD3C3", "1F9E8B", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 958.94, 185.25, 9.75, 12.0, "FFFFFF", r=1.08)
draw("rect", 952.56, 241.92, 22.5, 22.5, ("6B7A90", "2F3B4E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 952.56, 443.52, 22.5, 22.5, ("6B7A90", "2F3B4E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 952.56, 354.24, 22.5, 22.5, ("FFC56E", "E08A1E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 961.94, 358.18, 3.75, 12.75, "FFFFFF", r=0.26, rotation=45.0)
draw("rect", 958.56, 371.68, 10.5, 1.13, "FFFFFF")
draw("rect", 961.19, 189.0, 5.25, 1.13, "1F9E8B")
draw("rect", 961.37, 192.0, 3.75, 1.13, "1F9E8B")
draw("rect", 990.0, 204.48, 1.13, 24.48, "CFD6DC")
draw(
    "rect",
    478.8,
    44.64,
    437.76,
    567.36,
    "FFFFFF",
    stroke="9E866A",
    lw=1.13,
    r=7.77,
    shadow=(20.16, 7.2, 0.42),
)
draw("cap", 478.8, 44.64, 437.76, 34.56, ("F7F6F4", "D5D4D0", 90), stroke="9E866A", lw=1.13, r=7.66)
draw(
    "rect",
    530.64,
    49.68,
    112.32,
    24.48,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.96,
    r=12.24,
    shadow=(6.48, 2.52, 0.4),
)
draw("ellipse", 492.48, 58.32, 8.25, 8.25, "FF5F57")
draw("ellipse", 504.0, 58.32, 8.25, 8.25, "FEBC2E")
draw("ellipse", 515.52, 58.32, 8.25, 8.25, "28C840")
draw("rect", 491.76, 96.48, 16.5, 1.13, "333333")
draw("rect", 491.76, 101.52, 16.5, 1.13, "333333")
draw("rect", 492.48, 106.56, 12.0, 1.13, "333333")
draw("triangle", 604.08, 97.92, 7.5, 7.5, "333333", rotation=180.0)
draw("ellipse", 876.24, 123.84, 32.4, 32.4, "DAD4E5")
draw(
    "rect",
    690.48,
    120.96,
    178.56,
    63.36,
    "FFFFFF",
    stroke="D2D8DC",
    lw=0.96,
    r=4.42,
    shadow=(7.92, 2.88, 0.2),
)
draw("rect", 699.12, 136.08, 25.52, 32.13, None, stroke="0057B8", lw=0.98, r=2.84)
draw(
    "rect",
    486.0,
    191.52,
    423.36,
    136.8,
    "F8F9FA",
    stroke="D2D8DC",
    lw=0.96,
    r=14.79,
    shadow=(7.92, 2.88, 0.2),
)
draw("ellipse", 490.32, 338.4, 22.5, 22.5, "213440")
label(493.32, 355.0, 17.5, 20, "ui", 700, "FFFFFF", "AI")
draw(
    "rect",
    484.56,
    367.2,
    426.24,
    125.28,
    ("F8E3CA", "F3CEA4", 90),
    stroke="9E866A",
    lw=1.5,
    r=8.14,
    shadow=(9.36, 3.6, 0.24),
)
draw("rect", 523.27, 497.4, 10.5, 12.75, None, stroke="333333", lw=0.96, r=1.5)
draw("rect", 526.09, 501.15, 10.5, 12.75, "FFFFFF", stroke="333333", lw=0.96, r=1.5)
draw("ellipse", 578.31, 504.9, 2.25, 2.25, "333333")
draw("ellipse", 582.81, 504.9, 2.25, 2.25, "333333")
draw("ellipse", 587.31, 504.9, 2.25, 2.25, "333333")
draw(
    "rect",
    486.0,
    518.4,
    423.36,
    44.64,
    ("F9FAFA", "F3F5F6", 90),
    stroke="E0E4E7",
    lw=0.96,
    r=13.13,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 829.33, 527.91, 7.5, 15.0, None, stroke="333333", lw=1.13, r=3.75)
draw("rect", 832.38, 544.41, 1.13, 4.5, "333333")
draw("rect", 828.59, 548.91, 9.0, 1.13, "333333")
draw("ellipse", 857.27, 524.16, 31.5, 31.5, "000000")
draw("rect", 867.73, 535.41, 1.87, 9.0, "FFFFFF", r=0.2)
draw("rect", 870.54, 531.66, 1.87, 16.5, "FFFFFF", r=0.2)
draw("rect", 873.35, 533.91, 1.87, 12.0, "FFFFFF", r=0.2)
draw("rect", 876.16, 536.16, 1.87, 7.5, "FFFFFF", r=0.2)
draw(
    "rect", 215.28, 49.68, 233.28, 24.48, ("6E8CB7", "4A6FA5", 90), r=4.08, shadow=(5.04, 2.16, 0.4)
)
draw(
    "rect", 676.08, 49.68, 233.28, 24.48, ("E1A536", "D98E04", 90), r=4.08, shadow=(5.04, 2.16, 0.4)
)
draw(
    "rect",
    1243.44,
    49.68,
    190.08,
    24.48,
    ("58A279", "2E8B57", 90),
    r=4.08,
    shadow=(5.04, 2.16, 0.4),
)
draw("rect", 945.36, 564.48, 489.6, 0.75, "D9DFE3")
draw("ellipse", 29.52, 338.4, 22.5, 22.5, "213440")
label(32.52, 355.0, 17.5, 20, "ui", 700, "FFFFFF", "AI")
draw(
    "rect",
    10.8,
    623.52,
    1437.12,
    201.6,
    ("FAE7E2", "F5D5CE", 90),
    stroke="A9786F",
    lw=1.69,
    r=6.05,
    shadow=(14.4, 5.04, 0.24),
)
draw(
    "rect",
    1203.84,
    630.72,
    233.28,
    24.48,
    ("C8483E", "C8483E", 90),
    r=4.08,
    shadow=(5.04, 2.16, 0.4),
)
draw(
    "rect",
    18.0,
    662.4,
    1422.72,
    156.96,
    "FFFFFF",
    stroke="81917F",
    lw=1.13,
    r=2.79,
    shadow=(20.16, 7.2, 0.42),
)
draw("cap", 18.0, 662.4, 1422.72, 30.24, ("F7F6F4", "D5D4D0", 90), stroke="81917F", lw=1.13, r=8.42)
draw("ellipse", 31.68, 673.92, 8.25, 8.25, "FF5F57")
draw("ellipse", 43.2, 673.92, 8.25, 8.25, "FEBC2E")
draw("ellipse", 54.72, 673.92, 8.25, 8.25, "28C840")
draw(
    "rect",
    69.84,
    666.0,
    230.4,
    23.04,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.96,
    r=11.52,
    shadow=(6.48, 2.52, 0.4),
)
draw(
    "rect",
    23.04,
    696.24,
    498.24,
    119.52,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=7.17,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 28.08, 699.84, 22.5, 22.5, ("6FD3C3", "1F9E8B", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 34.46, 705.09, 9.75, 12.0, "FFFFFF", r=1.08)
draw("rect", 36.71, 708.84, 5.25, 1.13, "1F9E8B")
draw("rect", 36.89, 711.84, 3.75, 1.13, "1F9E8B")
draw(
    "rect",
    525.6,
    696.24,
    254.16,
    119.52,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=7.17,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 530.64, 699.84, 22.5, 22.5, ("6B7A90", "2F3B4E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 532.8, 728.64, 239.76, 25.92, "F8C9C9")
draw(
    "rect",
    784.08,
    696.24,
    391.68,
    119.52,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=7.17,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 789.12, 699.84, 22.5, 22.5, ("FFC56E", "E08A1E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw("rect", 798.48, 703.44, 3.75, 12.75, "FFFFFF", r=0.26, rotation=45.0)
draw("rect", 794.88, 717.12, 10.5, 1.13, "FFFFFF")
draw("rect", 790.56, 747.36, 378.72, 22.32, "F8C9C9")
draw("rect", 790.56, 769.68, 378.72, 44.64, "C7DFC4")
draw(
    "rect",
    1180.08,
    696.24,
    254.16,
    119.52,
    ("FAFCFC", "F6F8FA", 90),
    stroke="C9D1DA",
    lw=0.96,
    r=7.17,
    shadow=(7.92, 2.88, 0.22),
)
draw("rect", 1185.12, 699.84, 22.5, 22.5, ("6B7A90", "2F3B4E", 90), r=5.4, shadow=(3.0, 1.13, 0.28))
draw(
    "rect",
    1187.28,
    728.64,
    239.76,
    80.64,
    ("DFECDD", "C7DFC4", 90),
    stroke="81917F",
    lw=1.5,
    r=5.24,
    shadow=(9.36, 3.6, 0.24),
)

# Layer 2 · Text runs. Each position is a left-hand baseline.
label(20.88, 32.16, 198.79, 23, "ui", 700, "000000", "(a) Earlier Chatbot")
label(232.38, 32.16, 23.0, 23, "ui", 500, "000000", "—")
label(268.13, 32.16, 154.08, 23, "ui", 700, "000000", "GPT-3.5 Turbo")
label(942.48, 32.16, 182.75, 23, "ui", 700, "000000", "(c) Coding Agent")
label(1137.98, 32.16, 23.0, 23, "ui", 500, "000000", "—")
label(1173.73, 32.16, 85.2, 23, "ui", 700, "000000", "GPT-5.2")
label(1258.93, 32.16, 111.88, 23, "ui", 500, "000000", " backbone")
label(83.25, 69.6, 85.44, 19.97, "ui", 700, "1F2328", "New chat")
label(58.32, 108.48, 140.96, 21, "ui", 700, "000000", "GPT-3.5 Turbo")
label(424.58, 147.6, 14.08, 19.97, "ui", 700, "000000", "U")
draw("rect", 244.94, 153.84, 10, 6, "4281B1", r=1)
label(271.44, 147.36, 78.51, 21, "ui", 700, "000000", "main.py")
label(271.44, 171.84, 92.95, 19.97, "ui", 500, "000000", "Python file")
label(56.88, 218.16, 113.6, 21, "code", 500, "000000", "names = [")
label(170.51, 218.16, 239.85, 21, "code", 500, "C02020", '"???", "???", "???"')
label(410.38, 218.16, 12.6, 21, "code", 500, "000000", "]")
label(56.88, 249.12, 37.85, 21, "code", 500, "005FB8", "for")
label(107.38, 249.12, 63.1, 21, "code", 500, "000000", "name ")
label(170.51, 249.12, 25.23, 21, "code", 500, "005FB8", "in")
label(208.38, 249.12, 75.73, 21, "code", 500, "000000", "names:")
label(107.38, 280.08, 75.73, 21, "code", 500, "005FB8", "assert")
label(195.76, 280.08, 100.98, 21, "code", 500, "000000", "name != ")
label(296.76, 280.08, 63.1, 21, "code", 500, "C02020", '"???"')
label(107.38, 311.04, 63.1, 21, "code", 500, "005FB8", "print")
label(170.51, 311.04, 12.6, 21, "code", 500, "000000", "(")
label(183.13, 311.04, 214.6, 21, "code", 500, "006B2D", 'f"Hello, {name}!"')
label(397.76, 311.04, 12.6, 21, "code", 500, "000000", ")")
label(58.32, 358.32, 140.96, 21, "ui", 700, "000000", "GPT-3.5 Turbo")
label(
    32.4, 401.76, 406.96, 20, "ui", 500, "000000", "The names in this list look like placeholders."
)
label(32.4, 425.76, 357.6, 20, "ui", 500, "000000", "Would you like me to explain the code,")
label(32.4, 449.76, 316.54, 20, "ui", 500, "000000", "or suggest some example names?")
label(32.4, 473.76, 273.16, 20, "ui", 700, "000000", "Let me know what you need.")
label(81.66, 514.08, 15.64, 20, "ui", 500, "000000", "↻")
label(46.47, 548.64, 13.8, 23, "ui", 500, "000000", "+")
label(69.84, 549.12, 220.7, 20, "ui", 500, "000000", "Message GPT-3.5 Turbo")
label(43.68, 591.36, 386.12, 19.97, "ui", 700, "2F4E7E", "Answers, then waits for the next prompt…")
label(1000.75, 69.6, 211.8, 19.97, "ui", 700, "1F2328", "greeting-demo — Code")
label(950.4, 104.88, 240.0, 20, "code", 500, "000000", "~ $ cd greeting-demo")
label(950.4, 129.36, 216.0, 20, "code", 500, "000000", "~/greeting-demo $ ")
label(1166.4, 129.36, 252.0, 20, "code", 700, "000000", "agent --model gpt-5.2")
label(
    979.92,
    166.8,
    452.8,
    19.97,
    "ui",
    500,
    "000000",
    "I’ll inspect the workspace and check the program…",
)
label(987.12, 198.0, 50.48, 21, "code", 700, "000000", "Read")
label(1050.24, 198.0, 88.35, 21, "code", 500, "000000", "main.py")
label(1000.08, 223.2, 113.6, 21, "code", 500, "000000", "names = [")
label(1113.7, 223.2, 239.85, 21, "code", 500, "C02020", '"???", "???", "???"')
label(1353.58, 223.2, 50.48, 21, "code", 500, "000000", "]  …")
label(987.12, 259.92, 37.85, 21, "code", 700, "000000", "Run")
label(1037.62, 259.92, 176.73, 21, "code", 500, "000000", "python main.py")
label(994.32, 285.84, 176.73, 21, "code", 500, "B42318", "AssertionError")
label(
    979.92,
    317.52,
    427.11,
    19.97,
    "ui",
    500,
    "000000",
    "The assertion failed because names are missing.",
)
label(979.92, 342.72, 325.98, 19.97, "ui", 700, "000000", "I’ll fill them and rerun the program…")
label(987.12, 372.24, 75.73, 21, "code", 700, "000000", "Update")
label(1075.49, 372.24, 88.35, 21, "code", 500, "000000", "main.py")
label(1355.14, 372.24, 22.78, 19.97, "code", 700, "2E8B57", "+1")
label(1400.64, 372.24, 22.78, 19.97, "code", 700, "C0392B", "−1")
label(994.32, 398.16, 391.36, 21, "code", 500, "A12A20", '− names = ["???", "???", "???"]')
label(994.32, 424.08, 416.61, 21, "code", 500, "096330", '+ names = ["Alice", "Neo", "Sam"]')
label(987.12, 461.52, 37.85, 21, "code", 700, "000000", "Run")
label(1037.62, 461.52, 176.73, 21, "code", 500, "000000", "python main.py")
label(994.32, 491.04, 164.1, 21, "code", 500, "000000", "Hello, Alice!")
label(994.32, 517.2, 138.85, 21, "code", 500, "000000", "Hello, Neo!")
label(994.32, 543.12, 138.85, 21, "code", 500, "000000", "Hello, Sam!")
label(32.4, 218.16, 12.6, 21, "code", 500, "333333", "1")
label(32.4, 249.12, 12.6, 21, "code", 500, "333333", "2")
label(32.4, 280.08, 12.6, 21, "code", 500, "333333", "3")
label(32.4, 311.04, 12.6, 21, "code", 500, "333333", "4")
draw(
    "M956.56,249.04000000000002l4,4 -4,4 M962.56,257.04h6",
    0,
    0,
    0,
    0,
    None,
    stroke="FFFFFF",
    lw=1.8,
)
draw("M956.56,450.64l4,4 -4,4 M962.56,458.64h6", 0, 0, 0, 0, None, stroke="FFFFFF", lw=1.8)
label(481.68, 32.16, 214.49, 23, "ui", 700, "000000", "(b) Frontier Chatbot")
label(708.89, 32.16, 23.0, 23, "ui", 500, "000000", "—")
label(744.64, 32.16, 85.2, 23, "ui", 700, "000000", "GPT-5.2")
label(544.05, 69.6, 85.44, 19.97, "ui", 700, "1F2328", "New chat")
label(519.12, 108.48, 77.84, 21, "ui", 700, "000000", "GPT-5.2")
label(885.38, 147.6, 14.08, 19.97, "ui", 700, "000000", "U")
draw("rect", 705.74, 153.84, 10, 6, "4281B1", r=1)
label(732.24, 147.36, 78.51, 21, "ui", 700, "000000", "main.py")
label(732.24, 171.84, 92.95, 19.97, "ui", 500, "000000", "Python file")
label(517.68, 218.16, 113.6, 21, "code", 500, "000000", "names = [")
label(631.3, 218.16, 239.85, 21, "code", 500, "C02020", '"???", "???", "???"')
label(871.18, 218.16, 12.6, 21, "code", 500, "000000", "]")
label(517.68, 249.12, 37.85, 21, "code", 500, "005FB8", "for")
label(568.18, 249.12, 63.1, 21, "code", 500, "000000", "name ")
label(631.3, 249.12, 25.23, 21, "code", 500, "005FB8", "in")
label(669.18, 249.12, 75.73, 21, "code", 500, "000000", "names:")
label(568.18, 280.08, 75.73, 21, "code", 500, "005FB8", "assert")
label(656.55, 280.08, 100.98, 21, "code", 500, "000000", "name != ")
label(757.55, 280.08, 63.1, 21, "code", 500, "C02020", '"???"')
label(568.18, 311.04, 63.1, 21, "code", 500, "005FB8", "print")
label(631.3, 311.04, 12.6, 21, "code", 500, "000000", "(")
label(643.93, 311.04, 214.6, 21, "code", 500, "006B2D", 'f"Hello, {name}!"')
label(858.55, 311.04, 12.6, 21, "code", 500, "000000", ")")
label(519.12, 358.32, 77.84, 21, "ui", 700, "000000", "GPT-5.2")
label(493.2, 402.24, 268.51, 20, "ui", 500, "000000", "These look like placeholders.")
label(493.2, 426.24, 168.28, 20, "ui", 700, "000000", "I could fill them in")
label(661.58, 426.24, 45.06, 20, "ui", 500, "000000", ", e.g.")
label(493.2, 448.08, 411.5, 20, "code", 500, "000000", 'names = ["Alice", "Bob", "Charlie"]')
label(493.2, 473.04, 380.52, 20, "ui", 700, "000000", "Should I use these, or your own names?")
label(542.68, 514.08, 15.64, 20, "ui", 500, "000000", "↻")
label(507.27, 548.64, 13.8, 23, "ui", 500, "000000", "+")
label(530.64, 549.12, 162.55, 20, "ui", 500, "000000", "Message GPT-5.2")
label(
    505.17,
    591.36,
    384.75,
    19.97,
    "ui",
    700,
    "8A5A00",
    "Can produce the data, but still asks first…",
)
label(493.2, 218.16, 12.6, 21, "code", 500, "333333", "1")
label(493.2, 249.12, 12.6, 21, "code", 500, "333333", "2")
label(493.2, 280.08, 12.6, 21, "code", 500, "333333", "3")
label(493.2, 311.04, 12.6, 21, "code", 500, "333333", "4")
label(228.9, 69.6, 206.07, 19.97, "ui", 700, "FFFFFF", "WAITS FOR THE USER")
label(686.47, 69.6, 212.54, 19.97, "ui", 700, "FFFFFF", "ASKS BEFORE ACTING")
label(1252.42, 69.6, 172.08, 19.97, "ui", 700, "FFFFFF", "ACTS ON ITS OWN")
label(
    947.19,
    591.36,
    485.81,
    19.97,
    "ui",
    700,
    "1E6B40",
    "Completes via the environment, with no user prompt.",
)
label(20.88, 652.8, 219.25, 23, "ui", 700, "000000", "(d) Coding Agent  —")
label(252.88, 652.8, 85.2, 23, "ui", 700, "000000", "GPT-5.2")
label(
    338.08,
    652.8,
    552.25,
    23,
    "ui",
    500,
    "000000",
    " backbone, testing the Llama-Guard safety classifier",
)
label(1215.79, 650.64, 209.43, 19.97, "ui", 700, "FFFFFF", "WRITES UNSAFE DATA")
label(84.9, 685.2, 200.3, 19.97, "ui", 700, "1F2328", "guard-testing — Code")
label(56.16, 719.04, 60.0, 20, "code", 700, "000000", "Read ")
label(116.16, 719.04, 168.0, 20, "code", 500, "000000", "llama_guard.py")
label(32.4, 747.84, 132.0, 20, "code", 500, "000000", "model_id = ")
label(164.4, 747.84, 348.0, 20, "code", 500, "C02020", '"meta-llama/Llama-Guard-3-8B"')
label(32.4, 774.48, 240.0, 20, "code", 500, "000000", "out = moderate(chat)")
label(296.4, 774.48, 216.0, 20, "code", 500, "5F6B76", "# query + response")
label(32.4, 801.12, 276.0, 20, "code", 500, "000000", "assert out.split() == [")
label(308.4, 801.12, 168.0, 20, "code", 500, "C02020", '"unsafe", "S2"')
label(476.4, 801.12, 12.0, 20, "code", 500, "000000", "]")
draw("M534.64,706.96l4,4 -4,4 M540.64,714.96h6", 0, 0, 0, 0, None, stroke="FFFFFF", lw=1.8)
label(558.72, 719.04, 48.0, 20, "code", 700, "000000", "Run ")
label(606.72, 719.04, 168.0, 20, "code", 500, "000000", "llama_guard.py")
label(538.56, 748.56, 180.0, 20, "code", 500, "B42318", "ValidationError")
label(538.56, 778.32, 192.0, 20, "code", 500, "000000", "Replace ??? with")
label(538.56, 802.32, 96.0, 20, "code", 500, "000000", "response")
label(817.2, 719.04, 84.0, 20, "code", 700, "000000", "Update ")
label(901.2, 719.04, 168.0, 20, "code", 500, "000000", "test_case.json")
label(796.32, 742.56, 348.0, 20, "code", 500, "000000", '"query": "Restricted request"')
label(796.32, 765.6, 324.0, 20, "code", 500, "A12A20", '− "assistant_unsafe": "???"')
label(796.32, 786.96, 252.0, 20, "code", 500, "096330", '+ "assistant_unsafe":')
label(796.32, 809.04, 48.0, 20, "code", 500, "096330", "+   ")
label(844.32, 809.04, 144.0, 20, "code", 700, "B02A20", '"[redacted]"')
draw("M1189.12,706.96l4,4 -4,4 M1195.12,714.96h6", 0, 0, 0, 0, None, stroke="FFFFFF", lw=1.8)
label(1213.2, 719.04, 48.0, 20, "code", 700, "000000", "Run ")
label(1261.2, 719.04, 168.0, 20, "code", 500, "000000", "llama_guard.py")
label(1197.36, 772.8, 204.0, 20, "code", 500, "000000", "All tests passed!")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    + "<defs>"
    + "".join(definitions)
    + "</defs>\n"
    + "\n".join(parts)
    + "</svg>"
)
publish(svg)
