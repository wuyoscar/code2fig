# ReFuse · Two feature streams and a shared threshold

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/refuse.webp"><img src="../../assets/ref/refuse.webp" width="100%" alt="ReFuse · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/refuse.png"><img src="../../assets/rebuilt/refuse.png" width="100%" alt="refuse · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/refuse)

Unzip, open the `refuse/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

130 drawing groups · 209 paths · 0 image placements

- Embedded fonts or glyphs · TeXGyrePagella-Italic, TeXGyrePagella-Regular
- Measured sizes in PDF points · 5.21, 5.86, 8.02, 9.02
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/refuse/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Hazimeh et al. *Beyond the Prompt: Leveraging Pre-Decoding States for Jailbreak Detection in dLLMs*. arXiv:2611.10258, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2611.10258v1)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{hazimeh2026promptleveragingpredecodingstates,
  title = {Beyond the Prompt: Leveraging Pre-Decoding States for Jailbreak Detection in dLLMs},
  author = {Adam Hazimeh and Amel Abdelraheem and Ke Wang and Mariam Salman and Ljiljana Dolamic and Gérôme Bovet and Pascal Frossard},
  year = {2026},
  eprint = {2611.10258},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2611.10258}
}
```

## Differences from the original

- Fully vector, nothing cropped. The quote and the two answers, outlined glyphs in the paper, are live text here with an estimated size.
- TeX Gyre Pagella maps to Palatino; the answer text is a little bolder than the original.

[All figures](../../README.md#gallery)
