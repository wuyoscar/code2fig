# EpiRealBench · A fan of claims and a format gallery

扇形分类与媒介样例墙

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/epireal.webp"><img src="../../assets/ref/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/epireal.png"><img src="../../assets/rebuilt/epireal.png" width="100%" alt="epireal · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/epireal)

Unzip, open the `epireal/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 48 paths · 73 image placements

- Embedded fonts or glyphs · ComicSansMS, ComicSansMS-Bold, SimSun, TimesNewRomanPS-BoldMT
- Measured sizes in PDF points · 6.0, 9.83, 9.88, 9.94, 9.95, 9.98, 9.99, 10.0, 10.02, 10.04 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/epireal.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

EpiRealBench · Fig. 1. [Paper](https://arxiv.org/abs/2610.11112)

## Notes

The ten source-format thumbnails are vector sketches.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
