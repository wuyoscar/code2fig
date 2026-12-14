# BrowserGym · Nested browser experiment layers

浏览器实验的嵌套架构

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/browsergym.webp"><img src="../../assets/ref/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

BrowserGym · Fig. 1. [Paper](https://arxiv.org/abs/2412.05467)

## Notes

Nested panels separate the agent, browser interface, environments and experiment tools.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
