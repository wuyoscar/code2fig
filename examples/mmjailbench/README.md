# MMJailBench · From benchmark construction to evaluation

从基准构建到评测

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/mmjailbench.webp"><img src="../../assets/ref/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

Run the script to write `figure.svg` and `figure.pdf` beside it. The 1200 × 585 grid starts at the upper left. Edit `diagram()` to rearrange the four construction stages and five evaluation stages. Each stage has its own function. The smallest label is 6.25 pt at a print width of seven inches.

## Source

MMJailBench · Fig. 2. [Paper](https://arxiv.org/abs/2608.25490)

## Notes

The blue and green bands, dashed groups, arrows and nested cards follow the reference layout. Five original vector miniatures replace photographs and documents. The model icons are illustrative. Captions are shortened for print, and the response bubbles omit sensitive examples.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
