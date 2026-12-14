# ObligationBench · Three parallel panels and a review lane

三段式流程与人工复核

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/obligation.webp"><img src="../../assets/ref/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 4 --out work/obligation
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

ObligationBench · Fig. 4. [Paper](https://arxiv.org/abs/2610.11773)

## Notes

A shared lower lane joins annotation and human review.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
