# ASB · Four parallel agent configurations

四种智能体配置对照

[![Four parallel agent configurations](figure.png)](figure.pdf)

[Drawing code](draw.py#L232) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[ASB · Fig. 3](https://arxiv.org/abs/2410.02644)

Each quadrant reuses the same node vocabulary. The content is intentionally abstract.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
