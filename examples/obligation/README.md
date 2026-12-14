# ObligationBench · Three parallel panels and a review lane

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/obligation.webp"><img src="../../assets/ref/obligation.webp" width="100%" alt="ObligationBench · Fig. 4 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/obligation.png"><img src="../../assets/rebuilt/obligation.png" width="100%" alt="obligation · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/obligation)

Unzip, open the `obligation/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 466 paths · 0 image placements

- Embedded fonts or glyphs · CambriaMath, TimesNewRomanPS-BoldItalicMT, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 5.64, 6.12, 6.72, 6.96, 7.08, 7.44, 7.56, 7.92, 8.04, 8.16 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/obligation.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/obligation/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Feng et al. *Safe Actions Alone Do Not Ensure Safe Agents: Identifying Unfulfilled Obligations with Guard Models*. arXiv:2610.11773, 2026. Fig. 4. [Paper](https://arxiv.org/abs/2610.11773)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{feng2026safeactionsensuresafe,
  title = {Safe Actions Alone Do Not Ensure Safe Agents: Identifying Unfulfilled Obligations with Guard Models},
  author = {Youwei Feng and Yitong Zhang and Yuetong Liu and Jia Li},
  year = {2026},
  eprint = {2610.11773},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2610.11773}
}
```

## Notes

A shared lower lane joins annotation and human review.

[All figures](../../README.md#gallery)
