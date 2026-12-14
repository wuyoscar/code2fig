# /// script
# requires-python = ">=3.11"
# dependencies = ["pikepdf>=10,<11", "pymupdf>=1.25,<2"]
# ///
"""Turn one author-supplied vector diagram into editable drawing commands.

Use a standalone figure PDF, or name the exact Form XObject on a paper page.
The command list is generated locally. Keep the reference, assets and extracted
content private unless you have permission to redistribute those materials.
"""

from __future__ import annotations

import argparse
import json
import shutil
import tempfile
from collections import Counter
from decimal import Decimal
from pathlib import Path

import pikepdf as pdf

# Names instead of terse PDF operator codes in the editable representation.
OPS = {
    "q": "save",
    "Q": "restore",
    "cm": "matrix",
    "m": "move",
    "l": "line",
    "c": "cubic",
    "h": "close",
    "re": "rectangle",
    "S": "stroke",
    "f": "fill",
    "w": "line_width",
    "j": "join",
    "J": "cap",
    "M": "miter_limit",
    "d": "dash",
    "rg": "fill_rgb",
    "RG": "stroke_rgb",
    "k": "fill_cmyk",
    "K": "stroke_cmyk",
    "g": "fill_gray",
    "G": "stroke_gray",
    "BT": "begin_text",
    "ET": "end_text",
    "Tm": "text_matrix",
    "Td": "text_shift",
    "Tf": "font",
    "Tj": "text",
    "TJ": "spaced_text",
    "Tc": "tracking",
    "Tw": "word_space",
    "TL": "leading",
    "Tz": "text_scale",
    "Ts": "rise",
    "Tr": "text_mode",
    "W": "clip",
    "n": "end_path",
    "gs": "graphics_state",
    "Do": "paint_asset",
    "cs": "fill_space",
    "CS": "stroke_space",
    "scn": "fill_components",
    "SCN": "stroke_components",
    "sh": "shade",
    "B": "fill_stroke",
}
OPS.update({"f*": "fill_even_odd", "B*": "fill_stroke_even_odd", "W*": "clip_even_odd"})
CODE = {v: k for k, v in OPS.items()}


def unpack(value):
    if isinstance(value, pdf.Array):
        return [unpack(v) for v in value]
    if isinstance(value, pdf.String):
        raw = bytes(value)
        # PDF strings can be glyph indices rather than Unicode text.
        if all(32 <= b < 127 for b in raw):
            return {"text": raw.decode("ascii")}
        return {"glyphs": raw.hex()}
    if isinstance(value, pdf.Name):
        return {"name": str(value)}
    if isinstance(value, Decimal):
        return {"decimal": str(value)}
    if isinstance(value, (int, bool)) or value is None:
        return value
    return {"object": value.unparse().hex()}


def encode(arg):
    """Serialize numeric tokens without losing sub-millionth transform components."""
    if isinstance(arg, list):
        return b"[" + b" ".join(encode(v) for v in arg) + b"]"
    if isinstance(arg, dict):
        kind, value = next(iter(arg.items()))
        if kind == "name":
            return pdf.Name(value).unparse()
        if kind == "text":
            return pdf.String(value.encode("ascii")).unparse()
        if kind == "glyphs":
            return pdf.String(bytes.fromhex(value)).unparse()
        if kind == "decimal":
            num = Decimal(value)
            if not num.is_finite() or abs(num.adjusted()) > 100:
                raise ValueError("Invalid coordinate")
            return format(num, "f").encode("ascii")
        if kind == "object":
            return pdf.Object.parse(bytes.fromhex(value)).unparse()
        raise ValueError(kind)
    if arg is None:
        return b"null"
    if isinstance(arg, bool):
        return b"true" if arg else b"false"
    if isinstance(arg, int):
        return str(arg).encode("ascii")
    if isinstance(arg, float):
        return encode({"decimal": str(arg)})
    raise ValueError("Invalid operand")


def placements(page, height):
    """Place top-level Form bounds in physical page coordinates, including nested cm transforms."""
    import pymupdf as fitz

    matrix = fitz.Matrix(1, 1)
    stack = []
    objects = page.resources.get("/XObject", {})
    for cmd in pdf.parse_content_stream(page):
        op = str(cmd.operator)
        if op == "q":
            stack.append(fitz.Matrix(matrix))
        elif op == "Q" and stack:
            matrix = stack.pop()
        elif op == "cm":
            matrix = fitz.Matrix(*map(float, cmd.operands)) * matrix
        elif op == "Do":
            key = str(cmd.operands[0])
            ob = objects.get(key)
            if ob is None or ob.get("/Subtype") != pdf.Name.Form:
                continue
            form = fitz.Matrix(*map(float, ob.get("/Matrix", [1, 0, 0, 1, 0, 0])))
            box = fitz.Rect(*map(float, ob.BBox)).normalize() * form * matrix
            yield key[1:], fitz.Rect(box.x0, height - box.y1, box.x1, height - box.y0)


def find_figure(src, identifier, only_page=None):
    """Resolve an unambiguous caption to the closest aligned vector figure above it."""
    import re

    import pymupdf as fitz

    candidates = []
    pattern = re.compile(
        r"^\s*(?:Figure|Fig\.?)\s*"
        + re.escape(identifier)
        + r"(?=\s*[:|\uff1a\n]|\.(?:\s|$)|[ \t]+[A-Z])",
        re.IGNORECASE,
    )
    with fitz.open(src) as doc, pdf.open(src) as source:
        pages = [only_page - 1] if only_page else range(len(doc))
        for index in pages:
            p = doc[index]
            if p.rotation or abs(p.cropbox.x0) > 0.1 or abs(p.cropbox.y0) > 0.1:
                continue
            captions = [b for b in p.get_text("blocks") if pattern.search(b[4])]
            if not captions:
                continue
            for key, box in placements(source.pages[index], p.rect.height):
                if box.width < 80 or box.height < 25 or box.get_area() > 0.8 * p.rect.get_area():
                    continue
                for caption in captions:
                    gap = caption[1] - box.y1
                    overlap = min(box.x1, caption[2]) - max(box.x0, caption[0])
                    if -8 <= gap <= 54 and overlap > 0.5 * min(box.width, caption[2] - caption[0]):
                        candidates.append((index + 1, key))
    hits = sorted(set(candidates))
    if len(hits) != 1:
        raise ValueError(
            f"Expected one native vector group for Fig. {identifier}, found {hits}. Inspect --list --page N. For bitmap-only sources use the manual drawing workflow."
        )
    return hits[0]


def canvas_for(src, number, form):
    page = src.pages[number - 1]
    src_obj = page if not form else page.Resources.XObject["/" + form.lstrip("/")]
    if form and src_obj.get("/Subtype") != pdf.Name.Form:
        raise ValueError(
            "The selection is an image. Request the vector source or draw it manually."
        )
    if form and list(src_obj.get("/Matrix", [1, 0, 0, 1, 0, 0])) != [1, 0, 0, 1, 0, 0]:
        raise ValueError("Resolve the source form matrix before choosing page bounds")
    if not form and (page.get("/Rotate", 0) or len(src.pages) != 1):
        raise ValueError("Choose a named figure form, or supply an upright single-figure PDF.")
    bbox = src_obj.BBox if form else page.cropbox
    x, y, u, v = map(float, bbox)
    bounds = [min(x, u), min(y, v), max(x, u), max(y, v)]
    out = pdf.Pdf.new()
    sheet = out.add_blank_page()
    sheet.MediaBox = pdf.Array(bounds)
    sheet.CropBox = pdf.Array(bounds)
    for key in ("/Resources", "/Group"):
        if key in src_obj:
            sheet.obj[key] = out.copy_foreign(src.make_indirect(src_obj[key]))
    if not form and "/Resources" not in src_obj:
        sheet.Resources = out.copy_foreign(src.make_indirect(page.resources))
    # The reference and reconstructed diagram have exactly the same native box.
    sheet.Contents = out.make_stream(src_obj.read_bytes() if form else page_bytes(page))
    return out


def page_bytes(page):
    data = page.Contents
    if isinstance(data, pdf.Array):
        return b"\n".join(o.read_bytes() for o in data)
    return data.read_bytes()


def layers(sheet):
    """Walk vector groups in paint order. Do not treat a form as an opaque image."""
    seen = set()

    def visit(obj, key):
        if obj.objgen in seen:
            return
        seen.add(obj.objgen)
        yield key, obj
        refs = obj.Resources.get("/XObject", {}) if "/Resources" in obj else {}
        for name in sorted(refs.keys()):
            other = refs[name]
            if other.get("/Subtype") == pdf.Name.Form:
                yield from visit(other, key + str(name))

    yield from visit(sheet, "page")


def extract(src, number, form, out):
    if out.exists():
        raise FileExistsError("Choose a new directory to protect edited commands")
    if number < 1:
        raise ValueError("Page numbers start at 1")
    with pdf.open(src) as doc:
        clean = canvas_for(doc, number, form)
    commands = {}
    stats = Counter()
    for name, obj in layers(clean.pages[0]):
        rows = []
        for item in pdf.parse_content_stream(obj):
            op = str(item.operator)
            if op == "INLINE IMAGE":
                raise ValueError("Inline image. Convert this asset to an image XObject first.")
            label = OPS.get(op, op)
            stats[label] += 1
            rows.append([label, *map(unpack, item.operands)])
        commands[name] = rows
    if not stats["text"] and not stats["spaced_text"] and stats["cubic"] + stats["line"] < 10:
        raise ValueError("No editable diagram found. A raster PDF is not a reconstruction.")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        d = Path(tmp) / "drawing"
        d.mkdir()
        clean.save(d / "reference.pdf")
        # Empty all drawing streams. This document only supplies native fonts,
        # image assets, transparency states and profiles. It renders blank.
        for name, obj in layers(clean.pages[0]):
            if name == "page":
                obj.Contents = clean.make_stream(b"")
            else:
                obj.write(b"")
        clean.save(d / "resources.pdf")
        with (d / "scene.json").open("w", encoding="utf8") as f:
            f.write("{\n")
            for n, (name, rows) in enumerate(commands.items()):
                if n:
                    f.write(",\n")
                f.write(json.dumps(name) + ": [\n")
                f.write(
                    ",\n".join(
                        json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows
                    )
                )
                f.write("\n]")
            f.write("\n}\n")
        (d / "inventory.json").write_text(json.dumps(stats, indent=2) + "\n")
        shutil.copyfile(__file__, d / "draw.py")
        rebuild(d)
        d.rename(out)
    print(f"{out} · {len(commands)} groups · {sum(stats.values())} commands")


def rebuild(folder):
    """Execute scene instructions. The reference PDF is never read here."""
    scene = json.loads((folder / "scene.json").read_text())
    with pdf.open(folder / "resources.pdf") as doc:
        for name, obj in layers(doc.pages[0]):
            data = []
            for op, *args in scene.pop(name):
                operator = CODE.get(op, op)
                if not operator or any(ch.isspace() for ch in operator):
                    raise ValueError("Invalid operator")
                data.append(b" ".join([*(encode(v) for v in args), operator.encode("ascii")]))
            stream = b"\n".join(data)
            if name == "page":
                obj.Contents = doc.make_stream(stream)
            else:
                obj.write(stream)
        if scene:
            raise ValueError(f"Unmatched groups: {list(scene)}")
        doc.save(folder / "figure.pdf", deterministic_id=True)


def comparison(folder):
    """Place the PDF pages side by side. Zooming retains their paths and live type."""
    import pymupdf as fitz

    with (
        fitz.open(folder / "reference.pdf") as left,
        fitz.open(folder / "figure.pdf") as right,
        fitz.open() as doc,
    ):
        scale = min(1, 1000 / max(left[0].rect.width, left[0].rect.height))
        w, h = left[0].rect.width * scale, left[0].rect.height * scale
        page = doc.new_page(width=2 * w + 36, height=h + 48)
        for i, (src, title) in enumerate([(left, "Reference"), (right, "Rebuilt")]):
            x = 12 + i * (w + 12)
            page.insert_text((x, 21), title, fontsize=11, fontname="hebo")
            page.show_pdf_page(fitz.Rect(x, 30, x + w, h + 30), src, 0)
        doc.save(folder / "compare.pdf", garbage=4, deflate=True)


def measure(folder, scales=(100, 216)):
    """Compare RGB samples and exact text. Never rescale one side to force a match."""
    import hashlib

    import pymupdf as fitz

    results = []
    with fitz.open(folder / "reference.pdf") as a, fitz.open(folder / "figure.pdf") as b:
        if len(a) != 1 or len(b) != 1 or a[0].rect != b[0].rect:
            raise ValueError("Page count or bounds differ")
        with fitz.open(folder / "resources.pdf") as resources:
            if (
                resources[0].get_text()
                or resources[0].get_drawings()
                or resources[0].get_image_info()
            ):
                raise ValueError("Resource page must render blank")
        match = a[0].get_text() == b[0].get_text()
        for dpi in scales:
            if not 1 <= dpi <= 1200:
                raise ValueError("DPI out of range")
            scale = min(dpi / 72, 6000 / max(a[0].rect.width, a[0].rect.height))
            args = {"matrix": fitz.Matrix(scale, scale), "alpha": False}
            l = a[0].get_pixmap(**args)
            r = b[0].get_pixmap(**args)
            lhash = hashlib.sha256(l.samples_mv).hexdigest()
            rhash = hashlib.sha256(r.samples_mv).hexdigest()
            results.append(
                {
                    "requested_dpi": dpi,
                    "actual_dpi": round(72 * scale, 3),
                    "width": l.width,
                    "height": l.height,
                    "reference_rgb_sha256": lhash,
                    "rebuilt_rgb_sha256": rhash,
                    "match": lhash == rhash,
                }
            )
            print(f"{l.width}×{l.height} · identical RGB {lhash == rhash} · identical text {match}")
        stats = {
            "size_points": list(b[0].rect),
            "paths": len(b[0].get_drawings()),
            "images": len(b[0].get_image_info()),
            "fonts": list(dict.fromkeys(f[3] for f in b[0].get_fonts())),
            "text_equal": match,
            "text_characters": len(b[0].get_text()),
            "checks": results,
            "scene_sha256": hashlib.sha256((folder / "scene.json").read_bytes()).hexdigest(),
            "equal": match and all(r["match"] for r in results),
        }
    (folder / "report.json").write_text(json.dumps(stats, indent=2) + "\n")
    lines = [
        "# Reconstruction report",
        "",
        "Reference and rebuild match at the tested scales."
        if stats["equal"]
        else "Differences detected. Inspect compare.pdf before using this figure.",
        "",
        "This reconstruction reuses the supplied fonts and embedded media. The script repaints the decoded commands in scene.json. The resource page itself is blank.",
        "",
        f"- {stats['paths']} paths and {stats['images']} image placements",
        f"- Extracted text equal: {match} ({stats['text_characters']} characters)",
        "- Fonts: " + ", ".join(stats["fonts"]),
        "",
        "| Render size | Effective dpi | RGB equal |",
        "|---|---:|---|",
    ]
    for r in results:
        lines.append(f"| {r['width']} × {r['height']} | {r['actual_dpi']} | {r['match']} |")
    lines += [
        "",
        "Review [the PDF pair](compare.pdf) at high zoom. If the reference has no selectable text, equal text is not evidence of editability. See report.json for the exact raster hashes.",
        "",
    ]
    (folder / "REPORT.md").write_text("\n".join(lines), encoding="utf8")
    return stats["equal"]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", nargs="?", type=Path, help="Standalone diagram or local paper PDF")
    ap.add_argument("--page", type=int, help="Physical page, one-based")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--figure", help="Printed figure identifier, e.g. 2, B.1 or 3a")
    mode.add_argument("--form", help="Exact vector form name from --list")
    ap.add_argument("--out", type=Path, help="New output directory")
    ap.add_argument("--list", action="store_true", help="Inspect a page before choosing a figure")
    ap.add_argument("--check", action="store_true", help="Require an exact reference match")
    ap.add_argument("--dpi", type=int, action="append", help="One or more custom check resolutions")
    args = ap.parse_args()
    if args.page is not None and args.page < 1:
        ap.error("Physical page numbers start at 1")
    if args.list:
        if not args.source:
            ap.error("Choose a source PDF")
        import pymupdf as fitz

        with fitz.open(args.source) as d, pdf.open(args.source) as doc:
            pos = (args.page or 1) - 1
            p = d[pos]
            for key, box in placements(doc.pages[pos], p.rect.height):
                print("Form", key, tuple(round(x, 2) for x in box))
            for image in p.get_image_info():
                print("Bitmap", image["width"], image["height"])
        return
    if args.source:
        if not args.out:
            ap.error("Use --out with a new folder")
        if args.figure:
            args.page, args.form = find_figure(args.source, args.figure, args.page)
            print("Selected", args.page, args.form)
        folder = args.out
        extract(args.source, args.page or 1, args.form, folder)
        provenance = {
            "page": args.page or 1,
            "figure": args.figure,
            "form": args.form,
            "resource_use": "native fonts and embedded assets",
        }
        (folder / "selection.json").write_text(json.dumps(provenance, indent=2) + "\n")
        (folder / "README.md").write_text(
            """# Editable PDF drawing

Run `uv run draw.py` here after editing `scene.json`. The original paper is not required.
Use `uv run draw.py --check` to demand exact agreement before making edits.

- Each JSON row names a drawing operation and its parameters. PDF coordinates use points, with transformations applied in order.
- Change a `text` string, `fill_rgb`, `stroke_rgb`, `dash`, or a path coordinate. Keep text strings inside the font's encoding and glyph coverage. Encoded glyph IDs are not Unicode.
- `resources.pdf` supplies fonts, embedded images and graphics states. Its drawing streams are blank. Keep this file with the script and scene.
- `figure.pdf` is rebuilt from the commands. `reference.pdf` is only used for comparison. `compare.pdf`, `REPORT.md` and `report.json` record differences.
- Treat the original, extracted resources, and content as private unless you have permission to distribute them.
""",
            encoding="utf8",
        )
    else:
        folder = args.out or Path(__file__).resolve().parent
        if not (folder / "scene.json").is_file():
            ap.error("Pass a PDF or run from an extracted drawing folder")
        rebuild(folder)
    if (folder / "reference.pdf").exists():
        comparison(folder)
        same = measure(folder, args.dpi or [100, 216])
        if (args.source or args.check) and not same:
            raise SystemExit(1)
    elif args.check:
        ap.error("Missing reference.pdf")


if __name__ == "__main__":
    main()
