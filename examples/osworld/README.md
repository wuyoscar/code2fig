# OSWorld · Two desktop traces and a virtual machine

两条桌面轨迹与虚拟机

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/osworld.webp"><img src="../../assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/osworld.png"><img src="../../assets/rebuilt/osworld.png" width="100%" alt="osworld · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/osworld)

Unzip, open the `osworld/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 117 paths · 58 image placements

- Embedded fonts or glyphs · ArialMT, Consolas, Consolas-Bold, GillSans, GoogleSans18pt-Bold, GoogleSans18pt-Regular, Montserrat-Bold, Montserrat-Regular
- Measured sizes in PDF points · 7.0, 8.0, 9.0, 10.0, 11.0, 12.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/osworld.webp). Run the following commands inside `template/`. This alternative may simplify details.


[JavaScript](template/draw.mjs) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/template/draw.mjs) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

Download just `draw.mjs`. Use Node.js 18+ and Chrome or Chromium. The script needs no npm packages.

```sh
node draw.mjs
```

Set `FIG_CHROME` to your browser executable if it is not found. Use `node draw.mjs --svg-only` for SVG without a browser. The script writes beside itself. The small `draw.py` launcher supports earlier commands when both files are present.

The SVG uses a 1060 × 654 grid. Edit `sheet`, `receipts` and `editor` for the six illustrated desktops. The two pointer paths are independent Bézier curves. Chrome prints live text and vector layers with the fonts available on your machine. The in-app text fragments are illustrative marks.

## Source

OSWorld · Fig. 1. [Paper](https://arxiv.org/abs/2404.07972)

## Notes

Two illustrated task sequences share one environment diagram.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
