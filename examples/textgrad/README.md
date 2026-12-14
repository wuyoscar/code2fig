# TextGrad · Backpropagation with language feedback

语言反馈与反向传播

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/textgrad.webp"><img src="../../assets/ref/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The canvas uses a 2166 × 2360 design grid with the origin at the top left. At a print width of seven inches the smallest label is 6.25 pt. Edit `networks()` for panels a–b and `analogy()` for the table and feedback loop. Panels d–g each have their own function.

## Local media from the matching figure

The default run needs no paper. If you have permission to reuse the original illustration, supply a **single-figure PDF** containing its one full-page 2166 × 2360 RGB image. Use a working copy of this folder. The script replaces both outputs.

```sh
uv run --with pymupdf draw.py --reference /path/to/reference.pdf
```

The script places the two image wells in panel f. It keeps the rest of the drawing in code. Check the edition and crop positions yourself. The dimensions alone cannot identify the figure. The SVG and PDF now contain source images, so keep them private unless redistribution is permitted.

## Source

TextGrad · Fig. 1. [Paper](https://www.nature.com/articles/s41586-025-08661-4)

## Notes

This vector adaptation follows the seven panels of the published figure. Panel d redraws the visible molecular outlines. The scores in d and accuracies in g are labels reported in the paper. The feedback and code excerpts are condensed for print. Panel f reserves two labelled spaces for the clinical dose maps by default. The standalone example embeds no paper images and no experimental results are recomputed.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
