# AgentFlow · Fig. 2 · A multi-turn system and one expanded turn

多轮系统与单轮展开

[![A multi-turn system and one expanded turn](figure.png)](figure.pdf)

[Drawing code](draw.py#L236) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[AgentFlow · Fig. 2](https://arxiv.org/abs/2510.05592)

Repeated planning steps on the left link to module inputs and outputs on the right.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
