# SAFE-PRO · Fig. 2 · Six stages read in alternating directions

蛇形阅读的六步管线

[![Six stages read in alternating directions](figure.png)](figure.pdf)

[Drawing code](draw.py#L335) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[SAFE-PRO · Fig. 2](https://arxiv.org/abs/2610.22068)

Short, neutral examples keep the six stage cards editable.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
