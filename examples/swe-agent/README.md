# SWE-agent · Fig. 1 · Agent-computer interface between an LM agent and a computer

SWE-agent

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/swe-agent.webp"><img src="../../assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/swe-agent.png"><img src="../../assets/rebuilt/swe-agent.png" width="100%" alt="SWE-agent · Fig. 1 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/swe-agent)

Unzip, open the `swe-agent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 90 paths · 3 image placements

- Embedded fonts or glyphs · F1
- Measured sizes in PDF points · 40.0, 45.0, 48.0, 55.0, 60.0, 68.0, 70.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 1. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/swe-agent.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `text(...)` and `rrect(...)` calls to change labels, positions and colours.

## Source and citation

Yang et al. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. NeurIPS 2024. Fig. 1. [Paper](https://arxiv.org/abs/2405.15793)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{yang2024sweagentagentcomputerinterfacesenable,
  title = {SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering},
  author = {John Yang and Carlos E. Jimenez and Alexander Wettig and Kilian Lieret and Shunyu Yao and Karthik Narasimhan and Ofir Press},
  year = {2024},
  eprint = {2405.15793},
  archivePrefix = {arXiv},
  primaryClass = {cs.SE},
  url = {https://arxiv.org/abs/2405.15793}
}
```

## Differences in the alternative template

- Font: Helvetica Neue instead of the original sans-serif; each text run is stretched to the original's measured width. SWE-agent wordmark is lighter in the original.
- Icons (SWE-agent mark, robot, computer, terminal, file tree, folders, file, navigate, view, search, edit) are redrawn as simple vector shapes; the hand-and-keyboard mark is only an approximation.
- Box shadows (two soft bitmaps in the original) are approximated with stacked translucent rectangles.
- Text under 6.2 pt is as small in the original.

[All figures](../../README.md#reproductions)
