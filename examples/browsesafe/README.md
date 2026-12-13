# BrowseSafe++ · One domain wheel and four page views

站点分区与四种页面视图

[![One domain wheel and four page views](figure.png)](figure.pdf)

[Drawing code](draw.py#L417) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[BrowseSafe++ · Fig. 1](https://arxiv.org/abs/2610.17457)

Four illustrative view sets surround the domain ring. Segment lengths are schematic.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
