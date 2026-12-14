# CUA-Lite · Rollout, render and record paths

环境交互、渲染与记录路径

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/cua-lite.webp"><img src="../../assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/cua-lite.png"><img src="../../assets/rebuilt/cua-lite.png" width="100%" alt="cua-lite · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/cua-lite
```

The [PNG above](../../assets/rebuilt/cua-lite.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/cua-lite/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/cua-lite.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

CUA-Lite · Fig. 1. [Paper](https://arxiv.org/abs/2610.26071v1)

## Notes

The three interface blocks and return path follow the original overview. Screens are drawn with primitives.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
