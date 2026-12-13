# GMAI-MMBench · Anatomy callouts across two banks

人体轮廓与两侧标注

[![Anatomy callouts across two banks](figure.png)](figure.pdf)

[Drawing code](draw.py#L151) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[GMAI-MMBench · Fig. 2](https://arxiv.org/abs/2408.03361)

The body and medical tiles are schematic illustrations with no clinical interpretation.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
