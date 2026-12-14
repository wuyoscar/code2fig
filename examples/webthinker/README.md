# WebThinker · Nested reasoning, search and writing

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/webthinker.webp"><img src="../../assets/ref/webthinker.webp" width="100%" alt="WebThinker · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/webthinker.png"><img src="../../assets/rebuilt/webthinker.png" width="100%" alt="webthinker · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/webthinker)

Unzip, open the `webthinker/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 207 paths · 10 image placements

- Embedded fonts or glyphs · TimesNewRomanPS-BoldItalicMT, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT, Wingdings-Regular
- Measured sizes in PDF points · 8.05, 8.4, 9.0, 9.6, 9.95, 10.55, 11.05, 12.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/webthinker/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Li et al. *WebThinker: Empowering Large Reasoning Models with Deep Research Capability*. arXiv:2504.21776, 2025. Fig. 3. [Paper](https://arxiv.org/abs/2504.21776)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{li2025webthinkerempoweringlargereasoning,
  title = {WebThinker: Empowering Large Reasoning Models with Deep Research Capability},
  author = {Xiaoxi Li and Jiajie Jin and Guanting Dong and Hongjin Qian and Yongkang Wu and Ji-Rong Wen and Yutao Zhu and Zhicheng Dou},
  year = {2025},
  eprint = {2504.21776},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2504.21776}
}
```

## Differences from the original

- Boxes keep the measured dash patterns; circles, bubbles, arrows and wavy lines are vector.
- Cropped from the paper: the ten small icons. Corner radii of the three large frames are estimated.

[All figures](../../README.md#gallery)
