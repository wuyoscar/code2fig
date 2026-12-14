# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Record visible-area candidates for a measured redraw. Keep the JSON private."""

import argparse
import json
from pathlib import Path

import pymupdf as pdf


def measure(page, clip):
    """Keep geometry in unrotated page points, including paths crossing the crop."""
    paths = []
    for path in page.get_drawings():
        # MuPDF regards a horizontal or vertical line's centerline box as empty.
        # Expand only the hit test, never the coordinates of the drawing itself.
        pad = max(0.1, (path.get("width") or 0) / 2)
        bounds = path["rect"] + (-pad, -pad, pad, pad)
        if bounds.intersects(clip):
            paths.append(path)

    spans = []
    for block in page.get_text("dict", flags=0)["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if pdf.Rect(span["bbox"]).intersects(clip):
                    spans.append({**span, "direction": line["dir"]})
    images = [
        {key: item[key] for key in ("bbox", "width", "height", "transform")}
        for item in page.get_image_info()
        if pdf.Rect(item["bbox"]).intersects(clip)
    ]
    return {
        "page": page.number + 1,
        "coordinates": "unrotated PDF points from top left; subtract crop origin for local positions",
        "rotation": page.rotation,
        "crop": list(clip),
        "paths": paths,
        "text_runs": spans,
        "images": images,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--page", type=int, help="1-based page number for a paper")
    parser.add_argument("--clip", type=float, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--out", type=Path, required=True, help="New .json file")
    args = parser.parse_args()
    if args.out.suffix.lower() != ".json" or args.out.exists():
        parser.error("Choose a new JSON file")
    with pdf.open(args.pdf) as doc:
        if not doc.is_pdf or doc.needs_pass:
            parser.error("Supply an accessible PDF")
        if len(doc) > 1 and (args.page is None or args.clip is None):
            parser.error("For a paper, specify both --page and --clip to isolate the figure")
        number = 1 if args.page is None else args.page
        if not 1 <= number <= len(doc):
            parser.error("Page number out of range")
        page = doc[number - 1]
        bounds = page.rect * page.derotation_matrix
        clip = pdf.Rect(args.clip) if args.clip else bounds
        if clip.is_empty or not bounds.contains(clip):
            parser.error(f"Choose a nonempty rectangle inside {bounds}")
        result = measure(page, clip)
    data = json.dumps(result, default=list, ensure_ascii=False, allow_nan=False)
    with args.out.open("x", encoding="utf-8") as stream:
        stream.write(data + "\n")
    print(", ".join(f"{len(result[k])} {k}" for k in ("paths", "text_runs", "images")))
    if not result["text_runs"]:
        print("No selectable text. Check for outlined or rasterized labels.")


if __name__ == "__main__":
    main()
