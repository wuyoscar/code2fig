# Shaping Useful Noise · One contour envelope, two distributions

分布与等高线对照

[![One contour envelope, two distributions](figure.png)](figure.pdf)

[Drawing code](draw.py#L141) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[Shaping Useful Noise · Fig. 1](https://arxiv.org/abs/2611.11962v1)

Ellipses are a conceptual illustration. Axis-free contours do not represent fitted observations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
