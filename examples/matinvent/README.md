# MatInvent · Fig. 4 · Magnet design: target distribution, progress, examples

MatInvent · 图 4 · 磁体设计：目标分布、优化进程与示例结构

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/matinvent.webp"><img src="../../assets/ref/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found; without one the script writes `figure.svg` only). Edit the data lists at the top (`DENSITY`, `MARGINAL`, `POINTS`, `SERIES_*`, `BARS`, `TEXT`) to change plotted values and labels.

## Source

Chen et al. *Accelerating inverse materials design using generative diffusion models with reinforcement learning*. Nature Machine Intelligence, 2026. Figure 4. [Paper](https://www.nature.com/articles/s42256-026-01334-5)

## Differences from the original

- The four crystal-structure renderings in panel e are empty grey frames labelled "structure".
- Contours, marginal curves, scatter points, line series and axis geometry are the values read from the original vector drawing (contour and curve outlines simplified to 0.03 pt).
- The colour bar is a 13-stop vector gradient sampled from the original bitmap.
- Font: Arial in place of Graphik Naturel; text widths differ slightly.
- The overbar in the space group of the LiMn8FeO10 label is a combining macron and sits slightly off the original position.
- The figure crop excludes the caption.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
