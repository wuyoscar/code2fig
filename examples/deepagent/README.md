# DeepAgent · Fig. 3 · Framework with memory folding and ToolPO training

DeepAgent

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/deepagent.webp"><img src="../../assets/ref/deepagent.webp" width="100%" alt="DeepAgent · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/deepagent.png"><img src="../../assets/rebuilt/deepagent.png" width="100%" alt="DeepAgent · Fig. 3 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deepagent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/deepagent)

Unzip, open the `deepagent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 200 paths · 41 image placements

- Embedded fonts or glyphs · Constantia-Italic, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 5.05, 6.95, 7.2, 8.5, 8.75, 9.0, 9.35, 9.6, 9.95, 11.05 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 3. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/deepagent.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `rect(...)`, `tri_arrow(...)`, `chev_arrow(...)` calls for layout and the `TEXTS` table for labels.

## Source and citation

Li et al. *DeepAgent: A General Reasoning Agent with Scalable Toolsets*. WWW 2026. Fig. 3. [Paper](https://arxiv.org/abs/2510.21618)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{li2026deepagentgeneralreasoningagent,
  title = {DeepAgent: A General Reasoning Agent with Scalable Toolsets},
  author = {Xiaoxi Li and Wenxiang Jiao and Jiarui Jin and Guanting Dong and Jiajie Jin and Yinuo Wang and Hao Wang and Yutao Zhu and Ji-Rong Wen and Yuan Lu and Zhicheng Dou},
  year = {2026},
  eprint = {2510.21618},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2510.21618}
}
```

## Differences in the alternative template

- Fonts: Times New Roman as in the original; the Constantia italic lines ("Ah, there's a tool ...") fall back to Georgia italic. Every run is stretched to the original's measured width.
- The 41 small bitmap icons are redrawn as simple vector shapes and differ in detail (globe, brain, wrench, books, robot arm, cart, picture and others).
- The soft shadows under the Tool Server panel, tool pills and reward boxes (bitmaps in the original) are approximated with stacked translucent shapes.
- Wavy "multiple steps" lines are fitted sine curves; dash phases on some dashed boxes are not matched.
- Text under 6.2 pt is as small in the original.

[All figures](../../README.md#reproductions)
