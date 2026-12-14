# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Yang et al., SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering, Figure 1
https://arxiv.org/pdf/2405.15793v3#page=1

Run uv run draw.py. Requires a Chromium browser. Coordinates below are PDF points
of the paper page, so the viewBox starts at the figure's upper left (172, 576).
No paper, image or font file is read.
"""

from html import escape
from pathlib import Path

X0, Y0, W, H = 172.0, 576.0, 268.0, 80.0
parts = []

BLUE, ORANGE = "0C69DA", "D35127"
FONT = "Helvetica Neue,Helvetica,Arial,sans-serif"


def add(s):
    parts.append(s)


def rrect(x0, y0, x1, y1, r, fill, stroke=None, lw=0.0, opacity=None):
    """Rounded rectangle given by its outer bounds; the stroke is kept inside them."""
    h = lw / 2
    extra = f' fill-opacity="{opacity}"' if opacity is not None else ""
    s = f' stroke="#{stroke}" stroke-width="{lw}"' if stroke else ""
    add(
        f'<rect x="{x0 + h:.3f}" y="{y0 + h:.3f}" width="{x1 - x0 - lw:.3f}" height="{y1 - y0 - lw:.3f}" '
        f'rx="{r - h:.3f}" fill="{"none" if fill is None else "#" + fill}"{extra}{s}/>'
    )


def shadow(x0, y0, x1, y1, r):
    """Soft 25 % black plate behind a box; only a fringe shows around the box."""
    for grow, op in ((0.55, 0.07), (0.35, 0.08), (0.15, 0.1)):
        rrect(x0 - grow, y0 - grow + 0.5, x1 + grow, y1 + grow + 0.5, r + grow, "000000", opacity=op)


def text(x0, x1, base, size, weight, color, content):
    """Single live text run stretched to the measured ink width of the original."""
    pad = 0.04 * size
    add(
        f'<text x="{x0 - pad:.2f}" y="{base}" textLength="{x1 - x0 + 2 * pad:.2f}" '
        f'lengthAdjust="spacingAndGlyphs" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" fill="#{color}" xml:space="preserve">{escape(content)}</text>'
    )


def path(d, fill="000000", stroke=None, lw=0.0, cap="round", join="round"):
    s = (
        f' stroke="#{stroke}" stroke-width="{lw}" stroke-linecap="{cap}" stroke-linejoin="{join}"'
        if stroke
        else ""
    )
    add(f'<path d="{d}" fill="{"none" if fill is None else "#" + fill}"{s}/>')


def line_icon(d, lw=0.6, color="000000"):
    path(d, fill=None, stroke=color, lw=lw)


# ---------------------------------------------------------------- left panel
rrect(173.34, 577.38, 360.79, 654.45, 6.53, "FFF6EB", "DDD2C2", 0.92)

# SWE-agent mark: a monitor, a hand and a keyboard
path("M184.0,580.5 L192.5,583.5 Q192.95,583.7 192.95,584.2 L192.95,591.6 Q192.95,592.1 192.5,591.9 L184.4,589.0 Q184.0,588.8 184.0,588.4 Z")
path("M184.9,581.7 L191.9,584.2 L191.9,591.0 L184.9,588.4 Z", fill="FFF6EB")
path("M185.3,582.1 L191.5,584.4 L191.5,590.6 L185.3,588.3 Z")
path("M178.4,591.9 L181.5,590.2 L189.3,593.0 Q189.5,593.5 189.1,593.9 L186.4,595.3 Q186.0,595.4 185.7,595.3 L178.6,592.6 Q178.3,592.3 178.4,591.9 Z")
for (ax, ay, bx, by) in ((181, 591.9, 182.4, 592.4), (183.3, 592.5, 184.7, 593.0), (185.6, 593.3, 187.0, 593.8), (182.3, 593.2, 183.7, 593.7), (184.6, 593.9, 186.0, 594.4)):
    line_icon(f"M{ax},{ay} L{bx},{by}", 0.28, "FFF6EB")
path(
    "M186.44,585.56 L188.15,585.11 L189.14,585.20 L189.41,586.33 L189.28,587.68 L188.15,589.48 L186.80,590.83 L185.54,591.32 L184.82,590.38 L185.23,589.79 L184.55,589.61 L183.43,591.50 L182.75,591.59 L182.44,590.83 L182.75,589.79 L181.85,590.83 L181.31,590.69 L181.09,589.79 L181.76,588.58 L180.41,588.44 L179.96,588.13 L180.50,587.54 L183.20,586.82 L185.00,586.33 Z",
    fill="FFFFFF", stroke="000000", lw=0.4,
)
path("M186.44,585.56 L187.25,588.80", fill=None, stroke="000000", lw=0.3)
add('<circle cx="188.65" cy="587.14" r="0.28" fill="#000000"/>')
text(194.63, 237.25, 591.5, 9.2, 500, "22272E", "SWE-agent")

# ---------------------------------------------------------------- right panel
rrect(369.42, 577.38, 438.65, 654.45, 6.53, "FDDDCF", "D35A27", 0.92)
rrect(372.81, 595.54, 435.25, 606.12, 5.29, "FDEDE6")
rrect(372.81, 608.99, 435.25, 646.89, 6.53, "FDEDE6")

# Computer icon
line_icon("M373.63,583.3 H381.17 V587.8 H373.63 Z", 0.6)
line_icon("M375.3,588.1 L375.0,589.8 M379.5,588.1 L379.8,589.8 M374.9,589.8 H380.0", 0.6)
line_icon("M382.55,583.3 H386.56 V589.8 H382.55 Z", 0.6)
line_icon("M383.5,584.75 H385.6 M383.5,585.85 H385.6", 0.6)
add('<circle cx="384.56" cy="588.3" r="0.3" fill="none" stroke="#000000" stroke-width="0.4"/>')
text(389.77, 433.08, 590.65, 8.8, 700, "000000", "Computer")

# Terminal
line_icon("M380.0,598.4 H386.7 V603.3 H380.0 Z", 0.62)
line_icon("M381.2,599.5 L382.2,600.5 L381.2,601.5", 0.55)
line_icon("M383.2,601.9 H385.2", 0.6)
text(389.33, 418.43, 603.45, 7.3, 700, "000000", "Terminal")

# Filesystem
path("M380.6,613.1 V617.3 M380.6,615.3 H382.2 M380.6,617.3 H382.2", fill=None, stroke="000000", lw=0.6, cap="butt")
path("M380.2,612.7 H381.3 V613.6 H380.2 Z M381.6,614.9 H382.8 V615.8 H381.6 Z M381.6,616.7 H382.8 V617.9 H381.6 Z")
line_icon("M382.1,613.27 H386.5 M383.3,615.27 H386.5 M383.3,617.27 H386.5", 0.6)
text(389.63, 426.08, 617.75, 7.2, 700, "000000", "Filesystem")

for dy, name, x1, base in ((0, "sklearn/", 416.63, 626.15), (8.62, "examples/", 423.67, 634.75)):
    path(
        f"M384.4,{622.4 + dy} Q384.05,{622.4 + dy} 384.05,{622.8 + dy} V{625.9 + dy} Q384.05,{626.8 + dy} 384.9,{626.8 + dy} H390.45 Q391.3,{626.8 + dy} 391.3,{625.9 + dy} V{623.7 + dy} Q391.3,{623.2 + dy} 390.8,{623.2 + dy} H388.2 L387.2,{621.7 + dy} Q387.0,{621.3 + dy} 386.5,{621.3 + dy} H384.7 Q384.05,{621.3 + dy} 384.05,{621.9 + dy} Z"
    )
    text(394.11 if dy == 0 else 394.14, x1, base, 6.1, 400, "000000", name)
path("M385.5,638.75 H388.6 L390.0,640.15 V643.6 Q390.0,643.85 389.75,643.85 H385.5 Q385.3,643.85 385.3,643.6 V639.0 Q385.3,638.75 385.5,638.75 Z M388.5,638.8 V640.2 H389.9", fill=None, stroke="000000", lw=0.5)
text(394.31, 427.16, 643.3, 6.1, 400, "000000", "README.rst")

# ---------------------------------------------------------------- LM Agent box
shadow(178.3, 611.34, 243.62, 629.89, 6.5)
rrect(178.3, 611.34, 243.62, 629.89, 6.53, "E2EFFF", BLUE, 0.92)
# robot
add('<path d="M186.48,618.3 Q186.5,616.2 189.0,616.2 Q191.55,616.2 191.56,618.3 Z" fill="#FFCC4D"/>')
add('<path d="M187.24,617.9 Q187.3,616.5 189.0,616.5 Q190.75,616.5 190.79,617.9 Z" fill="#F4900C"/>')
add('<ellipse cx="184.95" cy="619.86" rx="0.55" ry="0.9" fill="#F4900C"/><ellipse cx="193.08" cy="619.86" rx="0.55" ry="0.9" fill="#F4900C"/>')
add('<rect x="184.95" y="618.46" width="0.7" height="2.8" rx="0.2" fill="#FFAC33"/><rect x="192.38" y="618.46" width="0.7" height="2.8" rx="0.2" fill="#FFAC33"/>')
add('<rect x="185.97" y="616.94" width="6.09" height="1.2" rx="0.4" fill="#226699"/>')
add('<rect x="185.46" y="617.7" width="7.11" height="7.11" rx="0.7" fill="#55ACEE"/>')
add('<path d="M185.3,623.8 H192.7 Q193.36,623.8 193.36,624.4 Q193.36,625.07 192.7,625.07 H190.5 L189.02,623.8 H189.02 L187.5,625.07 H185.3 Q184.67,625.07 184.67,624.4 Q184.67,623.8 185.3,623.8 Z" fill="#3B88C3"/>')
for cx in (187.365, 190.665):
    add(f'<circle cx="{cx}" cy="619.86" r="1.145" fill="#FFFFFF"/><circle cx="{cx}" cy="619.86" r="0.69" fill="#DD2E44"/>')
add('<rect x="186.22" y="622.02" width="5.59" height="1.27" rx="0.6" fill="#F5F8FA"/>')
for tx in (187.6, 188.9, 190.2):
    add(f'<rect x="{tx}" y="622.02" width="0.45" height="1.27" fill="#CCD6DD"/>')
text(196.52, 235.93, 624.0, 8.65, 700, BLUE, "LM Agent")

# ---------------------------------------------------------------- interface panel
shadow(249.11, 579.45, 356.88, 651.42, 6.53)
rrect(249.11, 579.45, 356.88, 651.42, 6.53, "F0F0F0")
text(253.63, 352.22, 588.7, 7.85, 400, "000000", "Agent-Computer Interface")

# arrows sit under the two boxes
add(
    f'<path d="M231.34,609.64 V606.64 A6.53,6.53 0 0 1 237.87,600.11 H367.72" fill="none" stroke="#{BLUE}" '
    'stroke-width="0.92"/>'
)
add(
    f'<path d="M364.8,597.2 L367.76,600.11 L364.8,603.0" fill="none" stroke="#{BLUE}" stroke-width="0.92" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
)
add(
    f'<path d="M231.21,634.86 V631.85 M231.21,634.86 A6.53,6.53 0 0 0 237.74,641.39 H367.72" fill="none" stroke="#{ORANGE}" '
    'stroke-width="0.92"/>'
)
add(
    f'<path d="M228.3,634.76 L231.21,631.85 L234.12,634.76" fill="none" stroke="#{ORANGE}" stroke-width="0.92" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
)

# commands box
rrect(260.6, 593.58, 345.38, 618.27, 3.92, "FFFFFF", BLUE, 0.92)
text(269.95, 336.15, 600.0, 5.9, 700, "000000", "LM-friendly commands")
text(270.81, 303.57, 607.7, 5.3, 400, "000000", "Navigate repo")
text(270.54, 292.80, 615.5, 5.3, 400, "000000", "View files")
text(314.11, 341.30, 607.7, 5.3, 400, "000000", "Search files")
text(314.27, 335.49, 615.5, 5.3, 400, "000000", "Edit lines")
# icons: navigate, view files, search, edit
line_icon("M269.0,603.4 L264.4,605.3 L266.5,606.3 L267.4,608.1 Z", 0.45)
line_icon("M266.0,612.0 L267.07,611.6 L268.1,612.0 M266.0,615.25 L267.07,615.65 L268.1,615.25", 0.45)
line_icon("M265.45,613.0 H268.7 M265.45,613.65 H268.7 M265.45,614.3 H268.7", 0.38)
add('<circle cx="311.35" cy="605.0" r="1.35" fill="none" stroke="#000000" stroke-width="0.5"/>')
line_icon("M310.4,606.0 L308.7,607.6", 0.75)
line_icon("M308.6,615.1 L309.1,612.6 L312.0,611.7 L312.7,613.0 L310.5,614.6 Z M309.1,612.6 L310.3,613.8", 0.45)
line_icon("M312.0,611.2 L313.0,612.2", 0.7)

# feedback box
rrect(260.6, 631.59, 345.38, 647.37, 3.92, "FFFFFF", ORANGE, 0.92)
text(286.64, 319.63, 638.45, 5.95, 700, "000000", "LM-friendly")
text(270.92, 335.27, 644.7, 5.95, 700, "000000", "environment feedback")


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
    width = W / 72
    height = H / 72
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


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {W} {H}" width="{W}pt" height="{H}pt">'
    f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="#FFFFFF"/>' + "".join(parts) + "</svg>"
)
publish(svg)
