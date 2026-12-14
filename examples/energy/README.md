# Shaping Useful Noise · One contour envelope, two distributions

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/energy.webp"><img src="../../assets/ref/energy.webp" width="100%" alt="Shaping Useful Noise · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/energy.png"><img src="../../assets/rebuilt/energy.png" width="100%" alt="energy · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/energy)

Unzip, open the `energy/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

6 drawing groups · 52 paths · 0 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold, DejaVuSans-Oblique, DejaVuSerif
- Measured sizes in PDF points · 7.14, 8.4, 8.82, 10.2, 10.8, 12.0, 12.6, 16.8, 18.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/energy.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/energy/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Choi et al. *Shaping Useful Noise: Energy Distributions Predict Visual Pretraining Quality*. arXiv:2611.11962, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2611.11962v1)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{choi2026shapingusefulnoiseenergy,
  title = {Shaping Useful Noise: Energy Distributions Predict Visual Pretraining Quality},
  author = {Ching Lam Choi and Antonio Torralba and Phillip Isola and Stefanie Jegelka},
  year = {2026},
  eprint = {2611.11962},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG},
  url = {https://arxiv.org/abs/2611.11962}
}
```

## Notes

Ellipses are a conceptual illustration. Axis-free contours do not represent fitted observations.

[All figures](../../README.md#gallery)
