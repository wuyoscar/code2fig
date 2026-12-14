# InternAgent-1.5 · Fig. 3 · Generation, Verification and Evolution subsystems

InternAgent-1.5 · 图 3 · 生成、验证与演化三个子系统

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/internagent-1.5.webp"><img src="../../assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/internagent-1.5)

Unzip, open the `internagent-1.5/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

10 drawing groups · 320 paths · 13 image placements

- Embedded fonts or glyphs · Arial-BoldMT, ArialMT, ComicSansMS, F49, F75, F82, F84
- Measured sizes in PDF points · 3.27, 3.6, 3.61, 5.15, 6.41, 6.62, 6.69, 6.97, 7.66, 7.94 …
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

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found) · Comic Sans MS installed. Edit the `PATHS` and `TEXTS` lists for shapes and labels, and the `icon_*` functions for icons.

## Source

InternScience Team (Shanghai Artificial Intelligence Laboratory) *InternAgent-1.5: A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery*. arXiv, 2026. Figure 3. [Paper](https://arxiv.org/abs/2602.08990)

## Differences from the original

- Font is Comic Sans MS as in the original. Panel titles use a thin text outline (stroke width taken from the original, scaled by eye).
- The three stacked paper-page thumbnails at the top left are bitmaps of paper pages; they are left as grey frames labelled "paper page".
- The other 50 bitmap icons (Google, Hugging Face, lab and robot illustrations, arrows, smileys, graph-node pictures) are redrawn as simple vector shapes; inner detail and colours are approximate.
- Gradients (Dry Lab to Wet Lab bar, "Solution 3-1" boxes) use colours sampled from the original; the "InternAgent" reflection is a faded flipped copy of the label.
- Green and red link arrows, and the big red and blue arrows, are redrawn polygons measured from the render.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
