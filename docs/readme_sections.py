# /// script
# dependencies = ["pillow"]
# ///
"""Rewrite README images to light WebP files and rebuild the icon and colour sections.

    python3 docs/readme_assets.py && uv run docs/readme_sections.py

Each "original | rebuild" table becomes one stitched image: side by side on wide
screens, stacked on phones (<picture> with a max-width source). Needs cwebp on PATH
and a CJK-capable font for the Chinese labels.
"""
import json
import re, subprocess
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import importlib.util
spec = importlib.util.spec_from_file_location("ra", ROOT / "docs/readme_assets.py")
ra = importlib.util.module_from_spec(spec); spec.loader.exec_module(ra)


def thumb(src):
    rel = src[len("assets/"):]
    out = f"assets/thumb/{rel.rsplit('.', 1)[0]}.webp"
    dst, orig = ROOT / out, ROOT / src
    if not dst.exists() or dst.stat().st_mtime < orig.stat().st_mtime:
        dst.parent.mkdir(parents=True, exist_ok=True)
        width = "1400" if "overview" in src else "720"
        subprocess.run(["cwebp", "-quiet", "-q", "78", "-m", "6", "-resize", width, "0", str(orig), "-o", str(dst)], check=True)
    return out


def light_images(s):
    skip = ("assets/thumb/", "assets/badges/", "assets/colors/", "assets/pairs/", "icons/")
    def img(m):
        href, src = m.group(1), m.group(2)
        if src.startswith(skip) or src.endswith(".svg") or not (ROOT / src).exists():
            return m.group(0)
        t = thumb(src)
        if href.endswith(".pdf"):
            href = src  # open the full-size image, not the PDF viewer
        return m.group(0).replace(f'href="{m.group(1)}"', f'href="{href}"', 1).replace(f'src="{src}"', f'src="{t}"', 1)
    s = re.sub(r'<a href="([^"]+)"><img src="([^"]+)"', img, s)
    def md(m):
        alt, src, href = m.groups()
        if src.startswith("assets/thumb/") or not (ROOT / src).exists():
            return m.group(0)
        return f"[![{alt}]({thumb(src)})]({src if href.endswith('.pdf') else href})"
    s = re.sub(r'\[!\[([^\]]*)\]\((assets/[^)]+\.(?:webp|png))\)\]\(([^)]+)\)', md, s)
    return s.replace('src="assets/code2fig.gif"', 'src="assets/code2fig.webp"')

FONT_FILE = "/System/Library/Fonts/Hiragino Sans GB.ttc"


def original(src):
    """assets/thumb/x.webp -> the full-size file it was made from."""
    if not src.startswith("assets/thumb/"):
        return src
    stem = "assets/" + src[len("assets/thumb/"):].rsplit(".", 1)[0]
    for ext in (".png", ".webp", ".jpg"):
        if (ROOT / (stem + ext)).exists():
            return stem + ext
    return src


LOCALE = {lang: json.loads((ROOT / f"docs/locale/{lang}.json").read_text()) for lang in ("en", "zh")}


def T(zh, key):
    """README text for one language; Chinese strings live in docs/locale/zh.json."""
    return LOCALE["zh" if zh else "en"][key]


def stitch(left, right, labels, out_h, out_v, w=720):
    font = ImageFont.truetype(FONT_FILE, 22, index=1)
    ims = []
    for f in (left, right):
        im = Image.open(ROOT / f).convert("RGB")
        ims.append(im.resize((w, round(im.height * w / im.width)), Image.LANCZOS))
    bar, gap = 44, 28

    def label(d, x, y, text):
        d.rectangle([x, y, x + w - 1, y + bar - 1], fill="#F6F8FA")
        d.text((x + 14, y + bar / 2), text, font=font, fill="#1F2328", anchor="lm")

    hh = bar + max(i.height for i in ims)
    H = Image.new("RGB", (2 * w + gap, hh), "white"); d = ImageDraw.Draw(H)
    for k, (im, t) in enumerate(zip(ims, labels)):
        x = k * (w + gap); label(d, x, 0, t); H.paste(im, (x, bar))
    V = Image.new("RGB", (w, 2 * bar + ims[0].height + ims[1].height + gap), "white"); d = ImageDraw.Draw(V)
    y = 0
    for im, t in zip(ims, labels):
        label(d, 0, y, t); V.paste(im, (0, y + bar)); y += bar + im.height + gap
    (ROOT / out_h).parent.mkdir(parents=True, exist_ok=True)
    H.save(ROOT / out_h, "WEBP", quality=78, method=6)
    V.save(ROOT / out_v, "WEBP", quality=78, method=6)


PAIR = re.compile(r'<a id="pair-([^"]+)"></a>\n\n<table>\n<tr><th[^>]*>([^<]*)</th><th[^>]*>([^<]*)</th></tr>\n<tr>\n'
                  r'<td[^>]*><a href="([^"]+)"><img src="([^"]+)"[^>]*alt="([^"]*)"></a></td>\n'
                  r'<td[^>]*><a href="([^"]+)"><img src="([^"]+)"[^>]*alt="([^"]*)"></a></td>\n</tr>\n'
                  r'<tr><td colspan="2" align="center">(.*?)</td></tr>\n</table>')


def stitched_pairs(s, zh):
    lang = "zh" if zh else "en"
    def one(m):
        slug, l1, l2, lh, ls, la, rh, rs, ra_, cap = m.groups()
        h, v = f"assets/pairs/{slug}-{lang}.webp", f"assets/pairs/{slug}-{lang}-stacked.webp"
        stitch(original(ls), original(rs), (l1, l2), h, v)
        extra = (f' · <a href="{lh}">{T(zh, "original")}</a> · <a href="{rh}">{l2}</a>')
        cap = cap.replace("</sub>", extra + "</sub>", 1) if "</sub>" in cap else cap + f"<br><sub>{extra[3:]}</sub>"
        folder = re.search(r'href="(examples/[^"]+/)"', cap)
        target = folder.group(1) if folder else h
        return (f'<a id="pair-{slug}"></a>\n\n<p align="center"><a href="{target}"><picture>'
                f'<source media="(max-width: 700px)" srcset="{v}"><img src="{h}" width="100%" alt="{la} / {ra_}">'
                f'</picture></a><br>{cap}</p>')
    return PAIR.sub(one, s)


def icon_names():
    names, rows = {}, (ROOT / "icons/README.md").read_text()
    for name, cells in re.findall(r"^\| \*\*(.+?)\*\* \|(.*)$", rows, re.M):
        for f in re.findall(r"svg/([\w.-]+)\.svg", cells):
            names[f] = name
    return names


def brand_card(name, files):
    """One SVG card per brand: its variants on checker tiles, then the name."""
    w, h, t, gap = 150, 112, 44, 8
    n = len(files)
    x0 = (w - (n * t + (n - 1) * gap)) / 2
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{name}">',
             f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="#FFFFFF" stroke="#D0D7DE"/>']
    for i, f in enumerate(files):
        tile = ra.tile((ROOT / f"icons/svg/{f}.svg").read_text(), size=t, icon=28)
        tile = tile.replace('id="chk"', f'id="chk{i}"').replace("url(#chk)", f"url(#chk{i})").replace('id="r"', f'id="r{i}"').replace("url(#r)", f"url(#r{i})")
        parts.append(tile.replace("<svg ", f'<svg x="{x0 + i * (t + gap):.1f}" y="14" ', 1))
    parts.append(f'<text x="{w / 2}" y="84" text-anchor="middle" font-family="{ra.FONT}" font-size="13.5" font-weight="700" fill="#1F2328">{name}</text>')
    kinds = " · ".join("text" if f.endswith("-text") else "color" if f.endswith("-color") else "mono" for f in files)
    parts.append(f'<text x="{w / 2}" y="101" text-anchor="middle" font-family="{ra.FONT}" font-size="11" fill="#59636E">{kinds}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def icon_section(zh):
    names = icon_names()
    brands = {}
    for f, name in names.items():
        brands.setdefault(name, []).append(f)
    order = lambda f: (0 if f.endswith("-color") else 1 if not f.endswith("-text") else 2)
    cdir = ROOT / "icons/cards"
    cdir.mkdir(exist_ok=True)
    cards, rows = [], []
    for name, files in brands.items():
        files = sorted(set(files), key=order)
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        (cdir / f"{slug}.svg").write_text(brand_card(name, files))
        cards.append(f'<a href="icons/svg/{files[0]}.svg"><img src="icons/cards/{slug}.svg" width="150" alt="{name}"></a>')
        cell = lambda f: f'<a href="icons/svg/{f}.svg">SVG</a> · <a href="icons/pdf/{f}.pdf">PDF</a>'
        pick = lambda suf: next((f for f in files if (f.endswith(suf) if suf else not f.endswith(("-color", "-text")))), None)
        c, m, x = pick("-color"), pick(""), pick("-text")
        rows.append(f"| **{name}** | {cell(c) if c else '—'} | {cell(m) if m else '—'} |")
        if x:
            rows.append(f"| **{name}** {T(zh, "wordmark")} | — | {cell(x)} |")
    head = T(zh, "icon_table_head")
    summary = T(zh, "icon_table_summary")
    grid = ('<p align="center">\n' + "\n".join(cards) + "\n</p>\n\n"
            f"<details>\n<summary><b>{summary}</b></summary>\n\n{head}\n|---|---|---|\n" + "\n".join(rows) + "\n\n</details>")
    return grid, len(names), len(brands)


def color_section(zh):
    cards = "\n".join(f'<a href="examples/{s}/"><img src="assets/colors/{s}.svg" width="272" alt="{n} palette: {" ".join(c)}"></a>' for s, n, u, c in ra.PALETTES)
    head = T(zh, "colors_head")
    return f'<a id="colors"></a>\n\n{head}\n\n<p align="center">\n{cards}\n</p>\n\n'


for p, zh in (("README.md", False), ("README.zh.md", True)):
    s = stitched_pairs(light_images((ROOT / p).read_text()), zh)
    grid, n, b = icon_section(zh)
    head = T(zh, "icons_head")
    intro = T(zh, "icons_intro").format(n=n, b=b)
    links = T(zh, "icons_links")
    body = f"{head}\n\n{intro}\n\n{grid}\n\n{links}\n\n"
    s = re.sub(re.escape(head) + r"\n.*?(?=(?:<a id=\"colors\"></a>\n\n)?<a id=\"reproductions\"></a>)", lambda m: body + color_section(zh), s, count=1, flags=re.S)
    if '<a href="#colors">' not in s.split("<a id=\"install\">")[0]:
        s = re.sub(r'(<a href="#icons"><strong>[^<]+</strong></a> · )', r'\1<a href="#colors"><strong>' + T(zh, "colors_nav") + "</strong></a> · ", s, count=1)
    (ROOT / p).write_text(s)
    print(p, "ok")
