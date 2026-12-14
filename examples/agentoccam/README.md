# AgentOccam · Aligning actions and observations

动作与观察空间对齐

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/agentoccam.webp"><img src="../../assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/agentoccam.png"><img src="../../assets/rebuilt/agentoccam.png" width="100%" alt="agentoccam · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/agentoccam
```

The [PNG above](../../assets/rebuilt/agentoccam.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/agentoccam/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/agentoccam.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The drawing grid is 1060 × 369, with its origin at the top left. Edit `connections()` to reroute the two paths. Edit `actions()`, `speech()` or `observations()` to change their contents.

## Source

AgentOccam · Fig. 1. [Paper](https://arxiv.org/abs/2410.13825)

## Notes

This vector adaptation follows the original panel proportions, color palette and feedback paths. The robot and browser windows are hand-coded illustrations. The observation excerpts are shortened to fit at seven inches. The script uses bundled DejaVu fonts.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
