"""Build the README icon tiles and colour cards.

    python3 docs/readme_assets.py

Writes icons/tiles/<name>.svg (each mark on a transparent-checker tile),
assets/colors/<slug>.svg (one card per palette) and assets/colors/palettes.json.
Standard library only.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PALETTES = [
    ("browsergym", "BrowserGym", "Pipeline", ["#337E78", "#66A7C1", "#CBE1EA", "#FAF1D2", "#F0D67C"]),
    ("saver", "SAVER", "Categories", ["#247AAB", "#198672", "#C08927", "#B55080", "#7554A0"]),
    ("pearl-tokens", "PEARL", "Two groups", ["#3D69C2", "#839FD8", "#D4DEF2", "#DFA499", "#C55D48"]),
    ("airbench", "AIR-Bench", "Diverging", ["#7297CA", "#A8BFDE", "#C8D6EA", "#F9D6C1", "#EF9761"]),
    ("litmus", "LITMUS", "Modules", ["#52759B", "#83AC67", "#F3BE40", "#C05A56", "#B598C3"]),
    ("internagent", "InternAgent", "Layers", ["#2F6DB5", "#9FD2E8", "#CFCFEF", "#F0A8B8", "#F7D07A"]),
    ("cell-synergy", "Cell synergy", "Muted science", ["#4C72B0", "#7FC6C3", "#B8C6A3", "#E1B955", "#C97A7A"]),
    ("deepagent", "DeepAgent", "Two families", ["#0B3D91", "#794B9B", "#C1A9D5", "#A9D18E", "#548235"]),
    ("energy", "Energy", "Soft contrast", ["#5C869F", "#A2BAC8", "#EAEFF2", "#D9B3AC", "#BC796D"]),
    ("textgrad", "TextGrad", "Deep accents", ["#374E9D", "#B5D3EA", "#006D39", "#E62472", "#900F1D"]),
    ("safepro-stages", "SAFE-PRO", "Stages", ["#3A9555", "#A2CB7B", "#F8E39E", "#E6B074", "#CA4541"]),
    ("matinvent", "MatInvent", "Sequential", ["#0D0887", "#7E03A8", "#CC4778", "#F89540", "#F0F921"]),
]

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def ink(hexcode):
    r, g, b = (int(hexcode[i:i + 2], 16) for i in (1, 3, 5))
    return "#1F2328" if 0.299 * r + 0.587 * g + 0.114 * b > 150 else "#FFFFFF"


def card(name, use, colors):
    w, h, pad, gap = 420, 196, 18, 8
    sw = (w - 2 * pad - gap * (len(colors) - 1)) / len(colors)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{name} palette: {" ".join(colors)}">',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="#FFFFFF" stroke="#D0D7DE"/>',
        f'<text x="{pad}" y="34" font-family="{FONT}" font-size="17" font-weight="700" fill="#1F2328">{name}</text>',
        f'<text x="{w - pad}" y="34" text-anchor="end" font-family="{FONT}" font-size="13" fill="#59636E">{use}</text>',
    ]
    # gradient strip
    x = pad
    for c in colors:
        out.append(f'<rect x="{x:.1f}" y="48" width="{(w - 2 * pad) / len(colors) + 0.5:.1f}" height="10" fill="{c}"/>')
        x += (w - 2 * pad) / len(colors)
    for i, c in enumerate(colors):
        x = pad + i * (sw + gap)
        out.append(f'<rect x="{x:.1f}" y="68" width="{sw:.1f}" height="86" rx="8" fill="{c}" stroke="#00000014"/>')
        out.append(f'<text x="{x + sw / 2:.1f}" y="146" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="600" fill="{ink(c)}">{i + 1}</text>')
        out.append(f'<text x="{x + sw / 2:.1f}" y="178" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="#1F2328">{c}</text>')
    out.append("</svg>")
    return "\n".join(out)


def tile(svg_text, size=96, icon=56):
    inner = re.sub(r"<\?xml[^>]*>", "", svg_text).strip()
    vb = re.search(r'viewBox="([^"]+)"', inner)
    vb = vb.group(1) if vb else "0 0 24 24"
    _, _, vw, vh = (float(v) for v in vb.split())
    iw = icon if vw >= vh else icon * vw / vh
    ih = icon if vh >= vw else icon * vh / vw
    if vw / vh > 2.2:  # wordmarks: use the full width
        iw, ih = size - 16, (size - 16) * vh / vw
    inner = re.sub(r"<svg\b[^>]*?>", lambda m: re.sub(r'\s(width|height|x|y)="[^"]*"', "", m.group(0))[:-1]
                   + f' x="{(size - iw) / 2:.2f}" y="{(size - ih) / 2:.2f}" width="{iw:.2f}" height="{ih:.2f}">', inner, count=1)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
        '<defs><pattern id="chk" width="12" height="12" patternUnits="userSpaceOnUse">'
        '<rect width="12" height="12" fill="#FFFFFF"/><rect width="6" height="6" fill="#E6E9ED"/>'
        '<rect x="6" y="6" width="6" height="6" fill="#E6E9ED"/></pattern>'
        f'<clipPath id="r"><rect width="{size}" height="{size}" rx="12"/></clipPath></defs>'
        f'<rect width="{size}" height="{size}" fill="url(#chk)" clip-path="url(#r)"/>'
        f'{inner}</svg>'
    )


def main():
    cdir = ROOT / "assets/colors"
    cdir.mkdir(parents=True, exist_ok=True)
    for slug, name, use, colors in PALETTES:
        (cdir / f"{slug}.svg").write_text(card(name, use, colors))
    (cdir / "palettes.json").write_text(json.dumps(
        {s: {"name": n, "use": u, "colors": c} for s, n, u, c in PALETTES}, indent=2) + "\n")
    tdir = ROOT / "icons/tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    for f in sorted((ROOT / "icons/svg").glob("*.svg")):
        (tdir / f.name).write_text(tile(f.read_text()))
    print(f"{len(PALETTES)} palettes, {len(list(tdir.glob('*.svg')))} tiles")


if __name__ == "__main__":
    main()
