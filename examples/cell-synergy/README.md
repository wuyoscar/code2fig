# Cell synergy · Fig. 1 · Fusion in CFMs: pipeline, tasks, information decomposition

Cell synergy

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/cell-synergy.webp"><img src="../../assets/ref/cell-synergy.webp" width="100%" alt="Cell synergy · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/cell-synergy.png"><img src="../../assets/rebuilt/cell-synergy.png" width="100%" alt="cell-synergy · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cell-synergy/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/cell-synergy)

Unzip, open the `cell-synergy/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

8 drawing groups · 143 paths · 24 image placements

- Embedded fonts or glyphs · GraphikNaturel-Black, GraphikNaturel-Regular2, GraphikNaturel-RegularItalic
- Measured sizes in PDF points · 4.38, 4.5, 6.33, 6.5, 9.3
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/cell-synergy.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found; without one the script writes `figure.svg` only). Edit `ITEMS` (boxes, tables, arrows, icons), `TEXT` (labels) and the `FRAMES_*` lists (image placeholders).

## Source and citation

Richter et al. *Multimodal cell foundation models require synergistic integration beyond alignment*. Nature Machine Intelligence 8, 1756-1772, 2026. Fig. 1. [Paper](https://www.nature.com/articles/s42256-026-01328-3)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@article{richter2026multimodal,
  title = {Multimodal cell foundation models require synergistic integration beyond alignment},
  author = {Richter, Till and Zimmermann, Eric and Hall, James and Theis, Fabian J. and Raghavan, Srivatsan and Winter, Peter S. and Amini, Ava P. and Crawford, Lorin},
  journal = {Nature Machine Intelligence},
  volume = {8},
  number = {11},
  pages = {1756--1772},
  year = {2026},
  doi = {10.1038/s42256-026-01328-3},
  url = {https://doi.org/10.1038/s42256-026-01328-3}
}
```

## Differences from the original

- Histology slide and crops, spatial expression maps and the panel c plots are empty grey frames with a short label; the pie chart and legend inside them are not drawn.
- Panel a funnels, panel b connectors and the panel d circles, link bands and arrows were bitmaps or shaded clips in the original; they are redrawn as vector gradients and approximate the original colours and edges.
- The grey cell icon in panel d is a simple shaded blob with a dark disc; the pink tissue inside the magnifier is a flat disc.
- Font: Arial in place of the journal font; text widths differ slightly.
- The figure crop excludes the caption.

[All figures](../../README.md#reproductions)
