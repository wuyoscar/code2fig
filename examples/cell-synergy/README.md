# Cell synergy · Fig. 1 · Fusion in CFMs: pipeline, tasks, information decomposition

Cell synergy · 图 1 · CFM 中的融合：流程、下游任务与信息分解

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/cell-synergy.webp"><img src="../../assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/cell-synergy.png"><img src="../../assets/rebuilt/cell-synergy.png" width="100%" alt="cell-synergy · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --page 3 --form Fm2 --out work/cell-synergy
```

The [PNG above](../../assets/rebuilt/cell-synergy.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/cell-synergy/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/cell-synergy.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found; without one the script writes `figure.svg` only). Edit `ITEMS` (boxes, tables, arrows, icons), `TEXT` (labels) and the `FRAMES_*` lists (image placeholders).

## Source

Richter et al. *Multimodal cell foundation models require synergistic integration beyond alignment*. Nature Machine Intelligence, 2026. Figure 1. [Paper](https://www.nature.com/articles/s42256-026-01328-3)

## Differences from the original

- Histology slide and crops, spatial expression maps and the panel c plots are empty grey frames with a short label; the pie chart and legend inside them are not drawn.
- Panel a funnels, panel b connectors and the panel d circles, link bands and arrows were bitmaps or shaded clips in the original; they are redrawn as vector gradients and approximate the original colours and edges.
- The grey cell icon in panel d is a simple shaded blob with a dark disc; the pink tissue inside the magnifier is a flat disc.
- Font: Arial in place of the journal font; text widths differ slightly.
- The figure crop excludes the caption.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
