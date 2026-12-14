# PACE · A three-part model editing pipeline

三段式模型编辑流程

<table>
<tr><th width="50%">Reference · 参考图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle">Screenshot withheld<br><sub>Paper source unconfirmed</sub></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/pace.webp" width="100%" alt="PACE — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. The SVG is assembled from reusable paths and labels. Adjust module positions and texture seeds before export.

## Source

A supplied screenshot. The paper and figure number are not confirmed.

## Notes

Texture patches are procedural illustrations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
