# SAFE-PRO · Fig. 4 · Outer clarification and inner optimization

外层澄清与内层优化

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/safepro-loops.webp"><img src="../../assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

In the SVG, labels containing mathematics use vector outlines to preserve their glyphs in viewers without the math font. Edit their values in `draw.py`. Ordinary labels remain SVG text, and the PDF embeds its fonts.

## Source

SAFE-PRO · Fig. 4. [Paper](https://arxiv.org/abs/2610.22068)

## Notes

The state, two curved return paths, threshold expressions, sampling tree and training strip are editable. The input products and robot are vector illustrations. Product labels, typography and some line breaks differ from the original. The equations transcribe the diagram for layout study.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
