# SWE-bench · Issue, generated patch and tests

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/swebench.webp"><img src="../../assets/ref/swebench.webp" width="100%" alt="SWE-bench · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/swebench.png"><img src="../../assets/rebuilt/swebench.png" width="100%" alt="swebench · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/swebench)

Unzip, open the `swebench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

2 drawing groups · 120 paths · 0 image placements

- Embedded fonts or glyphs · F1
- Measured sizes in PDF points · 18.0, 45.0, 48.0, 52.0, 56.0, 68.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/swebench.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swebench/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Jimenez et al. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*. arXiv:2310.06770, 2024. Fig. 1. [Paper](https://arxiv.org/abs/2310.06770)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{jimenez2024swebenchlanguagemodelsresolve,
  title = {SWE-bench: Can Language Models Resolve Real-World GitHub Issues?},
  author = {Carlos E. Jimenez and John Yang and Alexander Wettig and Shunyu Yao and Kexin Pei and Ofir Press and Karthik Narasimhan},
  year = {2024},
  eprint = {2310.06770},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2310.06770}
}
```

## Notes

A fictional repository and illustrative test outcomes replace the original text.

[All figures](../../README.md#gallery)
