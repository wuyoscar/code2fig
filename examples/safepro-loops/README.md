# SAFE-PRO · Fig. 4 · Outer clarification and inner optimization

外层澄清与内层优化

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/safepro-loops.webp"><img src="../../assets/ref/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/safepro-loops.webp" width="100%" alt="SAFE-PRO · Fig. 4 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/safepro-loops)

Unzip, open the `safepro-loops/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 114 paths · 2 image placements

- Embedded fonts or glyphs · ComicSansMS, ComicSansMS-Bold, STIXGeneral-Italic, STIXGeneral-Regular, STIXNonUnicode-Italic
- Measured sizes in PDF points · 6.72, 6.76, 7.06, 7.35, 7.64, 7.94, 8.23, 8.53, 8.82, 9.0 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-loops/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

In the SVG, labels containing mathematics use vector outlines to preserve their glyphs in viewers without the math font. Edit their values in `draw.py`. Ordinary labels remain SVG text, and the PDF embeds its fonts.

## Source

SAFE-PRO · Fig. 4. [Paper](https://arxiv.org/abs/2610.22068)

## Differences from the original

The input photo and assistant illustration come from the original. The tree, formula spacing and borders are approximations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
