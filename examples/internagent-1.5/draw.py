# /// script
# requires-python = ">=3.11"
# dependencies = ["pikepdf>=10,<11", "pymupdf>=1.25,<2"]
# ///
"""Draw this figure with uv run draw.py. No source paper or installed fonts required."""
from pathlib import Path
from decimal import Decimal
import json
import zipfile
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


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    # A checkout stores the same editable files inside the download package.
    package = folder / "rebuild.zip"
    required = ("scene.json", "resources.pdf", "inventory.json")
    if package.is_file():
        with zipfile.ZipFile(package) as archive:
            for name in required:
                dest = folder / name
                if not dest.exists():
                    data = archive.read("internagent-1.5/" + name)
                    with dest.open("xb") as out:
                        out.write(data)
    if not all((folder / f).is_file() for f in required[:2]):
        raise SystemExit("Download and unpack the complete figure ZIP beside draw.py.")
    rebuild(folder)
    print(folder / "figure.pdf")
