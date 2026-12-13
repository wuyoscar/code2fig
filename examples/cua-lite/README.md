# CUA-Lite · Rollout, render and record paths

环境交互、渲染与记录路径

[![Rollout, render and record paths](figure.png)](figure.pdf)

[Drawing code](draw.py#L367) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[CUA-Lite · Fig. 1](https://arxiv.org/abs/2610.26071v1)

The three interface blocks and return path follow the original overview. Screens are drawn with primitives.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
