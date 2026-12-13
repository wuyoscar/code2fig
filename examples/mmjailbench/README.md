# MMJailBench · From benchmark construction to evaluation

从基准构建到评测

[![From benchmark construction to evaluation](figure.png)](figure.pdf)

[Drawing code](draw.py#L232) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[MMJailBench · Fig. 2](https://arxiv.org/abs/2608.25490)

Colored bands separate preparation and evaluation. Examples use neutral labels.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
