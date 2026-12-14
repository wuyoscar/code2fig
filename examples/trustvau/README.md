# TrustVAU · From event descriptions to matching

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/trustvau.webp"><img src="../../assets/ref/trustvau.webp" width="100%" alt="TrustVAU · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/trustvau.png"><img src="../../assets/rebuilt/trustvau.png" width="100%" alt="trustvau · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/trustvau)

Unzip, open the `trustvau/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 104 paths · 8 image placements

- Embedded fonts or glyphs · CambriaMath, ComicSansMS, ComicSansMS-Bold, ComicSansMS-BoldItalic, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 6.95, 8.5, 9.95, 12.0, 14.05, 15.95, 18.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/trustvau/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Leng et al. *Towards Trustworthy Video Anomaly Understanding: A Class-Guided Chain-of-Evaluation Metric and An Anomaly-focused Meta-Benchmark*. ICML 2026. Fig. 1. [Paper](https://openreview.net/forum?id=7waVdY1WmW)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@inproceedings{leng2026trustworthyvau,
  title = {Towards Trustworthy Video Anomaly Understanding: A Class-Guided Chain-of-Evaluation Metric and An Anomaly-focused Meta-Benchmark},
  author = {Jiaxu Leng and Zhoujie Huang and Mingpi Tan and Zhanjie Wu and Xinbo Gao},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning (ICML)},
  year = {2026},
  url = {https://openreview.net/forum?id=7waVdY1WmW}
}
```

## Differences from the original

- Fully vector, nothing cropped, including the funnel, warning and pencil icons, which are simplified.
- Cambria Math falls back to STIX Two; formulas were transcribed by eye.

[All figures](../../README.md#gallery)
