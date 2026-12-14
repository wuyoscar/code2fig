# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2", "pillow"]
# ///
"""Crop the bitmaps of the GUI-agent survey Fig. 1 (arXiv 2411.18279, page 2) into media/.

Optional: draw.py only needs the finished media/ folder. Usage: uv run crop_media.py paper.pdf
Large screenshots are limited to 600 px on the long side to keep the folder small.
"""
import io
import sys
from pathlib import Path

import pymupdf
from PIL import Image

XREFS = [535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 549, 550, 551, 552, 553, 554, 555, 556,
         557, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 586, 587]
out = Path(__file__).resolve().parent / "media"
out.mkdir(exist_ok=True)
doc = pymupdf.open(sys.argv[1])
for x in XREFS:
    info = doc.extract_image(x)
    im = Image.open(io.BytesIO(info["image"])).convert("RGB")
    if info.get("smask"):
        a = Image.open(io.BytesIO(doc.extract_image(info["smask"])["image"])).convert("L")
        im.putalpha(a.resize(im.size) if a.size != im.size else a)
    if max(im.size) > 600:
        im.thumbnail((600, 600), Image.LANCZOS)
    im.save(out / f"x{x}.png", optimize=True)
