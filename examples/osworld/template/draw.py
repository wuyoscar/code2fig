"""Compatibility entry point for older checkouts. The drawing lives in draw.mjs."""

import subprocess
from pathlib import Path

if __name__ == "__main__":
    script = Path(__file__).with_name("draw.mjs")
    if not script.is_file():
        raise SystemExit("Download examples/osworld/draw.mjs and run node draw.mjs.")
    subprocess.run(["node", str(script)], check=True)
