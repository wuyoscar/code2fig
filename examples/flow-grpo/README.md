# Flow-GRPO · Grouped rollouts with a feedback arc

分组轨迹与反馈弧线

[![Grouped rollouts with a feedback arc](../../assets/flow-grpo.webp)](figure.pdf)

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 4 --out work/flow-grpo
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Reference

[AgentFlow · Flow-GRPO](https://arxiv.org/abs/2510.05592)

The repeated rows communicate variable trajectory lengths.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
