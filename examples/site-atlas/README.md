# Website atlas · A semicircle with six site callouts

半圆分层与六组站点卡片

<table>
<tr><th width="50%">Earlier version · 早期版本</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/site-atlas.webp"><img src="../../assets/ref/site-atlas.webp" width="100%" alt="Website atlas — Earlier version · 早期版本"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/site-atlas.png"><img src="../../assets/rebuilt/site-atlas.png" width="100%" alt="site-atlas · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the [public earlier PDF](https://github.com/wuyoscar/code2fig/blob/718ab04/examples/site-atlas/figure.pdf) as `source.pdf`. Run from the repository root.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py source.pdf --out work/site-atlas
```

The [PNG above](../../assets/rebuilt/site-atlas.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/site-atlas/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/site-atlas.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

The left image is the [earlier code2fig design](https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas). The right panel rebuilds that version. The standalone template is a later design.

## Notes

The wedge widths reflect the number of fictional subtopics. The letters are identifiers. All six example sites and the inspection panels are original illustrations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
