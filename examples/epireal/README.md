# EpiRealBench · A fan of claims and a format gallery

扇形分类与媒介样例墙

[![A fan of claims and a format gallery](figure.png)](figure.pdf)

[Drawing code](draw.py#L410) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[EpiRealBench · Fig. 1](https://arxiv.org/abs/2610.11112)

The ten source-format thumbnails are vector sketches.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
