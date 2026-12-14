# MedMemoryBench · Fig. 3 · Four-stage data construction pipeline

MedMemoryBench · 图 3 · 四阶段数据构建流程

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/medmemorybench.webp"><img src="../../assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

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
