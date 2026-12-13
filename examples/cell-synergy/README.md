# Cell synergy · Modality fusion and information overlap

模态融合与信息分解

[![Modality fusion and information overlap](../../assets/cell-synergy.webp)](figure.pdf)

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF and a Chromium browser. Set `FIG_CHROME` to a browser executable if discovery fails.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. The code builds individual SVG paths, labels and groups, then prints the result into one PDF page.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/cell-synergy
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Reference

[Cell synergy · Fig. 1](https://www.nature.com/articles/s42256-026-01328-3)

This drawing preserves panels a–e and intentionally leaves the tissue and expression images blank. Supply the publisher PDF to recover original media and typography locally.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
