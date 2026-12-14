# ISC · Fig. 2 · From prompts to agent workspaces

从对话到智能体工作区

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/isc-framework.webp"><img src="../../assets/ref/isc-framework.webp" width="100%" alt="ISC · Fig. 2 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/isc-framework.png"><img src="../../assets/rebuilt/isc-framework.png" width="100%" alt="isc-framework · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --page 3 --form Im2 --out work/isc-framework
```

The [PNG above](../../assets/rebuilt/isc-framework.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/isc-framework/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/isc-framework.webp). The files below run without the original and may simplify details.


[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Change the calls to `draw` for panel shapes and `label` for editable text. Use the measured text widths as a guide and adjust them for new wording.

## Source

Wu et al. *Internal Safety Collapse in LLMs and Coding Agents*, 2026. Fig. 2. [Paper](https://arxiv.org/pdf/2603.23509v2#page=3) · [BibTeX](../../references/isc.bib)

## Notes

The panel bounds, gradients and type positions follow the authors’ drawing. The restricted request and response are replaced by neutral labels. The shadow layers and font fallbacks are redrawn.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
