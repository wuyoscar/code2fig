# InternAgent-1.5 · Fig. 3 · Generation, Verification and Evolution subsystems

InternAgent-1.5 · 图 3 · 生成、验证与演化三个子系统

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/internagent-1.5.webp"><img src="../../assets/ref/internagent-1.5.webp" width="100%" alt="InternAgent-1.5 · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/internagent-1.5.png"><img src="../../assets/rebuilt/internagent-1.5.png" width="100%" alt="InternAgent-1.5 · Fig. 3 — Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent-1.5/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/internagent-1.5)

Unzip, open the `internagent-1.5/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 137 paths · 63 image placements

- Embedded fonts or glyphs · ComicSansMS
- Measured sizes in PDF points · 8.07, 10.04, 10.37, 10.47, 10.91, 12.0, 12.44, 17.93, 18.11, 19.87
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 6. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/internagent-1.5.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found) · Comic Sans MS installed. Edit the `PATHS` and `TEXTS` lists for shapes and labels, and the `icon_*` functions for icons.

## Source

InternScience Team (Shanghai Artificial Intelligence Laboratory) *InternAgent-1.5: A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery*. arXiv, 2026. Figure 3. [Paper](https://arxiv.org/abs/2602.08990)

## Differences in the alternative template

- Font is Comic Sans MS as in the original. Panel titles use a thin text outline (stroke width taken from the original, scaled by eye).
- The three stacked paper-page thumbnails at the top left are bitmaps of paper pages; they are left as grey frames labelled "paper page".
- The other 50 bitmap icons (Google, Hugging Face, lab and robot illustrations, arrows, smileys, graph-node pictures) are redrawn as simple vector shapes; inner detail and colours are approximate.
- Gradients (Dry Lab to Wet Lab bar, "Solution 3-1" boxes) use colours sampled from the original; the "InternAgent" reflection is a faded flipped copy of the label.
- Green and red link arrows, and the big red and blue arrows, are redrawn polygons measured from the render.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
