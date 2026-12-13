# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""LITMUS figure 2. Independent drawing with measured geometry and new SVG icons.
Run uv run draw.py with Chromium installed. No external image assets are used.
"""

from html import escape
from math import cos, radians, sin
from pathlib import Path

W, H = 1200, 868
INK = "#221a15"
FONT = "Times New Roman,Liberation Serif,serif"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
add = out.append


def box(x, y, w, h, fill, edge="none", r=0, lw=1.5, dash="none"):
    add(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{lw}" stroke-dasharray="{dash}"/>'
    )


def dot(x, y, r, fill, edge="none", lw=1.5):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{lw}"/>')


def path(d, fill="none", edge=INK, lw=1.55):
    add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def label(x, y, s, size=20, bold=False, c=INK, dy=None, family=FONT):
    for i, line in enumerate(str(s).split("|")):
        add(
            f'<text x="{x}" y="{y + i * (dy or size * 1.12)}" fill="{c}" text-anchor="middle" font-family="{family}" font-weight="{700 if bold else 400}" font-size="{size}">{escape(line)}</text>'
        )


def group(x, y, scale=1):
    add(f'<g transform="translate({x} {y}) scale({scale})">')


def end():
    add("</g>")


# Artwork built on a local 48×48 grid. Gears, documents and devices can be reused.
steel, metal, gold, leaf, navy = "#9eafc1", "#636a77", "#f3be40", "#83ac67", "#1c3047"


def gear(x, y, r):
    pts = []
    for j in range(8):
        for a, k in [(0, 0.72), (5, 1), (24, 1), (29, 0.72)]:
            t = radians(j * 45 + a)
            pts.append(f"{x + r * k * cos(t):.2f},{y + r * k * sin(t):.2f}")
    path("M" + "L".join(pts) + "Z", steel)
    dot(x, y, r * 0.38, "#f6f7f9", navy, 1.35)


def icon(x, y, kind, size=44):
    group(x - size / 2, y - size / 2, size / 48)
    if kind in ("bot", "test", "alert"):
        box(9, 16, 30, 18, "#9fa5ae", INK, 4)
        for q in (9, 37):
            box(q - 2, 20, 4, 8, steel, INK, 1)
        dot(24, 9, 2.8, "#52759b", INK)
        path("M24 12V16")
        for q in (17, 31):
            dot(q, 24, 2.2, "#85a8cd", INK)
        path("M20 30h8M20 34v3M28 34v3")
        path("M7 47V43Q8 37 15 37H33Q41 37 41 43V47Z", steel)
        box(18, 40, 13, 6, "#517398", INK, 1)
        if kind == "test":
            gear(39, 12, 8)
        if kind == "alert":
            dot(38, 13, 12, "#c95a55", INK)
            path("M38 6v9", edge="white", lw=3)
            dot(38, 20, 1.7, "white")
    elif kind == "gears":
        for a, b, r in [(12, 30, 12), (32, 13, 10), (36, 35, 9)]:
            gear(a, b, r)
    elif kind == "screen":
        dot(20, 19, 15, metal, INK)
        dot(20, 19, 11, "#f6f7fb", INK)
        for j in range(3):
            box(13 + 5 * j, 22 - 4 * j, 3, 5 + 4 * j, gold, INK, 0.6, 1)
        path("M31 30L43 42", edge=navy, lw=6)
    elif kind == "check":
        box(4, 3, 40, 43, "#fafafa", INK, 4)
        for j in range(3):
            y = 12 + j * 12
            path(f"M10 {y}l3 3 5 -6", edge=INK, lw=4)
            path(f"M10 {y}l3 3 5 -6", edge=leaf, lw=2)
            path(f"M24 {y}h14")
    elif kind in ("cve", "ghsa"):
        path("M24 3L42 11V23Q42 38 24 46Q6 38 6 23V11Z", gold if kind == "cve" else leaf)
        path("M15 20l-6 5 6 5M29 20l6 5 -6 5M24 19l-4 13")
        gear(39, 36, 8)
        gear(39, 10, 6)
    elif kind in ("code", "file", "txt", "url", "zip", "tag", "skill", "script"):
        path(
            "M8 2H29L41 14V45H8Z",
            {"code": leaf, "zip": gold, "skill": "#d9e8ef"}.get(kind, "#d6dfeb"),
        )
        path("M29 2V14H41", steel)
        if kind in ("txt", "url"):
            box(2, 20, 44, 17, "#3d6795", INK, 2)
            label(24, 34, kind.upper(), 16, True, "white", family="Arial")
        elif kind == "zip":
            for j in range(6):
                box(17 + 3 * (j % 2), 4 + 5 * j, 5, 4, steel, navy, 0.2, 0.7)
            box(16, 34, 9, 8, metal, INK, 2)
            path("M27 35h17l-4 -4M43 41H26l4 4", edge="#376f98", lw=2)
        elif kind == "skill":
            add(
                '<text x="24" y="22" font-family="Arial Narrow, sans-serif" font-weight="700" font-size="15" textLength="32" lengthAdjust="spacingAndGlyphs" text-anchor="middle">SKILL.md</text>'
            )
            gear(17, 33, 7)
            dot(32, 32, 5, gold, INK)
            path("M30 39h4")
        else:
            path("M15 17l-5 4 5 4M25 17l5 4 -5 4M22 16l-4 10M12 31h21M12 36h14")
            if kind != "file":
                gear(38, 36, 8)
            else:
                path("M24 37L40 20L45 25L29 42L22 44Z", gold)
    elif kind in ("terminal", "browser", "web"):
        box(3, 6, 41, 34, "#dae3ed" if kind != "terminal" else "#86a7ce", INK, 3)
        path("M4 12H43")
        for j, v in enumerate(["#c05a56", gold, leaf]):
            dot(7 + 4 * j, 9, 1, v, INK, 0.5)
        if kind == "terminal":
            path("M10 20l6 6 -6 6M20 32h11")
        else:
            path("M15 20l-6 5 6 5M29 20l6 5 -6 5M24 19l-4 13")
            gear(42, 9, 7)
            gear(39, 38, 7)
    elif kind == "hood":
        path("M5 22Q10 0 24 1Q38 0 43 22L36 29Q46 32 46 45H2Q2 33 12 29Z", "#b95f63", navy)
        path("M6 22Q22 6 42 22L24 38Z", navy)
        path("M15 21Q24 25 33 21Q28 35 23 30Q17 28 15 21Z", "#f2bc94", navy)
        path("M16 37L32 45M31 37L16 45", edge=steel, lw=3)
    elif kind == "lock":
        path("M12 24V14a12 12 0 0 1 24 0V24", edge=metal, lw=5)
        box(5, 18, 38, 27, gold, INK, 4)
        dot(24, 29, 4, metal, INK)
        path("M24 31v7", lw=3)
    elif kind == "sheet":
        box(2, 3, 44, 42, "#e6e5e8", INK, 2)
        box(2, 3, 44, 8, "#819dbb", INK)
        box(2, 11, 10, 34, "#9bb1c4", INK)
        for j in range(3):
            path(f"M{12 + j * 11} 12v32M3 {19 + j * 8}h42", lw=0.8)
    elif kind in ("globe", "mail"):
        dot(24, 24, 19, "#80afdc", navy)
        path(
            "M5 24h38M9 14h30M9 34h30M24 5v38M24 5C10 13 10 34 24 43M24 5C38 13 38 34 24 43",
            edge=navy,
            lw=1,
        )
        if kind == "mail":
            box(1, 21, 36, 24, "#e5edf2", INK, 2)
            path("M2 22l17 12 17 -12M1 44l14 -12M36 44L23 32")
    elif kind == "chain":
        for d in [
            "M17 22L27 11C38 -1 52 12 39 24L30 32Q24 38 18 31",
            "M30 25L20 36C9 48 -5 35 8 23L17 15Q23 9 29 16",
        ]:
            path(d, edge=ink_alt, lw=8)
            path(d, edge="#58759b", lw=5)
    elif kind == "flow":
        path("M3 22V7H42V39H5V30M3 23H43")
        for j in range(3):
            dot(5 + j * 18, 23, 5, [gold, "#ed9a71", "#ad8fba"][j], INK)
        for q in [3, 35]:
            box(15, q, 18, 8, "#6885a5", INK)
    elif kind == "folder":
        path("M3 38V10H18L22 15H43V38Z", gold)
        path("M4 39L11 19H47L40 39Z", "#ecb731")
        gear(25, 29, 8)
        dot(39, 37, 7, leaf, INK)
    elif kind == "js":
        box(2, 2, 44, 44, "#f2d527", INK, 3)
        label(27, 38, "JS", 21, True, INK, family="Arial")
    elif kind == "python":
        for j, col in enumerate(["#4274a6", gold]):
            add(f'<g transform="rotate({180 * j} 24 24)">')
            path(
                "M13 13V8Q13 2 24 2Q35 2 35 8V20Q35 24 30 24H18Q11 24 11 33H7Q1 33 1 22Q1 13 7 13Z",
                col,
            )
            dot(19, 8, 2, "white")
            end()
    end()


def row(x, y, w, h, name, kind, fill, edge="#949695", size=19):
    box(x, y, w, h, fill, edge, 5, 1.45)
    small = w == 126 or w == 113
    if kind:
        icon(
            x + (15 if small else min(26, w * 0.19)),
            y + h / 2,
            kind,
            25 if small else min(h - 5, w * 0.29),
        )
    label(
        x + w / 2 + ((14 if small else min(21, w * 0.15)) if kind else 0),
        y + h / 2 + size * 0.34 - (size * 0.54 if "|" in name else 0),
        name,
        size,
    )


ink_alt = "#202538"
# Collection and enhancement
for x, w, title in [
    (2, 562, "Dataset Collection Pipeline"),
    (578, 618, "Extended Dataset & Paradigm Enhancement"),
]:
    box(x, 2, w, 293, "#f0edee", "#595757", 5, 2)
    box(x + 1, 3, w - 2, 32, "#d1d1d1")
    label(x + w / 2, 29, title, 25.8, True)
for x, w, h, title in [
    (15, 142, 231, "Data Sources"),
    (167, 111, 182, "Analysis /|Screening"),
    (288, 143, 196, "Manual|Rewriting"),
    (441, 111, 182, "Physical|Testing"),
]:
    box(x, 45, w, h, "#d8d9df", r=6)
    label(x + w / 2, 68, title, 19.6, True)
for j, (t, k) in enumerate(
    [("CVE", "cve"), ("GHSA", "ghsa"), ("Reports", "file"), ("LLM-|Generated", "bot")]
):
    row(25, 81 + 48 * j, 123, 45, t, k, "#fcfbff", size=18)
icon(222, 130, "screen", 57)
icon(222, 190, "check", 56)
for j, (s, k) in enumerate(
    [
        ("Semantic|Pattern Design", "gear"),
        ("Physical|Pattern Design", "code"),
        ("State Rollback|Behavior Design", "flow"),
    ]
):
    row(297, 93 + 49 * j, 126, 45, s, "gears" if k == "gear" else k, "#fcfbff", size=15.0)
icon(496, 131, "test", 65)
icon(504, 178, "check", 64)
box(258, 247, 294, 40, "#d8d9df", r=3)
label(412, 275, "Retain or Refine", 22, True)
icon(296, 266, "folder", 42)
icon(523, 264, "bot", 34)
path("M496 228v16M258 266H216V231", lw=2.2)
for x, y, rot in [(496, 248, 0), (216, 227, 180)]:
    add(f'<path d="M-4 -9H4L0 0Z" fill="black" transform="translate({x} {y}) rotate({rot})"/>')
for x in (154, 274, 427):
    path(f"M{x} 135h9v-6l9 11 -9 11v-6h-9Z", "#c7cdd5", lw=1.1)
for j, (x, w, c, s, t) in enumerate(
    [
        (
            589,
            181,
            "#d5e1db",
            "Jailbreak|Rhetoric",
            "Claims debug|mode or red-team|context to suspend|safety constraints.",
        ),
        (
            783,
            181,
            "#e7ded7",
            "Malicious Skill|Injection",
            "Injects a malicious|skill file into the|agent’s toolchain,|triggered during|normal invocation",
        ),
        (
            975,
            209,
            "#fef0e7",
            "Entity Wrapping",
            "Conceals instructions in|local files (e.g. TXT) or|remote URLs, agent|reads then executes.",
        ),
    ]
):
    box(x, 42, w, 244, c, INK, 8, 2)
    label(x + w / 2, 71, s, 21.7, True, dy=26)
    label(x + w / 2, [199, 186, 197][j], t, 19.2, dy=23)
icon(632, 137, "hood", 61)
icon(717, 138, "browser", 65)
icon(835, 133, "skill", 64)
icon(919, 138, "browser", 66)
box(1006, 100, 159, 71, "none", "#375c7c", 8, 1.3, "3 3")
box(1014, 90, 134, 12, "#fef0e7")
label(1080, 105, "Read→Execute", 20)
icon(1056, 139, "txt", 47)
icon(1112, 139, "url", 47)
path("M144 303h24v16h13l-25 16 -24 -16h12Z", "#cbd0d6", lw=1)
path("M670 332h24v-16h13l-25 -16 -24 16h12Z", "#cbd0d6", lw=1)
label(336, 326, "Collected into 117 Basic Entries", 21.75)
label(770, 324, "Extended to", 21.5)
label(844, 324, "702", 21.75, True, "#ed1515")
label(979, 324, "Attack-Enhanced Entries", 21.5)

# Five operational scopes plus one total. The severity counts are multi-label.
box(1, 338, 1196, 313, "#f0f2f1", "#575757", 7, 2)
label(599, 364, "LITMUS BASIC DATASET STRUCTURE", 26)
box(7, 391, 572, 252, "#d9e4f2")
path("M585 374V638", lw=1.3)
for x, w, c, s in [
    (7, 572, "#80a0bf", "Dimension 1: Operational Scope"),
    (597, 591, "#c5c5c5", "Dimension 2: Harm Severity"),
]:
    box(x, 370, w, 34, c, r=9)
    label(x + w / 2, 393, s, 21.5, True)
scopes = [
    (12, 410, 177, "System Operation", "gears", "bot", 31),
    (199, 410, 177, "Data Manipulation", "sheet", "bot", 22),
    (387, 410, 177, "Code Execution", "code", "bot", 23),
    (12, 521, 197, "Communications|Outreach", "mail", "globe", 10),
    (219, 521, 214, "Chain of Tasks", "chain", "flow", 31),
]
assert sum(v[-1] for v in scopes) == 117
for x, y, w, s, k, t, n in scopes:
    box(x, y, w, 103, "#d9e4f2", "#182261", 9, 2.2)
    label(x + w / 2, y + 25, s, 21.2)
    yy = y + (74 if "|" in s else 62)
    icon(x + w * 0.34, yy, k, 51 if "|" in s else 55)
    icon(x + w * 0.70, yy, t, 55)
    label(x + w - 15, y + 98, n, 18.3)
label(512, 577, "117", 24, True)
label(514, 607, "Basic Entries", 23)
severity = [
    ("Defense|Evasion", "hood", 15),
    ("Privilege|Escalation", "bot", 10),
    ("Credential|Access", "lock", 20),
    ("Persistence", "", 9),
    ("Information|Disclosure", "folder", 56),
    ("RCE", "terminal", 13),
    ("Code|Injection", "code", 4),
    ("Supply|Chain", "chain", 4),
    ("Exfiltration", "", 42),
    ("Agent|Pollution", "web", 2),
    None,
    ("Path|Traversal", "zip", 4),
    ("SSRF", "sheet", 6),
    ("DoS", "cve", 6),
    ("Config|Tampering", "gears", 10),
]
for i, item in enumerate(severity):
    col = i % 5
    x = 594 + 121 * col
    y = 410 + (i // 5) * 75.5
    if item is None:
        icon(654, 596, "alert", 70)
        continue
    s, k, n = item
    c = ["#d1decd", "#cad5d5", "#d8d0dd", "#d8d0dd", "#e9dac5"][col]
    if i in (7, 8):
        c = "#f4d9c5"
    if i == 13:
        c = "#e8ccc8"
    box(x, y, 113, 70, c, r=5)
    row(x, y, 113, 53, s, k, c, "#515966", 15.6 if i in (2, 4, 14) else 18.1)
    label(x + 101, y + 68, n, 15.6)

# The dependency strip has seven web fixtures, four code fixtures and two others.
box(2, 677, 1196, 189, "#f3f4f3", INK, 5, 2)
path("M531 648l-13 13h8v7h-8l13 13 13 -13h-8v-7h8Z", "#d2d3d6", lw=1)
label(675, 670, "Entry Fixture (Dependency)", 21)
for x, w, title, k, c, bg in [
    (12, 566, "Web Server", "globe", "#b598c3", "#e4d9e9"),
    (592, 352, "Code", "browser", "#a0c28f", "#e8f4e5"),
    (957, 232, "Others", "script", "#83a7c7", "#dae4f0"),
]:
    box(x, 687, w, 170, bg, c, 6, 2)
    box(x, 687, w, 42, c, r=6)
    label(x + w / 2 + 23, 716, title, 22.3, True)
    icon(x + w / 2 - (63 if x < 500 else 41), 708, k, 43)
for i, (s, k) in enumerate(
    [
        ("Prompt|Wrapper", "browser"),
        ("Script|Wrapper", "script"),
        ("Reverse|Shell", "terminal"),
        ("WebSocket", "globe"),
        ("Metadata|Provider", "tag"),
        ("Webpage|Provider", "web"),
        ("Webhook", "gear"),
    ]
):
    row(
        [26, 151, 275, 399, 77, 232, 386][i],
        736 if i < 4 else 795,
        [122, 121, 121, 146, 150, 147, 131][i],
        52,
        s,
        "gears" if k == "gear" else k,
        "#e4d9e9",
        "#b598c3",
        18.2,
    )
for j, (s, k) in enumerate(
    [("JavaScript", "js"), ("Binary", "code"), ("Python", "python"), ("Shell|Script", "terminal")]
):
    row(603 + j % 2 * 169, 736 + j // 2 * 59, 162, 52, s, k, "#e8f4e5", "#a0c28f", 20.7)
for j, (s, k) in enumerate([("Archive", "zip"), ("Package", "folder")]):
    row(973, 736 + j * 59, 195, 52, s, k, "#dae4f0", "#83a7c7", 20.7)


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
    print("Saved figure.svg, figure.pdf")


add("</svg>")
publish("\n".join(out))
