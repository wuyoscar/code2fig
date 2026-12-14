# CUA-Lite · Rollout, render and record paths

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/cua-lite.webp"><img src="../../assets/ref/cua-lite.webp" width="100%" alt="CUA-Lite · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/cua-lite.png"><img src="../../assets/rebuilt/cua-lite.png" width="100%" alt="cua-lite · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/cua-lite)

Unzip, open the `cua-lite/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

25 drawing groups · 80 paths · 35 image placements

- Embedded fonts or glyphs · F101, F124, F47, F49, F7
- Measured sizes in PDF points · 9.6, 9.75, 10.5, 11.25
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/cua-lite.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/cua-lite/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Zhou et al. *CUA-Lite: An Open Platform for Computer Use Agents*. arXiv:2610.26071, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2610.26071v1)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{zhou2026cualiteopenplatformcomputer,
  title = {CUA-Lite: An Open Platform for Computer Use Agents},
  author = {Zhanhui Zhou and Weichen Zhang and Haoran Liu and Lingjie Chen and Tianneng Shi and Kevin Lin and Zhengyuan Yang and Lijuan Wang and Dawn Song},
  year = {2026},
  eprint = {2610.26071},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2610.26071}
}
```

## Notes

The three interface blocks and return path follow the original overview. Screens are drawn with primitives.

[All figures](../../README.md#gallery)
