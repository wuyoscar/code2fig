# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2", "pillow"]
# ///
"""Crop the bitmaps of OSWorld Fig. 1 out of the paper PDF (arXiv 2404.07972, page 2) into media/.

Optional: draw.py only needs the finished media/ folder. Usage: uv run crop_media.py paper.pdf
Screenshots are kept at native pixels (JPEG); small icons are PNG with their alpha mask.
"""
import io
import sys
from pathlib import Path

import pymupdf
from PIL import Image

out = Path(__file__).resolve().parent / "media"
out.mkdir(exist_ok=True)
doc = pymupdf.open(sys.argv[1])


def get(xref):
    info = doc.extract_image(xref)
    im = Image.open(io.BytesIO(info["image"])).convert("RGB")
    if info.get("smask"):
        mask = Image.open(io.BytesIO(doc.extract_image(info["smask"])["image"])).convert("L")
        if mask.size != im.size:
            mask = mask.resize(im.size)
        im.putalpha(mask)
    return im


def save(im, name, maxside=None):
    if maxside and max(im.size) > maxside:
        im.thumbnail((maxside, maxside), Image.LANCZOS)
    im.save(out / name, optimize=True)


# screenshots: (xref, file)
for xref, name in [(349, "shot1"), (351, "shot2"), (354, "shot3"), (357, "shot4"), (359, "shot5"), (361, "shot6")]:
    get(xref).convert("RGB").save(out / f"{name}.jpg", quality=88, optimize=True)
# icons: (xref, file, max side)
for xref, name in [(338, "camera"), (339, "code"), (340, "keyboard"), (341, "mouse"), (342, "windows"), (343, "ubuntu"),
                   (344, "apple"), (345, "terminal"), (346, "gui"), (347, "dots"), (370, "excel"), (371, "powerpoint"),
                   (372, "vlc"), (373, "gimp"), (374, "thunderbird"), (375, "files"), (376, "chrome"), (377, "vscode")]:
    save(get(xref), f"{name}.png", 360)
# cursors cut from sprite sheets: (xref, file, sheet box, wanted rect) in figure units
CUT = {
    "c_arrow1": (362, (84.8, 57.2, 155.7, 128.2), (89.6, 81.2, 108.0, 106.6)),
    "c_hand1": (362, (170.0, 9.2, 232.8, 72.0), (190.2, 21.2, 208.7, 37.6)),
    "c_arrow3": (362, (357.6, 104.8, 420.4, 167.6), (377.8, 116.7, 396.3, 133.2)),
    "c_hand_stack": (362, (380.7, 68.8, 443.5, 131.6), (400.9, 80.7, 419.4, 97.2)),
    "c_hand5": (362, (576.3, 78.2, 647.3, 149.2), (581.1, 102.1, 599.6, 127.6)),
    "c_arrow2": (362, (404.7, 73.7, 467.5, 136.5), (424.9, 85.7, 443.4, 102.1)),
    "c_ibeam": (363, (542.3, 80.8, 566.5, 105.0), (542.3, 80.8, 558.2, 101.2)),
    "c_big_arrow1": (365, (120.0, 209.6, 143.0, 226.7), (120.0, 212.1, 130.1, 224.5)),
    "c_big_arrow2": (365, (220.2, 165.8, 238.6, 179.5), (228.5, 167.1, 238.6, 178.5)),
    "c_big_arrow3": (365, (534.3, 233.7, 557.3, 250.9), (534.3, 236.3, 544.4, 248.7)),
}
for name, (xref, box, want) in CUT.items():
    im = get(xref)
    w, h = im.size
    sx, sy = w / (box[2] - box[0]), h / (box[3] - box[1])
    crop = im.crop((round((want[0] - box[0]) * sx), round((want[1] - box[1]) * sy),
                    round((want[2] - box[0]) * sx), round((want[3] - box[1]) * sy)))
    save(crop, f"{name}.png", 360)
