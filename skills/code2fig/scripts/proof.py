# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Check the final PDF and SVG. Optionally render a local side-by-side proof."""

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

import pymupdf as pdf


def render(path, page, crop):
    with pdf.open(path) as src:
        if page < 1 or page > len(src):
            raise ValueError(f"Choose a page from 1 to {len(src)}")
        p = src[page - 1]
        area = pdf.Rect(crop) if crop else p.rect
        if area.is_empty or not p.rect.contains(area):
            raise ValueError("The crop must fit inside the selected reference page")
        scale = min(1800 / area.width, 2250 / area.height)
        pix = p.get_pixmap(matrix=pdf.Matrix(scale, scale), clip=area, alpha=False)
        return pix.tobytes("png"), pix.height / pix.width


def proof(ref, result, out):
    with pdf.open() as sheet:
        h = 32 + min(900, max(ref[1], result[1]) * 720)
        page = sheet.new_page(width=1476, height=h)
        for i, (name, (data, ratio)) in enumerate([("Reference", ref), ("Rendered PDF", result)]):
            x = 12 + 732 * i
            page.insert_text((x, 17), name, fontsize=11, fontname="hebo")
            page.insert_image(pdf.Rect(x, 24, x + 720, 24 + min(900, 720 * ratio)), stream=data)
        page.get_pixmap(matrix=pdf.Matrix(1.8, 1.8), alpha=False).save(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--width", type=float, default=7, help="Placed width in inches")
    ap.add_argument("--reference", type=Path)
    ap.add_argument("--page", type=int, default=1)
    ap.add_argument("--crop", nargs=4, type=float, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    ap.add_argument("--out", type=Path, help="New PNG path outside the example")
    args = ap.parse_args()
    if bool(args.reference) != bool(args.out) or args.width <= 0:
        ap.error("Use a positive width. Provide --reference and --out together for comparison.")
    if args.out and (
        args.out.exists()
        or args.out.suffix.lower() != ".png"
        or args.out.resolve().is_relative_to(args.folder.resolve())
    ):
        ap.error("Choose a new .png path outside the example directory")
    svg = ET.parse(args.folder / "figure.svg").getroot()
    labels = svg.findall(".//{*}text")
    if not labels:
        raise SystemExit("No editable SVG labels")
    path = args.folder / "figure.pdf"
    issues = []
    with pdf.open(path) as doc:
        if len(doc) != 1:
            raise SystemExit("Expected a single PDF page")
        page = doc[0]
        spans = [
            s
            for b in page.get_text("dict", flags=0, clip=pdf.INFINITE_RECT())["blocks"]
            for line in b.get("lines", [])
            for s in line["spans"]
            if s["text"].strip()
        ]
        if not spans:
            raise SystemExit("No selectable PDF text")
        minimum = min(s["size"] for s in spans) * args.width * 72 / page.rect.width
        if minimum < 6.2:
            issues.append(f"Small type at {args.width:g} inches: {minimum:.2f} pt")
        if any(not page.rect.contains(pdf.Rect(s["bbox"])) for s in spans):
            issues.append("Text extends outside the page")
        if any(f[2] == "Type3" for f in page.get_fonts()):
            issues.append("Type 3 font detected")
        png = pdf.Pixmap(str(args.folder / "figure.png"))
        if abs(png.width / png.height - page.rect.width / page.rect.height) > 0.01:
            issues.append("PNG and PDF aspect ratios differ")
        print(
            f"{args.folder.name} · {len(labels)} SVG labels · {len(page.get_drawings())} paths · "
            f"{minimum:.2f} pt at {args.width:g} in · {png.width} × {png.height} px"
        )
    if args.reference:
        proof(render(args.reference, args.page, args.crop), render(path, 1, None), args.out)
        print(args.out)
    if issues:
        raise SystemExit("\n".join(issues))


if __name__ == "__main__":
    main()
