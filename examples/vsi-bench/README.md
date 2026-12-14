# VSI-Bench · Table 1 · Evaluation results with radar chart

VSI-Bench · 表 1 · 评测结果与雷达图

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/vsi-bench.webp"><img src="../../assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for shading, rules and the radar polygons.

## Source

Yang et al. *Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces*. arXiv, 2025. Table 1. [Paper](https://arxiv.org/abs/2412.14171)

## Differences from the original

- Reproduces the table and the radar chart of the same float; the caption below them is not included.
- Nimbus Roman, Nimbus Mono and Times New Roman are replaced by Times New Roman and Courier New; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
