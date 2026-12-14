# WildTeaming · Two-column mining and composition

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/wildteaming.webp"><img src="../../assets/ref/wildteaming.webp" width="100%" alt="WildTeaming · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/wildteaming.png"><img src="../../assets/rebuilt/wildteaming.png" width="100%" alt="wildteaming · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/wildteaming)

Unzip, open the `wildteaming/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

3 drawing groups · 57 paths · 26 image placements

- Embedded fonts or glyphs · AvenirNext-Bold, AvenirNext-DemiBold, AvenirNext-Medium, STIXGeneral-Italic, STIXGeneral-Regular, STIXVariants-Regular
- Measured sizes in PDF points · 5.57, 5.84, 6.17, 7.43, 7.84, 8.23, 8.25, 8.68, 9.91, 12.38
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/wildteaming.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/wildteaming/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Jiang et al. *WildTeaming at Scale: From In-the-Wild Jailbreaks to (Adversarially) Safer Language Models*. arXiv:2406.18510, 2024. Fig. 1. [Paper](https://arxiv.org/abs/2406.18510)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{jiang2024wildteamingscaleinthewildjailbreaks,
  title = {WildTeaming at Scale: From In-the-Wild Jailbreaks to (Adversarially) Safer Language Models},
  author = {Liwei Jiang and Kavel Rao and Seungju Han and Allyson Ettinger and Faeze Brahman and Sachin Kumar and Niloofar Mireshghallah and Ximing Lu and Maarten Sap and Yejin Choi and Nouha Dziri},
  year = {2024},
  eprint = {2406.18510},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2406.18510}
}
```

## Notes

Neutral placeholders illustrate the annotation structure and selection loop.

[All figures](../../README.md#gallery)
