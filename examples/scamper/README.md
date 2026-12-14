# SCAMPER · Fig. 1 · Four training stages

SCAMPER · 图 1 · 四个训练阶段

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/scamper.webp"><img src="../../assets/ref/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/scamper)

Unzip, open the `scamper/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 297 paths · 4 image placements

- Embedded fonts or glyphs · F42, Helvetica, Helvetica-Bold, TimesNewRomanPS-BoldItalicMT, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 3.39, 3.59, 4.07, 4.39, 4.4, 4.43, 4.46, 4.47, 4.63, 4.65 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit `SHAPES` for panels, boxes, bars and arrows, `TEXTS` for labels, `MATHS` for symbols.

## Source

Sirbu et al. *A latent control model for realistic rodent motion*. arXiv, 2026. Figure 1. [Paper](https://arxiv.org/abs/2610.27279)

## Differences from the original

- All text in the paper figure is outlined glyphs. Words are live text in Helvetica, fitted to the measured widths. Math is set one glyph at a time in Times and STIX, positioned on the measured glyph boxes; typeface shapes differ from Computer Modern.
- The mocap strip (panel 1) and the four rendered rodents are empty grey frames labelled "photo".
- The JAX logo is a simplified redraw. The MuJoCo banner is a two-colour gradient rectangle with live text.
- The crop excludes the caption; page size is 406 x 352.4 pt.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
