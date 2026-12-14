# SAFE-PRO · Fig. 2 · Six stages read in alternating directions

蛇形阅读的六步管线

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/safepro-stages.webp"><img src="../../assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/safepro-stages)

Unzip, open the `safepro-stages/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 500 paths · 0 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold, STIXGeneral-Italic, STIXGeneral-Regular
- Measured sizes in PDF points · 6.28, 6.38, 6.47, 6.63, 6.72, 7.5, 8.1, 9.0, 9.12, 9.24
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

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
