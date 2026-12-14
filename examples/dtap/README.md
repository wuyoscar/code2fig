# DTAP · An environment wheel between two toolbars

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/dtap.webp"><img src="../../assets/ref/dtap.webp" width="100%" alt="DTAP · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/dtap.png"><img src="../../assets/rebuilt/dtap.png" width="100%" alt="dtap · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/dtap)

Unzip, open the `dtap/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 193 paths · 83 image placements

- Embedded fonts or glyphs · Avenir-Book, AvenirNext-Bold, AvenirNext-Regular
- Measured sizes in PDF points · 21.82, 22.04, 25.09, 27.05, 27.65, 27.93, 30.11, 30.98, 32.07, 34.91
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/dtap/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Chen et al. *DecodingTrust-Agent Platform (DTap): A Controllable and Interactive Red-Teaming Platform for AI Agents*. arXiv:2605.04808, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2605.04808)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{chen2026decodingtrustagentplatformdtapcontrollable,
  title = {DecodingTrust-Agent Platform (DTap): A Controllable and Interactive Red-Teaming Platform for AI Agents},
  author = {Zhaorun Chen and Xun Liu and Haibo Tong and Chengquan Guo and Yuzhou Nie and Jiawei Zhang and Mintong Kang and Chejian Xu and Qichang Liu and Xiaogeng Liu and Tianneng Shi and Chaowei Xiao and Sanmi Koyejo and Percy Liang and Wenbo Guo and Dawn Song and Bo Li},
  year = {2026},
  eprint = {2605.04808},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2605.04808}
}
```

## Differences from the original

- The ring, cards, pills, frames, hatch bars and connectors are vector; ring labels are live text on a circular path.
- Cropped from the paper: the 80 app screenshots, logos and small icons, downsampled to keep the folder small.
- The ring text size is estimated and the hatch pattern approximated.

[All figures](../../README.md#gallery)
