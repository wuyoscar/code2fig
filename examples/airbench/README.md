# AIR-Bench · Benchmark coverage and a nested taxonomy

分层分类与覆盖对照

[![Benchmark coverage and a nested taxonomy](figure.png)](figure.pdf)

[Drawing code](draw.py#L191) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[AIR-Bench · Fig. 1](https://arxiv.org/abs/2407.17436)

The small coverage arcs are visual estimates. The original uses shared counts for topics 39–40 and 41–42. Each pair repeats its common value here. Do not sum these rows. Topic names and angular spans are condensed.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
