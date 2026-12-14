# VSI-Bench · Table 1 · Evaluation results with radar chart

VSI-Bench · 表 1 · 评测结果与雷达图

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/vsi-bench.webp"><img src="../../assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/vsi-bench)

Unzip, open the `vsi-bench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 158 paths · 0 image placements

- Embedded fonts or glyphs · CourierNewPS-ItalicMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 4.24, 4.25, 5.03, 6.97, 6.98, 7.12, 7.16, 7.17, 7.18, 7.19 …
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

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for shading, rules and the radar polygons.

## Source

Yang et al. *Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces*. arXiv, 2025. Table 1. [Paper](https://arxiv.org/abs/2412.14171)

## Differences from the original

- Reproduces the table and the radar chart of the same float; the caption below them is not included.
- Nimbus Roman, Nimbus Mono and Times New Roman are replaced by Times New Roman and Courier New; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
