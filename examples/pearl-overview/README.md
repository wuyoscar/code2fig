# PEARL · Fig. 1 · Behavior, intervention and evaluation

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/pearl-overview.webp"><img src="../../assets/ref/pearl-overview.webp" width="100%" alt="PEARL · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/pearl-overview.png"><img src="../../assets/rebuilt/pearl-overview.png" width="100%" alt="pearl-overview · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/pearl-overview)

Unzip, open the `pearl-overview/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 66 paths · 0 image placements

- Embedded fonts or glyphs · CMSY7, NimbusSanL-Bold, NimbusSanL-Regu, NimbusSanL-ReguItal
- Measured sizes in PDF points · 4.98, 6.97, 8.97
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/pearl-overview.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-overview/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

He et al. *Suppressing Misaligned Behaviors in Language Models, Durably*. arXiv:2611.05358, 2026. Fig. 1. [Paper](https://arxiv.org/abs/2611.05358v1)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{he2026suppressingmisalignedbehaviorslanguage,
  title = {Suppressing Misaligned Behaviors in Language Models, Durably},
  author = {Luxi He and Pengcheng Jiang and Jifan Zhang and Jiawei Han and Danqi Chen},
  year = {2026},
  eprint = {2611.05358},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2611.05358}
}
```

## Notes

The small response curves illustrate the figure layout. They do not encode measurements.

[All figures](../../README.md#gallery)
