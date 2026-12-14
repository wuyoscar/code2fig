# SAVER · Five linked facets and a governance map

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/saver.webp"><img src="../../assets/ref/saver.webp" width="100%" alt="SAVER · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/saver.png"><img src="../../assets/rebuilt/saver.png" width="100%" alt="saver · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/saver)

Unzip, open the `saver/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 78 paths · 149 image placements

- Embedded fonts or glyphs · ArialMT, Cambria, Cambria-Bold, Cambria-BoldItalic, CambriaMath, Chalkboard, CourierNewPSMT, DengXian-Bold, TimesNewRomanPS-BoldItalicMT
- Measured sizes in PDF points · 18.11, 20.07, 27.93, 32.07, 66.11
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/saver/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Chen et al. *Safety in Self-Evolving Agents: A Survey*. arXiv:2610.00093, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2610.00093)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{chen2026safetyselfevolvingagentssurvey,
  title = {Safety in Self-Evolving Agents: A Survey},
  author = {Jiahao Chen and Zhou Feng and Oubo Ma and Yichen Yan and Ruixiao Lin and Hangtao Zhang and Linkang Du and Hengyu An and Yong Yang and Jun Liu and Junhao Li and Naen Xu and Chunyi Zhou and Yuan Su and Zehao Jin and Qianli Ma and Leyi Qi and Yiming Wang and Zhe Ma and Yuwen Pu and Mengyao Du and Yuanyi Song and Enhao Huang and Zhihui Fu and Jun Wang and Jinfeng Li and Yuefeng Chen and Hui Xue and Yiming Li and Tianyu Du and Shouling Ji},
  year = {2026},
  eprint = {2610.00093},
  archivePrefix = {arXiv},
  primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2610.00093}
}
```

## Differences from the original

- Frames, cards, dots, connectors, arrows and all labels are vector.
- Cropped from the paper: about 96 illustrations, including the petals, robot, ring and icons, placed at their exact transforms.
- Cambria falls back to Caladea or Georgia. The band behind the top cards is a plain rectangle where the original slants.

[All figures](../../README.md#gallery)
