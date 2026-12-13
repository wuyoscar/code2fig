# TrustVAU · From event descriptions to matching

从事件描述到匹配

[![From event descriptions to matching](figure.png)](figure.pdf)

[Drawing code](draw.py#L239) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[TrustVAU · Fig. 1](https://openreview.net/forum?id=7waVdY1WmW)

A condensed example shows the layout of extraction, event alignment and scoring.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
