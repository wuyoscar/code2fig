# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Measure the drawing style of a vector figure PDF: type, strokes, corners, colour, images.

    uv run scripts/style.py reference.pdf [more.pdf ...] [--width 7] [--json]

Sizes print at --width inches (default: the PDF's own width). Ratios do not depend on it.
Compare the numbers with references/patterns.md and with your own draft.
"""
import argparse, colorsys, json, re, statistics as st
from collections import Counter
import pymupdf


def family(name):
    n = re.sub(r"^[A-Z]{6}\+", "", name)
    return re.split(r"[-,]", n)[0].replace("PSMT", "").replace("MT", "")


def corner(d):
    """Median corner radius of a rounded rectangle path (4 curves, at most 4 lines)."""
    items = d["items"]
    curves = [i for i in items if i[0] == "c"]
    if len(curves) != 4 or len(items) > 8 or any(i[0] not in "lc" for i in items):
        return None
    return st.median(abs(c[1].x - c[4].x) for c in curves)


def measure(path, width_in):
    page = pymupdf.open(path)[0]
    W, H = page.rect.width, page.rect.height
    k = width_in * 72 / W if width_in else 1.0
    fams, sizes, colour = Counter(), Counter(), Counter()
    bold = total = 0
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for s in line["spans"]:
                n = len(s["text"].strip())
                if not n:
                    continue
                total += n
                fams[family(s["font"])] += n
                sizes[round(s["size"] * k * 2) / 2] += n
                bold += n * ("bold" in s["font"].lower() or bool(s["flags"] & 16))
                c = s["color"]
                rgb = ((c >> 16) & 255, (c >> 8) & 255, c & 255)
                colour["black" if max(rgb) < 40 else "grey" if max(rgb) - min(rgb) < 20 else "colour"] += n
    widths, radii, fills = [], [], []
    dashed = strokes = translucent = 0
    for d in page.get_drawings():
        if (d.get("fill_opacity") or 1) < 0.99 or (d.get("stroke_opacity") or 1) < 0.99:
            translucent += 1
        if d["type"] in ("s", "fs") and d.get("width"):
            strokes += 1
            widths.append(d["width"] * k)
            dashed += bool(d.get("dashes")) and not str(d["dashes"]).startswith("[] ")
        r = d["rect"]
        rad = corner(d)
        if rad and min(r.width, r.height) > 0:
            radii.append((rad * k, rad / min(r.width, r.height)))
        if d["type"] in ("f", "fs") and d.get("fill") and r.width * r.height * k * k > 400:
            fills.append((tuple(d["fill"][:3]), r.width * r.height))
    body = sizes.most_common(1)[0][0] if sizes else None
    big = Counter()
    for c, a in fills:
        big[tuple(round(x, 2) for x in c)] += a
    palette = []
    for c, _ in big.most_common(10):
        h, l, s = colorsys.rgb_to_hls(*c)
        palette.append({"hex": "#%02x%02x%02x" % tuple(round(x * 255) for x in c), "lightness": round(l, 2), "saturation": round(s, 2)})
    img = sum((pymupdf.Rect(i["bbox"]) & page.rect).get_area() for i in page.get_image_info())
    sw = st.median(widths) if widths else None
    return {
        "file": str(path), "size_in": [round(W * k / 72, 2), round(H * k / 72, 2)], "aspect": round(W / H, 2),
        "fonts": [(f, round(n / total, 2)) for f, n in fams.most_common(5)] if total else [],
        "body_pt": body, "smallest_pt": min(sizes) if sizes else None, "largest_pt": max(sizes) if sizes else None,
        "sizes_used": sorted(s for s, n in sizes.items() if n / max(total, 1) > 0.03),
        "largest_over_body": round(max(sizes) / body, 2) if body else None,
        "bold_share": round(bold / max(total, 1), 2),
        "text_colour": {a: round(b / max(total, 1), 2) for a, b in colour.most_common()},
        "stroke_pt": round(sw, 2) if sw else None, "stroke_over_body": round(sw / body, 3) if sw and body else None,
        "dashed_share": round(dashed / max(strokes, 1), 2),
        "corner_pt": round(st.median(r for r, _ in radii), 2) if radii else None,
        "corner_over_short_side": round(st.median(q for _, q in radii), 2) if radii else None,
        "translucent_shapes": translucent, "image_area_share": round(img / (W * H), 2),
        "large_fills": palette,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", nargs="+")
    ap.add_argument("--width", type=float, help="placement width in inches")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = [measure(p, a.width) for p in a.pdf]
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f"\n{r['file']}  {r['size_in'][0]} x {r['size_in'][1]} in")
            for key, v in r.items():
                if key not in ("file", "size_in", "large_fills"):
                    print(f"  {key:24} {v}")
            print("  large_fills             " + "  ".join(f"{p['hex']} L{p['lightness']} S{p['saturation']}" for p in r["large_fills"]))
