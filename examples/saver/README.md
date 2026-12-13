# SAVER · Five linked facets and a governance map

五面环图与治理框架

[![Five linked facets and a governance map](figure.png)](figure.pdf)

[Drawing code](draw.py#L220) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[SAVER · Fig. 2](https://arxiv.org/abs/2610.00093)

The illustrated hierarchy condenses the five facets around an agent.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
