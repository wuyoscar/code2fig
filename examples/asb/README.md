# ASB · Four parallel agent configurations

四种智能体配置对照

[![Four parallel agent configurations](../../assets/asb.webp)](figure.pdf)

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/asb/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 3 --out work/asb
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

ASB · Fig. 3. [Paper](https://arxiv.org/abs/2410.02644)

## Notes

Each quadrant reuses the same node vocabulary. The content is intentionally abstract.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
