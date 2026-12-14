# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""GMAI-MMBench, Figure 2: sixteen example questions around the human body.
https://arxiv.org/abs/2408.03361

The paper prints this figure as one raster (4096 x 3010 px). This script redraws it as vector
panels and live text in that pixel space (printed at 396 x 291 pt). The medical thumbnails and
the body illustration are cropped from the paper's raster at native resolution into media/.
Run uv run draw.py. Needs Google Chrome or Chromium for the PDF.
Font: Calibri (Carlito, Helvetica Neue, Arial as fallbacks); every line is pinned to its measured width.
"""

import math, os, re, shutil, subprocess, tempfile
from html import escape
from pathlib import Path
import pymupdf

import base64
PX_W, PX_H = 4096, 3010
W, H = 396.0, 291.0  # print size in points
HERE = Path(__file__).resolve().parent
P = []
add = P.append
FONT = "Calibri,Carlito,'Helvetica Neue',Arial,sans-serif"
ORANGE, RED, BLACK = "ed7d31", "ff0000", "000000"
NAVY = "1f3864"
COL = {"O": ORANGE, "R": RED, "K": BLACK}
TITLE_SIZE, BODY_SIZE = 50, 41
TITLE_BASE, BODY_BASE = 37, 28.5  # baseline below the ascender top of a line


def uri(name):
    return "data:image/jpeg;base64," + base64.b64encode((HERE / "media" / f"{name}.jpg").read_bytes()).decode()


def image(name, box):
    x0, y0, x1, y1 = box
    add(f'<image href="{uri(name)}" x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" preserveAspectRatio="none"/>')


def rect(x0, y0, x1, y1, fill):
    add(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#{fill}"/>')


def title(top, x0, x1, segs):
    tl = x1 - x0
    inner = "".join(f'<tspan fill="#{COL[c]}">{escape(t)}</tspan>' for t, c in segs)
    add(f'<text x="{x0}" y="{top + TITLE_BASE}" font-family="{FONT}" font-size="{TITLE_SIZE}" textLength="{tl}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{inner}</text>')


def body(top, x0, x1, s):
    add(f'<text x="{x0}" y="{top + BODY_BASE}" font-family="{FONT}" font-size="{BODY_SIZE}" fill="#000" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(s)}</text>')


# colour bands behind the panels (left column x 0..1188, right column x 2897..4096)
LB = [(0, 677, "e2f0d9"), (678, 1448, "fde4d6"), (1449, 1832, "e1dfff"), (1833, 2272, "b2ffff"), (2273, 3009, "eae4e4")]
RB = [(0, 408, "e2f0d9"), (409, 797, "fff2cc"), (798, 1962, "fbe4d7"), (1963, 2296, "f6bcd1"), (2297, 2644, "fb9e99"), (2645, 3009, "e6e7e8")]

add(f'<rect width="{PX_W}" height="{PX_H}" fill="#fff"/>')
for a, b, c in LB:
    rect(0, a, 1188, b + 1, c)
for a, b, c in RB:
    rect(2897, a, 4096, b + 1, c)

# the body illustration (centre) from the paper raster
image("body", (1440, 120, 2790, 2850))


# dashed leader lines (vector) with arrow heads and their labels (live text)
LEADERS = [
    ([(1192, 339), (2081, 339)], "Head and Neck", 1254, 1546, 322),
    ([(1192, 1061), (1566, 1061), (1566, 1125), (1942, 1125)], "Abdomen", 1276, 1464, 1045),
    ([(1192, 1641), (2119, 1641), (2119, 1573)], "Pelvic", 1283, 1389, 1623),
    ([(1192, 2052), (1529, 2052), (1529, 2176), (1876, 2176)], "Skin", 1283, 1358, 2035),
    ([(2897, 203), (2572, 203), (2572, 346), (2251, 346)], "Head and Neck", 2586, 2878, 188),
    ([(2897, 604), (2160, 604)], "Thorax", 2708, 2840, 585),
    ([(2897, 1378), (2649, 1378), (2649, 1127), (2301, 1127)], "Abdomen", 2686, 2874, 1361),
    ([(2897, 2128), (2538, 2128), (2538, 1570), (2359, 1570)], "Muscle", 2654, 2788, 2112),
    ([(2897, 2469), (2459, 2469), (2459, 1331), (2258, 1331)], "Bone", 2666, 2760, 2453),
]
for pts, label, lx0, lx1, ly in LEADERS:
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    ang = math.atan2(yb - ya, xb - xa)
    hl, hw = 24, 9
    bx, by = xb - hl * math.cos(ang), yb - hl * math.sin(ang)
    d = "M" + "L".join(f"{x},{y}" for x, y in pts[:-1]) + f"L{bx:.1f},{by:.1f}"
    add(f'<path d="{d}" fill="none" stroke="#000" stroke-width="5" stroke-dasharray="22 17"/>')
    nx, ny = -math.sin(ang) * hw, math.cos(ang) * hw
    add(f'<path d="M{xb},{yb}L{bx + nx:.1f},{by + ny:.1f}L{bx - nx:.1f},{by - ny:.1f}Z" fill="#000"/>')
    add(f'<text x="{lx0}" y="{ly}" font-family="{FONT}" font-size="44" fill="#000" textLength="{lx1 - lx0}" lengthAdjust="spacingAndGlyphs">{label}</text>')

# (panel id, dashed frame y0, y1, thumbnail, title lines [(top, x0, x1, segments)], body lines [(top, x0, x1, text)], highlights)
PANELS = [
    ("L", 25, 278.5, "quality", (63, 109, 196, 255),
     [(55, 50, 1132, [("Image Quality Grading", "O"), (" & Ophthalmology & ", "K"), ("Image Level", "R")])],
     [(121, 235, 1115, "Q: Please evaluate the quality of the image and choose"), (170, 233, 890, "the most appropriate option from below."),
      (220, 234, 1134, "O: A. image with good quality, B. image with bad quality")], [(726, 209, 1134, 259)]),
    ("L", 301.5, 646, "oct", (50, 484, 216, 611),
     [(318, 428, 764, [("Nervous Tissue", "O"), (" &", "K")]), (377, 280, 908, [("Ophthalmology & ", "K"), ("Contour Level", "R")])],
     [(438, 239, 1063, "Q: Which of the following options best matches the"), (488, 240, 761, "marked organ in the OCT image?"),
      (537, 239, 949, "O: A. retinal vein, B. retinal nerve fiber layer,"), (587, 239, 858, "C. inflammatory cell, D. brachial plexus")], [(525, 527, 949, 576)]),
    ("L", 711, 1027.5, "abdomen", (56, 874, 223, 1011),
     [(726, 278, 913, [("Organ Recognition - Abdomen", "O"), (" &", "K")]), (784, 127, 1062, [("Gastroenterology and Hepatology & ", "K"), ("Mask Level", "R")])],
     [(864, 239, 1135, "Q: View the CT image provided. What organ is displayed"), (913, 240, 557, "in the marked area?"),
      (961, 239, 1124, "O: A. spleen, B. stomach, C. liver, D. pancreas, E. kidney")], [(451, 952, 629, 1002)]),
    ("L", 1058.5, 1428.5, "vessels", (56, 1216, 219, 1385),
     [(1075, 316, 866, [("Blood Vessels Recognition", "O"), (" &", "K")]), (1136, 310, 870, [("Hematology & ", "K"), ("Contour Level", "R")])],
     [(1204, 239, 1064, "Q: Which of the following options best matches the"), (1254, 240, 735, "marked organ in the CT image?"),
      (1304, 239, 1081, "O: A. left circumflex artery, B. iliac vein, C. vena cava,"), (1354, 286, 854, "D. renal artery, E. inferior vena cava")], [(287, 1341, 514, 1391)]),
    ("L", 1483, 1803.5, "pelvic", (58, 1582, 218, 1784),
     [(1504, 313, 877, [("Organ Recognition – Pelvic", "O"), (" &", "K")]), (1563, 357, 833, [("Urology & ", "K"), ("Contour Level", "R")])],
     [(1618, 232, 1057, "Q: Which of the following options best matches the"), (1667, 233, 728, "marked organ in the CT image?"),
      (1716, 232, 980, "O: A. prostate, B. bladder, C. uterus, D. testicle,"), (1765, 282, 491, "E. duodenum")], [(473, 1705, 634, 1754)]),
    ("L", 1857.5, 2253.5, "skin", (52, 1995, 208, 2200),
     [(1893, 105, 1087, [("Disease Diagnosis", "O"), (" & Dermatology & ", "K"), ("Contour Level", "R")])],
     [(1962, 232, 1122, "Q: Considering the symptoms visible in highlighted area"), (2011, 232, 1097, "of the Dermoscopy picture, which option corresponds"),
      (2061, 233, 502, "most accurately?"), (2110, 232, 1134, "O: A. streaks skin lesion, B. negative network skin lesion,"),
      (2160, 232, 1099, "C. globules skin lesion, D. pigment network skin lesion")], [(603, 2149, 1099, 2199)]),
    ("L", 2304.5, 2649.5, "counting", (49, 2405, 203, 2624),
     [(2337, 220, 975, [("Counting", "O"), (" & Hematology & ", "K"), ("Image Level", "R")])],
     [(2402, 232, 1091, "Q: Look at the uploaded image and tell me how many"), (2452, 233, 598, "lymphocytes are there."),
      (2501, 232, 1117, "O: A. the number of lymphocytes:16, B. the number of"), (2551, 230, 1071, "lymphocytes:2, C. the number of lymphocytes:28, D."),
      (2600, 231, 705, "the number of lymphocytes:6")], [(836, 2491, 1117, 2541), (231, 2540, 466, 2590)]),
    ("L", 2667.5, 2992, "cell", (50, 2784, 206, 2946),
     [(2690, 172, 1017, [("Cell Recognition", "O"), (" & Hematology & ", "K"), ("Box Level", "R")])],
     [(2748, 239, 1139, "Q: Looking at the region delineated by a rectangle in the"), (2797, 240, 1129, "provided microscopy image, which option would be the"),
      (2846, 240, 505, "most target-like?"), (2896, 239, 1144, "O: A. white blood cell, B. mycobacterium tuberculosis, C."),
      (2945, 240, 639, "red blood cell, D. platelet")], [(283, 2886, 582, 2935)]),
    ("R", 24.5, 392.5, "headneck", (2939, 181, 3113, 368),
     [(51, 2956, 4010, [("Organ Recognition - Head and Neck", "O"), (" & Otolaryngology", "K")]), (109, 3028, 3936, [("(ENT)/Head and Neck Surgery & ", "K"), ("Contour Level", "R")])],
     [(192, 3133, 3937, "Q: Looking at the marked areas in the provided CT"), (242, 3133, 3955, "image, which option would be the most organ-like?"),
      (291, 3133, 3580, "O: A. mandible, B. inner ear,"), (341, 3182, 3862, "C. temporomandibular joint, D. middle ear")], [(3648, 330, 3863, 380)]),
    ("R", 432.5, 776.5, "thorax", (2941, 546, 3107, 759),
     [(448, 2953, 4003, [("Organ Recognition – Thorax", "O"), (" & Pulmonary Medicine &", "K")]), (509, 3372, 3583, [("Mask Level", "R")])],
     [(578, 3133, 3925, "Q: Considering the organ visible marked in the CT"), (628, 3134, 3963, "picture, which option corresponds most accurately?"),
      (677, 3133, 3929, "O: A. myocardium, B. pulmonary artery, C. airway,"), (727, 3183, 3393, "D. esophagus")], [(3779, 667, 3922, 716)]),
    ("R", 836, 1153.5, "surgeon", (2942, 942, 3118, 1120),
     [(858, 2990, 3980, [("Surgeon Action Recognition", "O"), (" & Urology & ", "K"), ("Box Level", "R")])],
     [(916, 3138, 4009, "Q: Observing the action taking place within the square"), (965, 3138, 3920, "in this endoscopy video, what procedure is being"),
      (1015, 3137, 3322, "conducted?"), (1064, 3138, 4008, "O: A. passing needle, B. pulling vas deferens, C. pulling"),
      (1114, 3136, 3953, "tissue, D. bladder anastomosis, E. bagging prostate")], [(3645, 1103, 3953, 1150)]),
    ("R", 1181, 1491, "workflow", (2942, 1310, 3119, 1471),
     [(1190, 3172, 3813, [("Surgical Workflow Recognition", "O"), (" &", "K")]), (1249, 3192, 3791, [("General Surgery & ", "K"), ("Image Level", "R")])],
     [(1301, 3143, 3982, "Q: Please identify which of the following options the"), (1350, 3142, 3947, "surgical procedure shown in the image belongs to."),
      (1399, 3143, 3907, "O: A. synthetic graft placement, B. haemostasis,"), (1449, 3191, 3769, "C. nasal packing, D. debris clearance")], [(3660, 1389, 3900, 1439)]),
    ("R", 1517, 1933, "instruments", (3138, 1634, 3847, 1783),
     [(1527, 3148, 3817, [("Surgical Instrument Recognition", "O"), (" &", "K")]), (1587, 3207, 3757, [("General Surgery & ", "K"), ("Box Level", "R")])],
     [(1789, 2968, 4020, "Q: Looking at the marked areas in the provided Endoscopy image,"), (1839, 2967, 3673, "which option would be the most organ-like?"),
      (1888, 2968, 3963, "O: A. grasper, B. gallbladder, C. bipolar forceps, D. clip, E. hook")], [(3428, 1878, 3709, 1927)]),
    ("R", 1986, 2274.5, "muscle", (2951, 2111, 3107, 2235),
     [(2000, 3086, 3870, [("Muscle", "O"), (" & Sports Medicine & ", "K"), ("Mask Level", "R")])],
     [(2073, 3142, 3946, "Q: Looking at the marked areas in the provided CT"), (2122, 3142, 3960, "image, which option would be the most organ like?"),
      (2172, 3142, 3832, "O: A. gluteus minimus, B. gluteus maximus,"), (2221, 3190, 3812, "C. autochthonous muscles, D. iliopsoas")], [(3514, 2161, 3826, 2211)]),
    ("R", 2321, 2630.5, "bone", (2951, 2424, 3117, 2610),
     [(2349, 3056, 3917, [("Bone", "O"), (" & Orthopedic Surgery & ", "K"), ("Contour Level", "R")])],
     [(2435, 3141, 4015, "Q: This is a CT image. Which of the following options is"), (2485, 3139, 3960, "the most appropriate to describe the marked area?"),
      (2534, 3141, 3919, "O: A. clavicle, B. scapula, C. hip, D. thoracic spine"), (2584, 3191, 3518, "E. intervertebral disc")], [(3545, 2524, 3635, 2574)]),
    ("R", 2671.5, 2992, "microorganism", (2957, 2812, 3108, 2939),
     [(2684, 3203, 3783, [("Microorganism Recognition", "O"), (" &", "K")]), (2743, 3001, 3984, [("Laboratory Medicine and Pathology & ", "K"), ("Image Level", "R")])],
     [(2811, 3143, 3879, "Q: Identify the option that the content of the image"), (2860, 3143, 3390, "corresponds to."),
      (2910, 3142, 4005, "O: A. lymphocyte,B. background, C. debris, D. adipose")], [(3837, 2925, 4005, 2975)]),
]
for side, y0, y1, thumb, tb, titles, bodies, hls in PANELS:
    xa, xb = (29, 1156.5) if side == "L" else (2922.5, 4049.5)
    add(f'<rect x="{xa}" y="{y0}" width="{xb - xa}" height="{y1 - y0}" fill="none" stroke="#{NAVY}" stroke-width="5" stroke-dasharray="28 14"/>')
    image(thumb, tb)
    for x0, y, x1, y2 in hls:
        rect(x0, y, x1, y2, "00ff00")
    for top, x0, x1, segs in titles:
        title(top, x0, x1, segs)
    for top, x0, x1, s in bodies:
        body(top, x0, x1, s)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PX_W} {PX_H}" width="{W}pt" height="{H}pt">'
       + "".join(P) + "</svg>")

# ---- shared output code (SVG string -> figure.svg + vector figure.pdf through headless Chrome) ----
def publish(svg, W, H, root=None, pdf_svg=None):
    root = Path(root or Path(__file__).resolve().parent)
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
    w, h = W / 72, H / 72
    css = (f"@page {{ size: {w}in {h}in; margin:0 }} html,body {{ margin:0; overflow:hidden }}"
           f" svg {{ display:block; width:{w}in; height:{h}in }}")
    clean = re.sub(r"<[?]xml.*?[?]>", "", pdf_svg or svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        (temp / "figure.html").write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        r = subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run",
            "--disable-background-networking", "--no-pdf-header-footer",
            f"--user-data-dir={temp / 'profile'}", f"--print-to-pdf={pdf}",
            (temp / "figure.html").as_uri()], capture_output=True, timeout=120, check=False)
        if not pdf.exists():
            raise RuntimeError(r.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({}); doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")

publish(svg, W, H, pdf_svg=globals().get("PDF_SVG"))
