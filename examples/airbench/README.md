# AIR-Bench · Benchmark coverage and a nested taxonomy

分层分类与覆盖对照

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/airbench.webp"><img src="../../assets/ref/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/airbench
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

AIR-Bench · Fig. 1. [Paper](https://arxiv.org/abs/2407.17436)

## Notes

The small coverage arcs are visual estimates. The original uses shared counts for topics 39–40 and 41–42. Each pair repeats its common value here. Do not sum these rows. Topic names and angular spans are condensed.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
