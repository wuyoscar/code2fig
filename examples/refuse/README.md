# ReFuse · Two feature streams and a shared threshold

双路特征与决策阈值

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/refuse.webp"><img src="../../assets/ref/refuse.webp" width="100%" alt="ReFuse · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/refuse.png"><img src="../../assets/rebuilt/refuse.png" width="100%" alt="refuse · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/refuse)

Unzip, open the `refuse/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

130 drawing groups · 209 paths · 0 image placements

- Embedded fonts or glyphs · TeXGyrePagella-Italic, TeXGyrePagella-Regular
- Measured sizes in PDF points · 5.21, 5.86, 8.02, 9.02
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/refuse.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

ReFuse · Fig. 1. [Paper](https://arxiv.org/abs/2611.10258v1)

## Notes

Colors trace each branch into a shared score. Hidden states are schematic.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
