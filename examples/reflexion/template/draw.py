# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Shinn et al., Reflexion: Language Agents with Verbal Reinforcement Learning, Figure 1.
https://arxiv.org/abs/2303.11366

Run uv run draw.py. Requires a Chromium browser (set FIG_CHROME if it is not found).
Coordinates are PDF points of the paper page, relative to the figure's upper left
(108.0, 72.0). No paper, image or font file is read.
"""

from pathlib import Path

root = Path(__file__).resolve().parent
W, H = 396.0, 148.3
MONO = "'Courier New','Cousine','Liberation Mono',monospace"
SANS = "Arial,'Helvetica Neue',Helvetica,'Liberation Sans',sans-serif"
INK, EDGE = "#000000", "#595959"
RED, GREEN, BLUE, YELLOW, TAB = "#ea9999", "#93c47d", "#cfe2f3", "#fff2cc", "#eeeeee"
LW = 0.3527  # box outline width

COLS = (35.42, 156.06, 276.70)  # left edge of the three task columns
BOX_W = 117.46
ROWS = ((6.92, 30.82), (33.69, 66.47), (69.34, 83.18), (86.04, 116.59), (119.45, 145.48))
TABS = ((60.37, 127.94), (181.00, 248.58), (301.64, 369.21))  # y 1.92 .. 8.53

# (x, baseline y, advance width, text, bold, size); the last twelve are the sans row labels
RUNS = [
    (39.16, 14.31, 101.51, 'You are in the middle of a room ', False, 5.17),
    (39.16, 20.66, 18.62, '[...] ', False, 5.17),
    (58.21, 20.66, 12.41, 'Task', True, 5.17),
    (70.62, 20.66, 79.29, ': clean some pan and put ', False, 5.17),
    (39.16, 27.01, 52.76, 'it in countertop.', False, 5.17),
    (66.24, 7.01, 55.86, '1. Decision making', True, 5.17),
    (159.8, 14.31, 12.41, 'Task', True, 5.17),
    (172.21, 14.31, 95.16, ': You are given a list of two ', False, 5.17),
    (159.8, 20.66, 111.03, "strings [...] of open '(' or close ", False, 5.17),
    (159.8, 27.01, 80.69, "')' parentheses only [...]", False, 5.17),
    (193.08, 7.01, 43.45, '2. Programming', True, 5.17),
    (280.44, 14.31, 12.41, 'Task', True, 5.17),
    (292.84, 14.31, 88.81, ': What profession does John ', False, 5.17),
    (280.44, 20.66, 101.51, 'Lanchester and Alan Dean Foster ', False, 5.17),
    (280.44, 27.01, 46.55, 'have in common?', False, 5.17),
    (316.82, 7.01, 37.24, '3. Reasoning', True, 5.17),
    (38.92, 39.18, 18.98, '[...] ', False, 5.17),
    (38.92, 45.52, 18.62, 'Action', True, 5.17),
    (57.53, 45.52, 86.89, ':take pan1 from stoveburner1', False, 5.17),
    (38.92, 51.87, 9.31, 'Obs', True, 5.17),
    (48.23, 51.87, 71.38, ':Nothing happens. [...]', False, 5.17),
    (38.92, 58.22, 18.62, 'Action', True, 5.17),
    (57.53, 58.22, 83.79, ':clean pan1 with sinkbasin1', False, 5.17),
    (38.92, 64.57, 9.31, 'Obs', True, 5.17),
    (48.23, 64.57, 71.38, ':Nothing happens. [...]', False, 5.17),
    (280.19, 39.18, 15.52, 'Think', True, 5.17),
    (295.7, 39.18, 95.16, ': [...] novelist, journalist, ', False, 5.17),
    (280.19, 45.52, 72.94, 'critic [...] novelist, ', False, 5.17),
    (280.19, 51.87, 91.99, 'screenwriter [...] common is ', False, 5.17),
    (280.19, 58.22, 80.69, 'novelist and screenwriter.', False, 5.17),
    (280.19, 64.57, 18.62, 'Action', True, 5.17),
    (298.8, 64.57, 80.69, ': “novelist, screenwriter”', False, 5.17),
    (159.56, 39.18, 68.27, 'def match_parens(lst):', False, 5.17),
    (159.56, 45.52, 72.94, "    if s1.count('(') +", False, 5.17),
    (159.56, 51.87, 104.68, "s2.count('(') == s1.count(')') +", False, 5.17),
    (159.56, 58.22, 62.07, "s2.count(')'): [...]", False, 5.17),
    (159.56, 64.57, 46.55, "    return 'No'", False, 5.17),
    (159.56, 74.88, 93.1, 'Self-generated unit tests fail', True, 5.17),
    (252.61, 74.88, 6.28, ': ', False, 5.17),
    (159.56, 81.22, 74.48, 'assert match_parens(...)', False, 5.17),
    (280.2, 74.88, 77.58, 'Environment Binary Reward', True, 5.17),
    (357.74, 74.88, 6.28, ': ', False, 5.17),
    (280.2, 81.22, 3.1, '0', False, 5.17),
    (38.93, 74.88, 52.76, 'Rule/LM Heuristic', True, 5.17),
    (91.65, 74.88, 6.28, ': ', False, 5.17),
    (38.93, 81.22, 46.55, 'Hallucination. ', False, 5.17),
    (280.17, 90.41, 111.03, '[...] failed because I incorrectly ', False, 5.17),
    (280.17, 96.76, 98.33, 'assumed that they both had the ', False, 5.17),
    (280.17, 103.1, 101.51, 'same multiple professions [...] ', False, 5.17),
    (280.17, 109.45, 91.99, 'accurately identifying their ', False, 5.17),
    (280.17, 115.8, 37.24, 'professions.', False, 5.17),
    (159.54, 93.58, 111.03, '[...] wrong because it only checks ', False, 5.17),
    (159.54, 99.93, 98.33, 'if the total count of open and ', False, 5.17),
    (159.54, 106.28, 104.68, 'close parentheses is equal [...]', False, 5.17),
    (159.54, 112.63, 93.1, 'order of the parentheses [...]', False, 5.17),
    (38.9, 96.76, 107.86, '[...] tried to pick up the pan in ', False, 5.17),
    (38.9, 103.1, 101.51, 'stoveburner 1 [...] but the pan ', False, 5.17),
    (38.9, 109.45, 96.2, 'was not in stoveburner 1. [...]', False, 5.17),
    (159.49, 127.91, 15.52, '[...]', False, 5.17),
    (159.49, 134.26, 104.68, "    return 'Yes' if check(S1) or ", False, 5.17),
    (159.49, 140.61, 58.96, "check(S2) else 'No'", False, 5.17),
    (280.13, 124.74, 15.52, 'Think', True, 5.17),
    (295.64, 124.74, 82.46, ': [...] So the profession ', False, 5.17),
    (280.13, 131.08, 95.16, 'John Lanchester and Alan Dean ', False, 5.17),
    (280.13, 137.43, 105.51, 'Foster have in common is novelist.', False, 5.17),
    (280.13, 143.78, 18.62, 'Action', True, 5.17),
    (298.74, 143.78, 37.24, ': “novelist”', False, 5.17),
    (38.85, 124.74, 18.62, '[...] ', False, 5.17),
    (57.9, 124.74, 18.62, 'Action', True, 5.17),
    (76.51, 124.74, 55.86, ': take pan 1 from ', False, 5.17),
    (38.85, 131.08, 40.34, 'stoveburner 2', False, 5.17),
    (38.85, 137.43, 18.62, '[...] ', False, 5.17),
    (57.9, 137.43, 15.52, 'Obs: ', True, 5.17),
    (73.41, 137.43, 66.59, 'You put the pan 1 in ', False, 5.17),
    (38.85, 143.78, 40.34, 'countertop 1.', False, 5.17),
    (15.46, 70.64, 7.46, '(c) ', False, 5.17),
    (5.41, 77.77, 26.13, 'Evaluation', True, 5.17),
    (15.31, 101.08, 7.75, '(d) ', False, 5.17),
    (5.98, 108.21, 24.99, 'Reflection', True, 5.17),
    (8.99, 131.57, 7.76, '(e) ', False, 5.17),
    (16.74, 131.57, 12.64, 'Next ', True, 5.17),
    (5.97, 138.7, 24.99, 'Trajectory', True, 5.17),
    (15.32, 46.07, 7.75, '(b) ', False, 5.17),
    (5.98, 53.21, 24.99, 'Trajectory', True, 5.17),
    (8.7, 20.73, 7.76, '(a) ', False, 5.17),
    (16.46, 20.73, 11.78, 'Task', True, 5.17),
    (0.83, 84.52, 35.26, '(internal / external)', False, 4.23),
]
N_LABEL = 12

# highlights: (x0, y0, x1, y1) in figure points
HL = {
    RED: [(51.40, 46.91, 102.19, 53.11), (308.76, 53.25, 359.55, 59.46), (172.26, 59.60, 207.17, 65.81),
          (280.17, 91.79, 375.40, 98.00), (280.17, 98.14, 359.53, 104.35), (223.02, 88.62, 267.46, 94.82),
          (159.54, 94.97, 216.67, 101.17), (57.95, 91.79, 143.65, 98.00), (38.90, 98.14, 80.17, 104.35)],
    GREEN: [(102.39, 98.14, 137.31, 104.35), (38.90, 104.49, 118.26, 110.69), (280.17, 104.49, 369.05, 110.69),
            (280.17, 110.83, 318.26, 117.04), (159.54, 107.66, 235.72, 113.87), (172.19, 129.29, 261.07, 135.50),
            (159.49, 135.64, 219.80, 141.85), (321.03, 119.77, 375.00, 125.98), (280.13, 126.12, 372.18, 132.33),
            (280.13, 132.47, 388.06, 138.67), (38.85, 126.12, 80.12, 132.33)],
    BLUE: [(159.56, 69.91, 255.79, 76.12), (38.93, 69.91, 94.83, 76.12), (2.24, 80.46, 16.12, 85.54)],
    YELLOW: [(280.20, 69.91, 360.91, 76.12), (19.65, 80.46, 34.70, 85.54)],
}

def publish(svg, W, H, root):
    """Write figure.svg and print it to a one-page vector figure.pdf with headless Chrome."""
    import os, re, shutil, subprocess, tempfile
    from pathlib import Path
    import pymupdf
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium", "chromium-browser", "google-chrome", "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    width, height = W / 72, H / 72
    css = (f"@page {{ size: {width}in {height}in; margin:0 }}"
           "html,body { margin:0; overflow:hidden }"
           f"svg {{ display:block; width:{width}in; height:{height}in }}")
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        result = subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-first-run",
             "--disable-background-networking", "--no-pdf-header-footer",
             f"--user-data-dir={temp / 'profile'}", f"--print-to-pdf={pdf}", html.as_uri()],
            capture_output=True, timeout=90, check=False)
        if not pdf.exists():
            raise RuntimeError(result.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


parts = []
add = parts.append


def rrect(x0, y0, x1, y1, r, fill, stroke=EDGE, lw=LW):
    add(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="{r}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{lw}"/>')


# task boxes: 3 columns x 5 rows (the evaluation row has no fill)
for ri, (ya, yb) in enumerate(ROWS):
    for cx in COLS:
        rrect(cx, ya, cx + BOX_W, yb, 1.93, "none" if ri == 2 else "#ffffff")
# column tabs
for xa, xb in TABS:
    rrect(xa, 1.92, xb, 8.53, 1.04, TAB)
# row connectors (a long thin shaft with a notched arrowhead)
X = 18.48
for y0, y1 in ((25.71, 38.53), (54.62, 62.32), (85.96, 91.23), (111.92, 124.02)):
    add(f'<line x1="{X}" y1="{y0}" x2="{X}" y2="{y1}" stroke="{EDGE}" stroke-width="0.7053"/>')
    add(f'<path d="M{X} {y1 + 1.6:.2f}L{X - 1.5:.2f} {y1 - 1.3:.2f}L{X} {y1 - 0.4:.2f}L{X + 1.5:.2f} {y1 - 1.3:.2f}Z" fill="{EDGE}"/>')
# a white text-line plate overlaps the top outline of the reflection box (column 3)
add('<rect x="280.17" y="85.44" width="107.93" height="6.21" fill="#ffffff"/>')
# highlights sit above the box outlines and below the text
for colour, rects in HL.items():
    for x0, y0, x1, y1 in rects:
        add(f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="{colour}"/>')
# text
for i, (x, y, w, s, bold, size) in enumerate(RUNS):
    sans = i >= len(RUNS) - N_LABEL
    fam = SANS if sans else MONO
    wt = ' font-weight="700"' if bold else ""
    add(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}"{wt} fill="{INK}" '
        f'textLength="{w}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{esc(s)}</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">'
       '<rect width="100%" height="100%" fill="#ffffff"/>' + "".join(parts) + "</svg>")

publish(svg, W, H, root)
