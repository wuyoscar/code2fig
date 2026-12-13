"""Make an independent working copy of a gallery script. No network access."""

import argparse
import zipfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("name", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    with zipfile.ZipFile(Path(__file__).resolve().parents[1] / "assets" / "templates.zip") as sf:
        available = sorted(
            p.removesuffix("/draw.py") for p in sf.namelist() if p.endswith("/draw.py")
        )
        if args.list:
            print("\n".join(available))
            return
        if args.name not in available or args.out is None:
            ap.error("Select a name from --list and give --out")
        source = sf.read(args.name + "/draw.py")
    if args.out.exists():
        ap.error("A new folder is required to preserve earlier work")
    args.out.mkdir(parents=True)
    (args.out / "draw.py").write_bytes(source)
    print("Edit", args.out / "draw.py", "then run it with uv run.")


if __name__ == "__main__":
    main()
