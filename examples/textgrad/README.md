# TextGrad · Backpropagation with language feedback

语言反馈与反向传播

[![Backpropagation with language feedback](figure.png)](figure.pdf)

[Drawing code](draw.py#L234) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Reference

[TextGrad · Fig. 1](https://www.nature.com/articles/s41586-025-08661-4)

Seven subfigures combine computation graphs, a comparison table and illustrative edits. The lower examples are diagrammatic.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
