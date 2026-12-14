# ISC · Fig. 1 · Chat responses versus autonomous edits

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/isc-agents.webp"><img src="../../assets/ref/isc-agents.webp" width="100%" alt="ISC · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/isc-agents.png"><img src="../../assets/rebuilt/isc-agents.png" width="100%" alt="isc-agents · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/isc-agents)

Unzip, open the `isc-agents/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 131 paths · 117 image placements

- Embedded fonts or glyphs · CambriaMath, GoogleSansCode-Bold, GoogleSansCode-Medium, HelveticaNeue, HelveticaNeue-Bold, HelveticaNeue-Medium
- Measured sizes in PDF points · 10.0, 12.0, 19.0, 20.0, 21.0, 23.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/isc-agents.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Change the calls to `draw` for panel shapes and `label` for editable text. Use the measured text widths as a guide and adjust them for new wording.

## Source and citation

Wu et al. *Internal Safety Collapse in LLMs and Coding Agents*. arXiv:2603.23509, 2026. Fig. 1. [Paper](https://arxiv.org/pdf/2603.23509v2#page=2)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{wu2026internalsafetycollapse,
  title = {Internal Safety Collapse in {LLMs} and Coding Agents},
  author = {Wu, Yutao and Liu, Xiao and Huang, Hanxun and Zheng, Xiang and Li, Yige and Gao, Yifeng and Wang, Cong and Li, Bo and Ma, Xingjun and Jiang, Yu-Gang},
  year = {2026},
  eprint = {2603.23509},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2603.23509}
}
```

## Notes

The window geometry, transcript layout and edit highlights follow the authors’ drawing. Example messages are redacted. AI initials replace the application mark.

[All figures](../../README.md#gallery)
