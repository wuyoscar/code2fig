# AgentFlow · Fig. 2 · A multi-turn system and one expanded turn

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/agentflow.webp"><img src="../../assets/ref/agentflow.webp" width="100%" alt="AgentFlow · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/agentflow.png"><img src="../../assets/rebuilt/agentflow.png" width="100%" alt="agentflow · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/agentflow)

Unzip, open the `agentflow/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

12 drawing groups · 193 paths · 5 image placements

- Embedded fonts or glyphs · CambriaMath, ComicSansMS, ComicSansMS-Bold, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 8.25, 8.27, 9.0, 9.75, 9.77, 12.0, 12.02, 12.75, 12.77, 18.02
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/agentflow.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentflow/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Li et al. *In-the-Flow Agentic System Optimization for Effective Planning and Tool Use*. arXiv:2510.05592, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2510.05592)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{li2026intheflowagenticoptimizationeffective,
  title = {In-the-Flow Agentic System Optimization for Effective Planning and Tool Use},
  author = {Zhuofeng Li and Haoxiang Zhang and Seungju Han and Sheng Liu and Jianwen Xie and Yu Zhang and Yejin Choi and James Zou and Pan Lu},
  year = {2026},
  eprint = {2510.05592},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2510.05592}
}
```

## Notes

Repeated planning steps on the left link to module inputs and outputs on the right.

[All figures](../../README.md#gallery)
