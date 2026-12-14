# LITMUS · Construction, dimensions and dependencies

构建、维度与依赖关系

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/litmus.webp"><img src="../../assets/ref/litmus.webp" width="100%" alt="LITMUS · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/litmus.png"><img src="../../assets/rebuilt/litmus.png" width="100%" alt="litmus · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/litmus)

Unzip, open the `litmus/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

6 drawing groups · 4047 paths · 1 image placements

- Embedded fonts or glyphs · Arial-BoldMT, TimesNewRomanPS-BoldMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 30.75, 34.5, 37.5, 39.0, 41.25, 46.5, 48.0, 48.75, 51.75, 54.0 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/litmus.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/litmus/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. The code builds individual SVG paths, labels and groups, then prints the result into one PDF page.

## Source

LITMUS · Fig. 2. [Paper](https://arxiv.org/abs/2605.10779)

## Notes

This standalone adaptation retains the five scope cards, the separate total, counts, feedback path, dashed box and dependency strip. Its SVG icons are redrawn. For original paths, use the layer workflow above.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
