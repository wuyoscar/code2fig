# SuperGPQA · Table 14 · Top five models per subfield

SuperGPQA · 表 14 · 各子领域前五名模型

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/supergpqa.webp"><img src="../../assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/supergpqa.png"><img src="../../assets/rebuilt/supergpqa.png" width="100%" alt="SuperGPQA · Table 14 — Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/supergpqa)

Unzip, open the `supergpqa/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 282 paths · 0 image placements

- Embedded fonts or glyphs · URWPalladioL-Bold, URWPalladioL-Roma
- Measured sizes in PDF points · 8.97
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 81. Only this portion of Table 14 is included. Only the page 81 portion of Table 14 is included. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/supergpqa.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for fills and rules.

## Source

M-A-P Team et al. *SuperGPQA: Scaling LLM Evaluation across 285 Graduate Disciplines*. arXiv, 2025. Table 14. [Paper](https://arxiv.org/abs/2502.14739)

## Differences in the alternative template

- Only the part of Table 14 on page 81 (through the "Landscape Plants and Ornamental Horticulture", "Poromechanics and Reservoir Physics" and "Nutrition and Food Hygiene" groups, third row); the table continues on the next page. The caption line is not included.
- URW Palladio L is replaced by Palatino; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
