"""List offline icon names or copy SVG/PDF pairs into a new directory."""

import argparse
import re
from pathlib import Path
from zipfile import ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Exact icon stems from --list")
    parser.add_argument("--list", action="store_true", help="Show all available variants")
    parser.add_argument("--out", type=Path, help="New folder for the marks and credits")
    args = parser.parse_args()
    bundle = Path(__file__).resolve().parents[1] / "assets" / "icons.zip"
    with ZipFile(bundle) as archive:
        available = {
            match.group(1)
            for member in archive.namelist()
            if (match := re.fullmatch(r"icons/svg/([a-z0-9-]+)\.svg", member))
        }
        if args.list:
            print("\n".join(sorted(available)))
            return
        if not args.names or not args.out:
            parser.error("Choose names with --list and specify --out for a new folder")
        unknown = sorted(set(args.names) - available)
        if unknown:
            parser.error("Unknown icon(s) " + ", ".join(unknown) + ". See --list.")
        if args.out.exists():
            parser.error("Choose a new folder to preserve existing artwork")
        files = {name: archive.read("icons/" + name) for name in ("LICENSE", "NOTICE.md")}
        for name in dict.fromkeys(args.names):
            for fmt in ("svg", "pdf"):
                files[f"{name}.{fmt}"] = archive.read(f"icons/{fmt}/{name}.{fmt}")
    args.out.mkdir(parents=True)
    for name, data in files.items():
        (args.out / name).write_bytes(data)
    print(f"Saved {len(set(args.names))} icon pairs to {args.out}")


if __name__ == "__main__":
    main()
