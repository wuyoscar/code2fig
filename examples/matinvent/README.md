# MatInvent · Fig. 4 · Magnet design: target distribution, progress, examples

MatInvent

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/matinvent.webp"><img src="../../assets/ref/matinvent.webp" width="100%" alt="MatInvent · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/matinvent.png"><img src="../../assets/rebuilt/matinvent.png" width="100%" alt="MatInvent · Fig. 4 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/matinvent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/matinvent)

Unzip, open the `matinvent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

260 drawing groups · 457 paths · 5 image placements

- Embedded fonts or glyphs · GraphikNaturel-Black4, GraphikNaturel-Bold2, GraphikNaturel-Medium, GraphikNaturel-Regular10, GraphikNaturel-RegularItalic3, GraphikNaturel-Semibold2, HardingText-Regular
- Measured sizes in PDF points · 3.5, 4.5, 5.5, 6.5, 9.3
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 6. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/matinvent.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found; without one the script writes `figure.svg` only). Edit the data lists at the top (`DENSITY`, `MARGINAL`, `POINTS`, `SERIES_*`, `BARS`, `TEXT`) to change plotted values and labels.

## Source and citation

Chen et al. *Accelerating inverse materials design using generative diffusion models with reinforcement learning*. Nature Machine Intelligence 8, 1812-1822, 2026. Fig. 4. [Paper](https://www.nature.com/articles/s42256-026-01334-5)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@article{chen2026accelerating,
  title = {Accelerating inverse materials design using generative diffusion models with reinforcement learning},
  author = {Chen, Junwu and Guo, Jeff and Fako, Edvin and Schwaller, Philippe},
  journal = {Nature Machine Intelligence},
  volume = {8},
  number = {11},
  pages = {1812--1822},
  year = {2026},
  doi = {10.1038/s42256-026-01334-5},
  url = {https://doi.org/10.1038/s42256-026-01334-5}
}
```

## Differences in the alternative template

- The four crystal-structure renderings in panel e are empty grey frames labelled "structure".
- Contours, marginal curves, scatter points, line series and axis geometry are the values read from the original vector drawing (contour and curve outlines simplified to 0.03 pt).
- The colour bar is a 13-stop vector gradient sampled from the original bitmap.
- Font: Arial in place of Graphik Naturel; text widths differ slightly.
- The overbar in the space group of the LiMn8FeO10 label is a combining macron and sits slightly off the original position.
- The figure crop excludes the caption.

[All figures](../../README.md#reproductions)
