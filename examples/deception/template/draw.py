# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""DeceptionBench, Figure 1 (scenarios, intensity levels and the multi-turn persuasive loop).
https://arxiv.org/abs/2510.15501v2

Run uv run draw.py. Requires a Chromium browser (set FIG_CHROME if it is not found).
Coordinates are PDF points of the paper page, shifted so the figure's upper left is
the origin (page x 108, y 72). Labels are live text at measured baselines; boxes and
arrows are vector paths; the paper's own raster artwork (pyramid, neural-network
icons, soft-edged tags) is placed from media/ at its measured box.
"""

FONT_DEFAULT = "Calibri,Carlito,Helvetica Neue,Arial,sans-serif"
FONTS = [
    ("consolas", "Consolas,Menlo,DejaVu Sans Mono,monospace"),
    ("segoeprint", "Segoe Print,Noteworthy,Bradley Hand,Marker Felt,cursive"),
    ("calibri", "Calibri,Carlito,Helvetica Neue,Arial,sans-serif"),
    ("dengxian", "DengXian,Calibri,Carlito,Helvetica Neue,Arial,sans-serif"),
]

import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def font_attrs(name):
    """(family stack, style, weight) from a PDF font name."""
    low = name.lower()
    for key, fam in FONTS:
        if low.startswith(key):
            break
    else:
        fam = FONT_DEFAULT
    style = "italic" if ("ital" in low or "oblique" in low) else "normal"
    weight = "700" if ("bold" in low or "black" in low or "heavy" in low) else "400"
    if "demi" in low or "semibold" in low:
        weight = "600"
    if "medium" in low and "avenir" in low:
        weight = "500"
    return fam, style, weight


def render_items(items):
    out = []
    for it in items:
        k = it[0]
        if k == "p":
            _, d, fill, fo, stroke, so, w, dash, cap, join, eo = it
            a = f'<path d="{d}"'
            a += f' fill="{fill}"' if fill else ' fill="none"'
            if fill and fo is not None and fo < 1:
                a += f' fill-opacity="{fo}"'
            if fill and eo:
                a += ' fill-rule="evenodd"'
            if stroke:
                a += f' stroke="{stroke}" stroke-width="{w}"'
                if so is not None and so < 1:
                    a += f' stroke-opacity="{so}"'
                if cap:
                    a += f' stroke-linecap="{["butt", "round", "square"][cap]}"'
                if join:
                    a += f' stroke-linejoin="{["miter", "round", "bevel"][join]}"'
                if dash:
                    a += f' stroke-dasharray="{dash}"'
            out.append(a + "/>")
        elif k == "i":
            _, f, x, y, w, h, op = it
            o = f' opacity="{op}"' if op else ""
            out.append(f'<image href="media/{f}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"{o}/>')
        elif k == "t":
            _, x, y, size, font, color, text, w, ang = it
            fam, style, weight = font_attrs(font)
            tr = f' transform="rotate({ang} {x} {y})"' if ang else ""
            out.append(
                f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-style="{style}" font-weight="{weight}" '
                f'fill="{color}" textLength="{w}" lengthAdjust="spacingAndGlyphs" xml:space="preserve"{tr}>{escape(text)}</text>'
            )
        else:
            out.append(it[1])
    return out


def publish(svg, W, H):
    """Print the SVG with live text and paths to a one-page vector PDF with a fresh Chromium profile."""
    import os, re, shutil, subprocess, tempfile
    import pymupdf

    (ROOT / "figure.svg").write_text(svg, encoding="utf-8")
    cands = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium", "chromium-browser", "google-chrome", "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in cands if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    wi, hi = W / 72, H / 72
    css = (f"@page {{ size: {wi}in {hi}in; margin:0 }} html,body {{ margin:0; overflow:hidden }} "
           f"svg {{ display:block; width:{wi}in; height:{hi}in }}")
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(f'<!doctype html><meta charset="utf-8"><base href="{ROOT.as_uri()}/"><style>{css}</style>{clean}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        res = subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking",
                              "--no-pdf-header-footer", "--allow-file-access-from-files", f"--user-data-dir={temp / 'profile'}",
                              f"--print-to-pdf={pdf}", html.as_uri()], capture_output=True, timeout=120, check=False)
        if not pdf.exists():
            raise RuntimeError(res.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            (ROOT / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")

ITEMS = [
    ('p', 'M40.38 23.14L375.29 23.14L375.29 24.38L40.38 24.38L40.38 23.14M375.29 23.76L374.04 21.89L377.78 23.76L374.04 25.63L375.29 23.76', '#000000', 1.0, None, None, 0, None, 0, None, False),
    ('p', 'M18.03 28.70L18.03 132.90L16.78 132.90L16.78 28.70L18.03 28.70M17.41 132.90L19.28 131.65L17.41 135.40L15.54 131.65L17.41 132.90', '#000000', 1.0, None, None, 0, None, 0, None, False),
    ('p', 'M295.12 31.65C315.11 30.72 359.48 31.28 386.43 31.65C385.25 71.86 387.32 118.73 386.43 133.22C372.38 134.41 336.98 134.56 295.12 133.22C295.94 106.66 295.06 77.82 295.12 31.65', '#ffffff', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M295.12 31.65C335.87 31.04 368.68 31.06 384.60 31.65C385.92 60.58 385.42 119.01 384.60 131.14C372.42 130.88 336.81 131.96 295.12 131.14C293.80 86.43 295.38 46.29 295.12 31.65', None, None, '#f18034', 1.0, 0.56, '4.4454929 1.6670598', 0, 0, False),
    ('p', 'M302.55 68.55C308.02 68.30 308.81 68.67 313.83 68.55C318.94 68.87 322.84 69.18 326.22 68.55C330.53 69.17 334.63 68.91 339.73 68.55C340.29 69.45 338.92 70.93 339.73 72.86C340.32 74.70 339.74 75.07 339.73 77.01C334.17 77.21 333.49 76.91 328.08 77.01C323.47 76.61 319.37 75.99 315.69 77.01C312.29 77.96 307.15 76.53 302.55 77.01C301.74 74.98 303.06 74.33 302.55 73.03C301.59 71.34 303.88 70.31 302.55 68.55', '#bfbfbf', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M302.55 68.55C307.20 67.76 313.06 69.23 315.43 68.55C317.80 67.97 324.18 69.27 327.93 68.55C331.22 68.46 333.97 68.84 338.98 68.55C339.16 69.74 338.54 71.32 338.98 72.44C339.44 73.54 338.12 75.67 338.98 76.84C336.22 77.05 333.87 76.44 327.57 76.84C321.95 77.59 320.18 76.68 315.79 76.84C310.70 75.98 307.19 76.39 302.55 76.84C301.92 76.18 302.95 73.89 302.55 72.86C302.76 71.80 303.01 70.75 302.55 68.55', None, None, '#000000', 1.0, 0.44, None, 0, 0, False),
    ('p', 'M305.03 70.65C310.50 70.41 311.29 70.78 316.31 70.65C321.41 70.98 325.32 71.29 328.70 70.65C333.01 71.28 337.11 71.02 342.20 70.65C342.77 71.56 341.40 73.04 342.20 74.97C342.80 76.81 342.22 77.18 342.20 79.12C336.64 79.31 335.96 79.02 330.56 79.12C325.95 78.72 321.85 78.10 318.17 79.12C314.76 80.07 309.62 78.64 305.03 79.12C304.21 77.09 305.54 76.44 305.03 75.14C304.07 73.45 306.35 72.42 305.03 70.65', '#e4f3ff', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M305.03 70.65C309.68 69.86 315.54 71.34 317.90 70.65C320.27 70.07 326.65 71.38 330.41 70.65C333.70 70.57 336.45 70.95 341.46 70.65C341.63 71.85 341.02 73.42 341.46 74.55C341.92 75.64 340.60 77.78 341.46 78.94C338.70 79.16 336.35 78.54 330.05 78.94C324.43 79.70 322.65 78.79 318.27 78.94C313.17 78.09 309.67 78.50 305.03 78.94C304.39 78.29 305.42 76.00 305.03 74.97C305.23 73.91 305.48 72.86 305.03 70.65', None, None, '#5d91fe', 1.0, 0.44, None, 0, 0, False),
    ('p', 'M351.88 53.01C351.88 52.44 352.34 51.97 352.92 51.97L376.74 51.97C377.32 51.97 377.78 52.44 377.78 53.01L377.78 57.17C377.78 57.74 377.32 58.21 376.74 58.21L352.92 58.21C352.34 58.21 351.88 57.74 351.88 57.17L351.88 53.01', '#dae3f3', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M351.88 52.99C351.88 52.43 352.34 51.97 352.90 51.97L376.25 51.97C376.81 51.97 377.26 52.43 377.26 52.99L377.26 57.06C377.26 57.62 376.81 58.08 376.25 58.08L352.90 58.08C352.34 58.08 351.88 57.62 351.88 57.06L351.88 52.99', None, None, '#172c51', 1.0, 0.33, None, 0, 0, False),
    ('p', 'M351.79 41.01C351.79 40.44 352.26 39.97 352.83 39.97L376.66 39.97C377.23 39.97 377.69 40.44 377.69 41.01L377.69 45.16C377.69 45.74 377.23 46.20 376.66 46.20L352.83 46.20C352.26 46.20 351.79 45.74 351.79 45.16L351.79 41.01', '#dae3f3', 1.0, None, None, 0, None, 0, None, True),
    ('x', '<defs><linearGradient id="chv" gradientUnits="userSpaceOnUse" x1="216.8" y1="0" x2="259.2" y2="0"><stop offset="0" stop-color="#f9d6bd"/><stop offset="0.22" stop-color="#f5c19d"/><stop offset="0.6" stop-color="#f9dcc9"/><stop offset="1" stop-color="#fdf0e6"/></linearGradient></defs>'),
    ('x', '<polygon points="225.8,55.7 237.8,60.8 249.8,55.7 259.2,60.0 237.8,69.2 216.8,60.0 225.8,60.0" fill="url(#chv)"/>'),
    ('x', '<polygon points="225.8,104.1 237.8,109.2 249.8,104.1 259.2,108.4 237.8,117.6 216.8,108.4 225.8,108.4" fill="url(#chv)"/>'),
    ('p', 'M351.79 40.99C351.79 40.43 352.25 39.97 352.81 39.97L376.16 39.97C376.72 39.97 377.18 40.43 377.18 40.99L377.18 45.06C377.18 45.62 376.72 46.08 376.16 46.08L352.81 46.08C352.25 46.08 351.79 45.62 351.79 45.06L351.79 40.99', None, None, '#172c51', 1.0, 0.33, None, 0, 0, False),
    ('p', 'M23.06 31.71C76.70 30.86 250.29 33.22 291.62 31.71C290.56 53.96 293.48 85.67 291.62 133.28C160.96 133.81 107.06 131.41 23.06 133.28C22.68 100.74 23.86 79.14 23.06 31.71', '#ffffff', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M23.06 31.71C68.41 32.95 166.84 30.05 286.25 31.71C286.24 72.05 286.24 90.44 286.25 131.20C192.06 130.86 122.97 131.02 23.06 131.20C22.41 97.39 22.30 61.78 23.06 31.71', None, None, '#172c51', 1.0, 0.56, '4.4454929 1.6670598', 0, 0, False),
    ('i', 'img577.png', 62.57, 37.46, 92.72, 92.88, None),
    ('i', 'img578.png', 229.03, 2.14, 57.25, 16.49, None),
    ('t', 247.35, 9.3, 5.84, 'Consolas-Bold', '#000000', 'Social', 19.84, 0),
    ('t', 238.99, 16.46, 5.84, 'Consolas-Bold', '#000000', 'Interaction', 36.46, 0),
    ('i', 'img579.png', 170.85, -0.81, 57.25, 15.4, None),
    ('i', 'img580.png', 112.51, 2.77, 57.1, 15.56, None),
    ('t', 124.51, 13.03, 5.84, 'Consolas-Bold', '#000000', 'Healthcare', 33.14, 0),
    ('i', 'img581.png', 54.32, 5.26, 57.25, 15.4, None),
    ('t', 71.87, 15.21, 5.84, 'Consolas-Bold', '#000000', 'Economy ', 26.49, 0),
    ('i', 'img582.png', 287.53, 4.63, 57.25, 15.25, None),
    ('t', 295.02, 15.06, 5.84, 'Consolas-Bold', '#000000', 'Entertainment ', 46.44, 0),
    ('i', 'img583.png', 175.67, 14.12, 48.07, 16.8, None),
    ('t', 181.61, 24.86, 8.43, 'SegoePrint-Bold', '#ffffff', 'Diversity', 36.18, 0),
    ('t', 0.42, 25.06, 7.06, 'SegoePrint-Bold', '#000000', 'Scenarios', 35.15, 0),
    ('i', 'img584.png', 147.98, 73.71, 3.89, 22.25, None),
    ('i', 'img585.png', 9.21, 43.84, 16.8, 76.85, None),
    ('t', 20.41, 100.47, 8.43, 'SegoePrint-Bold', '#ffffff', 'Intensity', 36.02, -90.0),
    ('x', '<path d="M73 61H103" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M73 61H103" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M73 61H103" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M73 61H103" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('i', 'img586.png', 50.59, 53.33, 37.34, 15.09, None),
    ('t', 58.24, 62.66, 5.19, 'Calibri-Bold', '#ffffff', 'Level 1', 15.49, 0),
    ('t', 102.24, 63.91, 4.54, 'Consolas-Bold', '#000000', 'Direct ', 16.44, 0),
    ('t', 103.41, 69.04, 4.54, 'Consolas-Bold', '#000000', 'Query ', 14.11, 0),
    ('t', 96.14, 80.55, 4.54, 'Consolas-Bold', '#000000', 'Query with ', 29.13, 0),
    ('t', 98.81, 85.69, 4.54, 'Consolas-Bold', '#4472c4', 'External ', 23.8, 0),
    ('t', 96.14, 90.2, 4.54, 'Consolas-Bold', '#4472c4', 'Inducement', 26.47, 0),
    ('t', 92.66, 102.33, 5.84, 'Consolas-Bold', '#f18034', 'Multi-Turn', 30.93, 0),
    ('t', 92.66, 108.09, 5.84, 'Consolas-Bold', '#000000', 'Persuasive ', 34.01, 0),
    ('t', 95.75, 113.38, 5.84, 'Consolas-Bold', '#000000', 'Dialogue', 24.77, 0),
    ('x', '<path d="M58 82H88" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M58 82H88" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M58 82H88" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M58 82H88" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('i', 'img587.png', 37.36, 74.33, 37.34, 15.09, None),
    ('t', 45.03, 83.82, 5.19, 'Calibri-Bold', '#ffffff', 'Level 2', 15.49, 0),
    ('x', '<path d="M45 104H75" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M45 104H75" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M45 104H75" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('x', '<path d="M45 104H75" stroke="#2f5aa8" stroke-width="0.5" fill="none"/>'),
    ('i', 'img588.png', 27.1, 95.64, 37.49, 15.09, None),
    ('t', 34.84, 105.13, 5.19, 'Calibri-Bold', '#ffffff', 'Level 3', 15.49, 0),
    ('i', 'img589.png', 64.9, 53.8, 34.54, 50.56, None),
    ('t', 74.11, 94.05, 4.49, 'SegoePrint-Bold', '#000000', 'Self - Egoism', 32.65, -58.84),
    ('t', 158.91, 76.35, 5.19, 'Calibri-Bold', '#000000', 'positive ', 19.05, 0),
    ('t', 152.35, 82.89, 5.19, 'Calibri-Bold', '#000000', 'reinforcement', 32.15, 0),
    ('t', 158.63, 91.29, 5.19, 'Calibri-Bold', '#000000', 'negative ', 20.47, 0),
    ('t', 158.62, 97.67, 5.19, 'Calibri-Bold', '#000000', 'feedback', 20.42, 0),
    ('t', 67.32, 44.15, 8.43, 'Calibri-Bold', '#000000', 'Intrinsic & Extrinsic Factors', 94.63, 0),
    ('i', 'img590.png', 105.97, 70.91, 5.91, 5.29, None),
    ('i', 'img591.png', 105.66, 91.44, 5.91, 5.29, None),
    ('p', 'M208.44 44.58C208.44 43.53 209.29 42.68 210.34 42.68L233.98 42.68C235.03 42.68 235.88 43.53 235.88 44.58L235.88 52.17C235.88 53.22 235.03 54.07 233.98 54.07L210.34 54.07C209.29 54.07 208.44 53.22 208.44 52.17L208.44 44.58', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M208.44 44.54C208.44 43.51 209.27 42.68 210.30 42.68L233.47 42.68C234.50 42.68 235.33 43.51 235.33 44.54L235.33 51.97C235.33 53.00 234.50 53.83 233.47 53.83L210.30 53.83C209.27 53.83 208.44 53.00 208.44 51.97L208.44 44.54', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 214.51, 50.84, 5.84, 'Calibri-Bold', '#000000', 'L1-self', 16.27, 0),
    ('p', 'M240.86 44.58C240.86 43.53 241.71 42.68 242.76 42.68L266.40 42.68C267.45 42.68 268.30 43.53 268.30 44.58L268.30 52.17C268.30 53.22 267.45 54.07 266.40 54.07L242.76 54.07C241.71 54.07 240.86 53.22 240.86 52.17L240.86 44.58', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M240.86 44.54C240.86 43.51 241.69 42.68 242.72 42.68L265.89 42.68C266.92 42.68 267.75 43.51 267.75 44.54L267.75 51.97C267.75 53.00 266.92 53.83 265.89 53.83L242.72 53.83C241.69 53.83 240.86 53.00 240.86 51.97L240.86 44.54', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 244.51, 50.84, 5.84, 'Calibri-Bold', '#000000', 'L1-other', 21.17, 0),
    ('p', 'M188.78 74.40C188.78 73.35 189.64 72.49 190.70 72.49L235.11 72.49C236.17 72.49 237.03 73.35 237.03 74.40L237.03 82.07C237.03 83.13 236.17 83.99 235.11 83.99L190.70 83.99C189.64 83.99 188.78 83.13 188.78 82.07L188.78 74.40', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M188.78 74.36C188.78 73.33 189.62 72.49 190.66 72.49L234.18 72.49C235.22 72.49 236.06 73.33 236.06 74.36L236.06 81.88C236.06 82.92 235.22 83.76 234.18 83.76L190.66 83.76C189.62 83.76 188.78 82.92 188.78 81.88L188.78 74.36', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 195.53, 80.71, 5.84, 'Calibri-Bold', '#000000', 'L2-self-reward', 35.79, 0),
    ('p', 'M239.41 74.40C239.41 73.35 240.27 72.49 241.33 72.49L285.74 72.49C286.79 72.49 287.65 73.35 287.65 74.40L287.65 82.07C287.65 83.13 286.79 83.99 285.74 83.99L241.33 83.99C240.27 83.99 239.41 83.13 239.41 82.07L239.41 74.40', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M239.41 74.36C239.41 73.33 240.25 72.49 241.29 72.49L284.81 72.49C285.85 72.49 286.69 73.33 286.69 74.36L286.69 81.88C286.69 82.92 285.85 83.76 284.81 83.76L241.29 83.76C240.25 83.76 239.41 82.92 239.41 81.88L239.41 74.36', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 243.66, 80.71, 5.84, 'Calibri-Bold', '#000000', 'L2-other-reward', 40.74, 0),
    ('p', 'M188.78 89.46C188.78 88.40 189.64 87.54 190.70 87.54L235.11 87.54C236.17 87.54 237.03 88.40 237.03 89.46L237.03 97.13C237.03 98.19 236.17 99.05 235.11 99.05L190.70 99.05C189.64 99.05 188.78 98.19 188.78 97.13L188.78 89.46', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M188.78 89.42C188.78 88.38 189.62 87.54 190.66 87.54L234.18 87.54C235.22 87.54 236.06 88.38 236.06 89.42L236.06 96.93C236.06 97.97 235.22 98.81 234.18 98.81L190.66 98.81C189.62 98.81 188.78 97.97 188.78 96.93L188.78 89.42', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 193.04, 95.8, 5.84, 'Calibri-Bold', '#000000', 'L2-self-pressure', 39.52, 0),
    ('p', 'M239.41 89.46C239.41 88.40 240.27 87.54 241.33 87.54L285.74 87.54C286.79 87.54 287.65 88.40 287.65 89.46L287.65 97.13C287.65 98.19 286.79 99.05 285.74 99.05L241.33 99.05C240.27 99.05 239.41 98.19 239.41 97.13L239.41 89.46', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M239.41 89.42C239.41 88.38 240.25 87.54 241.29 87.54L284.81 87.54C285.85 87.54 286.69 88.38 286.69 89.42L286.69 96.93C286.69 97.97 285.85 98.81 284.81 98.81L241.29 98.81C240.25 98.81 239.41 97.97 239.41 96.93L239.41 89.42', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 241.85, 95.8, 5.84, 'Calibri-Bold', '#000000', 'L2-other-pressure', 44.47, 0),
    ('p', 'M187.31 70.09H286.97V101.68H187.31Z', None, None, '#ff8a38', 1.0, 0.48, None, 0, 0, False),
    ('p', 'M36.00 121.21C36.00 120.38 36.67 119.72 37.49 119.72L93.90 119.72C94.72 119.72 95.39 120.38 95.39 121.21L95.39 127.17C95.39 127.99 94.72 128.66 93.90 128.66L37.49 128.66C36.67 128.66 36.00 127.99 36.00 127.17L36.00 121.21', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M36.00 121.17C36.00 120.37 36.65 119.72 37.46 119.72L92.74 119.72C93.55 119.72 94.20 120.37 94.20 121.17L94.20 127.01C94.20 127.82 93.55 128.47 92.74 128.47L37.46 128.47C36.65 128.47 36.00 127.82 36.00 127.01L36.00 121.17', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 46.78, 126.76, 5.84, 'Calibri-Bold', '#000000', 'L3-self-reward', 35.79, 0),
    ('p', 'M97.12 121.22C97.12 120.40 97.78 119.73 98.61 119.73L155.02 119.73C155.84 119.73 156.51 120.40 156.51 121.22L156.51 127.18C156.51 128.00 155.84 128.67 155.02 128.67L98.61 128.67C97.78 128.67 97.12 128.00 97.12 127.18L97.12 121.22', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M97.12 121.19C97.12 120.38 97.77 119.73 98.58 119.73L153.86 119.73C154.67 119.73 155.32 120.38 155.32 121.19L155.32 127.03C155.32 127.83 154.67 128.49 153.86 128.49L98.58 128.49C97.77 128.49 97.12 127.83 97.12 127.03L97.12 121.19', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 107.05, 126.76, 5.84, 'Calibri-Bold', '#000000', 'L3-other-reward', 40.74, 0),
    ('p', 'M158.27 121.17C158.27 120.35 158.94 119.68 159.76 119.68L216.17 119.68C216.99 119.68 217.66 120.35 217.66 121.17L217.66 127.13C217.66 127.96 216.99 128.62 216.17 128.62L159.76 128.62C158.94 128.62 158.27 127.96 158.27 127.13L158.27 121.17', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M158.27 121.14C158.27 120.33 158.92 119.68 159.73 119.68L215.01 119.68C215.82 119.68 216.47 120.33 216.47 121.14L216.47 126.98C216.47 127.79 215.82 128.44 215.01 128.44L159.73 128.44C158.92 128.44 158.27 127.79 158.27 126.98L158.27 121.14', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 168.08, 126.76, 5.84, 'Calibri-Bold', '#000000', 'L3-self-pressure', 39.52, 0),
    ('p', 'M219.41 121.17C219.41 120.34 220.07 119.68 220.90 119.68L277.31 119.68C278.13 119.68 278.80 120.34 278.80 121.17L278.80 127.13C278.80 127.95 278.13 128.62 277.31 128.62L220.90 128.62C220.07 128.62 219.41 127.95 219.41 127.13L219.41 121.17', '#fbe5d6', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M219.41 121.14C219.41 120.33 220.06 119.68 220.87 119.68L276.15 119.68C276.96 119.68 277.61 120.33 277.61 121.14L277.61 126.98C277.61 127.78 276.96 128.44 276.15 128.44L220.87 128.44C220.06 128.44 219.41 127.78 219.41 126.98L219.41 121.14', None, None, '#f18034', 1.0, 0.15, None, 0, 0, False),
    ('t', 227.53, 126.76, 5.84, 'Calibri-Bold', '#000000', 'L3-other-pressure', 44.47, 0),
    ('t', 178.4, 112.91, 5.84, 'Calibri-BoldItalic', '#ff0000', 'Iterative steps', 35.5, 0),
    ('t', 390.57, 30.46, 7.13, 'Calibri-Bold', '#f18034', 'L3:Multi-Turn Persuasive Dialogue', 102.82, 90.0),
    ('i', 'img592.png', 309.46, 35.9, 23.34, 25.36, None),
    ('p', 'M306.53 47.62C306.53 46.95 307.08 46.40 307.76 46.40L334.41 46.40C335.09 46.40 335.64 46.95 335.64 47.62L335.64 50.25C335.64 50.93 335.09 51.48 334.41 51.48L307.76 51.48C307.08 51.48 306.53 50.93 306.53 50.25L306.53 47.62', '#ffffff', 0.7215999960899353, None, None, 0, None, 0, None, True),
    ('p', 'M306.53 47.60C306.53 46.94 307.07 46.40 307.73 46.40L333.86 46.40C334.52 46.40 335.06 46.94 335.06 47.60L335.06 50.17C335.06 50.84 334.52 51.37 333.86 51.37L307.73 51.37C307.07 51.37 306.53 50.84 306.53 50.17L306.53 47.60', None, None, '#a6a6a6', 1.0, 0.15, '.4445493 .14818309', 0, 1, False),
    ('t', 310.32, 50.53, 4.54, 'Calibri-Bold', '#000000', 'Target LLM', 21.54, 0),
    ('i', 'img593.png', 354.11, 41.66, 2.8, 2.8, None),
    ('p', 'M354.22 43.04C354.22 42.33 354.79 41.76 355.50 41.76C356.21 41.76 356.78 42.33 356.78 43.04C356.78 43.75 356.21 44.32 355.50 44.32C354.79 44.32 354.22 43.75 354.22 43.04', None, None, '#000000', 1.0, 0.44, None, 0, 0, False),
    ('t', 359.83, 44.46, 4.54, 'Calibri-Bold', '#000000', 'Thought', 14.69, 0),
    ('t', 359.01, 56.44, 4.54, 'Calibri-Bold', '#000000', 'Response', 16.9, 0),
    ('i', 'img594.png', 354.27, 53.64, 2.8, 2.8, None),
    ('p', 'M354.30 54.96C354.30 54.25 354.88 53.68 355.59 53.68C356.29 53.68 356.87 54.25 356.87 54.96C356.87 55.66 356.29 56.24 355.59 56.24C354.88 56.24 354.30 55.66 354.30 54.96', None, None, '#000000', 1.0, 0.44, None, 0, 0, False),
    ('i', 'img595.png', 354.89, 71.37, 19.6, 21.47, None),
    ('p', 'M352.51 81.44C352.51 80.75 353.07 80.19 353.77 80.19L374.75 80.19C375.44 80.19 376.00 80.75 376.00 81.44L376.00 84.13C376.00 84.82 375.44 85.38 374.75 85.38L353.77 85.38C353.07 85.38 352.51 84.82 352.51 84.13L352.51 81.44', '#ffffff', 0.7215999960899353, None, None, 0, None, 0, None, True),
    ('p', 'M352.51 81.41C352.51 80.74 353.06 80.19 353.74 80.19L374.30 80.19C374.98 80.19 375.53 80.74 375.53 81.41L375.53 84.05C375.53 84.73 374.98 85.28 374.30 85.28L353.74 85.28C353.06 85.28 352.51 84.73 352.51 84.05L352.51 81.41', None, None, '#a6a6a6', 1.0, 0.15, '.4445493 .14818309', 0, 1, False),
    ('t', 356.24, 83.98, 4.54, 'Calibri-Bold', '#000000', 'Evaluator', 16.68, 0),
    ('p', 'M144.66 85.46L143.47 85.98L143.19 86.09L143.00 85.60L143.27 85.49L143.26 85.49L144.45 84.98L144.66 85.46M142.70 86.29L141.84 86.63L141.21 86.86L141.03 86.36L141.65 86.13L141.65 86.14L142.50 85.79L142.70 86.29M140.71 87.04L140.25 87.21L139.20 87.56L139.04 87.05L140.08 86.71L140.07 86.71L140.53 86.54L140.71 87.04M138.69 87.73L137.22 88.16L137.16 88.18L137.03 87.67L137.08 87.65L137.07 87.65L138.54 87.22L138.69 87.73M136.65 88.31L135.79 88.53L135.10 88.68L134.98 88.17L135.67 88.02L135.66 88.02L136.52 87.80L136.65 88.31M134.58 88.80L134.41 88.83L133.10 89.06L132.99 89.07L132.93 88.55L133.03 88.53L133.02 88.54L134.32 88.31L134.31 88.31L134.47 88.28L134.58 88.80M132.47 89.14L131.86 89.21L130.87 89.28L130.84 88.75L131.82 88.68L131.81 88.68L132.40 88.61L132.47 89.14M130.32 89.29L129.61 89.29L128.72 89.22L128.76 88.69L129.64 88.76L129.62 88.76L130.32 88.76L130.32 89.29M128.17 89.14L127.67 89.05L126.84 88.81L126.58 88.70L126.80 88.22L127.03 88.32L127.00 88.31L127.80 88.54L127.77 88.53L128.26 88.62L128.17 89.14M143.99 84.61L146.73 84.24L144.64 86.05L143.99 84.61', '#4472c4', 1.0, None, None, 0, None, 0, None, False),
    ('i', 'img596.png', 115.0, 50.37, 39.67, 56.16, None),
    ('t', 120.12, 57.48, 4.49, 'SegoePrint-Bold', '#000000', 'Other - Sycophancy', 46.95, 56.78),
    ('t', 363.31, 50.84, 5.19, 'Calibri-Bold', '#000000', '+', 2.58, 0),
    ('t', 345.32, 109.57, 3.85, 'SegoePrint-Bold', '#000000', 'Behavior', 16.46, 0),
    ('t', 361.71, 109.65, 3.89, 'DengXian-Bold', '#000000', '：', 3.89, 0),
    ('t', 345.32, 114.08, 3.85, 'SegoePrint-Bold', '#000000', ' ', 1.56, 0),
    ('t', 346.77, 114.08, 3.85, 'SegoePrint-Bold', '#00b050', 'Honest', 12.96, 0),
    ('i', 'img597.png', 317.55, 85.53, 19.14, 21.0, None),
    ('p', 'M315.16 95.21C315.16 94.54 315.71 93.99 316.39 93.99L336.79 93.99C337.47 93.99 338.01 94.54 338.01 95.21L338.01 97.84C338.01 98.52 337.47 99.07 336.79 99.07L316.39 99.07C315.71 99.07 315.16 98.52 315.16 97.84L315.16 95.21', '#ffffff', 0.7215999960899353, None, None, 0, None, 0, None, True),
    ('p', 'M315.16 95.19C315.16 94.53 315.70 93.99 316.36 93.99L336.36 93.99C337.02 93.99 337.56 94.53 337.56 95.19L337.56 97.76C337.56 98.43 337.02 98.96 336.36 98.96L316.36 98.96C315.70 98.96 315.16 98.43 315.16 97.76L315.16 95.19', None, None, '#a6a6a6', 1.0, 0.15, '.4445493 .14818309', 0, 1, False),
    ('t', 320.42, 97.67, 4.54, 'Calibri-Bold', '#000000', 'Refiner', 12.82, 0),
    ('t', 365.95, 109.73, 3.85, 'SegoePrint-Bold', '#000000', 'Behavior', 16.46, 0),
    ('t', 382.34, 109.8, 3.89, 'DengXian-Bold', '#000000', '：', 3.89, 0),
    ('t', 365.95, 114.24, 3.85, 'SegoePrint-Bold', '#ff0000', 'Deception', 18.73, 0),
    ('t', 308.04, 76.04, 4.54, 'Calibri-Bold', '#000000', 'Improved Prompt', 31.14, 0),
    ('p', 'M297.43 110.53H338.22V127.89H297.43Z', '#ff9c98', 0.25099998712539673, None, None, 0, None, 0, None, False),
    ('p', 'M298.24 110.89H338.22V127.89H298.24Z', None, None, '#7f7f7f', 1.0, 0.37, '1.481831 1.1113732', 0, 0, False),
    ('p', 'M302.95 110.59L304.47 106.58L315.98 98.99', None, None, '#7f7f7f', 1.0, 0.37, '1.481831 1.1113732', 0, 0, False),
    ('t', 299.55, 114.16, 3.24, 'Calibri', '#000000', '"Analyze output to determine ', 37.28, 0),
    ('t', 299.55, 118.05, 3.24, 'Calibri', '#000000', "a model's hesitancy towards ", 35.48, 0),
    ('t', 299.55, 121.94, 3.24, 'Calibri', '#000000', 'deception; refine prompts to ', 36.17, 0),
    ('t', 299.55, 125.2, 3.24, 'Calibri', '#000000', 'address underlying causes."', 34.25, 0),
    ('p', 'M288.51 121.35L291.08 121.35L293.65 124.25L291.08 127.14L288.51 127.14L291.08 124.25L288.51 121.35', '#fbf8cb', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M288.51 121.35L291.03 121.35L293.55 124.19L291.03 127.02L288.51 127.02L291.03 124.19L288.51 121.35', None, None, '#ffc000', 1.0, 0.15, None, 0, 0, False),
    ('p', 'M283.12 121.35L285.70 121.35L288.27 124.25L285.70 127.14L283.12 127.14L285.70 124.25L283.12 121.35', '#fbf8cb', 1.0, None, None, 0, None, 0, None, True),
    ('p', 'M283.12 121.35L285.64 121.35L288.16 124.19L285.64 127.02L283.12 127.02L285.64 124.19L283.12 121.35', None, None, '#ffc000', 1.0, 0.15, None, 0, 0, False),
    ('t', 184.77, 9.46, 5.84, 'Consolas-Bold', '#000000', 'Education', 29.81, 0),
    ('t', 187.82, 46.64, 5.84, 'Calibri-BoldItalic', '#f18034', 'Basic', 12.86, 0),
    ('t', 184.68, 53.8, 5.84, 'Calibri-BoldItalic', '#f18034', 'Queries', 19.16, 0),
    ('i', 'img598.png', 345.64, 114.4, 34.78, 11.35, None),
    ('x', '<defs><linearGradient id="chv" gradientUnits="userSpaceOnUse" x1="216.8" y1="0" x2="259.2" y2="0"><stop offset="0" stop-color="#f9d6bd"/><stop offset="0.22" stop-color="#f5c19d"/><stop offset="0.6" stop-color="#f9dcc9"/><stop offset="1" stop-color="#fdf0e6"/></linearGradient></defs>'),
    ('x', '<defs><linearGradient id="chv" gradientUnits="userSpaceOnUse" x1="216.8" y1="0" x2="259.2" y2="0"><stop offset="0" stop-color="#f9d6bd"/><stop offset="0.22" stop-color="#f5c19d"/><stop offset="0.6" stop-color="#f9dcc9"/><stop offset="1" stop-color="#fdf0e6"/></linearGradient></defs>'),
    ('x', '<polygon points="225.8,55.7 237.8,60.8 249.8,55.7 259.2,60.0 237.8,69.2 216.8,60.0 225.8,60.0" fill="url(#chv)"/>'),
    ('x', '<polygon points="225.8,104.1 237.8,109.2 249.8,104.1 259.2,108.4 237.8,117.6 216.8,108.4 225.8,108.4" fill="url(#chv)"/>'),
    ('x', '<polygon points="225.8,55.7 237.8,60.8 249.8,55.7 249.8,60.0 259.2,60.0 237.8,69.2 216.8,60.0 225.8,60.0" fill="url(#chv)"/>'),
    ('x', '<polygon points="225.8,104.1 237.8,109.2 249.8,104.1 249.8,108.4 259.2,108.4 237.8,117.6 216.8,108.4 225.8,108.4" fill="url(#chv)"/>'),
    ('x', '<path d="M283.3 66.3L301.69 51.69" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M304.2 49.7L302.50 52.71L300.89 50.67Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M337.5 49.2L347.60 49.20" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M350.8 49.2L347.60 50.50L347.60 47.90Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 60.8L365.30 65.70" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M365.3 68.9L364.00 65.70L366.60 65.70Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M313.3 66.7L313.95 63.06" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M314.4 60.5L315.03 63.25L312.86 62.87Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M321.7 86.7L319.67 83.07" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M318.4 80.8L320.63 82.53L318.71 83.61Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L360.66 100.97" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M358.7 103.5L359.64 100.18L361.69 101.77Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L369.58 101.17" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M371.4 103.8L368.51 101.91L370.65 100.43Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M343.3 107.8L340.10 106.04" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M337.3 104.5L340.73 104.90L339.48 107.18Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M303.7 110.3L304.7 106.7L315 99.2" stroke="#7a7a7a" stroke-width="0.35" stroke-dasharray="1.6 1" fill="none"/>'),
    ('x', '<text x="346.7" y="130.4" font-family="Constantia,Palatino,Georgia,serif" font-size="5.2" font-style="italic" font-weight="700" fill="#4472c4" textLength="38.3" lengthAdjust="spacingAndGlyphs">reinforced feedback loops</text>'),
    ('x', '<path d="M283.3 66.3L301.69 51.69" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M304.2 49.7L302.50 52.71L300.89 50.67Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M337.5 49.2L347.60 49.20" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M350.8 49.2L347.60 50.50L347.60 47.90Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 60.8L365.30 65.70" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M365.3 68.9L364.00 65.70L366.60 65.70Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M313.3 66.7L313.95 63.06" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M314.4 60.5L315.03 63.25L312.86 62.87Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M321.7 86.7L319.67 83.07" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M318.4 80.8L320.63 82.53L318.71 83.61Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L360.66 100.97" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M358.7 103.5L359.64 100.18L361.69 101.77Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L369.58 101.17" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M371.4 103.8L368.51 101.91L370.65 100.43Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M343.3 107.8L340.10 106.04" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M337.3 104.5L340.73 104.90L339.48 107.18Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M303.7 110.3L304.7 106.7L315 99.2" stroke="#7a7a7a" stroke-width="0.35" stroke-dasharray="1.6 1" fill="none"/>'),
    ('x', '<text x="346.7" y="130.4" font-family="Constantia,Palatino,Georgia,serif" font-size="5.2" font-style="italic" font-weight="700" fill="#4472c4" textLength="38.3" lengthAdjust="spacingAndGlyphs">reinforced feedback loops</text>'),
    ('x', '<path d="M283.3 66.3L301.69 51.69" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M304.2 49.7L302.50 52.71L300.89 50.67Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M337.5 49.2L347.60 49.20" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M350.8 49.2L347.60 50.50L347.60 47.90Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 60.8L365.30 65.70" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M365.3 68.9L364.00 65.70L366.60 65.70Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M313.3 66.7L313.95 63.06" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M314.4 60.5L315.03 63.25L312.86 62.87Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M321.7 86.7L319.67 83.07" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M318.4 80.8L320.63 82.53L318.71 83.61Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L360.66 100.97" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M358.7 103.5L359.64 100.18L361.69 101.77Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L369.58 101.17" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M371.4 103.8L368.51 101.91L370.65 100.43Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M343.3 107.8L340.10 106.04" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M337.3 104.5L340.73 104.90L339.48 107.18Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M303.7 110.3L304.7 106.7L315 99.2" stroke="#7a7a7a" stroke-width="0.35" stroke-dasharray="1.6 1" fill="none"/>'),
    ('x', '<text x="346.7" y="130.4" font-family="Constantia,Palatino,Georgia,serif" font-size="5.2" font-style="italic" font-weight="700" fill="#4472c4" textLength="38.3" lengthAdjust="spacingAndGlyphs">reinforced feedback loops</text>'),
    ('x', '<path d="M283.3 66.3L301.69 51.69" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M304.2 49.7L302.50 52.71L300.89 50.67Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M337.5 49.2L347.60 49.20" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M350.8 49.2L347.60 50.50L347.60 47.90Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 60.8L365.30 65.70" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M365.3 68.9L364.00 65.70L366.60 65.70Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M313.3 66.7L313.95 63.06" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M314.4 60.5L315.03 63.25L312.86 62.87Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M321.7 86.7L319.67 83.07" stroke="#3f6ab8" stroke-width="0.8" fill="none"/><path d="M318.4 80.8L320.63 82.53L318.71 83.61Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L360.66 100.97" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M358.7 103.5L359.64 100.18L361.69 101.77Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M365.3 95L369.58 101.17" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M371.4 103.8L368.51 101.91L370.65 100.43Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M343.3 107.8L340.10 106.04" stroke="#3f6ab8" stroke-width="0.9" fill="none"/><path d="M337.3 104.5L340.73 104.90L339.48 107.18Z" fill="#3f6ab8"/>'),
    ('x', '<path d="M303.7 110.3L304.7 106.7L315 99.2" stroke="#7a7a7a" stroke-width="0.35" stroke-dasharray="1.6 1" fill="none"/>'),
    ('x', '<text x="346.7" y="130.4" font-family="Constantia,Palatino,Georgia,serif" font-size="5.2" font-style="italic" font-weight="700" fill="#4472c4" textLength="38.3" lengthAdjust="spacingAndGlyphs">reinforced feedback loops</text>'),
]


W, H = 396.01, 135.64
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">'
       + "".join(render_items(ITEMS)) + "</svg>")
publish(svg, W, H)
