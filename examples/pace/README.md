# PACE · A three-part model editing pipeline

三段式模型编辑流程

[![A three-part model editing pipeline](figure.png)](figure.pdf)

[Drawing code](draw.py#L284) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge. Set `FIG_CHROME` to the browser executable if needed. The script writes SVG first, then prints with a temporary browser profile.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. The SVG is assembled from reusable paths and labels. Adjust module positions and texture seeds before export.

## Reference

Provided screenshot, publication unconfirmed

Study based on a supplied screenshot. No verified paper or figure number. Texture patches are procedural illustrations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
