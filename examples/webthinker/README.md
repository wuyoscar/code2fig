# WebThinker · Nested reasoning, search and writing

推理、检索与写作嵌套流程

[![Nested reasoning, search and writing](figure.png)](figure.pdf)

[Drawing code](draw.py#L361) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[WebThinker · Fig. 3](https://arxiv.org/abs/2504.21776)

Small node chains mark transitions between the three systems.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
