# DeceptionBench · A pyramid with two independent axes

双轴分级金字塔

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/deception.webp"><img src="../../assets/ref/deception.webp" width="100%" alt="DeceptionBench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/deception.png"><img src="../../assets/rebuilt/deception.png" width="100%" alt="deception · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/deception
```

The [PNG above](../../assets/rebuilt/deception.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/deception/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/deception.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

DeceptionBench · Fig. 1. [Paper](https://arxiv.org/abs/2510.15501v2)

## Notes

A tiered pyramid organizes the scenario and interaction dimensions.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
