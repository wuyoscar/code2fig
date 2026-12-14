# SWE-agent · Fig. 1 · Agent-computer interface between an LM agent and a computer

SWE-agent · 图 1 · LM 智能体与计算机之间的智能体-计算机接口

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/swe-agent.webp"><img src="../../assets/ref/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/swe-agent.webp" width="100%" alt="SWE-agent · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/swe-agent/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/swe-agent)

Unzip, open the `swe-agent/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 69 paths · 0 image placements

- Embedded fonts or glyphs · HelveticaNeue, HelveticaNeue-Bold, HelveticaNeue-Medium
- Measured sizes in PDF points · 5.31, 5.37, 5.97, 6.02, 6.05, 6.28, 6.29, 7.22, 7.31, 8.16 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

The original design script below is a separate way to edit the layout. Its requirements are listed below.

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `text(...)` and `rrect(...)` calls to change labels, positions and colours.

## Source

Yang et al. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. NeurIPS, 2024. Figure 1. [Paper](https://arxiv.org/abs/2405.15793)

## Differences from the original

- Font: Helvetica Neue instead of the original sans-serif; each text run is stretched to the original's measured width. SWE-agent wordmark is lighter in the original.
- Icons (SWE-agent mark, robot, computer, terminal, file tree, folders, file, navigate, view, search, edit) are redrawn as simple vector shapes; the hand-and-keyboard mark is only an approximation.
- Box shadows (two soft bitmaps in the original) are approximated with stacked translucent rectangles.
- Text under 6.2 pt is as small in the original.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
