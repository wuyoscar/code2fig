# VSI-Bench · Table 1 · Evaluation results with radar chart

VSI-Bench

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/vsi-bench.webp"><img src="../../assets/ref/vsi-bench.webp" width="100%" alt="VSI-Bench · Table 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/vsi-bench.png"><img src="../../assets/rebuilt/vsi-bench.png" width="100%" alt="VSI-Bench · Table 1 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/vsi-bench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/vsi-bench)

Unzip, open the `vsi-bench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

2 drawing groups · 157 paths · 0 image placements

- Embedded fonts or glyphs · NimbusMonL-ReguObli, NimbusRomNo9L-Regu, NimbusRomNo9L-ReguItal, TimesNewRomanPSMT
- Measured sizes in PDF points · 4.25, 5.04, 6.98, 7.19
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 5. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/vsi-bench.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for shading, rules and the radar polygons.

## Source and citation

Yang et al. *Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces*. arXiv:2412.14171, 2025. Table 1. [Paper](https://arxiv.org/abs/2412.14171)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{yang2025thinkingspacemultimodallarge,
  title = {Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces},
  author = {Jihan Yang and Shusheng Yang and Anjali W. Gupta and Rilyn Han and Li Fei-Fei and Saining Xie},
  year = {2025},
  eprint = {2412.14171},
  archivePrefix = {arXiv},
  primaryClass = {cs.CV},
  url = {https://arxiv.org/abs/2412.14171}
}
```

## Differences in the alternative template

- Reproduces the table and the radar chart of the same float; the caption below them is not included.
- Nimbus Roman, Nimbus Mono and Times New Roman are replaced by Times New Roman and Courier New; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions)
