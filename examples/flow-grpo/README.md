# Flow-GRPO · Grouped rollouts with a feedback arc

分组轨迹与反馈弧线

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/flow-grpo.webp"><img src="../../assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/flow-grpo.png"><img src="../../assets/rebuilt/flow-grpo.png" width="100%" alt="flow-grpo · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 4 --out work/flow-grpo
```

The [PNG above](../../assets/rebuilt/flow-grpo.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/flow-grpo/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/flow-grpo.webp). The files below run without the original and may simplify details.


[LaTeX / TikZ](draw.tex) · [Raw TeX](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/draw.tex) · [PDF](tikz.pdf)

## Typeset the equations

Run the following in the example folder with pdfLaTeX, `standalone`, `newtxtext`, `newtxmath` and TikZ. The result is `tikz.pdf`. Edit the trajectory macros to change the subscripts, superscripts or row lengths.

```sh
pdflatex -no-shell-escape -jobname=tikz draw.tex
```

For an optional outlined SVG, use Poppler’s `pdftocairo -svg tikz.pdf tikz.svg`. Edit mathematical text in the TeX source.

## Python alternative

The earlier simplified layout remains available as a separate [Python script](draw.py), [SVG](figure.svg) and [PDF](figure.pdf).

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

AgentFlow · Fig. 4, Flow-GRPO. [Paper](https://arxiv.org/abs/2510.05592)

## Notes

The repeated rows communicate variable trajectory lengths.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
