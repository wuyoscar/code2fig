# SCAMPER · Fig. 1 · Four training stages

SCAMPER · 图 1 · 四个训练阶段

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/scamper.webp"><img src="../../assets/ref/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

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
