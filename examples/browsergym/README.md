# BrowserGym · Nested browser experiment layers

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/browsergym.webp"><img src="../../assets/ref/browsergym.webp" width="100%" alt="BrowserGym · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/browsergym.png"><img src="../../assets/rebuilt/browsergym.png" width="100%" alt="browsergym · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/browsergym)

Unzip, open the `browsergym/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

23 drawing groups · 76 paths · 27 image placements

- Embedded fonts or glyphs · Helvetica, Verdana
- Measured sizes in PDF points · 4.2, 4.36, 5.02, 5.21, 5.78, 5.86, 6.38, 6.54, 8.28, 9.72
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/browsergym.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/browsergym/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Chezelles et al. *The BrowserGym Ecosystem for Web Agent Research*. arXiv:2412.05467, 2025. Fig. 1. [Paper](https://arxiv.org/abs/2412.05467)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{dechezelles2025browsergymecosystemwebagent,
  title = {The BrowserGym Ecosystem for Web Agent Research},
  author = {Thibault Le Sellier De Chezelles and Maxime Gasse and Alexandre Drouin and Massimo Caccia and Léo Boisvert and Megh Thakkar and Tom Marty and Rim Assouel and Sahar Omidi Shayegan and Lawrence Keunho Jang and Xing Han Lù and Ori Yoran and Dehan Kong and Frank F. Xu and Siva Reddy and Quentin Cappart and Graham Neubig and Ruslan Salakhutdinov and Nicolas Chapados and Alexandre Lacoste},
  year = {2025},
  eprint = {2412.05467},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG},
  url = {https://arxiv.org/abs/2412.05467}
}
```

## Notes

Nested panels separate the agent, browser interface, environments and experiment tools.

[All figures](../../README.md#gallery)
