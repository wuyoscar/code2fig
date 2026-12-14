# MetaGPT · Fig. 1 · Agents collaborating along a developing SOP

MetaGPT · 图 1 · 智能体沿开发 SOP 协作

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/metagpt-sop.webp"><img src="../../assets/ref/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/metagpt-sop.webp" width="100%" alt="MetaGPT · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-sop/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/metagpt-sop)

Unzip, open the `metagpt-sop/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 86 paths · 18 image placements

- Embedded fonts or glyphs · TimesNewRomanPS-BoldMT
- Measured sizes in PDF points · 6.4, 6.46, 6.47, 6.48, 6.49, 6.55, 6.89, 6.9, 6.94, 7.16 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the label tables and the connector lists in `build()` to change text or routing.

## Source

Hong et al. *MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework*. ICLR, 2024. Figure 1. [Paper](https://arxiv.org/abs/2308.00352)

## Differences from the original

Role badges, portraits and the payment detail come from the paper. The connectors, type and document icons are redrawn.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
