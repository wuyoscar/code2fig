# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Measure a newly drawn PDF at its intended placement width."""

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

import pymupdf as pdf


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "target", type=Path, help="A folder with figure.svg and figure.pdf, or a standalone PDF"
    )
    ap.add_argument("--width", type=float, default=7, help="Placement width in inches")
    args = ap.parse_args()
    if args.width <= 0:
        ap.error("Width must be positive")
    if args.target.is_dir():
        svg = ET.parse(args.target / "figure.svg").getroot()
        if not svg.findall(".//{*}text"):
            raise ValueError("No editable SVG labels")
        source = args.target / "figure.pdf"
    elif args.target.suffix.lower() == ".pdf":
        source = args.target
        print("PDF only. SVG editability was not checked.")
    else:
        ap.error("Expected a figure directory or a PDF file")
    with pdf.open(source) as doc:
        if len(doc) != 1:
            raise ValueError("Expected one page")
        page = doc[0]
        spans = [
            s
            for b in page.get_text("dict", flags=0, clip=pdf.INFINITE_RECT())["blocks"]
            for line in b.get("lines", [])
            for s in line["spans"]
            if s["text"].strip()
        ]
        if not spans:
            raise ValueError("No selectable PDF text")
        minimum = min(s["size"] for s in spans) * args.width * 72 / page.rect.width
        print(
            f"{args.target.name} · {len(spans)} text runs · {minimum:.2f} pt minimum at {args.width:g} in"
        )
        if any(not page.rect.contains(pdf.Rect(s["bbox"])) for s in spans):
            raise ValueError("Text extends off page")
        if any(f[2] == "Type3" for f in page.get_fonts()):
            raise ValueError("Type 3 font detected")
        if minimum < 6.2:
            raise SystemExit("Small type. Review at print size or reflow for a wider placement.")


if __name__ == "__main__":
    main()
