# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Compare standalone figures at equal width, with optional vector close-ups."""

import argparse
from pathlib import Path

import pymupdf as pdf


def read(path):
    source = pdf.open(path)
    if len(source) != 1:
        source.close()
        raise ValueError("Supply one isolated figure per input")
    if source.is_pdf:
        if source[0].rotation:
            source[0].remove_rotation()
        return source
    with source:
        return pdf.open("pdf", source.convert_to_pdf())


def add_pair(out, docs, cols=1, rows=1, col=0, row=0):
    # Both crops use fractions of page width. Leave unmatched height blank.
    heights = [doc[0].rect.height / doc[0].rect.width for doc in docs]
    height = max(heights)
    unit = min(800 * cols, 1400 * rows / height)
    w, h = unit / cols, height * unit / rows
    view = out.new_page(width=2 * w + 36, height=h + 40)
    detail = f"    Row {row + 1}, column {col + 1}" if cols * rows > 1 else ""
    for i, (doc, label) in enumerate(zip(docs, ("Reference", "Drawing"))):
        x = 12 + i * (w + 12)
        view.insert_text((x, 17), label + detail, fontsize=10)
        page = doc[0]
        size = page.rect.width
        clip = (
            pdf.Rect(
                size * col / cols,
                size * height * row / rows,
                size * (col + 1) / cols,
                size * height * (row + 1) / rows,
            )
            & page.rect
        )
        if not clip.is_empty:
            target = pdf.Rect(x, 25, x + w, 25 + unit * clip.height / size)
            view.show_pdf_page(target, doc, 0, clip=clip)


def exact_match(left, right):
    """Compare visible page geometry and pixels before fitting either page to a grid."""
    if left.rect != right.rect:
        print(f"Page bounds differ: {left.rect} vs {right.rect}")
        return False
    matched = True
    for edge in (900, 2200):
        scale = edge / max(left.rect.width, left.rect.height)
        matrix = pdf.Matrix(scale, scale)
        a, b = (page.get_pixmap(matrix=matrix, alpha=False) for page in (left, right))
        same = a.samples_mv == b.samples_mv
        print(f"PyMuPDF {pdf.VersionBind} {a.width} x {a.height} RGB equal: {same}")
        matched = matched and same
    return matched


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("reference", type=Path)
    ap.add_argument("drawing", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--grid", type=int, nargs=2, metavar=("COLUMNS", "ROWS"), default=(1, 1))
    ap.add_argument("--force", action="store_true", help="Refresh an existing comparison")
    ap.add_argument("--exact", action="store_true", help="Fail on different bounds or pixels")
    args = ap.parse_args()
    cols, rows = args.grid
    if min(cols, rows) < 1 or cols * rows > 100:
        ap.error("Choose a positive grid of at most 100 regions")
    if args.out.suffix.lower() != ".pdf":
        ap.error("--out must end in .pdf")
    if args.out.exists():
        if any(args.out.samefile(src) for src in (args.reference, args.drawing)):
            ap.error("The comparison cannot replace either input")
        if not args.force:
            ap.error("Choose a new file or use --force to refresh a previous comparison")
    with read(args.reference) as a, read(args.drawing) as b, pdf.open() as out:
        add_pair(out, (a, b))
        if cols * rows > 1:
            for row in range(rows):
                for col in range(cols):
                    add_pair(out, (a, b), cols, rows, col, row)
        out.save(args.out, garbage=4, deflate=True)
        if args.exact and not exact_match(a[0], b[0]):
            raise SystemExit(1)


if __name__ == "__main__":
    main()
