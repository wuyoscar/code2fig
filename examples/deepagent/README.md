# DeepAgent · Fig. 3 · Framework with memory folding and ToolPO training

DeepAgent · 图 3 · 含记忆折叠与 ToolPO 训练的框架

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/deepagent.webp"><img src="../../assets/ref/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/deepagent)

Unzip, open the `deepagent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 297 paths · 1 image placements

- Embedded fonts or glyphs · Georgia-Italic, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 3.43, 3.44, 4.76, 4.91, 4.92, 5.65, 5.69, 5.8, 5.81, 5.82 …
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

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `rect(...)`, `tri_arrow(...)`, `chev_arrow(...)` calls for layout and the `TEXTS` table for labels.

## Source

Li et al. *DeepAgent: A General Reasoning Agent with Scalable Toolsets*. WWW '26, 2026 (arXiv:2510.21618). Figure 3. [Paper](https://arxiv.org/abs/2510.21618)

## Differences from the original

- Fonts: Times New Roman as in the original; the Constantia italic lines ("Ah, there's a tool ...") fall back to Georgia italic. Every run is stretched to the original's measured width.
- The 41 small bitmap icons are redrawn as simple vector shapes and differ in detail (globe, brain, wrench, books, robot arm, cart, picture and others).
- The soft shadows under the Tool Server panel, tool pills and reward boxes (bitmaps in the original) are approximated with stacked translucent shapes.
- Wavy "multiple steps" lines are fitted sine curves; dash phases on some dashed boxes are not matched.
- Text under 6.2 pt is as small in the original.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
