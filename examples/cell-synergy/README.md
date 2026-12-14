# Cell synergy · Fig. 1 · Fusion in CFMs: pipeline, tasks, information decomposition

Cell synergy · 图 1 · CFM 中的融合：流程、下游任务与信息分解

[![Cell synergy Fig. 1 redrawn](../../assets/cell-synergy.webp)](figure.pdf)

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
