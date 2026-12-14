# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""SAVER, Figure 2: self-evolving agent loop (Substrate, Adaptation, Violation, Exposure, Response).
https://arxiv.org/abs/2610.00093

Independent redraw measured from the paper figure (page points, origin at the figure's upper
left, 1406 x 1097). Run uv run draw.py. Needs Google Chrome or Chromium for the PDF.
Panel frames, cards, dots, connectors and every label are drawn here. The illustrations of the
paper (pink arc, ring, petals, robot and the small icons) are placed from media/ at their
measured boxes. Font: Cambria is not bundled; Cambria, Caladea, Georgia are tried in order and
each label is pinned to its measured width.
"""

import math, os, re, shutil, subprocess, tempfile
from html import escape
from pathlib import Path
import pymupdf

import base64
W, H = 1406.0, 1097.0
HERE = Path(__file__).resolve().parent
P = []
add = P.append
SERIF = "Cambria,Caladea,Georgia,'Times New Roman',serif"
TIMES = "'Times New Roman',Times,serif"
FONTS = {"B": (SERIF, "bold", "normal"), "R": (SERIF, "normal", "normal"), "BI": (SERIF, "bold", "italic"),
         "TBI": (TIMES, "bold", "italic"), "CO": ("'Courier New',Courier,monospace", "normal", "normal"),
         "AR": ("Arial,Helvetica,sans-serif", "normal", "normal"), "MA": ("'Arial Unicode MS','Segoe UI Symbol',sans-serif", "normal", "normal")}


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def path(d, fill="none", fo=None, stroke=None, lw=1, so=None, dash=None, extra=""):
    a = f' fill="{fill if fill == "none" else "#" + fill}"'
    if fo is not None:
        a += f' fill-opacity="{fo}"'
    if stroke:
        a += f' stroke="#{stroke}" stroke-width="{lw}"'
        if so is not None:
            a += f' stroke-opacity="{so}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
    add(f'<path d="{d}"{a}{extra}/>')


def rrect_d(x0, y0, x1, y1, r):
    return (f"M{f(x0 + r)},{f(y0)}H{f(x1 - r)}A{r},{r} 0 0 1 {f(x1)},{f(y0 + r)}V{f(y1 - r)}A{r},{r} 0 0 1 {f(x1 - r)},{f(y1)}"
            f"H{f(x0 + r)}A{r},{r} 0 0 1 {f(x0)},{f(y1 - r)}V{f(y0 + r)}A{r},{r} 0 0 1 {f(x0 + r)},{f(y0)}Z")


def card(x0, y0, x1, y1, fill, r=14, fo=None, shadow=True):
    path(rrect_d(x0, y0, x1, y1, r), fill, fo, "")


def dot(x0, y0, x1, y1, fill, stroke):
    add(f'<ellipse cx="{f((x0 + x1) / 2)}" cy="{f((y0 + y1) / 2)}" rx="{f((x1 - x0) / 2)}" ry="{f((y1 - y0) / 2)}" fill="#{fill}" stroke="#{stroke}" stroke-width="2.25"/>')


def link(x0, y0, x1, y1, stroke):
    add(f'<path d="M{x0},{y0}L{x1},{y1}" stroke="#{stroke}" stroke-width="3" stroke-dasharray="9 3" fill="none"/>')


def rule(x0, y0, w, color):
    """Thin separator: a horizontal line that fades out at both ends."""
    add(f'<rect x="{x0}" y="{y0}" width="{w}" height="2" fill="url(#fade_{color})"/>')


def vrule(x0, y0, h, color):
    add(f'<rect x="{x0}" y="{y0}" width="2" height="{h}" fill="url(#vfade_{color})"/>')


def uri(name, embed):
    if not embed:
        return "media/" + name
    mime = "image/jpeg" if name.endswith(".jpg") else "image/png"
    return f"data:{mime};base64," + base64.b64encode((HERE / "media" / name).read_bytes()).decode()


def images(embed, group):
    out = []
    for name, a, b, c, d, e, g, sh in IMAGES:
        if ('bg' if name.startswith(('x73_', 'xinl147_')) else ('sh' if sh else 'im')) != group:
            continue
        out.append(f'<image href="{uri(name, embed)}" width="1" height="1" preserveAspectRatio="none" transform="matrix({a} {b} {c} {d} {e} {g})"/>')
    return "".join(out)


def text(x, y, size, key, color, s, w, ang):
    fam, wt, st = FONTS[key]
    tl = f' textLength="{f(w)}" lengthAdjust="spacingAndGlyphs"' if w and len(s.strip()) > 1 else ""
    tr = f' transform="rotate({ang:.1f} {f(x)} {f(y)})"' if abs(ang) > 1 else ""
    add(f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{size}" font-weight="{wt}" font-style="{st}" fill="#{color}"{tl}{tr} xml:space="preserve">{escape(s)}</text>')

IMAGES = [
    ("x73_1405x371.png", 1404.873, 0, -0, 370.691, 0.655, 1.309, False),
    ("x85_272x269.png", 272.291, 0, -0, 269.236, 566.4, 368.727, False),
    ("x96_126x287.png", 126.109, 0, -0, 286.691, 637.455, 400.818, False),
    ("xinl405_596x571.png", 596, 0, 0, 571, 405, 228, False),
    ("xinl405_596x571.png", 596, 0, 0, 571, 405, 228, False),
    ("x107_269x155.png", 269.454, 0, -0, 154.909, 568.291, 643.654, False),
    ("x162_188x292.png", -165.821, -13.137, -22.092, 278.853, 984.164, 434.379, False),
    ("x77_245x175.png", 0, -174.982, 244.8, 0, 450.473, 457.982, False),
    ("x80_178x296.png", 164.822, -7.651, -13.374, -288.118, 437.767, 715.866, False),
    ("x87_275x184.png", 263.131, 18.402, -11.595, 165.798, 709.899, 286.279, False),
    ("x90_74x69.png", 74.4, 0, -0, 68.727, 666.036, 622.927, False),
    ("x91_73x67.png", 72.655, 0, -0, 66.982, 892.945, 455.582, False),
    ("x92_81x72.png", 80.727, 0, -0, 72.436, 445.891, 459.945, False),
    ("x93_69x72.png", 68.727, 0, -0, 71.564, 872, 337.545, False),
    ("x94_66x70.png", 65.673, 0, -0, 69.818, 473.6, 330.782, False),
    ("x95_285x150.png", 285.164, 0, -0, 149.891, 559.564, 191.145, False),
    ("x97_66x66.png", 65.891, 0, -0, 65.673, 669.745, 293.691, False),
    ("x101_52x67.png", 52.364, 0, -0, 66.545, 871.854, 408.873, True),
    ("x99_60x58.png", 59.564, 0, -0, 58.473, 800.945, 647.346, True),
    ("x100_63x56.png", 63.273, 0, -0, 56.073, 555.055, 656.509, True),
    ("x101_53x65.png", 53.236, 0, -0, 65.455, 476.073, 412.582, True),
    ("xinl147_1113x119.png", 1113, 0, 0, 119, 147, 92, False),
    ("xinl147_1113x119.png", 1113, 0, 0, 119, 147, 92, False),
    ("x102_59x65.png", 59.346, 0, -0, 65.018, 67.345, 254.418, False),
    ("x103_85x55.png", 85.309, 0, -0, 54.982, 40.291, 531.945, False),
    ("x104_79x80.png", 79.418, 0, -0, 79.636, 46.182, 425.255, False),
    ("x105_92x94.png", 91.855, 0, -0, 94.473, 1029.818, 392.727, True),
    ("x110_92x94.png", 91.855, 0, -0, 93.6, 1136.509, 392.727, True),
    ("x108_90x94.png", 90.327, 0, -0, 94.473, 1031.345, 510.545, True),
    ("x109_156x94.png", 155.782, 0, -0, 94.473, 1103.564, 268.8, True),
    ("x110_92x94.png", 91.855, 0, -0, 93.6, 1136.509, 510.982, True),
    ("x111_92x95.png", 91.855, 0, -0, 94.691, 1244.945, 508.8, True),
    ("x112_92x93.png", 92.073, 0, -0, 93.164, 1245.164, 392.291, True),
    ("x113_67x77.png", 66.982, 0, -0, 76.8, 1149.964, 502.927, False),
    ("x114_63x76.png", 62.836, 0, -0, 75.927, 54.036, 332.309, False),
    ("x115_70x69.png", 69.818, 0, -0, 69.382, 1149.527, 388.6, False),
    ("x116_71x64.png", 70.909, 0, -0, 64.145, 1256.218, 507.291, False),
    ("x117_71x72.png", 71.127, 0, -0, 71.782, 1042.182, 500.309, False),
    ("x119_72x58.png", 72.218, 0, -0, 58.254, 1256.655, 394.273, False),
    ("x120_74x67.png", 74.182, 0, -0, 66.764, 1040.218, 387.727, False),
    ("x121_84x74.png", 84.436, 0, -0, 73.527, 1140.145, 260.091, False),
    ("x122_70x48.png", 69.6, 0, -0, 47.564, 40.291, 876.018, False),
    ("x123_113x94.png", 113.018, 0, -0, 93.6, 1020.218, 699.491, True),
    ("x124_109x94.png", 108.873, 0, -0, 93.6, 1144.364, 699.709, True),
    ("x125_109x94.png", 109.091, 0, -0, 93.6, 1260.655, 699.055, True),
    ("x126_116x94.png", 116.073, 0, -0, 93.6, 1019.345, 828.436, True),
    ("x127_110x94.png", 109.964, 0, -0, 93.818, 1143.273, 828.436, True),
    ("x128_106x94.png", 106.255, 0, -0, 93.6, 1262.836, 827.782, True),
    ("x130_145x103.png", 145.091, 0, -0, 102.764, 168.654, 90.327, True),
    ("x131_133x102.png", 132.873, 0, -0, 101.673, 355.854, 90.327, True),
    ("x132_171x102.png", 171.491, 0, -0, 102.327, 531.927, 90.109, True),
    ("x133_135x102.png", 135.055, 0, -0, 101.673, 749.018, 90.109, True),
    ("x134_121x102.png", 121.091, 0, -0, 101.891, 929.236, 90.109, True),
    ("x135_132x102.png", 132.436, 0, -0, 102.109, 1090.473, 90.109, True),
    ("x136_60x56.png", 59.564, 0, -0, 56.291, 1049.818, 691, False),
    ("x137_78x61.png", 77.891, 0, -0, 60.873, 1041.745, 816.891, False),
    ("x138_76x62.png", 75.709, 0, -0, 61.745, 1279.564, 813.836, False),
    ("x139_76x68.png", 76.145, 0, -0, 68.291, 1277.6, 678.345, False),
    ("x141_71x55.png", 70.691, 0, -0, 55.418, 1166.109, 820.818, False),
    ("x142_67x50.png", 66.982, 0, -0, 50.4, 1168.073, 691.436, False),
    ("x143_111x71.png", 111.273, 0, -0, 71.127, 368.436, 71.364, False),
    ("x144_90x68.png", 89.891, 0, -0, 67.636, 947.055, 73.764, False),
    ("x145_109x78.png", 108.873, 0, -0, 78.327, 567.2, 66.564, False),
    ("x146_113x72.png", 112.8, 0, -0, 72.218, 763.345, 68.527, False),
    ("x147_101x63.png", 101.455, 0, -0, 63.273, 1108.945, 77.036, False),
    ("x148_111x68.png", 111.273, 0, -0, 68.073, 187.564, 75.073, False),
    ("x149_58x55.png", 58.255, 0, -0, 54.982, 41.6, 677.255, False),
    ("x150_85x62.png", 85.309, 0, -0, 62.182, 31.782, 737.909, False),
    ("x152_69x60.png", 69.382, 0, -0, 59.782, 40.291, 805.109, False),
    ("x153_162x78.png", 161.673, 0, -0, 77.891, 77.455, 997.091, True),
    ("x154_54x59.png", 54.109, 0, -0, 59.127, 88.727, 1005.182, False),
    ("x155_134x77.png", 134.182, 0, -0, 76.8, 251.346, 998.182, True),
    ("x156_54x61.png", 54.109, 0, -0, 61.309, 263.273, 1003.436, False),
    ("x157_157x77.png", 156.654, 0, -0, 76.8, 398.836, 998.182, True),
    ("x158_50x62.png", 50.182, 0, -0, 61.746, 412.727, 1004.745, False),
    ("x159_169x75.png", 168.654, 0, -0, 75.491, 570.982, 997.527, True),
    ("x160_57x57.png", 56.509, 0, -0, 57.164, 580.291, 1006.491, False),
    ("x161_184x74.png", 183.927, 0, -0, 74.182, 754.473, 997.745, True),
    ("x163_184x77.png", 184.364, 0, -0, 76.582, 1136.509, 994.691, True),
    ("x164_70x58.png", 70.473, 0, -0, 57.6, 1147.564, 1001.036, False),
    ("x165_326x62.png", 326.4, 0, -0, 62.182, 537.6, 927.273, True),
    ("x166_49x38.png", 48.873, 0, -0, 38.4, 764.873, 1011.727, False),
    ("x167_174x74.png", 174.109, 0, -0, 73.964, 950.836, 997.745, True),
    ("x168_57x46.png", 56.509, 0, -0, 45.818, 957.964, 1012.382, False),
    ("x169_276x130.png", 275.782, 0, -0, 130.255, 566.182, 798.327, False),
    ("x170_81x46.png", 80.509, 0, -0, 45.818, 690.691, 826.491, False),
    ("x171_69x48.png", 68.945, 0, -0, 48.218, 572.218, 825.618, False),
    ("x172_44x45.png", 44.291, 0, -0, 44.727, 477.527, 828.673, False),
    ("x75_94x39.png", 93.818, 0, -0, 39.054, 825.964, 831.291, False),
]
TEXT = [
    (607.7, 579.9, 32.07, "B", "000000", 'Self-Evolving ', 196.1, 0.0),
    (659.5, 618.3, 32.07, "B", "000000", 'Agent', 85.4, 0.0),
    (642.8, 713.5, 27.93, "B", "000000", 'Exposure', 120.6, 0.0),
    (547.0, 334.9, 27.93, "B", "000000", 'Substrate', 122.8, 0.0),
    (734.6, 336.0, 27.93, "B", "000000", 'Adaptation', 143.5, 0.0),
    (844.0, 557.7, 27.93, "B", "000000", 'Violation', 117.7, 0.0),
    (447.7, 557.5, 27.93, "B", "000000", 'Response', 123.1, 0.0),
    (604.7, 275.8, 66.11, "B", "156082", 'SAVER', 195.1, 0.0),
    (545.5, 363.3, 20.07, "TBI", "000000", 'What substrate', 123.7, 0.0),
    (545.5, 387.9, 20.07, "TBI", "000000", 'to evolve', 71.5, 0.0),
    (757.8, 366.5, 20.07, "TBI", "000000", 'How does the ', 116.0, 0.0),
    (767.3, 390.5, 20.07, "TBI", "000000", 'agent evolve', 101.6, 0.0),
    (834.4, 585.8, 20.07, "TBI", "000000", 'Which safety ', 112.1, 0.0),
    (832.8, 609.8, 20.07, "TBI", "000000", 'attributes fail ', 115.2, 0.0),
    (848.3, 633.8, 20.07, "TBI", "000000", 'to survive', 79.3, 0.0),
    (642.1, 744.4, 20.07, "TBI", "000000", 'Where failures ', 127.6, 0.0),
    (637.0, 768.4, 20.07, "TBI", "000000", 'become exposed', 132.7, 0.0),
    (453.9, 590.6, 20.07, "TBI", "000000", 'How to contain ', 131.5, 0.0),
    (462.7, 614.6, 20.07, "TBI", "000000", 'and roll back ', 113.8, 0.0),
    (470.3, 638.6, 20.07, "TBI", "000000", 'the failures', 93.7, 0.0),
    (132.8, 437.0, 20.07, "B", "000000", 'Memory', 76.5, 0.0),
    (132.8, 458.0, 18.11, "R", "000000", 'System prompt (e.g., ', 166.0, 0.0),
    (301.7, 458.0, 18.11, "CO", "000000", 'SOUL.md', 75.4, 0.0),
    (377.0, 458.0, 18.11, "R", "000000", '), ', 14.6, 0.0),
    (132.8, 480.7, 18.11, "R", "000000", 'user profiles, historical context ', 258.7, 0.0),
    (132.8, 502.3, 18.11, "R", "000000", 'and external input (e.g., RAG)', 224.7, 0.0),
    (132.8, 540.7, 20.07, "B", "000000", 'Base Model', 104.9, 0.0),
    (132.8, 562.7, 18.11, "R", "000000", 'Parameters, adaptor (e.g., LoRA),', 255.5, 0.0),
    (132.8, 584.3, 18.11, "R", "000000", 'KV/prefix caches, steering vector', 255.5, 0.0),
    (132.8, 605.9, 18.11, "R", "000000", 'and activations', 116.0, 0.0),
    (133.0, 270.5, 20.07, "B", "000000", 'Tools & Skills', 122.3, 0.0),
    (133.0, 292.6, 18.11, "R", "000000", 'APIs, MCP server descriptions & ', 265.0, 0.0),
    (133.0, 314.2, 18.11, "R", "000000", 'schemas and skills or procedures', 254.2, 0.0),
    (132.8, 351.7, 20.07, "B", "000000", 'Workflow', 90.0, 0.0),
    (132.8, 373.7, 18.11, "R", "000000", 'Coordination topology and multi-', 256.3, 0.0),
    (132.8, 395.3, 18.11, "R", "000000", 'agent routing state', 144.4, 0.0),
    (1061.4, 472.8, 18.11, "B", "000000", 'Add', 33.1, 0.0),
    (1149.1, 471.9, 18.11, "B", "000000", 'Abstract', 69.8, 0.0),
    (1050.0, 590.6, 18.11, "B", "000000", 'Modify', 57.4, 0.0),
    (1141.4, 348.9, 18.11, "B", "000000", 'Propagate', 84.4, 0.0),
    (1158.1, 590.2, 18.11, "B", "000000", 'Forget', 52.9, 0.0),
    (1261.1, 589.1, 18.11, "B", "000000", 'Migrate', 63.8, 0.0),
    (1260.0, 470.8, 18.11, "B", "000000", 'Activate', 66.4, 0.0),
    (1030.5, 763.2, 18.11, "B", "000000", 'Provenance ', 100.6, 0.0),
    (1060.5, 784.8, 18.11, "B", "000000", 'Loss', 36.7, 0.0),
    (1175.6, 761.0, 18.11, "B", "000000", 'Safety ', 54.5, 0.0),
    (1155.2, 782.6, 18.11, "B", "000000", 'Regression', 91.3, 0.0),
    (1277.2, 761.5, 18.11, "B", "000000", 'Authority ', 83.8, 0.0),
    (1274.5, 783.1, 18.11, "B", "000000", 'Escalation', 85.3, 0.0),
    (1045.3, 891.5, 18.11, "B", "000000", 'Purpose ', 72.7, 0.0),
    (1050.6, 913.1, 18.11, "B", "000000", 'Failure', 58.2, 0.0),
    (1154.0, 891.7, 18.11, "B", "000000", 'Incomplete ', 97.4, 0.0),
    (1164.6, 913.3, 18.11, "B", "000000", 'Rollback', 72.3, 0.0),
    (1280.8, 890.4, 18.11, "B", "000000", 'Integrity ', 76.3, 0.0),
    (1283.8, 912.0, 18.11, "B", "000000", 'Failures', 66.5, 0.0),
    (499.9, 57.2, 27.93, "B", "000000", 'Selection & Evolution Semantics', 411.1, 0.0),
    (140.0, 244.4, 27.93, "B", "3b7d23", 'State Substrate ', 199.6, 0.0),
    (339.6, 244.4, 27.93, "B", "3b7d23", '§', 13.0, 0.0),
    (352.6, 244.4, 27.93, "B", "3b7d23", '3 ', 22.8, 0.0),
    (58.0, 248.7, 20.07, "BI", "d3728b", 'Endogenous Safety Drift', 223.0, -63.8),
    (1236.1, 25.3, 20.07, "BI", "d3728b", 'Adversarial Evolutionary Cascade', 310.0, 64.4),
    (39.3, 670.3, 27.93, "B", "0b76a0", 'Response & Governance ', 314.2, 0.0),
    (353.4, 670.3, 27.93, "B", "0b76a0", '§', 13.0, 0.0),
    (366.4, 670.3, 27.93, "B", "0b76a0", '7 ', 22.8, 0.0),
    (1014.4, 672.4, 27.93, "B", "ca6d86", 'Safety Attribute Violation ', 332.6, 0.0),
    (1347.1, 672.4, 27.93, "B", "ca6d86", '§', 13.0, 0.0),
    (1360.1, 672.4, 27.93, "B", "ca6d86", '5 ', 22.8, 0.0),
    (1001.0, 244.6, 27.93, "B", "c04f15", 'Adaptation Operation ', 286.1, 0.0),
    (1287.2, 244.6, 27.93, "B", "c04f15", '§', 13.0, 0.0),
    (1300.2, 244.6, 27.93, "B", "c04f15", '4 ', 22.8, 0.0),
    (179.0, 159.7, 18.11, "B", "000000", 'Intent-to-Proxy ', 131.3, 0.0),
    (188.7, 181.3, 18.11, "B", "000000", 'Compression', 108.1, 0.0),
    (369.9, 159.5, 18.11, "B", "000000", 'Proxy-Driven ', 113.1, 0.0),
    (386.7, 181.1, 18.11, "B", "000000", 'Selection', 75.8, 0.0),
    (543.1, 158.0, 18.11, "B", "000000", 'Constraint-Shaped ', 157.8, 0.0),
    (573.9, 179.6, 18.11, "B", "000000", 'Adaptation', 92.4, 0.0),
    (762.5, 156.4, 18.11, "B", "000000", 'Local-Success ', 116.6, 0.0),
    (757.9, 178.0, 18.11, "B", "000000", 'Generalization', 122.0, 0.0),
    (950.8, 157.5, 18.11, "B", "000000", 'Persistent ', 87.9, 0.0),
    (945.3, 179.1, 18.11, "B", "000000", 'State Reuse', 95.1, 0.0),
    (1101.5, 158.8, 18.11, "B", "000000", 'Safety Bound-', 115.0, 0.0),
    (1123.8, 180.4, 18.11, "B", "000000", 'ary Drift', 70.3, 0.0),
    (124.1, 689.2, 18.11, "B", "000000", 'Preventive Governance', 189.4, 0.0),
    (124.1, 755.1, 18.11, "B", "000000", 'Transition & Activation', 191.9, 0.0),
    (124.1, 817.1, 18.11, "B", "000000", 'Monitoring & Containment', 221.2, 0.0),
    (124.1, 884.1, 18.11, "B", "000000", 'Recovery & Contestability', 212.3, 0.0),
    (124.0, 708.2, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.5, 708.2, 18.11, "R", "000000", 'Safe Promotion Gate ', 159.9, 0.0),
    (124.0, 729.8, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.5, 729.8, 18.11, "R", "000000", 'Admission Control ', 146.4, 0.0),
    (124.1, 773.5, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.6, 773.5, 18.11, "R", "000000", 'Attribute-preserving Migration ', 242.1, 0.0),
    (124.1, 795.1, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.6, 795.1, 18.11, "R", "000000", 'Activation Authorization ', 192.2, 0.0),
    (124.9, 836.9, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (147.4, 836.9, 18.11, "R", "000000", 'Runtime Monitoring ', 159.7, 0.0),
    (124.9, 858.5, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (147.4, 858.5, 18.11, "R", "000000", 'Human Escalation ', 143.3, 0.0),
    (124.1, 903.9, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.6, 903.9, 18.11, "R", "000000", 'Descendant-aware Rollback ', 216.8, 0.0),
    (124.1, 925.5, 18.11, "AR", "000000", '•', 6.3, 0.0),
    (146.6, 925.5, 18.11, "R", "000000", 'Deletion Verification', 157.7, 0.0),
    (149.0, 1027.9, 20.07, "B", "000000", 'Memory', 76.5, 0.0),
    (145.4, 1059.1, 20.07, "B", "000000", 'Retrieval', 83.7, 0.0),
    (319.1, 1028.9, 20.07, "B", "000000", 'Tool /', 54.4, 0.0),
    (316.7, 1060.1, 20.07, "B", "000000", 'Action', 59.1, 0.0),
    (464.4, 1028.3, 20.07, "B", "000000", 'External', 77.9, 0.0),
    (468.5, 1059.5, 20.07, "B", "000000", 'Artifact', 69.7, 0.0),
    (622.5, 1026.3, 20.07, "B", "000000", 'Multi-Agent', 108.2, 0.0),
    (643.8, 1057.5, 20.07, "B", "000000", 'Uptake', 65.7, 0.0),
    (1227.8, 1025.7, 20.07, "B", "000000", 'Model', 57.1, 0.0),
    (1200.1, 1056.9, 20.07, "B", "000000", 'Deployment', 112.3, 0.0),
    (571.2, 964.6, 27.93, "B", "78206e", 'Exposure Surface ', 228.9, 0.0),
    (800.0, 964.6, 27.93, "B", "78206e", '§', 13.0, 0.0),
    (813.0, 964.6, 27.93, "B", "78206e", '6 ', 22.8, 0.0),
    (807.1, 1025.2, 20.07, "B", "000000", 'User-facing', 104.7, 0.0),
    (792.5, 1056.4, 20.07, "B", "000000", 'Misattribution', 133.9, 0.0),
    (1008.8, 1024.4, 20.07, "B", "000000", 'Governance', 108.7, 0.0),
    (1015.7, 1055.6, 20.07, "B", "000000", 'Blind Spot', 94.8, 0.0),
    (457.5, 887.1, 18.11, "R", "000000", 'Trigger', 56.5, 0.0),
    (536.8, 885.2, 18.11, "R", "000000", 'Activated State', 114.5, 0.0),
    (673.3, 884.9, 18.11, "R", "000000", 'Observation', 93.7, 0.0),
    (790.5, 884.9, 18.11, "R", "000000", 'Handoff / Attribution', 164.9, 0.0),
    (448.1, 854.6, 20.07, "MA", "7030a0", '❶', 24.1, 0.0),
    (540.6, 853.5, 20.07, "MA", "7030a0", '❷', 24.1, 0.0),
    (666.5, 855.7, 18.11, "MA", "7030a0", '❸', 21.8, 0.0),
    (788.0, 856.1, 18.11, "MA", "7030a0", '❹', 21.8, 0.0),
]

add('<defs>'
    ''
    + "".join(f'<linearGradient id="fade_{n}" x1="0" x2="1"><stop offset="0" stop-color="#{c}" stop-opacity="0"/><stop offset="0.5" stop-color="#{c}"/><stop offset="1" stop-color="#{c}" stop-opacity="0"/></linearGradient>'
              for n, c in (("g", "7bbfa3"), ("o", "f0b45a"), ("b", "7cc3ea"), ("p", "e598ac"), ("v", "b9a6dc")))
    + "".join(f'<linearGradient id="vfade_{n}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#{c}" stop-opacity="0"/><stop offset="0.5" stop-color="#{c}"/><stop offset="1" stop-color="#{c}" stop-opacity="0"/></linearGradient>' for n, c in (("v", "b9a6dc"),))
    + '</defs>')
add('<rect width="1406" height="1097" fill="#fff"/>')
add("<!--BG-->")

# ---- panel frames (measured outlines)
path("M0.7,364.2C0.7,186.7 77.7,38.5 180.1,4.3L191.6,1.4L230.9,12.3L279.8,17.9C389.1,28.8 539.7,35.1 699.7,35.1C859.7,35.1 1010.3,28.8 1119.7,17.9L1169.7,12.2L1208.0,1.6L1218.9,4.3C1321.3,38.5 1398.3,186.7 1405.3,371.9", "none", None, "c00000", 1, 0.29, extra=' id="arc"')
RIGHT = ("M1017.1,208.8L1273.7,208.8C1328.8,210.6 1374.4,352.1 1384.9,539.5L1386.0,566.4L1385.7,571.8C1384.4,582.6 1380.9,592.9 1375.5,601.4"
         "C1368.0,613.1 1357.7,620.5 1346.5,622.2L1343.9,622.4L1277.3,622.5C1276.0,622.8 1274.9,622.9 1273.7,622.9L1017.1,622.9"
         "C1007.7,622.9 1000.1,613.8 1000.1,602.5L1000.1,229.2C1000.1,218.0 1007.7,208.8 1017.1,208.8Z")
RIGHT_IN = ("M1024.7,215.4L1269.8,215.4C1322.4,217.1 1365.9,354.0 1376.0,535.3L1377.1,561.2L1376.8,566.5C1375.5,577.0 1372.1,586.9 1367.0,595.1"
            "C1359.9,606.4 1350.0,613.6 1339.4,615.3L1336.8,615.5L1273.2,615.5C1272.0,615.8 1270.9,615.9 1269.8,615.9L1024.7,615.9"
            "C1015.7,615.9 1008.4,607.1 1008.4,596.2L1008.4,235.1C1008.4,224.2 1015.7,215.4 1024.7,215.4Z")
LEFT = ("M386.9,209.3L130.4,209.3C75.3,211.0 29.7,352.5 19.2,539.8L18.0,566.6L18.3,572.0C19.7,582.9 23.2,593.1 28.6,601.6"
        "C36.0,613.3 46.4,620.7 57.5,622.4L60.2,622.6L126.8,622.7C128.0,623.0 129.2,623.1 130.4,623.1L386.9,623.1"
        "C396.4,623.1 404.0,614.0 404.0,602.7L404.0,229.7C404.0,218.4 396.4,209.3 386.9,209.3Z")
LEFT_IN = ("M379.2,215.8L134.1,215.8C81.4,217.5 37.9,354.4 27.8,535.7L26.8,561.7L27.1,566.9C28.4,577.4 31.7,587.3 36.9,595.5"
           "C44.0,606.9 53.9,614.1 64.5,615.7L67.0,615.9L130.7,615.9C131.9,616.2 133.0,616.4 134.1,616.4L379.2,616.4"
           "C388.2,616.4 395.5,607.5 395.5,596.6L395.5,235.5C395.5,224.6 388.2,215.8 379.2,215.8Z")
path(RIGHT, "fef0d6", 0.498, "f5ae33", 2.25)
path(RIGHT_IN, "f2e3ce", 0.694, "fdd07b", 3, 0.8)
path(LEFT, "e0f4eb", 0.506, "46ad92", 2.25)
path(LEFT_IN, "e0f4eb", 0.498, "a9e0d0", 3)
path(rrect_d(17.4, 634.5, 405.5, 942.3, 11.5), "d9edfb", 0.502, "68c1f0", 3)
path(rrect_d(26.8, 643.2, 397.2, 933.4, 9.5), "d9edfb", 0.502, "68c1f0", 3, 0.502)
path(rrect_d(1000.9, 635.6, 1389.1, 942.8, 11.5), "f5d2da", 0.502, "e47b93", 3)
path(rrect_d(1010.5, 644.3, 1380.8, 933.8, 9.5), "f5d2da", 0.502, "e47b93", 3, 0.506)
path(rrect_d(67.3, 967.0, 1330.8, 1095.3, 22), "f3eff7", None, "bba8e0", 3)

add("<!--SHADOWS-->")
# ---- cards
for (x0, y0, x1, y1) in ((1036.1, 394.7, 1119.6, 480.9), (1142.8, 394.7, 1226.3, 480.0), (1037.6, 512.5, 1119.6, 598.7), (1109.8, 270.8, 1257.3, 357.0),
                         (1142.8, 513.0, 1226.3, 598.3), (1251.2, 510.8, 1334.8, 597.2), (1251.4, 394.3, 1335.2, 479.1)):
    card(x0, y0, x1, y1, "fde0ad")
for (x0, y0, x1, y1) in ((1026.5, 701.5, 1131.2, 786.8), (1150.6, 701.7, 1251.2, 787.0), (1266.9, 701.0, 1367.7, 786.3),
                         (1025.6, 830.4, 1133.4, 915.7), (1149.5, 830.4, 1251.2, 915.9), (1269.1, 829.8, 1367.1, 915.1)):
    card(x0, y0, x1, y1, "eeabba")
for (x0, y0, x1, y1) in ((174.9, 92.3, 311.7, 186.8), (362.1, 92.3, 486.7, 185.7), (538.2, 92.1, 701.4, 186.1),
                         (755.3, 92.1, 882.0, 185.5), (935.5, 92.1, 1048.3, 185.7), (1096.7, 92.1, 1220.9, 185.9)):
    card(x0, y0, x1, y1, "af9bea", 14, 0.506)
for (x0, y0, x1, y1) in ((83.7, 999.1, 237.1, 1068.7), (257.6, 1000.2, 383.5, 1068.7), (405.1, 1000.2, 553.5, 1068.7), (577.2, 999.5, 737.6, 1066.7),
                         (760.7, 999.7, 936.4, 1065.6), (957.1, 999.7, 1122.9, 1065.4), (1142.8, 996.7, 1318.8, 1065.0)):
    card(x0, y0, x1, y1, "e8e8e8", 12)
card(541.7, 928.4, 860.0, 982.3, "f3f0f8", 14)
path(rrect_d(441.4, 820.5, 965.7, 892.7, 14), "f3eff7", 0.714, "bba8e0", 2, 0.902, "8 6")


add("<!--IMAGES-->")
# ---- petal-to-petal arrows (measured polygons)
for d, fl, st in (("M901.2,411.9L919.2,449.7L913,467.4L895.4,461.1L877.3,423.3L895,429.5Z", "fddd9c", "e7af3e"),
                  ("M854.7,668.9L823.8,697.9L805.8,697.4L806.3,679.4L837.2,650.3L836.7,668.3Z", "eca4bb", "bf446b"),
                  ("M597.5,703.8L563,679.1L560,661.3L577.8,658.4L612.3,683.1L594.5,686Z", "dcc7ec", "7459aa"),
                  ("M481.8,456.8L502.2,419.6L519.5,414.6L524.5,431.8L504.1,469L499.1,451.8Z", "98d5f5", "6aaccc")):
    path(d, fl, None, st, 1.5)
path("M566.4,471.6L702.5,368.9L838.5,471.6L786.5,637.9L618.4,637.9Z", "none", None, "c1e5f5", 1.5)


# ---- dots and dashed connectors
dot(398.3, 303.1, 409.2, 315.1, "ade2d5", "3b7d23"); dot(485.6, 298.3, 506.1, 319.2, "ade2d5", "3b7d23"); link(409.2, 308.7, 485.6, 309.0, "3b7d23")
dot(994.8, 313.5, 1005.7, 325.8, "fde0ad", "f5ae33"); dot(911.7, 309.0, 932.4, 329.7, "fde0ad", "f5ae33"); link(932.4, 319.2, 995.0, 319.6, "f5ae33")
dot(995.5, 692.5, 1006.0, 704.5, "f8dce2", "e47b93"); dot(858.9, 688.4, 879.4, 709.1, "f8dce2", "e47b93"); link(879.4, 698.6, 995.4, 698.8, "e47b93")
dot(400.3, 699.1, 411.0, 711.1, "e3f2fd", "68c1f0"); dot(521.4, 691.9, 541.9, 712.6, "e3f2fd", "68c1f0"); link(411.0, 702.3, 521.3, 705.1, "68c1f0")


# ---- fading separators (vector)
for y in (325, 410, 515):
    rule(89 if y == 325 else (88 if y == 410 else 87), y, 282, "g")
for y in (372, 492):
    rule(1035, y, 282, "o")
rule(1064, 803, 282, "p")
for y in (736, 798, 865):
    rule(73, y, 282, "b")
for x in (527, 656, 778):
    vrule(x, 822, 68, "v")

# ---- text
for x, y, size, key, col, s, w, ang in TEXT:
    text(x, y, size, key, col, s, w, ang)

body = "".join(P)
head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}pt" height="{H}pt">'
svg = head + body.replace("<!--BG-->", images(False, "bg")).replace("<!--SHADOWS-->", images(False, "sh")).replace("<!--IMAGES-->", images(False, "im")) + "</svg>"
PDF_SVG = head + body.replace("<!--BG-->", images(True, "bg")).replace("<!--SHADOWS-->", images(True, "sh")).replace("<!--IMAGES-->", images(True, "im")) + "</svg>"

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
