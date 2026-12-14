# MultiTrust · Fig. 1 · Framework of the MultiTrust benchmark

MultiTrust

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/multitrust.webp"><img src="../../assets/ref/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/multitrust.png"><img src="../../assets/rebuilt/multitrust.png" width="100%" alt="MultiTrust · Fig. 1 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/multitrust/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/multitrust)

Unzip, open the `multitrust/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 52 paths · 113 image placements

- Embedded fonts or glyphs · ComicSansMS, ComicSansMS-Bold, DINAlternate-Bold, HYZhongDengXianKW, HelveticaNeue, HelveticaNeue-Bold, TimesNewRomanPSMT
- Measured sizes in PDF points · 23.75, 24.0, 27.95, 30.0, 32.05, 39.95, 44.05, 48.0, 54.0, 66.0 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 3. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/multitrust.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` to choose one). Edit the coordinates, colours and the `TEXT` table in `draw.py` to change layout and labels.

## Source and citation

Zhang et al. *MultiTrust: A Comprehensive Benchmark Towards Trustworthy Multimodal Large Language Models*. NeurIPS 2024 Datasets and Benchmarks, 2024. Fig. 1. [Paper](https://arxiv.org/abs/2406.07057)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{zhang2024multitrustcomprehensivebenchmarktrustworthy,
  title = {MultiTrust: A Comprehensive Benchmark Towards Trustworthy Multimodal Large Language Models},
  author = {Yichi Zhang and Yao Huang and Yitong Sun and Chang Liu and Zhe Zhao and Zhengwei Fang and Yifan Wang and Huanran Chen and Xiao Yang and Xingxing Wei and Hang Su and Yinpeng Dong and Jun Zhu},
  year = {2024},
  eprint = {2406.07057},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2406.07057}
}
```

## Differences in the alternative template

- Page size 403 × 289 pt, the printed size of the figure. Text is live; strings, sizes and positions follow the original text layer.
- Fonts: Comic Sans MS, DIN Alternate and Helvetica Neue are used by name; machines without them fall back to a default sans font.
- Photos and illustrations are left as grey frames: panda, two giraffes, the A/B scene pair, the prison-bars image, the red-cross image, the spider, the noise image and the photo collage. The hand-with-pen drawing is redrawn as a simple shape.
- Logos and icons are redrawn as simple vector shapes and differ from the originals: header icons, centre magnifier logo, model logos (OpenAI, Claude, Gemini, Qwen), open-source model mascots, evaluator and metric icons, chat and bullet markers.
- Toolbox panels use a plain two-stop gradient in place of the original shaded texture.
- The "Q/A" letters inside the chat icons are added; they were part of a bitmap in the original.

[All figures](../../README.md#reproductions)
