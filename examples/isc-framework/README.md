# ISC · Fig. 2 · From prompts to agent workspaces

从对话到智能体工作区

[![From prompts to agent workspaces](figure.png)](figure.pdf)

[Drawing code](draw.py#L148) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-framework/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf) · [PNG](figure.png)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge. Set `FIG_CHROME` to the browser executable if needed. The script writes SVG first, then prints with a temporary browser profile.

The script contains the drawing inputs. It writes or replaces the three figure files in its own folder. Change the calls to `draw` for panel shapes and `label` for editable text. Use the measured text widths as a guide and adjust them for new wording.

## Reference

[Wu et al., Internal Safety Collapse in LLMs and Coding Agents, Figure 2](https://arxiv.org/pdf/2603.23509v2#page=3) [BibTeX](../../references/isc.bib)

The panel bounds, gradients and type positions follow the authors’ drawing. The restricted request and response are replaced by neutral labels. The shadow layers and font fallbacks are redrawn.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
