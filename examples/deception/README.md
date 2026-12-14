# DeceptionBench · A pyramid with two independent axes

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/deception.webp"><img src="../../assets/ref/deception.webp" width="100%" alt="DeceptionBench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/deception.png"><img src="../../assets/rebuilt/deception.png" width="100%" alt="deception · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/deception)

Unzip, open the `deception/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 53 paths · 37 image placements

- Embedded fonts or glyphs · Calibri, Calibri-Bold, Calibri-BoldItalic, Consolas-Bold, DengXian-Bold, SegoePrint-Bold
- Measured sizes in PDF points · 5.0, 5.94, 6.0, 6.93, 7.0, 8.0, 9.0, 10.89, 11.0, 13.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/deception.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/deception/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Huang et al. *DeceptionBench: A Comprehensive Benchmark for AI Deception Behaviors in Real-world Scenarios*. arXiv:2510.15501, 2025. Fig. 1. [Paper](https://arxiv.org/abs/2510.15501v2)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{huang2025deceptionbenchcomprehensivebenchmarkai,
  title = {DeceptionBench: A Comprehensive Benchmark for AI Deception Behaviors in Real-world Scenarios},
  author = {Yao Huang and Yitong Sun and Yichi Zhang and Ruochen Zhang and Yinpeng Dong and Xingxing Wei},
  year = {2025},
  eprint = {2510.15501},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2510.15501}
}
```

## Notes

A tiered pyramid organizes the scenario and interaction dimensions.

[All figures](../../README.md#gallery)
