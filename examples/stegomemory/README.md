# StegoMemory · Fig. 3 · Attacks and benchmarks targeting agent memory

StegoMemory · 图 3 · 针对智能体记忆的攻击与基准

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/stegomemory.webp"><img src="../../assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/stegomemory)

Unzip, open the `stegomemory/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 317 paths · 0 image placements

- Embedded fonts or glyphs · ArialRoundedMTBold, Helvetica, Helvetica-Bold
- Measured sizes in PDF points · 4.7, 4.79, 4.8, 4.85, 4.92, 4.93, 4.97, 4.99, 5.04, 6.2 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit `WP` for the road, `PINS` and `BOXES` for pins and labels, `ROWS` for the table.

## Source

Mukhopadhyay et al. *StegoMemory: Agentic Memory Acts as Covert Steganographic Channel*. arXiv, 2026. Figure 3. [Paper](https://arxiv.org/abs/2610.04589)

## Differences from the original

- The road, pins, labels and dotted lines are one bitmap in the paper. They are redrawn as vectors in that bitmap's pixel grid (1774 x 887); no bitmap is embedded.
- The road follows 70 measured waypoints; sleepers, rails, rail spacing and shading are approximate, and sleeper positions do not match one to one.
- Label and citation text use Arial Rounded MT Bold (original: a rounded sans), fitted to the measured widths. Table text uses Helvetica in place of Inter, fitted to the measured widths.
- The crop includes the table's bottom rule; page size is 452.9 x 321.1 pt after browser rounding.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
