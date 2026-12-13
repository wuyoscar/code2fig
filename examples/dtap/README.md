# DTAP · An environment wheel between two toolbars

工具栏与环境环图

[![An environment wheel between two toolbars](figure.png)](figure.pdf)

[Drawing code](draw.py#L440) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[DTAP · Fig. 2](https://arxiv.org/abs/2605.04808)

The repeated app windows are newly drawn interface sketches.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
