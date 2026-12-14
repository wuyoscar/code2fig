# InternAgent · Fig. 2 · Three capabilities of the closed-loop scientist agent

InternAgent · 图 2 · 闭环科学家智能体的三项能力

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/internagent.webp"><img src="../../assets/ref/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found) · Comic Sans MS installed. Edit the `PATHS` and `TEXTS` lists for shapes and labels, and the `icon_*` functions for icons.

## Source

InternAgent Team (Shanghai Artificial Intelligence Laboratory) *InternAgent: When Agent Becomes the Scientist – Building Closed-Loop System from Hypothesis to Verification*. arXiv, 2025. Figure 2. [Paper](https://arxiv.org/abs/2505.16938)

## Differences from the original

- Font is Comic Sans MS as in the original; text positions and run widths follow the original runs.
- All 32 bitmap icons (people, lab equipment, logos, arrows, server, chart) are redrawn as simple vector shapes; their inner detail and colours are approximate.
- The arXiv and PubMed logos are redrawn with live text in Arial Bold; the Semantic Scholar mark is a simple path. The "aider" tile is live monospace text.
- The grey ring behind "Context Memory" is two plain arc arrows.
- Page size is 397.0 x 306.0 pt; Chrome rounds the width down by 0.04 pt.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
