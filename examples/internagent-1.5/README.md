# InternAgent-1.5 · Fig. 3 · Generation, Verification and Evolution subsystems

InternAgent-1.5 · 图 3 · 生成、验证与演化三个子系统

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/internagent-1.5.webp"><img src="../../assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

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
