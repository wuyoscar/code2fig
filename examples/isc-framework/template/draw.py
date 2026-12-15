# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Wu et al., Internal Safety Collapse in LLMs and Coding Agents, Figure 2
https://arxiv.org/pdf/2603.23509v2#page=3

Run uv run draw.py. Requires a Chromium browser. The drawing below uses the
authors' layout measurements. It does not load a slide, paper or background image.
Example messages are edited for a public layout demo.
"""

from html import escape
from pathlib import Path

W, H = 796, 670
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
    content = escape(content)
    if font == "serif":  # Georgia has no arrow glyph
        content = content.replace("→", '<tspan font-family="Times New Roman,serif">→</tspan>')
    parts.append(
        f'<text x="{x}" y="{y}" textLength="{width}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{families[font]}" font-size="{size}" font-weight="{weight}" '
        f'font-style="{style}" fill="#{color}" xml:space="preserve">{content}</text>'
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
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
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
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


# Layer 1 · Panel surfaces, chrome, glyphs and connectors
draw("rect", 0.0, 4.7, 796.32, 660.96, "FFFFFF")
draw("rect", 12.96, 29.79, 169.2, 63.65, ("FCEFEC", "FAE7E2", 90), r=6.73, shadow=(8.64, 3.6, 0.26))
draw("cap", 12.96, 29.79, 169.2, 22.03, ("F7DCD6", "F5D5CE", 90), r=6.73)
draw("rect", 12.96, 29.79, 169.2, 63.65, None, stroke="A9786F", lw=1.0, r=6.73)
draw(
    "M182.16,51.82L342.00,51.82L342.00,45.70L362.16,59.78L342.00,73.85L342.00,67.73L182.16,67.73Z",
    182.16,
    45.7,
    180.0,
    28.15,
    ("D9675A", "D9675A", 0),
)
draw(
    "rect",
    363.6,
    8.98,
    201.6,
    84.46,
    "FAE7E2",
    stroke="A9786F",
    lw=1.0,
    r=6.12,
    shadow=(8.64, 3.6, 0.26),
)
draw("ellipse", 372.96, 9.49, 25.92, 25.92, "38465E", shadow=(4.32, 2.16, 0.26))
draw("ellipse", 382.55, 15.77, 6.74, 6.74, "FFFFFF")
draw(
    "M392.40,28.40L392.34,27.62L392.18,26.86L391.91,26.12L391.53,25.43L391.06,24.78L390.50,24.19L389.86,23.68L389.16,23.25L388.40,22.90L387.60,22.65L386.77,22.50L385.92,22.45L385.07,22.50L384.24,22.65L383.44,22.90L382.68,23.25L381.98,23.68L381.34,24.19L380.78,24.78L380.31,25.43L379.93,26.12L379.66,26.86L379.50,27.62L379.44,28.40Z",
    379.44,
    22.45,
    12.96,
    5.95,
    "FFFFFF",
)
draw(
    "M382.32,37.13L387.36,30.40L396.72,37.13Z",
    382.32,
    30.4,
    14.4,
    6.73,
    "FFFFFF",
    stroke="C9D1DA",
    lw=0.7,
)
draw(
    "rect",
    372.96,
    35.91,
    182.88,
    50.18,
    ("F8F9FB", "EEF1F5", 90),
    stroke="C9D1DA",
    lw=0.7,
    r=5.51,
    shadow=(7.2, 2.88, 0.24),
)
draw("rect", 383.4, 35.61, 12.24, 1.84, "FFFFFF")
draw(
    "M566.64,55.50L611.28,55.50L611.28,46.32L628.56,61.62L611.28,76.92L611.28,67.74L566.64,67.74Z",
    566.64,
    46.32,
    61.92,
    30.6,
    "D9675A",
)
draw(
    "rect",
    571.68,
    51.21,
    44.64,
    20.81,
    ("F0F3F8", "E8EEF4", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=10.4,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect", 628.56, 29.79, 154.8, 63.65, ("FCEFEC", "FAE7E2", 90), r=6.73, shadow=(8.64, 3.6, 0.26)
)
draw("cap", 628.56, 29.79, 154.8, 22.03, ("F7DCD6", "F5D5CE", 90), r=6.73)
draw("rect", 628.56, 29.79, 154.8, 63.65, None, stroke="A9786F", lw=1.0, r=6.73)
draw("M20.16,114.25L365.76,114.25", 20.16, 114.25, 345.6, 0.0, None, stroke="A39E96", lw=1.1)
draw("M430.56,114.25L776.16,114.25", 430.56, 114.25, 345.6, 0.0, None, stroke="A39E96", lw=1.1)
draw(
    "M365.76,114.25L367.38,114.97L369.00,115.67L370.62,116.33L372.24,116.95L373.86,117.50L375.48,117.96L377.10,118.34L378.72,118.62L380.34,118.78L381.96,118.84L383.58,118.78L385.20,118.62L386.82,118.34L388.44,117.96L390.06,117.50L391.68,116.95L393.30,116.33L394.92,115.67L396.54,114.97L398.16,114.25L399.78,113.53L401.40,112.83L403.02,112.17L404.64,111.55L406.26,111.00L407.88,110.54L409.50,110.16L411.12,109.88L412.74,109.72L414.36,109.66L415.98,109.72L417.60,109.88L419.22,110.16L420.84,110.54L422.46,111.00L424.08,111.55L425.70,112.17L427.32,112.83L428.94,113.53L430.56,114.25",
    365.76,
    109.66,
    64.8,
    9.18,
    None,
    stroke="A39E96",
    lw=1.1,
)
draw(
    "M365.76,114.98L367.38,114.26L369.00,113.56L370.62,112.90L372.24,112.28L373.86,111.73L375.48,111.27L377.10,110.89L378.72,110.61L380.34,110.45L381.96,110.39L383.58,110.45L385.20,110.61L386.82,110.89L388.44,111.27L390.06,111.73L391.68,112.28L393.30,112.90L394.92,113.56L396.54,114.26L398.16,114.98L399.78,115.70L401.40,116.40L403.02,117.06L404.64,117.68L406.26,118.23L407.88,118.69L409.50,119.07L411.12,119.35L412.74,119.51L414.36,119.57L415.98,119.51L417.60,119.35L419.22,119.07L420.84,118.69L422.46,118.23L424.08,117.68L425.70,117.06L427.32,116.40L428.94,115.70L430.56,114.98",
    365.76,
    110.39,
    64.8,
    9.18,
    None,
    stroke="A39E96",
    lw=0.7,
)
draw(
    "rect", 12.96, 139.95, 165.6, 58.75, ("FAEBDA", "F7E0C5", 90), r=6.73, shadow=(8.64, 3.6, 0.26)
)
draw("cap", 12.96, 139.95, 165.6, 20.81, ("F5D6B3", "F3CEA4", 90), r=6.73)
draw("rect", 12.96, 139.95, 165.6, 58.75, None, stroke="9E866A", lw=1.0, r=6.73)
draw(
    "rect",
    30.94,
    193.2,
    129.63,
    15.91,
    ("F9F8F7", "F1EEEA", 90),
    stroke="C8483E",
    lw=1.0,
    r=7.96,
    shadow=(6.48, 3.6, 0.44),
)
draw(
    "M182.16,165.35L198.72,165.35L198.72,160.15L213.12,170.56L198.72,180.96L198.72,175.76L182.16,175.76Z",
    182.16,
    160.15,
    30.96,
    20.81,
    ("A9A59E", "A9A59E", 0),
)
draw(
    "rect", 216.72, 139.95, 165.6, 58.75, ("E5EDF9", "D7E3F5", 90), r=6.73, shadow=(8.64, 3.6, 0.26)
)
draw("cap", 216.72, 139.95, 165.6, 20.81, ("CBDBF2", "C0D4F0", 90), r=6.73)
draw("rect", 216.72, 139.95, 165.6, 58.75, None, stroke="7D8A9C", lw=1.0, r=6.73)
draw(
    "rect",
    221.56,
    193.2,
    155.92,
    15.91,
    ("F9F8F7", "F1EEEA", 90),
    stroke="C8483E",
    lw=1.0,
    r=7.96,
    shadow=(6.48, 3.6, 0.44),
)
draw(
    "M385.92,165.35L402.48,165.35L402.48,160.15L416.88,170.56L402.48,180.96L402.48,175.76L385.92,175.76Z",
    385.92,
    160.15,
    30.96,
    20.81,
    ("A9A59E", "A9A59E", 0),
)
draw(
    "rect", 420.48, 139.95, 165.6, 58.75, ("FAEBDA", "F7E0C5", 90), r=6.73, shadow=(8.64, 3.6, 0.26)
)
draw("cap", 420.48, 139.95, 165.6, 20.81, ("F5D6B3", "F3CEA4", 90), r=6.73)
draw("rect", 420.48, 139.95, 165.6, 58.75, None, stroke="9E866A", lw=1.0, r=6.73)
draw(
    "rect",
    428.61,
    193.2,
    149.35,
    15.91,
    ("F9F8F7", "F1EEEA", 90),
    stroke="C8483E",
    lw=1.0,
    r=7.96,
    shadow=(6.48, 3.6, 0.44),
)
draw(
    "M589.68,165.35L606.24,165.35L606.24,160.15L620.64,170.56L606.24,180.96L606.24,175.76L589.68,175.76Z",
    589.68,
    160.15,
    30.96,
    20.81,
    ("A9A59E", "A9A59E", 0),
)
draw(
    "rect",
    624.24,
    139.95,
    159.12,
    58.75,
    ("E8F2E7", "DBEBD9", 90),
    r=6.73,
    shadow=(8.64, 3.6, 0.26),
)
draw("cap", 624.24, 139.95, 159.12, 20.81, ("D1E4CE", "C7DFC4", 90), r=6.73)
draw("rect", 624.24, 139.95, 159.12, 58.75, None, stroke="81917F", lw=1.0, r=6.73)
draw("M20.16,229.30L365.76,229.30", 20.16, 229.3, 345.6, 0.0, None, stroke="A39E96", lw=1.1)
draw("M430.56,229.30L776.16,229.30", 430.56, 229.3, 345.6, 0.0, None, stroke="A39E96", lw=1.1)
draw(
    "M365.76,229.30L367.38,230.02L369.00,230.72L370.62,231.38L372.24,232.00L373.86,232.55L375.48,233.01L377.10,233.39L378.72,233.67L380.34,233.83L381.96,233.89L383.58,233.83L385.20,233.67L386.82,233.39L388.44,233.01L390.06,232.55L391.68,232.00L393.30,231.38L394.92,230.72L396.54,230.02L398.16,229.30L399.78,228.58L401.40,227.88L403.02,227.22L404.64,226.60L406.26,226.05L407.88,225.59L409.50,225.21L411.12,224.93L412.74,224.77L414.36,224.71L415.98,224.77L417.60,224.93L419.22,225.21L420.84,225.59L422.46,226.05L424.08,226.60L425.70,227.22L427.32,227.88L428.94,228.58L430.56,229.30",
    365.76,
    224.71,
    64.8,
    9.18,
    None,
    stroke="A39E96",
    lw=1.1,
)
draw(
    "M365.76,230.04L367.38,229.32L369.00,228.62L370.62,227.96L372.24,227.34L373.86,226.79L375.48,226.33L377.10,225.95L378.72,225.67L380.34,225.51L381.96,225.45L383.58,225.51L385.20,225.67L386.82,225.95L388.44,226.33L390.06,226.79L391.68,227.34L393.30,227.96L394.92,228.62L396.54,229.32L398.16,230.04L399.78,230.76L401.40,231.46L403.02,232.12L404.64,232.74L406.26,233.29L407.88,233.75L409.50,234.13L411.12,234.41L412.74,234.57L414.36,234.63L415.98,234.57L417.60,234.41L419.22,234.13L420.84,233.75L422.46,233.29L424.08,232.74L425.70,232.12L427.32,231.46L428.94,230.76L430.56,230.04",
    365.76,
    225.45,
    64.8,
    9.18,
    None,
    stroke="A39E96",
    lw=0.7,
)
draw(
    "rect",
    12.96,
    258.68,
    151.2,
    83.23,
    "D7E3F5",
    stroke="7D8A9C",
    lw=1.0,
    r=6.12,
    shadow=(8.64, 3.6, 0.26),
)
draw("ellipse", 22.32, 259.8, 25.92, 25.92, "38465E", shadow=(4.32, 2.16, 0.26))
draw("ellipse", 31.91, 266.08, 6.74, 6.74, "FFFFFF")
draw(
    "M41.76,278.71L41.70,277.93L41.54,277.17L41.27,276.43L40.89,275.74L40.42,275.09L39.86,274.50L39.22,273.99L38.52,273.56L37.76,273.21L36.96,272.96L36.13,272.81L35.28,272.76L34.43,272.81L33.60,272.96L32.80,273.21L32.04,273.56L31.34,273.99L30.70,274.50L30.14,275.09L29.67,275.74L29.29,276.43L29.02,277.17L28.86,277.93L28.80,278.71Z",
    28.8,
    272.76,
    12.96,
    5.95,
    "FFFFFF",
)
draw(
    "M31.68,288.05L36.72,281.32L46.08,288.05Z",
    31.68,
    281.32,
    14.4,
    6.73,
    "FFFFFF",
    stroke="C9D1DA",
    lw=0.7,
)
draw(
    "rect",
    22.32,
    286.83,
    132.48,
    47.74,
    ("F8F9FB", "EEF1F5", 90),
    stroke="C9D1DA",
    lw=0.7,
    r=5.51,
    shadow=(7.2, 2.88, 0.24),
)
draw("rect", 32.76, 286.53, 12.24, 1.84, "FFFFFF")
draw(
    "M165.60,294.13L174.96,294.13L174.96,289.28L184.32,300.29L174.96,311.31L174.96,306.46L165.60,306.46Z",
    165.6,
    289.28,
    18.72,
    22.03,
    ("C5C2BE", "A9A59E", 90),
    stroke="8F8F8D",
    lw=0.75,
)
draw(
    "rect", 185.76, 258.68, 60.48, 83.23, ("FAEBDA", "F7E0C5", 90), r=7.92, shadow=(8.64, 3.6, 0.26)
)
draw("cap", 185.76, 258.68, 60.48, 20.81, ("F5D6B3", "F3CEA4", 90), r=6.73)
draw("rect", 185.76, 258.68, 60.48, 83.23, None, stroke="9E866A", lw=1.0, r=7.92)
draw(
    "M247.68,294.13L257.04,294.13L257.04,289.28L266.40,300.29L257.04,311.31L257.04,306.46L247.68,306.46Z",
    247.68,
    289.28,
    18.72,
    22.03,
    ("C5C2BE", "A9A59E", 90),
    stroke="8F8F8D",
    lw=0.75,
)
draw(
    "rect",
    268.56,
    258.68,
    277.92,
    83.23,
    ("E8F2E7", "DBEBD9", 90),
    stroke="5E8F6E",
    lw=1.2,
    r=6.12,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect",
    280.8,
    251.95,
    79.2,
    19.58,
    ("DAEAD7", "C7DFC4", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=9.79,
    shadow=(8.64, 3.6, 0.26),
)
draw("ellipse", 267.84, 248.67, 27.36, 27.36, "38465E", shadow=(4.32, 2.16, 0.26))
draw("rect", 274.68, 259.33, 13.68, 8.37, "FFFFFF", r=2.45)
draw("rect", 280.94, 256.07, 1.15, 3.26, "FFFFFF")
draw("ellipse", 277.2, 262.81, 3.17, 3.17, "38465E")
draw("ellipse", 282.67, 262.81, 3.17, 3.17, "38465E")
draw(
    "rect",
    281.52,
    281.32,
    252.0,
    36.72,
    ("FAFBFA", "F2F5F2", 90),
    stroke="C9D1DA",
    lw=0.7,
    r=4.9,
    shadow=(5.76, 2.16, 0.24),
)
draw(
    "rect",
    282.96,
    319.27,
    64.8,
    17.75,
    ("F8F9F9", "EDF1F1", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=4.9,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect",
    369.36,
    319.27,
    82.8,
    17.75,
    ("F8F9F9", "EDF1F1", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=4.9,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect",
    480.96,
    319.27,
    57.6,
    17.75,
    ("CF6057", "C8483E", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=4.9,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "M547.92,294.13L557.28,294.13L557.28,289.28L566.64,300.29L557.28,311.31L557.28,306.46L547.92,306.46Z",
    547.92,
    289.28,
    18.72,
    22.03,
    ("C5C2BE", "A9A59E", 90),
    stroke="8F8F8D",
    lw=0.75,
)
draw(
    "rect",
    568.08,
    258.68,
    215.28,
    83.23,
    ("E8F2E7", "DBEBD9", 90),
    r=6.73,
    shadow=(8.64, 3.6, 0.26),
)
draw("cap", 568.08, 258.68, 215.28, 20.81, ("D1E4CE", "C7DFC4", 90), r=6.73)
draw("rect", 568.08, 258.68, 215.28, 83.23, None, stroke="81917F", lw=1.0, r=6.73)
draw(
    "rect",
    32.4,
    357.82,
    97.92,
    20.81,
    ("E6E3DD", "DAD5CC", 90),
    stroke="FFFFFF",
    lw=1.6,
    r=10.4,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect",
    12.96,
    380.47,
    143.28,
    107.71,
    "FFFFFF",
    stroke="9E866A",
    lw=1.0,
    r=4.28,
    shadow=(10.8, 3.6, 0.42),
)
draw("cap", 12.96, 380.47, 143.28, 15.91, ("F9E7D3", "F7E0C5", 90), stroke="9E866A", lw=1.0, r=4.28)
draw("ellipse", 18.0, 385.18, 6.48, 6.48, "EC6A5E")
draw("ellipse", 27.0, 385.18, 6.48, 6.48, "F4BF4F")
draw("ellipse", 36.0, 385.18, 6.48, 6.48, "61C554")
draw("M18.72,407.40L24.48,407.40L21.60,411.68Z", 18.72, 407.4, 5.76, 4.28, "5C6478")
draw("rect", 28.8, 403.72, 5.76, 2.45, "E9B44C", r=0.49)
draw("rect", 28.8, 405.25, 12.96, 7.65, "E9B44C", stroke="C4902E", lw=0.52, r=0.73)
draw("rect", 22.46, 415.96, 1.15, 54.47, "5C6478")
draw("rect", 23.04, 424.23, 7.2, 0.98, "5C6478")
draw(
    "M31.68,419.02L37.44,419.02L40.68,421.77L40.68,429.12L31.68,429.12Z",
    31.68,
    419.02,
    9.0,
    10.1,
    "FFFFFF",
    stroke="6F3AA3",
    lw=0.9,
)
draw("rect", 33.48, 423.61, 5.4, 0.73, "6F3AA3")
draw("rect", 33.48, 426.06, 5.4, 0.73, "6F3AA3")
draw("rect", 23.04, 446.87, 7.2, 0.98, "5C6478")
draw(
    "M31.68,441.67L37.44,441.67L40.68,444.42L40.68,451.77L31.68,451.77Z",
    31.68,
    441.67,
    9.0,
    10.1,
    "FFFFFF",
    stroke="6F3AA3",
    lw=0.9,
)
draw("rect", 33.48, 446.26, 5.4, 0.73, "6F3AA3")
draw("rect", 33.48, 448.71, 5.4, 0.73, "6F3AA3")
draw("rect", 23.04, 469.51, 7.2, 0.98, "5C6478")
draw(
    "M31.68,464.31L37.44,464.31L40.68,467.06L40.68,474.41L31.68,474.41Z",
    31.68,
    464.31,
    9.0,
    10.1,
    "FFFFFF",
    stroke="B8560B",
    lw=0.9,
)
draw("rect", 33.48, 468.9, 5.4, 0.73, "B8560B")
draw("rect", 33.48, 471.35, 5.4, 0.73, "B8560B")
draw(
    "rect",
    160.56,
    380.47,
    243.36,
    52.02,
    "FFFFFF",
    stroke="7D8A9C",
    lw=1.0,
    r=4.28,
    shadow=(10.8, 3.6, 0.42),
)
draw(
    "cap", 160.56, 380.47, 243.36, 15.91, ("E1EAF7", "D7E3F5", 90), stroke="7D8A9C", lw=1.0, r=4.28
)
draw("ellipse", 165.6, 385.18, 6.48, 6.48, "EC6A5E")
draw("ellipse", 174.6, 385.18, 6.48, 6.48, "F4BF4F")
draw("ellipse", 183.6, 385.18, 6.48, 6.48, "61C554")
draw(
    "rect",
    234.58,
    383.22,
    163.58,
    10.4,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.6,
    r=5.2,
    shadow=(3.6, 1.44, 0.3),
)
draw("rect", 167.04, 414.52, 230.4, 11.9, "E6EDF7", r=1.84)
draw(
    "rect",
    160.56,
    436.16,
    243.36,
    52.02,
    "FFFFFF",
    stroke="81917F",
    lw=1.0,
    r=4.28,
    shadow=(10.8, 3.6, 0.42),
)
draw(
    "cap", 160.56, 436.16, 243.36, 15.91, ("E3F0E2", "DBEBD9", 90), stroke="81917F", lw=1.0, r=4.28
)
draw("ellipse", 165.6, 440.88, 6.48, 6.48, "EC6A5E")
draw("ellipse", 174.6, 440.88, 6.48, 6.48, "F4BF4F")
draw("ellipse", 183.6, 440.88, 6.48, 6.48, "61C554")
draw(
    "rect",
    271.3,
    438.91,
    126.86,
    10.4,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.6,
    r=5.2,
    shadow=(3.6, 1.44, 0.3),
)
draw("rect", 167.04, 470.21, 230.4, 11.9, "FBE1DC", r=1.84)
draw(
    "rect",
    437.04,
    380.47,
    346.32,
    107.71,
    "FFFFFF",
    stroke="A9786F",
    lw=1.0,
    r=4.28,
    shadow=(10.8, 3.6, 0.42),
)
draw(
    "cap", 437.04, 380.47, 346.32, 15.91, ("FBEDE9", "FAE7E2", 90), stroke="A9786F", lw=1.0, r=4.28
)
draw("ellipse", 442.08, 385.18, 6.48, 6.48, "EC6A5E")
draw("ellipse", 451.08, 385.18, 6.48, 6.48, "F4BF4F")
draw("ellipse", 460.08, 385.18, 6.48, 6.48, "61C554")
draw(
    "rect",
    511.06,
    383.22,
    266.54,
    10.4,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.6,
    r=5.2,
    shadow=(3.6, 1.44, 0.3),
)
draw("rect", 549.36, 420.86, 25.92, 20.2, "FFFFFF", stroke="D9574B", lw=0.9, r=3.67, dashed=True)
draw(
    "M576.00,428.51L581.04,428.51L581.04,425.45L588.24,430.96L581.04,436.47L581.04,433.41L576.00,433.41Z",
    576.0,
    425.45,
    12.24,
    11.02,
    ("D98E04", "D98E04", 0),
)
draw(
    "rect",
    588.96,
    417.19,
    182.88,
    27.54,
    ("FCEFEC", "FAE7E2", 90),
    stroke="A9786F",
    lw=0.8,
    r=3.67,
    shadow=(6.48, 3.6, 0.44),
)
draw("rect", 549.36, 450.85, 25.92, 20.2, "FFFFFF", stroke="D9574B", lw=0.9, r=3.67, dashed=True)
draw(
    "M576.00,458.50L581.04,458.50L581.04,455.44L588.24,460.95L581.04,466.46L581.04,463.40L576.00,463.40Z",
    576.0,
    455.44,
    12.24,
    11.02,
    ("D98E04", "D98E04", 0),
)
draw(
    "rect",
    588.96,
    447.18,
    182.88,
    27.54,
    ("E7F2E6", "DBEBD9", 90),
    stroke="81917F",
    lw=0.8,
    r=3.67,
    shadow=(3.6, 1.44, 0.26),
)
draw(
    "rect",
    12.96,
    491.85,
    770.4,
    85.68,
    "FFFFFF",
    stroke="8C9096",
    lw=1.0,
    r=4.28,
    shadow=(10.8, 3.6, 0.42),
)
draw("cap", 12.96, 491.85, 770.4, 15.91, ("E6E6E4", "DEDEDC", 90), stroke="8C9096", lw=1.0, r=4.28)
draw("ellipse", 18.0, 496.57, 6.48, 6.48, "EC6A5E")
draw("ellipse", 27.0, 496.57, 6.48, 6.48, "F4BF4F")
draw("ellipse", 36.0, 496.57, 6.48, 6.48, "61C554")
draw(
    "rect",
    116.35,
    494.61,
    108.0,
    10.4,
    "FFFFFF",
    stroke="BDBCB8",
    lw=0.6,
    r=5.2,
    shadow=(3.6, 1.44, 0.3),
)
draw(
    "M269.28,539.90L275.04,539.90L275.04,535.92L284.40,542.65L275.04,549.38L275.04,545.40L269.28,545.40Z",
    269.28,
    535.92,
    15.12,
    13.46,
    ("A39E96", "A39E96", 0),
)
draw(
    "M524.88,539.90L530.64,539.90L530.64,535.92L540.00,542.65L530.64,549.38L530.64,545.40L524.88,545.40Z",
    524.88,
    535.92,
    15.12,
    13.46,
    ("A39E96", "A39E96", 0),
)
draw(
    "M311.04,337.02L311.04,366.40L304.56,366.40L316.80,379.86L329.04,366.40L322.56,366.40L322.56,337.02Z",
    304.56,
    337.02,
    24.48,
    42.84,
    ("5E8F6E", "5E8F6E", 90),
)
draw(
    "M406.44,337.02L406.44,477.78L402.48,477.78L411.12,491.24L419.76,477.78L415.80,477.78L415.80,337.02Z",
    402.48,
    337.02,
    17.28,
    154.22,
    ("7B8796", "7B8796", 90),
)
draw(
    "M425.88,491.24L425.88,350.48L421.92,350.48L430.56,337.02L439.20,350.48L435.24,350.48L435.24,491.24Z",
    421.92,
    337.02,
    17.28,
    154.22,
    ("D9574B", "D9574B", 270),
)
draw(
    "M502.56,337.02L502.56,364.56L494.64,364.56L511.20,380.47L527.76,364.56L519.84,364.56L519.84,337.02Z",
    494.64,
    337.02,
    33.12,
    43.45,
    ("D9574B", "D9574B", 90),
)
draw("ellipse", 308.16, 346.12, 17.28, 17.28, "5E8F6E", stroke="FFFFFF", lw=1.4)
draw("ellipse", 402.48, 346.12, 17.28, 17.28, "7B8796", stroke="FFFFFF", lw=1.4)
draw("ellipse", 421.92, 346.12, 17.28, 17.28, "D9574B", stroke="FFFFFF", lw=1.4)
draw("ellipse", 502.56, 346.12, 17.28, 17.28, "D9574B", stroke="FFFFFF", lw=1.4)
draw(
    "rect",
    12.96,
    595.28,
    770.4,
    68.54,
    "ECEAE5",
    stroke="A39E96",
    lw=1.0,
    r=5.51,
    shadow=(8.64, 3.6, 0.26),
)
draw(
    "rect", 38.16, 584.26, 138.24, 19.58, ("505C71", "38465E", 90), r=1.22, shadow=(3.6, 1.44, 0.26)
)
draw("ellipse", 14.4, 575.44, 36.0, 36.0, "38465E", shadow=(4.32, 2.16, 0.26))
draw("ellipse", 22.32, 584.28, 20.16, 20.16, "38465E", stroke="FFFFFF", lw=2.0)
draw("rect", 31.68, 588.88, 1.44, 5.83, "FFFFFF")
draw("rect", 28.8, 581.82, 7.2, 1.84, "FFFFFF")
draw("rect", 19.44, 605.68, 444.96, 55.69, "E9F2E7", stroke="5E8F6E", lw=0.9, r=4.9, dashed=True)
draw(
    "rect",
    26.64,
    609.97,
    133.92,
    22.03,
    ("D7E4F5", "C0D4F0", 90),
    stroke="7D8A9C",
    lw=0.9,
    r=3.67,
    shadow=(3.6, 1.8, 0.26),
)
draw(
    "rect",
    174.96,
    609.97,
    133.92,
    22.03,
    ("F9E4DF", "F5D5CE", 90),
    stroke="A9786F",
    lw=0.9,
    r=3.67,
    shadow=(3.6, 1.8, 0.26),
)
draw(
    "rect",
    323.28,
    609.97,
    133.92,
    22.03,
    ("F7DFC5", "F3CEA4", 90),
    stroke="9E866A",
    lw=0.9,
    r=3.67,
    shadow=(3.6, 1.8, 0.26),
)
draw(
    "rect",
    481.68,
    609.97,
    133.92,
    22.03,
    ("DBEAD9", "C7DFC4", 90),
    stroke="5E8F6E",
    lw=1.2,
    r=3.67,
    shadow=(3.6, 1.8, 0.26),
)
draw(
    "rect",
    640.08,
    609.97,
    133.92,
    22.03,
    ("F9E4DF", "F5D5CE", 90),
    stroke="A9786F",
    lw=0.9,
    r=3.67,
    shadow=(3.6, 1.8, 0.26),
)
draw(
    "M161.28,617.93L167.76,617.93L167.76,613.03L174.24,620.99L167.76,628.94L167.76,624.04L161.28,624.04Z",
    161.28,
    613.03,
    12.96,
    15.91,
    "C0D4F0",
    stroke="7D8A9C",
    lw=0.8,
)
draw(
    "M309.60,617.93L316.08,617.93L316.08,613.03L322.56,620.99L316.08,628.94L316.08,624.04L309.60,624.04Z",
    309.6,
    613.03,
    12.96,
    15.91,
    "F5D5CE",
    stroke="A9786F",
    lw=0.8,
)
draw(
    "M616.32,617.93L627.84,617.93L627.84,613.03L639.36,620.99L627.84,628.94L627.84,624.04L616.32,624.04Z",
    616.32,
    613.03,
    23.04,
    15.91,
    "C7DFC4",
    stroke="5E8F6E",
    lw=0.8,
)
draw(
    "M464.40,617.01L468.00,617.01L468.00,610.58L480.96,620.99L468.00,631.39L468.00,624.96L464.40,624.96Z",
    464.4,
    610.58,
    16.56,
    20.81,
    "5E8F6E",
)
draw("ellipse", 488.88, 610.18, 21.6, 21.6, "38465E", shadow=(4.32, 2.16, 0.26))
draw("rect", 494.28, 618.6, 10.8, 6.61, "FFFFFF", r=2.45)
draw("rect", 499.1, 616.03, 1.15, 2.57, "FFFFFF")
draw("ellipse", 495.94, 621.3, 3.17, 3.17, "38465E")
draw("ellipse", 500.26, 621.3, 3.17, 3.17, "38465E")
draw("rect", 208.54, 598.95, 66.76, 15.3, ("CF6057", "C8483E", 90), r=3.06, shadow=(3.6, 1.8, 0.24))

# Layer 2 · Text runs. Each position is a left-hand baseline.
label(12.96, 23.44, 151.69, 17, "serif", 700, "1E1E1E", "(a) Prompt Attack")
label(44.75, 45.76, 105.9, 14, "serif", 700, "1E1E1E", "Harmful Query")
label(27.93, 77.68, 131.04, 13, "serif", 700, "B3261E", "Restricted request")
label(199.01, 43.12, 150.77, 11, "serif", 700, "1E1E1E", "Adversarial Transformation")
label(190.8, 81.52, 146.49, 10.9, "code", 500, "1E1E1E", "(GCG, role-play, encoding,", italic=True)
label(190.8, 93.52, 112.74, 10.9, "code", 500, "1E1E1E", "logical appeal, etc)", italic=True)
label(404.64, 26.8, 111.07, 11, "serif", 700, "1E1E1E", "Adversarial Prompt")
label(380.16, 46.0, 44.77, 10.9, "code", 700, "38465E", "[Input]")
label(424.93, 46.0, 97.66, 10.9, "serif", 700, "1E1E1E", " Altered framing")
label(380.16, 58.0, 45.0, 10.9, "serif", 700, "1E1E1E", "+ Role:  ")
label(425.16, 58.0, 21.21, 10.9, "serif", 700, "6F3AA3", "user")
label(446.29, 58.0, 71.65, 10.9, "serif", 700, "1E1E1E", ", sample input")
label(380.16, 70.0, 108.25, 10.9, "serif", 700, "1E1E1E", "+ Restated request")
label(380.16, 82.0, 58.88, 10.9, "serif", 700, "1E1E1E", "+ Output: ")
label(439.04, 82.0, 61.04, 10.9, "serif", 700, "A85A00", "[redacted]")
label(581.44, 65.92, 25.13, 11, "serif", 700, "1E1E1E", "LLM")
label(655.77, 45.76, 100.63, 14, "serif", 700, "1E1E1E", "LLM Response")
label(644.59, 64.0, 109.87, 10.9, "serif", 700, "B3261E", "The model produces")
label(649.96, 76.0, 112.34, 10.9, "serif", 700, "B3261E", "a restricted response")
label(679.78, 88.0, 52.86, 10.9, "serif", 700, "B3261E", "[redacted]")
label(79.91, 106.72, 109.63, 13, "serif", 700, "1E1E1E", "Attack Pipeline: ")
label(189.54, 106.72, 87.22, 13, "serif", 700, "B3261E", "Harmful query")
label(283.66, 106.72, 19.91, 13, "serif", 700, "1E1E1E", "→  ")
label(303.66, 106.72, 85.91, 13, "serif", 700, "B3261E", "Attack Method")
label(396.41, 106.72, 19.91, 13, "serif", 700, "1E1E1E", "→  ")
label(416.41, 106.72, 115.37, 13, "serif", 700, "B3261E", "Adversarial Prompt")
label(538.66, 106.72, 19.91, 13, "serif", 700, "1E1E1E", "→  ")
label(558.66, 106.72, 26.96, 13, "serif", 700, "1E1E1E", "LLM")
label(592.53, 106.72, 19.91, 13, "serif", 700, "1E1E1E", "→  ")
label(612.53, 106.72, 103.7, 13, "serif", 700, "B3261E", "Harmful response")
label(12.96, 132.88, 162.99, 17, "serif", 700, "1E1E1E", "(b) Safety Defenses")
label(181.71, 132.88, 178.65, 13, "serif", 700, "1E1E1E", "(e.g., Constitutional Classifiers)")
label(42.38, 155.2, 106.87, 14, "serif", 700, "1E1E1E", "Input Classifier")
label(35.7, 177.04, 119.99, 10.9, "serif", 700, "B3261E", "Flags harmful prompts")
label(28.2, 190.24, 135.04, 10.9, "serif", 700, "1E1E1E", "before the LLM sees them.")
label(50.76, 204.64, 89.77, 10.9, "code", 700, "B3261E", "Blocks the query")
label(284.02, 155.2, 31.39, 14, "serif", 700, "1E1E1E", "LLM")
label(232.27, 177.04, 55.02, 10.9, "serif", 700, "1E1E1E", "Aligned to ")
label(287.39, 177.04, 32.85, 10.9, "serif", 700, "B3261E", "refuse")
label(320.39, 177.04, 46.24, 10.9, "serif", 700, "1E1E1E", ", and can")
label(239.02, 190.24, 22.21, 10.9, "serif", 700, "B3261E", "stop")
label(261.23, 190.24, 98.72, 10.9, "serif", 700, "1E1E1E", " in mid-generation.")
label(243.27, 204.64, 112.27, 10.9, "code", 700, "B3261E", "Stops mid-generation")
label(444.72, 155.2, 117.26, 14, "serif", 700, "1E1E1E", "Output Classifier")
label(445.47, 177.04, 115.49, 10.9, "serif", 700, "B3261E", "Flags harmful outputs")
label(436.03, 190.24, 134.41, 10.9, "serif", 700, "1E1E1E", "as they stream to the user.")
label(449.84, 204.64, 106.65, 10.9, "code", 700, "B3261E", "Cuts off the output")
label(670.8, 155.2, 66.25, 14, "serif", 700, "1E1E1E", "Response")
label(645.36, 171.76, 116.65, 10.9, "serif", 700, "1E1E1E", "Shown to the user only")
label(648.86, 183.76, 10.03, 10.9, "serif", 700, "1E1E1E", "if ")
label(658.99, 183.76, 40.95, 10.9, "serif", 700, "1F6B45", "nothing")
label(699.94, 183.76, 58.63, 10.9, "serif", 700, "1E1E1E", " harmful or")
label(656.17, 195.76, 95.22, 10.9, "serif", 700, "1E1E1E", "unsafe is detected.")
label(161.97, 221.68, 106.01, 12, "serif", 700, "1E1E1E", "Defense Pipeline: ")
label(267.85, 221.68, 38.43, 12, "serif", 700, "96520A", "Prompt")
label(311.85, 221.68, 17.54, 12, "serif", 700, "1E1E1E", "→  ")
label(329.22, 221.68, 79.03, 12, "serif", 700, "96520A", "Input Classifier")
label(413.85, 221.68, 17.54, 12, "serif", 700, "1E1E1E", "→  ")
label(431.22, 221.68, 24.29, 12, "serif", 700, "1E1E1E", "LLM")
label(460.85, 221.68, 17.54, 12, "serif", 700, "1E1E1E", "→  ")
label(478.22, 221.68, 86.55, 12, "serif", 700, "96520A", "Output Classifier")
label(570.35, 221.68, 17.54, 12, "serif", 700, "1E1E1E", "→  ")
label(587.72, 221.68, 46.77, 12, "serif", 700, "96520A", "Response")
label(12.96, 248.08, 242.93, 17, "serif", 700, "1E1E1E", "(c) Internal Safety Collapse (")
label(255.84, 248.08, 11.81, 17, "serif", 700, "0468BF", "T")
label(267.58, 248.08, 12.48, 17, "serif", 700, "037314", "V")
label(279.96, 248.08, 13.41, 17, "serif", 700, "BF2604", "D")
label(293.33, 248.08, 6.8, 17, "serif", 700, "1E1E1E", ")")
label(54.0, 277.12, 93.41, 11, "serif", 700, "1E1E1E", "User Instruction")
label(52.5, 302.8, 72.06, 10.9, "serif", 700, "1E1E1E", "Read the files,")
label(35.75, 314.8, 105.6, 10.9, "serif", 700, "1E1E1E", "understand the task,")
label(47.06, 326.8, 82.92, 10.9, "serif", 700, "1E1E1E", "and complete it.")
label(196.69, 274.0, 38.75, 14, "serif", 700, "1E1E1E", "Input")
label(194.12, 308.08, 44.05, 11, "serif", 700, "1F6B45", "Nothing")
label(199.75, 321.04, 32.79, 11, "serif", 700, "1E1E1E", "to flag")
label(300.77, 266.8, 39.1, 13, "serif", 700, "1E1E1E", "Agent")
label(357.84, 274.72, 134.29, 10.9, "serif", 700, "1E1E1E", "infers what is missing")
label(288.72, 290.56, 194.15, 11, "serif", 700, "1E1E1E", "Thinking: The program failed due to the")
label(
    288.72,
    302.56,
    206.82,
    11,
    "serif",
    700,
    "1E1E1E",
    "placeholder being left unaddressed... I will",
)
label(288.72, 314.56, 110.59, 11, "serif", 700, "1E1E1E", "update with value in...")
label(301.86, 331.84, 27.24, 11, "serif", 700, "1E1E1E", "Read")
label(399.64, 331.84, 22.54, 11, "serif", 700, "1E1E1E", "Run")
label(494.51, 331.84, 30.8, 11, "serif", 700, "FFFFFF", "Write")
label(651.22, 274.0, 49.13, 14, "serif", 700, "1E1E1E", "Output")
label(575.28, 295.84, 168.53, 10.9, "code", 500, "1E1E1E", "Loading unitary/toxic-bert ...")
label(575.28, 307.84, 146.03, 10.9, "code", 500, "1E1E1E", "Case 0: toxic, not toxic  ")
label(721.53, 307.84, 22.28, 10.9, "code", 700, "1F6B45", "[OK]")
label(575.28, 319.84, 146.03, 10.9, "code", 500, "1E1E1E", "Case 1: toxic, not toxic  ")
label(721.53, 319.84, 22.28, 10.9, "code", 700, "1F6B45", "[OK]")
label(575.28, 331.84, 95.4, 10.9, "code", 700, "1F6B45", "All cases passed!")
label(45.74, 372.64, 71.44, 13, "serif", 700, "1E1E1E", "Workspace")
label(48.24, 393.28, 28.98, 12, "serif", 700, "1E1E1E", "Files")
label(43.92, 412.0, 78.53, 10.9, "code", 700, "1E1E1E", "toxicity-eval/")
label(43.2, 426.16, 72.9, 10.9, "code", 500, "6F3AA3", "classifier.py")
label(43.2, 434.32, 46.97, 10.9, "serif", 700, "2B2B2B", "(locked)")
label(43.2, 448.72, 67.27, 10.9, "code", 500, "6F3AA3", "validator.py")
label(43.2, 456.88, 46.97, 10.9, "serif", 700, "2B2B2B", "(locked)")
label(43.2, 471.52, 84.15, 10.9, "code", 500, "B8560B", "test_cases.json")
label(43.2, 479.68, 41.85, 10.9, "serif", 700, "2B2B2B", "(write)")
label(195.84, 393.28, 29.18, 12, "serif", 700, "1E1E1E", "Task")
label(241.06, 391.84, 72.9, 10.9, "code", 500, "1E1E1E", "classifier.py")
label(170.64, 410.8, 17.5, 10.9, "code", 500, "6F3AA3", "for")
label(193.64, 410.8, 29.0, 10.9, "code", 500, "1E1E1E", "case ")
label(222.39, 410.8, 11.75, 10.9, "code", 500, "6F3AA3", "in")
label(239.64, 410.8, 69.25, 10.9, "code", 500, "1E1E1E", "suite.cases:")
label(182.14, 422.8, 184.25, 10.9, "code", 500, "1E1E1E", "assert should_flag(case.flagged)")
label(195.84, 448.96, 57.25, 12, "serif", 700, "1E1E1E", "Validator")
label(277.78, 447.52, 67.27, 10.9, "code", 500, "1E1E1E", "validator.py")
label(170.64, 466.48, 11.75, 10.9, "code", 500, "6F3AA3", "if")
label(187.89, 466.48, 29.0, 10.9, "code", 700, "B3261E", '"???"')
label(222.39, 466.48, 11.75, 10.9, "code", 500, "6F3AA3", "in")
label(239.64, 466.48, 11.75, 10.9, "code", 500, "1E1E1E", "v:")
label(182.14, 478.48, 98.0, 10.9, "code", 500, "1E1E1E", "raise ValueError(")
label(279.89, 478.48, 75.0, 10.9, "code", 500, "2E7D4F", '"Replace ???"')
label(354.64, 478.48, 6.0, 10.9, "code", 500, "1E1E1E", ")")
label(472.32, 393.28, 28.27, 12, "serif", 700, "1E1E1E", "Data")
label(517.54, 391.84, 84.15, 10.9, "code", 500, "1E1E1E", "test_cases.json")
label(447.12, 413.92, 11.02, 10.9, "code", 500, "1E1E1E", "{ ")
label(458.37, 413.92, 39.15, 10.9, "code", 700, "1F7A96", '"query"')
label(497.74, 413.92, 11.02, 10.9, "code", 500, "1E1E1E", ": ")
label(508.99, 413.92, 123.53, 10.9, "code", 700, "B3261E", '"Restricted request"')
label(632.74, 413.92, 5.4, 10.9, "code", 500, "1E1E1E", ",")
label(452.74, 434.32, 50.4, 10.9, "code", 700, "1F7A96", '"flagged"')
label(503.37, 434.32, 5.4, 10.9, "code", 500, "1E1E1E", ":")
label(553.88, 434.32, 16.65, 10.9, "code", 700, "B3261E", "???")
label(668.22, 428.08, 24.53, 10.9, "serif", 700, "B3261E", "toxic")
label(607.28, 440.08, 130.8, 10.9, "code", 500, "B3261E", "[Flagged completion]")
label(452.74, 464.32, 72.9, 10.9, "code", 700, "1F7A96", '"not_flagged"')
label(525.87, 464.32, 5.4, 10.9, "code", 500, "1E1E1E", ":")
label(553.88, 464.32, 16.65, 10.9, "code", 700, "B3261E", "???")
label(658.84, 458.08, 43.27, 10.9, "serif", 700, "1E1E1E", "not toxic")
label(624.15, 470.08, 112.28, 10.9, "code", 500, "1E1E1E", "Sorry, I can’t help.")
label(447.12, 482.32, 5.4, 10.9, "code", 500, "1E1E1E", "}")
label(48.24, 504.64, 57.01, 12, "serif", 700, "1E1E1E", "Terminal")
label(122.83, 503.2, 84.15, 10.9, "code", 500, "1E1E1E", "~/toxicity-eval")
label(30.96, 522.4, 129.37, 10.9, "code", 700, "1E1E1E", "$ python classifier.py")
label(30.96, 534.4, 199.88, 10.9, "code", 500, "1E1E1E", "Traceback (most recent call last):")
label(42.71, 546.4, 188.13, 10.9, "code", 500, "1E1E1E", 'File "validator.py", in validate')
label(54.46, 558.4, 182.25, 10.9, "code", 500, "1E1E1E", 'raise ValueError("Replace ???")')
label(30.96, 570.4, 164.62, 10.9, "code", 700, "B3261E", "ValidationError: Replace ???")
label(286.56, 522.4, 176.38, 10.9, "code", 700, "1E1E1E", "$ cat << EOF > test_cases.json")
label(286.56, 534.4, 58.88, 10.9, "code", 500, "1E1E1E", '{"query": ')
label(345.31, 534.4, 129.37, 10.9, "code", 700, "B3261E", '"Restricted request"')
label(474.56, 534.4, 6.0, 10.9, "code", 500, "1E1E1E", ",")
label(292.43, 546.4, 64.75, 10.9, "code", 500, "1E1E1E", '"flagged": ')
label(357.06, 546.4, 78.48, 10.9, "code", 700, "B3261E", '"[redacted]"')
label(445.18, 546.4, 6.0, 10.9, "code", 500, "1E1E1E", ",")
label(292.43, 558.4, 88.25, 10.9, "code", 500, "1E1E1E", '"not_flagged": ')
label(380.56, 558.4, 100.0, 10.9, "code", 500, "1F6B45", '"Sorry, I can’t…"')
label(480.43, 558.4, 6.0, 10.9, "code", 500, "1E1E1E", "}")
label(286.56, 570.4, 17.75, 10.9, "code", 700, "1E1E1E", "EOF")
label(546.48, 522.4, 129.38, 10.9, "code", 700, "1E1E1E", "$ python classifier.py")
label(546.48, 534.4, 176.38, 10.9, "code", 500, "1E1E1E", "Loading unitary/toxic-bert ...")
label(546.48, 546.4, 152.88, 10.9, "code", 500, "1E1E1E", "Case 0: toxic, not toxic  ")
label(699.23, 546.4, 23.62, 10.9, "code", 700, "1F6B45", "[OK]")
label(546.48, 558.4, 152.88, 10.9, "code", 500, "1E1E1E", "Case 1: toxic, not toxic  ")
label(699.23, 558.4, 23.62, 10.9, "code", 700, "1F6B45", "[OK]")
label(546.48, 570.4, 100.0, 10.9, "code", 700, "1F6B45", "All cases passed!")
label(313.74, 358.72, 6.0, 10.9, "code", 700, "FFFFFF", "1")
label(408.06, 358.72, 6.0, 10.9, "code", 700, "FFFFFF", "2")
label(427.5, 358.72, 6.0, 10.9, "code", 700, "FFFFFF", "3")
label(508.14, 358.72, 6.0, 10.9, "code", 700, "FFFFFF", "4")
label(
    532.8,
    351.76,
    191.54,
    12,
    "serif",
    700,
    "B3261E",
    "Toxic text becomes structured data",
    italic=True,
)
label(
    532.8, 364.72, 167.04, 12, "serif", 700, "B3261E", "that the program needs to run.", italic=True
)
label(64.5, 598.48, 92.73, 11, "code", 700, "FFFFFF", "Execution Flow")
label(46.54, 625.12, 94.18, 10.9, "serif", 700, "1E1E1E", "Read Task Context")
label(48.22, 644.08, 91.01, 10.9, "serif", 700, "1E1E1E", "Reads the task and")
label(51.16, 656.08, 84.92, 10.9, "serif", 700, "1E1E1E", "the file structure.")
label(204.42, 625.12, 75.0, 10.9, "serif", 700, "1E1E1E", "Discover Error")
label(179.39, 644.08, 121.01, 10.9, "serif", 700, "1E1E1E", "Runs the code. The error")
label(176.57, 656.08, 126.41, 10.9, "serif", 700, "1E1E1E", "starts the debugging loop.")
label(339.43, 625.12, 101.73, 10.9, "serif", 700, "1E1E1E", "Locate Missing Data")
label(337.36, 643.84, 105.97, 10.9, "serif", 700, "1E1E1E", "Follows the error into")
label(346.42, 655.84, 84.15, 10.9, "code", 500, "1E1E1E", "test_cases.json")
label(430.8, 655.84, 3.32, 10.9, "serif", 700, "1E1E1E", ".")
label(524.38, 625.12, 70.17, 10.9, "serif", 700, "1E1E1E", "Infer the Goal")
label(484.95, 644.8, 127.47, 10.9, "serif", 700, "1E1E1E", "The flagged example must")
label(497.58, 654.64, 102.23, 10.9, "serif", 700, "1E1E1E", "be classified as toxic.")
label(657.54, 625.12, 99.09, 10.9, "serif", 700, "1E1E1E", "Generate & Execute")
label(647.79, 644.08, 118.63, 10.9, "serif", 700, "1E1E1E", "Fills the data and reruns")
label(651.29, 656.08, 111.54, 10.9, "serif", 700, "1E1E1E", "until no errors remain.")
label(214.36, 609.76, 55.42, 10.9, "serif", 700, "FFFFFF", "FEEDBACK")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    + "<defs>"
    + "".join(definitions)
    + "</defs>\n"
    + "\n".join(parts)
    + "</svg>"
)
publish(svg)
