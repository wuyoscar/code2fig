"""Copy a bundled example into a new directory for editing. No network access."""

import argparse
import re
import zipfile
from pathlib import Path

COMMANDS = {
    "draw.mjs": "node draw.mjs",
    "draw.tex": "pdflatex -no-shell-escape -jobname=tikz draw.tex",
    "draw.py": "uv run draw.py",
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("name", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    bundle = Path(__file__).resolve().parents[1] / "assets" / "templates.zip"
    with zipfile.ZipFile(bundle) as archive:
        entries = {}
        for path in archive.namelist():
            slug, _, filename = path.partition("/")
            if re.fullmatch(r"[a-z0-9-]+", slug) and filename in COMMANDS:
                entries.setdefault(slug, set()).add(filename)
        if args.list:
            print("\n".join(sorted(entries)))
            return
        if args.name not in entries or args.out is None:
            ap.error("Select a name from --list and give --out")
        if args.out.exists():
            ap.error("A new folder is required to preserve earlier work")
        files = entries[args.name]
        sources = {f: archive.read(f"{args.name}/{f}") for f in files}
        for path in archive.namelist():
            if re.fullmatch(re.escape(args.name) + r"/media/[a-z0-9-]+\.png", path):
                sources[path.split("/", 1)[1]] = archive.read(path)
    args.out.mkdir(parents=True)
    for filename, content in sources.items():
        target = args.out / filename
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(content)
    print("Working directory", args.out)
    for filename, command in COMMANDS.items():
        if filename in files and not (filename == "draw.py" and "draw.mjs" in files):
            print(command)


if __name__ == "__main__":
    main()
