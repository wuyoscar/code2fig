# SCAMPER · Fig. 1 · Four training stages

SCAMPER

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/scamper.webp"><img src="../../assets/ref/scamper.webp" width="100%" alt="SCAMPER · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/scamper.png"><img src="../../assets/rebuilt/scamper.png" width="100%" alt="SCAMPER · Fig. 1 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/scamper/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/scamper)

Unzip, open the `scamper/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 479 paths · 13 image placements

- Embedded fonts or glyphs · Original glyphs drawn as paths
- Measured sizes in PDF points · No live text detected
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 2. The original lettering consists of outlines. Text is outlined in the original. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/scamper.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit `SHAPES` for panels, boxes, bars and arrows, `TEXTS` for labels, `MATHS` for symbols.

## Source and citation

Sirbu et al. *A latent control model for realistic rodent motion*. arXiv:2610.27279, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2610.27279)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{sirbu2026latentcontrolmodelrealistic,
  title = {A latent control model for realistic rodent motion},
  author = {Aidan Sirbu and Charles Y. Zhang and Yuanjia Yang and Bence P. Ölveczky and Talmo D. Pereira and Blake A. Richards},
  year = {2026},
  eprint = {2610.27279},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2610.27279}
}
```

## Differences in the alternative template

- All text in the paper figure is outlined glyphs. Words are live text in Helvetica, fitted to the measured widths. Math is set one glyph at a time in Times and STIX, positioned on the measured glyph boxes; typeface shapes differ from Computer Modern.
- The mocap strip (panel 1) and the four rendered rodents are empty grey frames labelled "photo".
- The JAX logo is a simplified redraw. The MuJoCo banner is a two-colour gradient rectangle with live text.
- The crop excludes the caption; page size is 406 x 352.4 pt.

[All figures](../../README.md#reproductions)
