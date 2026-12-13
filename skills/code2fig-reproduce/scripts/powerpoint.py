# /// script
# requires-python = ">=3.11"
# dependencies = ["python-pptx>=1.0.2,<2", "pymupdf>=1.25,<2", "lxml>=5"]
# ///
"""Convert a single-figure PDF to native PowerPoint text, paths and placed pictures.

Use the PDF as the fidelity master. Review the exported slide for type and mask
differences. No software is installed globally and no document leaves the machine.
"""

import argparse
import math
import re
import shutil
import subprocess
import tempfile
import unicodedata
from collections import Counter
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import pymupdf as fitz
from pptx import Presentation
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Pt


def unit(v):
    return round(v * 12700)


def paint(color, alpha=1):
    if color is None:
        return "<a:noFill/>"
    rgb = "".join(f"{min(255, max(0, round(255 * c))):02X}" for c in color)
    return f'<a:solidFill><a:srgbClr val="{rgb}"><a:alpha val="{round(alpha * 100000)}"/></a:srgbClr></a:solidFill>'


def custom(d, num):
    """Keep line joins, closed paths and Bézier control points editable."""
    rect = d["rect"]
    w = max(1, unit(rect.width))
    h = max(1, unit(rect.height))

    def point(q):
        return f'<a:pt x="{unit(q.x - rect.x0)}" y="{unit(q.y - rect.y0)}"/>'

    def move(q, first):
        op = "moveTo" if first else "lnTo"
        return f"<a:{op}>{point(q)}</a:{op}>"

    paths = []
    last = None
    for op, *args in d["items"]:
        if op in ("re", "qu"):
            q = args[0]
            pts = [q.tl, q.tr, q.br, q.bl] if op == "re" else [q.ul, q.ur, q.lr, q.ll]
            if op == "re" and args[1] < 0:
                pts.reverse()
            paths.extend(move(v, j == 0) for j, v in enumerate(pts))
            paths.append("<a:close/>")
            last = None
        elif op in ("l", "c"):
            if last is None or abs(last - args[0]) > 0.002:
                paths.append(move(args[0], True))
            if op == "c":
                paths.append(
                    "<a:cubicBezTo>" + "".join(point(v) for v in args[1:]) + "</a:cubicBezTo>"
                )
            else:
                paths.append(move(args[1], False))
            last = args[-1]
        else:
            raise ValueError(f"Unknown vector segment {op}")
    if not paths:
        return None
    if d["closePath"] and last is not None:
        paths.append("<a:close/>")
    fill = paint(d.get("fill"), d.get("fill_opacity", 1))
    edge = paint(d.get("color"), d.get("stroke_opacity", 1))
    size = d.get("width") or 0.35
    dash = ""
    pieces = re.search(r"\[([^]]*)\]", d.get("dashes") or "")
    if pieces and pieces[1].strip():
        lengths = [max(1, round(100000 * float(a) / size)) for a in pieces[1].split()]
        if len(lengths) % 2:
            lengths *= 2
        dash = (
            "<a:custDash>"
            + "".join(f'<a:ds d="{a}" sp="{b}"/>' for a, b in zip(lengths[::2], lengths[1::2]))
            + "</a:custDash>"
        )
    join = "<a:round/>" if d.get("lineJoin") == 1 else '<a:miter lim="800000"/>'
    cap = "rnd" if (d.get("lineCap") or [0])[0] == 1 else "flat"
    xml = f"""<p:sp {nsdecls("a", "p")}><p:nvSpPr><p:cNvPr id="{num}" name="Path {num}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
    <p:spPr><a:xfrm><a:off x="{unit(rect.x0)}" y="{unit(rect.y0)}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>
    <a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="l" t="t" r="r" b="b"/>
    <a:pathLst><a:path w="{w}" h="{h}">{"".join(paths)}</a:path></a:pathLst></a:custGeom>
    {fill}<a:ln w="{unit(size)}" cap="{cap}">{edge}{dash}{join}</a:ln></p:spPr></p:sp>"""
    return parse_xml(xml)


def family(name):
    s = name.casefold()
    if "times" in s:
        return "Times New Roman"
    if "graphik" in s:
        return "Arial"
    if "helvetica" in s:
        return "Helvetica Neue"
    if "mono" in s or "code" in s or "courier" in s:
        return "Courier New"
    if "dejavusans" in s:
        return "DejaVu Sans"
    if "dejavuserif" in s:
        return "DejaVu Serif"
    if "serif" in s or "stix" in s:
        return "Times New Roman"
    return "Arial"


def textbox(line, num, width, stats):
    spans = line["spans"]
    text = "".join(s["text"] for s in spans)
    if not text.strip():
        return None
    direction = line["dir"]
    angle = math.degrees(math.atan2(direction[1], direction[0]))
    size = max(s["size"] for s in spans)
    baseline = next(s["origin"][1] for s in spans if abs(s["size"] - size) < 0.01)
    x = spans[0]["origin"][0]
    y = baseline - 0.80 * size
    length = min(width - x, max(1, line["bbox"][2] - x) + size * 0.65)
    if abs(angle) > 0.01:
        b = fitz.Rect(line["bbox"])
        length = math.hypot(b.width * direction[0], b.height * direction[1]) + size * 0.35
        x = (b.x0 + b.x1 - length) / 2
        y = (b.y0 + b.y1 - size) / 2
    xml = []
    for span in spans:
        font = family(span["font"])
        if any(c in span["text"] for c in "ﬀﬁﬂﬃﬄ"):
            font = "DejaVu Sans"
            stats[span["font"] + " (ligature)"] = font
        else:
            stats[span["font"]] = font
        bold = int(bool(span["flags"] & 16))
        italic = int(bool(span["flags"] & 2))
        shift = 0 if abs(angle) > 0.01 else round((baseline - span["origin"][1]) * 100000 / size)
        fs = span["size"]
        if shift and span["size"] < size * 0.85:
            fs = span["size"] / 0.65
        # Match the advance of a missing font without enlarging its vertical metrics.
        spacing = 0
        if "graphik" in span["font"].lower() and len(span["text"]) > 1 and font == "Arial":
            target = span["bbox"][2] - span["bbox"][0]
            actual = fitz.get_text_length(
                span["text"], fontname="hebo" if bold else "helv", fontsize=span["size"]
            )
            spacing = round(100 * (target - actual) / len(span["text"]))
        xml.append(f"""<a:r><a:rPr lang="en-US" spc="{spacing}" sz="{max(100, round(fs * 100))}" b="{bold}" i="{italic}" baseline="{shift}">
            <a:solidFill><a:srgbClr val="{span["color"]:06X}"/></a:solidFill><a:latin typeface="{font}"/>
            <a:ea typeface="{font}"/></a:rPr><a:t>{escape(span["text"])}</a:t></a:r>""")
    return parse_xml(f"""<p:sp {nsdecls("a", "p")}><p:nvSpPr><p:cNvPr id="{num}" name="Label {num}"/>
    <p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm rot="{round(angle * 60000)}">
    <a:off x="{unit(x)}" y="{unit(y)}"/><a:ext cx="{max(1, unit(length))}" cy="{unit(size)}"/></a:xfrm>
    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>
    <p:txBody><a:bodyPr wrap="none" lIns="0" rIns="0" tIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr>
    <a:lstStyle/><a:p><a:pPr algn="l"><a:lnSpc><a:spcPts val="{round(size * 100)}"/></a:lnSpc></a:pPr>
    {"".join(xml)}</a:p></p:txBody></p:sp>""")


def normalize(s):
    return "".join(unicodedata.normalize("NFKC", s).split())


def convert(source, out):
    with fitz.open(source) as doc:
        if len(doc) != 1:
            raise ValueError("Use one cropped paper figure at a time")
        pg = doc[0]
        w, h = pg.rect.width, pg.rect.height
        if not (72 <= w <= 4032 and 72 <= h <= 4032):
            raise ValueError(
                "PowerPoint requires each page dimension to be between 1 and 56 inches"
            )
        info = pg.get_text("dict", flags=fitz.TEXTFLAGS_DICT)
        labels = [line for b in info["blocks"] if b["type"] == 0 for line in b["lines"]]
        if not labels:
            raise ValueError("No live type. Rebuild labels first instead of flattening the slide.")
        deck = Presentation()
        deck.slide_width = Pt(w)
        deck.slide_height = Pt(h)
        deck.core_properties.author = ""
        deck.core_properties.last_modified_by = ""
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        tree = slide.shapes._spTree
        fonts = {}
        shapes = Counter()
        paint_order = []
        alphas = {}
        clips = []
        for d in pg.get_drawings(extended=True):
            level = d.get("level", 0)
            alphas = {i: a for i, a in alphas.items() if i < level}
            if d["type"] == "group":
                alphas[level] = d["opacity"]
            elif d["type"] == "clip":
                clips.append(d)
            else:
                for key in ("fill_opacity", "stroke_opacity"):
                    if d.get(key) is not None:
                        d[key] *= math.prod(alphas.values())
                paint_order.append((d["seqno"], "path", d))
        pics = [b for b in info["blocks"] if b["type"] == 1]
        indices = [
            (i, typ)
            for i, (typ, *_) in enumerate(pg.get_bboxlog())
            if typ in ("fill-image", "fill-shade")
        ]
        if len(indices) != len(pics):
            indices = [entry for entry in indices if entry[1] == "fill-image"]
        if len(indices) != len(pics):
            raise ValueError("Image masks require manual layer ordering")
        for (idx, kind), pic in zip(indices, pics):
            if kind == "fill-shade":
                # A gradient clipped to an arrow must not turn into a solid rectangle.
                box = fitz.Rect(pic["bbox"])
                clip = next(
                    (
                        d
                        for d in clips
                        if d.get("items")
                        and abs(d["scissor"].x0 + d["scissor"].x1 - box.x0 - box.x1) < 0.2
                        and abs(d["scissor"].y0 + d["scissor"].y1 - box.y0 - box.y1) < 0.2
                        and max(abs(a - b) for a, b in zip(d["scissor"], box)) < 10.2
                    ),
                    None,
                )
                if clip:
                    pixels = fitz.Pixmap(pic["image"])
                    rgb = tuple(
                        c / 255 for c in pixels.pixel(pixels.width - 1, pixels.height // 2)[:3]
                    )
                    path = clip["items"]
                    closed = len(path) > 1 or clip.get("closePath")
                    shape = {
                        "items": path,
                        "rect": box,
                        "closePath": closed,
                        "width": 0.9,
                        "fill": rgb if closed else None,
                        "color": None if closed else rgb,
                    }
                    paint_order.append((idx, "path", shape))
                    continue
            paint_order.append((idx, "image", pic))
        for order, kind, obj in sorted(paint_order, key=lambda item: item[0]):
            if kind == "path":
                node = custom(obj, 2 + sum(shapes.values()))
                if node is not None:
                    tree.append(node)
                    shapes["paths"] += 1
            else:
                bounds = fitz.Rect(obj["bbox"])
                if bounds.get_area() > 0.90 * w * h:
                    raise ValueError("A page-sized image needs a separate manual reconstruction")
                data = obj["image"]
                if obj.get("mask"):
                    pix = fitz.Pixmap(data)
                    if pix.alpha:
                        pix = fitz.Pixmap(pix, 0)
                    data = fitz.Pixmap(pix, fitz.Pixmap(obj["mask"])).tobytes("png")
                elif obj["ext"] not in ["png", "jpeg", "jpg", "bmp", "tif", "tiff"]:
                    data = fitz.Pixmap(data).tobytes("png")
                slide.shapes.add_picture(
                    BytesIO(data), Pt(bounds.x0), Pt(bounds.y0), Pt(bounds.width), Pt(bounds.height)
                )
                shapes["pictures"] += 1
        for i, line in enumerate(labels):
            node = textbox(line, 800000 + i, w, fonts)
            if node is not None:
                tree.append(node)
                shapes["labels"] += 1
        deck.save(out)
        saved = Presentation(out)
        assert len(saved.slides) == 1
        ids = [s.shape_id for s in saved.slides[0].shapes]
        assert len(set(ids)) == len(ids)
        text = "".join(s.text for s in saved.slides[0].shapes if s.has_text_frame)
        if normalize(text) != normalize(pg.get_text()):
            raise ValueError("The PDF and the saved PowerPoint have different text")
        return shapes, fonts, w, h


def render(deck):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        profile = (Path(tmp) / "profile").as_uri()
        subprocess.run(
            [
                exe,
                f"-env:UserInstallation={profile}",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                tmp,
                str(deck.resolve()),
            ],
            check=True,
            timeout=180,
            capture_output=True,
        )
        result = deck.with_name(deck.stem + "_print.pdf")
        shutil.copyfile(Path(tmp) / deck.with_suffix(".pdf").name, result)
        return result


def audit(source, deck, proof, stats, fonts, w, h):
    """Record editability and rendering exceptions without declaring visual approval."""
    import hashlib

    out = deck.with_name(deck.stem + "_QA.md")
    target = "Print export was not requested. Render the slide before accepting it."
    review = "Not rendered. Manual comparison pending."
    more = ""
    if proof:
        with fitz.open(source) as a, fitz.open(proof) as b:
            if len(b) != 1:
                raise ValueError("Expected one printed page")
            p = b[0]
            if max(abs(w - p.rect.width), abs(h - p.rect.height)) > 0.1:
                raise ValueError("Paper size changed")
            equal = normalize(a[0].get_text()) == normalize(p.get_text())
            beyond = sum(not p.rect.contains(fitz.Rect(v[:4])) for v in p.get_text("words"))
            target = f"One page. Whitespace-normalized text equal: {equal}. Words outside the page: {beyond}."
            preview = deck.with_name(deck.stem + "_compare.pdf")
            scale = min(1, 900 / max(w, h))
            with fitz.open() as pair:
                view = pair.new_page(width=w * scale * 2 + 36, height=h * scale + 40)
                for j, (src, label) in enumerate([(a, "PDF"), (b, "PowerPoint print")]):
                    x = 12 + j * (w * scale + 12)
                    view.insert_text((x, 17), label, fontsize=10)
                    view.show_pdf_page(fitz.Rect(x, 25, x + w * scale, 25 + h * scale), src, 0)
                pair.save(preview, garbage=4, deflate=True)
            review = f"Inspect [{preview.name}]({preview.name}) at matched zoom. Rasterization and font substitutions can change the rendering."
            more = (
                "Print fonts: "
                + ", ".join(sorted({f[3].split("+")[-1] for f in p.get_fonts()}))
                + "."
            )
    kind = "mixed" if stats["pictures"] else "digital"
    qa = f"""# Conversion QA

- Source: {source.name} ({hashlib.sha256(source.read_bytes()).hexdigest()[:12]})
- Slides/pages: 1 / 1
- Page size/aspect ratio: {w:.3f} × {h:.3f} pt, {w / h:.4f}
- Page types: {kind} 1
- Editability: {"hybrid" if stats["pictures"] else "native"} 1, flattened 0. {stats["labels"]} editable text boxes and {stats["paths"]} native paths.
- Text verification: reopened the saved PPTX and compared all characters after Unicode and whitespace normalization.
- Visual verification: {review}
- Print PDF verification: {target}

## Exceptions and manual review

| Page | Severity | Issue | What was retained or changed | Recommended action |
|---:|---|---|---|---|
| 1 | Review | Font metrics and transparency | PowerPoint remaps PDF fonts and some graphics effects | Compare labels, arrows and masks at high zoom |

## Fonts and substitutions

| Source font | Output font | Pages | Effect |
|---|---|---|---|
"""
    for src, dst in fonts.items():
        qa += f"| {src} | {dst} | 1 | Font advances may differ |\n"
    qa += (
        "\n"
        + more
        + "\n\n## Non-editable elements\n\n| Page | Element | Reason |\n|---:|---|---|\n"
    )
    qa += (
        f"| 1 | {stats['pictures']} placed pictures | Individual embedded images retain their original pixels |\n"
        if stats["pictures"]
        else "No placed pictures.\n"
    )
    out.write_text(qa, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--render", action="store_true", help="Use LibreOffice for a local print check")
    args = ap.parse_args()
    deck = args.out or args.source.with_suffix(".pptx")
    if deck.suffix.lower() != ".pptx":
        ap.error("Use a .pptx destination")
    if any(
        deck.with_name(deck.stem + tail).exists()
        for tail in [".pptx", "_QA.md", "_print.pdf", "_compare.pdf"]
    ):
        ap.error("Choose a new PPTX filename to preserve existing edits")
    stats, fonts, w, h = convert(args.source, deck)
    print(deck, dict(stats), fonts)
    proof = None
    if args.render:
        proof = render(deck)
        if proof is None:
            audit(args.source, deck, None, stats, fonts, w, h)
            raise SystemExit("PPTX created. No LibreOffice executable available for rendering.")
        with fitz.open(proof) as doc:
            if len(doc) != 1:
                raise ValueError("Unexpected page count")
            print(proof, doc[0].rect)
    audit(args.source, deck, proof, stats, fonts, w, h)


if __name__ == "__main__":
    main()
