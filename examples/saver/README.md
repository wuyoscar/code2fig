# SAVER · Five linked facets and a governance map

五面环图与治理框架

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/saver.webp"><img src="../../assets/ref/saver.webp" width="100%" alt="SAVER · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/saver.png"><img src="../../assets/rebuilt/saver.png" width="100%" alt="saver · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/saver)

Unzip, open the `saver/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 78 paths · 149 image placements

- Embedded fonts or glyphs · ArialMT, Cambria, Cambria-Bold, Cambria-BoldItalic, CambriaMath, Chalkboard, CourierNewPSMT, DengXian-Bold, TimesNewRomanPS-BoldItalicMT
- Measured sizes in PDF points · 18.11, 20.07, 27.93, 32.07, 66.11
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/saver.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

SAVER · Fig. 2. [Paper](https://arxiv.org/abs/2610.00093)

## Notes

The illustrated hierarchy condenses the five facets around an agent.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
