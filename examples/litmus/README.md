# LITMUS · Construction, dimensions and dependencies

构建、维度与依赖关系

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/litmus.webp"><img src="../../assets/ref/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/litmus.png"><img src="../../assets/rebuilt/litmus.png" width="100%" alt="litmus · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the isolated one-page figure as `source.pdf`. Run from the repository root.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py source.pdf --out work/litmus
```

The [PNG above](../../assets/rebuilt/litmus.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/litmus/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/litmus.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. The code builds individual SVG paths, labels and groups, then prints the result into one PDF page.

## Source

LITMUS · Fig. 2. [Paper](https://arxiv.org/abs/2605.10779)

## Notes

This standalone adaptation retains the five scope cards, the separate total, counts, feedback path, dashed box and dependency strip. Its SVG icons are redrawn. For original paths, use the layer workflow above.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
