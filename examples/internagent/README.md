# InternAgent · Fig. 2 · Three capabilities of the closed-loop scientist agent

InternAgent

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/internagent.webp"><img src="../../assets/ref/internagent.webp" width="100%" alt="InternAgent · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/internagent.png"><img src="../../assets/rebuilt/internagent.png" width="100%" alt="InternAgent · Fig. 2 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/internagent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/internagent)

Unzip, open the `internagent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 48 paths · 32 image placements

- Embedded fonts or glyphs · ComicSansMS
- Measured sizes in PDF points · 3.93, 5.02, 6.11, 6.98, 8.07, 8.95, 10.04, 10.47, 12.0, 13.96
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 4. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/internagent.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found) · Comic Sans MS installed. Edit the `PATHS` and `TEXTS` lists for shapes and labels, and the `icon_*` functions for icons.

## Source and citation

InternAgent Team. *InternAgent: When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification*. arXiv:2505.16938, 2025. Fig. 2. [Paper](https://arxiv.org/abs/2505.16938)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{internagentteam2025internagentagentscientist,
  title = {InternAgent: When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification},
  author = {InternAgent Team and Bo Zhang and Shiyang Feng and Xiangchao Yan and Jiakang Yuan and Runmin Ma and Yusong Hu and Zhiyin Yu and Xiaohan He and Songtao Huang and Shaowei Hou and Zheng Nie and Zhilong Wang and Jinyao Liu and Tianshuo Peng and Peng Ye and Dongzhan Zhou and Shufei Zhang and Xiaosong Wang and Yilan Zhang and Meng Li and Zhongying Tu and Xiangyu Yue and Wangli Ouyang and Bowen Zhou and Lei Bai},
  year = {2025},
  eprint = {2505.16938},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2505.16938}
}
```

## Differences in the alternative template

- Font is Comic Sans MS as in the original; text positions and run widths follow the original runs.
- All 32 bitmap icons (people, lab equipment, logos, arrows, server, chart) are redrawn as simple vector shapes; their inner detail and colours are approximate.
- The arXiv and PubMed logos are redrawn with live text in Arial Bold; the Semantic Scholar mark is a simple path. The "aider" tile is live monospace text.
- The grey ring behind "Context Memory" is two plain arc arrows.
- Page size is 397.0 x 306.0 pt; Chrome rounds the width down by 0.04 pt.

[All figures](../../README.md#reproductions)
