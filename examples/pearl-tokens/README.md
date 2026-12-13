# PEARL · Fig. 2 · Cached prefixes and sampled tokens

缓存前缀与采样序列

[![Cached prefixes and sampled tokens](figure.png)](figure.pdf)

[Drawing code](draw.py#L160) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[PEARL · Fig. 2](https://arxiv.org/abs/2611.05358v1)

Each square is drawn from a sequence of token types. The sequences are examples.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
