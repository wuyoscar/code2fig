# BrowserGym · Nested browser experiment layers

浏览器实验的嵌套架构

[![Nested browser experiment layers](figure.png)](figure.pdf)

[Drawing code](draw.py#L237) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[BrowserGym · Fig. 1](https://arxiv.org/abs/2412.05467)

Nested panels separate the agent, browser interface, environments and experiment tools.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
