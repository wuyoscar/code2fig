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

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/cell-synergy)

Unzip, open the `cell-synergy/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

8 drawing groups · 143 paths · 24 image placements

- Embedded fonts or glyphs · GraphikNaturel-Black, GraphikNaturel-Regular2, GraphikNaturel-RegularItalic
- Measured sizes in PDF points · 4.38, 4.5, 6.33, 6.5, 9.3
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/cell-synergy.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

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
