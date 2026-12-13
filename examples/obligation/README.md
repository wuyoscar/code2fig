# ObligationBench · Three parallel panels and a review lane

三段式流程与人工复核

[![Three parallel panels and a review lane](figure.png)](figure.pdf)

[Drawing code](draw.py#L254) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[ObligationBench · Fig. 4](https://arxiv.org/abs/2610.11773)

A shared lower lane joins annotation and human review.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
