# SuperGPQA · Table 14 · Top five models per subfield

SuperGPQA · 表 14 · 各子领域前五名模型

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/supergpqa.webp"><img src="../../assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for fills and rules.

## Source

M-A-P Team et al. *SuperGPQA: Scaling LLM Evaluation across 285 Graduate Disciplines*. arXiv, 2025. Table 14. [Paper](https://arxiv.org/abs/2502.14739)

## Differences from the original

- Only the part of Table 14 on page 81 (through the "Landscape Plants and Ornamental Horticulture", "Poromechanics and Reservoir Physics" and "Nutrition and Food Hygiene" groups, third row); the table continues on the next page. The caption line is not included.
- URW Palladio L is replaced by Palatino; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
