# SWE-bench · Issue, generated patch and tests

问题、补丁与测试

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/swebench.webp"><img src="../../assets/ref/swebench.webp" width="100%" alt="SWE-bench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/swebench.png"><img src="../../assets/rebuilt/swebench.png" width="100%" alt="swebench · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/swebench
```

The [PNG above](../../assets/rebuilt/swebench.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/swebench/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/swebench.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

SWE-bench · Fig. 1. [Paper](https://arxiv.org/abs/2310.06770)

## Notes

A fictional repository and illustrative test outcomes replace the original text.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
