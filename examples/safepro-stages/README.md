# SAFE-PRO · Fig. 2 · Six stages read in alternating directions

蛇形阅读的六步管线

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/safepro-stages.webp"><img src="../../assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

SAFE-PRO · Fig. 2. [Paper](https://arxiv.org/abs/2610.22068)

## Notes

Read the top row from left to right, then return through the lower row. The cards reuse small document stacks, review marks, avatars and speech bubbles. The script condenses the dialogue and uses substitute type and icons.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
