# Website atlas · A semicircle with six site callouts

半圆分层与六组站点卡片

<table>
<tr><th width="50%">Earlier version · 早期版本</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/site-atlas.webp"><img src="../../assets/ref/site-atlas.webp" width="100%" alt="Website atlas — Earlier version · 早期版本"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/site-atlas.png"><img src="../../assets/rebuilt/site-atlas.png" width="100%" alt="site-atlas · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/site-atlas)

Unzip, open the `site-atlas/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 673 paths · 0 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold
- Measured sizes in PDF points · 6.35, 6.53, 6.96, 7.49, 8.01, 11.32
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/site-atlas.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/site-atlas/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

The left image is the [earlier code2fig design](https://github.com/wuyoscar/code2fig/tree/718ab04/examples/site-atlas). The right panel rebuilds that version. The standalone template is a later design.

## Notes

The wedge widths reflect the number of fictional subtopics. The letters are identifiers. All six example sites and the inspection panels are original illustrations.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
