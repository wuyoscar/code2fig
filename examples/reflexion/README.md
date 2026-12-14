# Reflexion · Reflection across three tasks

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/reflexion.webp"><img src="../../assets/ref/reflexion.webp" width="100%" alt="Reflexion · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/reflexion.png"><img src="../../assets/rebuilt/reflexion.png" width="100%" alt="reflexion · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/reflexion)

Unzip, open the `reflexion/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 127 paths · 0 image placements

- Embedded fonts or glyphs · font000000002a1566ab
- Measured sizes in PDF points · 9.0, 11.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/reflexion/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Shinn et al. *Reflexion: Language Agents with Verbal Reinforcement Learning*. arXiv:2303.11366, 2023. Fig. 1. [Paper](https://arxiv.org/abs/2303.11366)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{shinn2023reflexionlanguageagentsverbal,
  title = {Reflexion: Language Agents with Verbal Reinforcement Learning},
  author = {Noah Shinn and Federico Cassano and Edward Berman and Ashwin Gopinath and Karthik Narasimhan and Shunyu Yao},
  year = {2023},
  eprint = {2303.11366},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2303.11366}
}
```

## Differences from the original

- Fully vector, nothing cropped. The paper's mono font has no Unicode map, so all 87 runs were transcribed by hand.
- Courier New and Arial replace the embedded fonts; arrowheads are approximated.

[All figures](../../README.md#gallery)
