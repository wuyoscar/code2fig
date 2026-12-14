# MedMemoryBench · Fig. 3 · Four-stage data construction pipeline

MedMemoryBench · 图 3 · 四阶段数据构建流程

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/medmemorybench.webp"><img src="../../assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/medmemorybench)

Unzip, open the `medmemorybench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 313 paths · 17 image placements

- Embedded fonts or glyphs · F88, HelveticaNeue, HelveticaNeue-Bold, LucidaGrande-Bold, Times-Bold, Times-Roman, TimesNewRomanPS-BoldMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 2.33, 2.34, 2.38, 2.39, 2.4, 2.41, 2.6, 2.75, 2.98, 3.32 …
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

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` to choose one). Edit the `PATHS` and `TEXT` tables in `draw.py` to change shapes and labels.

## Source

Wang et al. *MedMemoryBench: Benchmarking Agent Memory in Personalized Healthcare*. arXiv preprint, 2026. Figure 3. [Paper](https://arxiv.org/abs/2605.11814)

## Differences from the original

- Page size 471 × 174 pt, the printed size of the figure. Text is live and follows the original text layer.
- Panels, cards, bubbles, block arrows and borders are the original vector shapes, stored as path data in `PATHS`.
- Fonts: Times New Roman and Calibri by name; Berlin Sans FB (note box) and Microsoft YaHei (bullet dots) fall back to Calibri or Arial.
- Character illustrations are left as grey frames: the patient avatar (large, small and in the profile ring), the physician and the small doctor avatars.
- Redrawn as simple vector shapes, differing from the originals: robots, document and book icons, the Historical Sessions stack, memory cylinder, funnel, clipboards, check badges, extended-profile icons, doctor/shield/pen icons and row icons.
- The hand-hatched circles (Q1–Q5, event graph, legend) are redrawn with a pattern fill; the blue graph arrows and the Memory Feedback arrow are redrawn with plain strokes.
- "PASS" and "REVISE" are live text added over redrawn pills; they were part of a bitmap in the original.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
