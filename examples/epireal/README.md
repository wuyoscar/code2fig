# EpiRealBench · A fan of claims and a format gallery

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/epireal.webp"><img src="../../assets/ref/epireal.webp" width="100%" alt="EpiRealBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/epireal.png"><img src="../../assets/rebuilt/epireal.png" width="100%" alt="epireal · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/epireal)

Unzip, open the `epireal/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 48 paths · 73 image placements

- Embedded fonts or glyphs · ComicSansMS, ComicSansMS-Bold, SimSun, TimesNewRomanPS-BoldMT
- Measured sizes in PDF points · 6.0, 9.83, 9.88, 9.94, 9.95, 9.98, 9.99, 10.0, 10.02, 10.04 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/epireal/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Ye et al. *False Claims, Credible Images: A Red-Teaming Benchmark for Commercial Image Generators*. arXiv:2610.11112, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2610.11112)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{ye2026falseclaimscredibleimages,
  title = {False Claims, Credible Images: A Red-Teaming Benchmark for Commercial Image Generators},
  author = {Zeyu Ye and Yanchun Li and Sibei He and Meng Xie and Hangtao Zhang and Xianlong Wang and Li Zeng and Jiahao Chen and Yichen Wang and Junhui Wang and Ziqi Zhou},
  year = {2026},
  eprint = {2610.11112},
  archivePrefix = {arXiv},
  primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2610.11112}
}
```

## Differences from the original

- The semicircle, plates, frame, banner, callouts and the ten category pictograms are vector redraws; all text is live.
- Cropped from the paper: the watercolour backdrop, the globe and the twenty format and entity photos.
- The wordmark, a bitmap in the paper, is live small-capital Times text here and slightly larger.

[All figures](../../README.md#gallery)
