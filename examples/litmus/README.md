# LITMUS · Construction, dimensions and dependencies

构建、维度与依赖关系

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/litmus.webp"><img src="../../assets/ref/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. The code builds individual SVG paths, labels and groups, then prints the result into one PDF page.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/litmus
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

LITMUS · Fig. 2. [Paper](https://arxiv.org/abs/2605.10779)

## Notes

This standalone adaptation retains the five scope cards, the separate total, counts, feedback path, dashed box and dependency strip. Its SVG icons are redrawn. For original paths, use the paper workflow below.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
