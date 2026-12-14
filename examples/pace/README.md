# PACE · A three-part model editing pipeline

三段式模型编辑流程

<p align="center"><a href="figure.pdf"><img src="../../assets/pace.webp" width="78%" alt="PACE · Standalone template"></a></p>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pace/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/pace)

Unzip, open the `pace/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

120 drawing groups · 312 paths · 27 image placements

- Embedded fonts or glyphs · AppleSymbols, HelveticaNeue-Bold, Menlo-Regular, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 6.47, 7.19, 8.27, 9.71
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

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
