# AgentOccam · Aligning actions and observations

动作与观察空间对齐

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/agentoccam.webp"><img src="../../assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The drawing grid is 1060 × 369, with its origin at the top left. Edit `connections()` to reroute the two paths. Edit `actions()`, `speech()` or `observations()` to change their contents.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/agentoccam
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

AgentOccam · Fig. 1. [Paper](https://arxiv.org/abs/2410.13825)

## Notes

This vector adaptation follows the original panel proportions, color palette and feedback paths. The robot and browser windows are hand-coded illustrations. The observation excerpts are shortened to fit at seven inches. The script uses bundled DejaVu fonts.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
