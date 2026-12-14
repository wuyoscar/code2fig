# SWE-agent · Fig. 1 · Agent-computer interface between an LM agent and a computer

SWE-agent · 图 1 · LM 智能体与计算机之间的智能体-计算机接口

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/swe-agent.webp"><img src="../../assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `text(...)` and `rrect(...)` calls to change labels, positions and colours.

## Source

Yang et al. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. NeurIPS, 2024. Figure 1. [Paper](https://arxiv.org/abs/2405.15793)

## Differences from the original

- Font: Helvetica Neue instead of the original sans-serif; each text run is stretched to the original's measured width. SWE-agent wordmark is lighter in the original.
- Icons (SWE-agent mark, robot, computer, terminal, file tree, folders, file, navigate, view, search, edit) are redrawn as simple vector shapes; the hand-and-keyboard mark is only an approximation.
- Box shadows (two soft bitmaps in the original) are approximated with stacked translucent rectangles.
- Text under 6.2 pt is as small in the original.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
