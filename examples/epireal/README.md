# EpiRealBench · A fan of claims and a format gallery

扇形分类与媒介样例墙

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/epireal.webp"><img src="../../assets/ref/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/epireal.png"><img src="../../assets/rebuilt/epireal.png" width="100%" alt="epireal · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/epireal
```

The [PNG above](../../assets/rebuilt/epireal.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/epireal/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/epireal.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

EpiRealBench · Fig. 1. [Paper](https://arxiv.org/abs/2610.11112)

## Notes

The ten source-format thumbnails are vector sketches.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
