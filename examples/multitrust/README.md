# MultiTrust · Fig. 1 · Framework of the MultiTrust benchmark

MultiTrust · 图 1 · MultiTrust 基准的整体框架

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/multitrust.webp"><img src="../../assets/ref/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/multitrust.webp" width="100%" alt="MultiTrust · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` to choose one). Edit the coordinates, colours and the `TEXT` table in `draw.py` to change layout and labels.

## Source

Zhang et al. *MultiTrust: A Comprehensive Benchmark Towards Trustworthy Multimodal Large Language Models*. NeurIPS 2024 Datasets and Benchmarks, 2024. Figure 1. [Paper](https://arxiv.org/abs/2406.07057)

## Differences from the original

- Page size 403 × 289 pt, the printed size of the figure. Text is live; strings, sizes and positions follow the original text layer.
- Fonts: Comic Sans MS, DIN Alternate and Helvetica Neue are used by name; machines without them fall back to a default sans font.
- Photos and illustrations are left as grey frames: panda, two giraffes, the A/B scene pair, the prison-bars image, the red-cross image, the spider, the noise image and the photo collage. The hand-with-pen drawing is redrawn as a simple shape.
- Logos and icons are redrawn as simple vector shapes and differ from the originals: header icons, centre magnifier logo, model logos (OpenAI, Claude, Gemini, Qwen), open-source model mascots, evaluator and metric icons, chat and bullet markers.
- Toolbox panels use a plain two-stop gradient in place of the original shaded texture.
- The "Q/A" letters inside the chat icons are added; they were part of a bitmap in the original.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
