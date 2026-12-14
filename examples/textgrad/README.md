# TextGrad · Backpropagation with language feedback

语言反馈与反向传播

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/textgrad.webp"><img src="../../assets/ref/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/textgrad)

Unzip, open the `textgrad/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 882 paths · 2 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold, DejaVuSansMono, DejaVuSansMono-Bold, DejaVuSerif
- Measured sizes in PDF points · 6.25, 6.45, 6.95, 7.8
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The canvas uses a 2166 × 2360 design grid with the origin at the top left. At a print width of seven inches the smallest label is 6.25 pt. Edit `networks()` for panels a–b and `analogy()` for the table and feedback loop. Panels d–g each have their own function.

## Source

TextGrad · Fig. 1. [Paper](https://www.nature.com/articles/s41586-025-08661-4)

## Differences from the original

Panel f now includes the original dose maps. Molecular outlines, code snippets and feedback text remain approximations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
