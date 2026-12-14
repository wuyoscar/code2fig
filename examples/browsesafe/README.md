# BrowseSafe++ · One domain wheel and four page views

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/browsesafe.webp"><img src="../../assets/ref/browsesafe.webp" width="100%" alt="BrowseSafe++ · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/browsesafe.png"><img src="../../assets/rebuilt/browsesafe.png" width="100%" alt="browsesafe · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/browsesafe)

Unzip, open the `browsesafe/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 206 paths · 3 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold
- Measured sizes in PDF points · 5.0, 5.3
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsesafe/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Chen et al. *BrowseSafe++: Benchmarking Prompt Injection Detection Across Web Contexts, Languages, and Browser Views*. arXiv:2610.17457, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2610.17457)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{chen2026browsesafebenchmarkingpromptinjection,
  title = {BrowseSafe++: Benchmarking Prompt Injection Detection Across Web Contexts, Languages, and Browser Views},
  author = {Yuetian Chen and Kaiyuan Zhang and Yuntao Du and Thomas Li and Mark Tenenholtz and Kyle Polley and Jerry Ma and Denis Yarats and Ninghui Li},
  year = {2026},
  eprint = {2610.17457},
  archivePrefix = {arXiv},
  primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2610.17457}
}
```

## Differences from the original

- The wheel, legend, icons and pills are vector. The sixteen evidence cards, one tilted bitmap in the paper, are rebuilt as live text warped to each card's measured corners.
- Cropped from the paper: the four screenshot thumbnails. Lines in the smaller cards sit up to half a line off.

[All figures](../../README.md#gallery)
