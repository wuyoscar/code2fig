# MedMemoryBench · Fig. 3 · Four-stage data construction pipeline

MedMemoryBench

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/medmemorybench.webp"><img src="../../assets/ref/medmemorybench.webp" width="100%" alt="MedMemoryBench · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/medmemorybench.png"><img src="../../assets/rebuilt/medmemorybench.png" width="100%" alt="MedMemoryBench · Fig. 3 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/medmemorybench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/medmemorybench)

Unzip, open the `medmemorybench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

2 drawing groups · 155 paths · 70 image placements

- Embedded fonts or glyphs · BerlinSansFB-Reg, Calibri-Bold, MicrosoftYaHei-Bold, TimesNewRomanPS-BoldMT, TimesNewRomanPSMT, TimesNewRomanUni
- Measured sizes in PDF points · 14.05, 14.4, 16.55, 18.0, 20.05, 24.0, 24.7, 27.95, 32.05, 39.95 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 4. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/medmemorybench.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` to choose one). Edit the `PATHS` and `TEXT` tables in `draw.py` to change shapes and labels.

## Source and citation

Wang et al. *MedMemoryBench: Benchmarking Agent Memory in Personalized Healthcare*. arXiv:2605.11814, 2026. Fig. 3. [Paper](https://arxiv.org/abs/2605.11814)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{wang2026medmemorybenchbenchmarkingagentmemory,
  title = {MedMemoryBench: Benchmarking Agent Memory in Personalized Healthcare},
  author = {Yihao Wang and Haoran Xu and Renjie Gu and Yixuan Ye and Xinyi Chen and Xinyu Mu and Yuan Gao and Chunxiao Guo and Peng Wei and Jinjie Gu and Huan Li and Ke Chen and Lidan Shou},
  year = {2026},
  eprint = {2605.11814},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2605.11814}
}
```

## Differences in the alternative template

- Page size 471 × 174 pt, the printed size of the figure. Text is live and follows the original text layer.
- Panels, cards, bubbles, block arrows and borders are the original vector shapes, stored as path data in `PATHS`.
- Fonts: Times New Roman as in the original. Helvetica Neue replaces Calibri and Berlin Sans FB (note box). The Microsoft YaHei bullet dots are Times New Roman bullets.
- Character illustrations are left as grey frames: the patient avatar (large, small and in the profile ring), the physician and the small doctor avatars.
- Redrawn as simple vector shapes, differing from the originals: robots, document and book icons, the Historical Sessions stack, memory cylinder, funnel, clipboards, check badges, extended-profile icons, doctor/shield/pen icons and row icons.
- The hand-hatched circles (Q1–Q5, event graph, legend) are redrawn with a pattern fill; the blue graph arrows and the Memory Feedback arrow are redrawn with plain strokes.
- "PASS" and "REVISE" are live text added over redrawn pills; they were part of a bitmap in the original.

[All figures](../../README.md#reproductions)
