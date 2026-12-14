# GUI agent survey · Cross-application document workflow

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/gui-agents.webp"><img src="../../assets/ref/gui-agents.webp" width="100%" alt="GUI agent survey · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/gui-agents.png"><img src="../../assets/rebuilt/gui-agents.png" width="100%" alt="gui-agents · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/gui-agents)

Unzip, open the `gui-agents/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

7 drawing groups · 5 paths · 41 image placements

- Embedded fonts or glyphs · Calibri-Bold, Candara-Bold
- Measured sizes in PDF points · 24.96, 30.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/gui-agents.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gui-agents/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Zhang et al. *Large Language Model-Brained GUI Agents: A Survey*. arXiv:2411.18279, 2025. Fig. 1. [Paper](https://arxiv.org/abs/2411.18279)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{zhang2025largelanguagemodelbrainedgui,
  title = {Large Language Model-Brained GUI Agents: A Survey},
  author = {Chaoyun Zhang and Shilin He and Jiaxu Qian and Bowen Li and Liqun Li and Si Qin and Yu Kang and Minghua Ma and Guyue Liu and Qingwei Lin and Saravan Rajmohan and Dongmei Zhang and Qi Zhang},
  year = {2025},
  eprint = {2411.18279},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2411.18279}
}
```

## Notes

Six drawn app surfaces show how a request moves between tools.

[All figures](../../README.md#gallery)
