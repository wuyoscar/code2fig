# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf==1.28.0", "pikepdf>=10,<11"]
# ///
"""Run trusted gallery packages from empty directories with uv run tests/check_packages.py."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
CHECKS = json.loads((ROOT / "assets/rebuilt/checks.json").read_text())["figures"]


def digest(page, edge):
    scale = edge / max(page.rect.width, page.rect.height)
    pixels = page.get_pixmap(matrix=pdf.Matrix(scale, scale), alpha=False)
    return hashlib.sha256(pixels.samples_mv).hexdigest()


def check(example):
    slug = example.name
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        with ZipFile(example / "rebuild.zip") as archive:
            for name in ("draw.py", "resources.pdf", "scene.json", "inventory.json"):
                (folder / name).write_bytes(archive.read(f"{slug}/{name}"))
        with pdf.open(folder / "resources.pdf") as resources:
            page = resources[0]
            assert not (page.get_text() or page.get_drawings() or page.get_image_info()), slug
        subprocess.run([sys.executable, "draw.py"], cwd=folder, check=True)
        with pdf.open(folder / "figure.pdf") as output:
            assert len(output) == 1, slug
            page = output[0]
            inventory = json.loads((folder / "inventory.json").read_text())
            assert list(page.rect) == inventory["bounds"], slug
            hashes = [digest(page, edge) for edge in (900, 2200)]
            if slug in CHECKS:
                assert (example / "draw.py").read_bytes() == (folder / "draw.py").read_bytes(), slug
                expected = [row[2] for row in CHECKS[slug]["rgb"]]
            else:
                with pdf.open(example / "figure.pdf") as reference:
                    expected = [digest(reference[0], edge) for edge in (900, 2200)]
            assert hashes == expected, slug
        print(f"{slug} OK")


if __name__ == "__main__":
    for example in sorted((ROOT / "examples").iterdir()):
        if (example / "rebuild.zip").exists():  # bitmap originals ship a redraw only
            check(example)
