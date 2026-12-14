# GMAI-MMBench · Anatomy callouts across two banks

人体轮廓与两侧标注

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/gmai.webp"><img src="../../assets/ref/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/gmai)

Unzip, open the `gmai/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 489 paths · 0 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold
- Measured sizes in PDF points · 6.28, 6.3, 6.53, 6.55, 6.59
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Local media from the matching figure

The default run needs no paper. If you have permission to reuse the original illustration, supply a **single-figure PDF** containing its one full-page 4096 × 3010 RGB image. Use a working copy of this folder. The script replaces both outputs.

```sh
uv run --with pymupdf draw.py --reference /path/to/reference.pdf
```

The script places 20 individual images in 16 callouts, including five frames in the instrument strip. It keeps the rest of the drawing in code. Check the edition and crop positions yourself. The dimensions alone cannot identify the figure. The SVG and PDF now contain source images, so keep them private unless redistribution is permitted.

## Source

GMAI-MMBench · Fig. 2. [Paper](https://arxiv.org/abs/2408.03361)

## Notes

The central silhouette is a schematic drawing. The two banks of eight callouts use shortened questions and topic labels. Empty frames mark unavailable media. This layout has no clinical interpretation.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
