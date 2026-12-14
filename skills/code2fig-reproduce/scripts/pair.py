# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Compare two standalone figures at equal width without flattening PDF content."""

import argparse
from pathlib import Path

import pymupdf as pdf


def read(path):
    d = pdf.open(path)
    if len(d) != 1:
        raise ValueError("Supply a single figure rather than a complete paper")
    if d.is_pdf:
        return d
    data = d.convert_to_pdf()
    d.close()
    return pdf.open("pdf", data)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("reference", type=Path)
    ap.add_argument("drawing", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--force", action="store_true", help="Replace an existing comparison, e.g. after each rerender")
    args = ap.parse_args()
    if args.out.suffix.lower() != ".pdf":
        ap.error("--out must end in .pdf")
    if args.out.exists() and not args.force:
        ap.error(f"{args.out} exists. Pass --force to replace it, or a stale comparison will hide your latest render")
    with read(args.reference) as a, read(args.drawing) as b, pdf.open() as out:
        width = min(800, 1400 / max(d[0].rect.height / d[0].rect.width for d in (a, b)))
        heights = [width * d[0].rect.height / d[0].rect.width for d in (a, b)]
        view = out.new_page(width=width * 2 + 36, height=max(heights) + 40)
        for i, (doc, label) in enumerate([(a, "Reference"), (b, "Drawing")]):
            x = 12 + i * (width + 12)
            view.insert_text((x, 17), label, fontsize=10)
            view.show_pdf_page(pdf.Rect(x, 25, x + width, 25 + heights[i]), doc, 0)
        out.save(args.out, garbage=4, deflate=True)


if __name__ == "__main__":
    main()
