# BlenderWorld · A radial taxonomy of design tasks

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/blenderworld.webp"><img src="../../assets/ref/blenderworld.webp" width="100%" alt="BlenderWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/blenderworld.png"><img src="../../assets/rebuilt/blenderworld.png" width="100%" alt="blenderworld · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/blenderworld)

Unzip, open the `blenderworld/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

53 drawing groups · 2023 paths · 83 image placements

- Embedded fonts or glyphs · Futura-Medium, Futura-MediumItalic
- Measured sizes in PDF points · 13.01, 14.99, 15.0, 15.51, 15.99, 16.61, 19.59, 19.7, 19.81, 20.1 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/blenderworld/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Fang et al. *BlenderWorld: Benchmarking Visual Agents for 3D Creation from Real-World References*. arXiv:2610.23986, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2610.23986)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{fang2026blenderworldbenchmarkingvisualagents,
  title = {BlenderWorld: Benchmarking Visual Agents for 3D Creation from Real-World References},
  author = {Xinyu Fang and Yuchi Wang and Weihao Yu and Rongyao Fang and Zhaohai Li and Zhixun Li and Tiancheng Gu and Xilin Wei and Yuhang Zang and Hongsheng Li and Dahua Lin and Guofeng Zhang and Shuai Bai and Zhibo Yang and Dayiheng Liu},
  year = {2026},
  eprint = {2610.23986},
  archivePrefix = {arXiv},
  primaryClass = {cs.CV},
  url = {https://arxiv.org/abs/2610.23986}
}
```

## Differences from the original

- Wedges, sides, cards and rings are measured vector paths; all labels are live text. Avenir Next Demi Bold replaces Futura Medium, which Chrome embeds as Type 3.
- The 83 photos, renders, the mascot and the logo are cropped from the paper at reduced resolution (720 px, JPEG).
- The inner-ring labels are lighter in weight than the original and the wedge shading is approximate.

[All figures](../../README.md#gallery)
