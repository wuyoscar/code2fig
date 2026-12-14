# AIR-Bench · Benchmark coverage and a nested taxonomy

分层分类与覆盖对照

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/airbench.webp"><img src="../../assets/ref/airbench.webp" width="100%" alt="AIR-Bench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/airbench.png"><img src="../../assets/rebuilt/airbench.png" width="100%" alt="airbench · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/airbench)

Unzip, open the `airbench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

2 drawing groups · 232 paths · 211 image placements

- Embedded fonts or glyphs · Lato-Bold, Lato-Regular, Lexend-Bold, Lexend-Regular
- Measured sizes in PDF points · 44.0, 48.0, 56.0, 61.0, 66.0, 67.0, 70.0, 77.0, 82.0, 93.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/airbench.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/airbench/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

AIR-Bench · Fig. 1. [Paper](https://arxiv.org/abs/2407.17436)

## Notes

The small coverage arcs are visual estimates. The original uses shared counts for topics 39–40 and 41–42. Each pair repeats its common value here. Do not sum these rows. Topic names and angular spans are condensed.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
