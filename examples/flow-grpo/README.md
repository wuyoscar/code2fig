# Flow-GRPO · Grouped rollouts with a feedback arc

分组轨迹与反馈弧线

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/flow-grpo.webp"><img src="../../assets/ref/flow-grpo.webp" width="100%" alt="AgentFlow · Flow-GRPO · Fig. 4 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/flow-grpo.png"><img src="../../assets/rebuilt/flow-grpo.png" width="100%" alt="flow-grpo · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/flow-grpo)

Unzip, open the `flow-grpo/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 212 paths · 0 image placements

- Embedded fonts or glyphs · TimesNewRomanPS-BoldMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 16.63, 19.4, 27.72
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/flow-grpo.webp). Run the following commands inside `template/`. This alternative may simplify details.


[LaTeX / TikZ](template/draw.tex) · [Raw TeX](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/flow-grpo/template/draw.tex) · [PDF](template/tikz.pdf)

## Typeset the equations

Run the following in the template folder with pdfLaTeX, `standalone`, `newtxtext`, `newtxmath` and TikZ. The result is `tikz.pdf`. Edit the trajectory macros to change the subscripts, superscripts or row lengths.

```sh
pdflatex -no-shell-escape -jobname=tikz draw.tex
```

For an optional outlined SVG, use Poppler’s `pdftocairo -svg tikz.pdf tikz.svg`. Edit mathematical text in the TeX source.

## Python alternative

The earlier simplified layout remains available as a separate [Python script](template/draw.py), [SVG](template/figure.svg) and [PDF](template/figure.pdf).

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source

AgentFlow · Fig. 4, Flow-GRPO. [Paper](https://arxiv.org/abs/2510.05592)

## Notes

The repeated rows communicate variable trajectory lengths.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
