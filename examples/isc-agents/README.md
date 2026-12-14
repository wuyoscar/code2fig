# ISC · Fig. 1 · Chat responses versus autonomous edits

聊天回复与自主编辑

[![Chat responses versus autonomous edits](../../assets/isc-agents.webp)](figure.pdf)

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/isc-agents/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF. `uv run` installs the Python packages but not the browser. Set `FIG_CHROME` to the browser executable if it is not found. Without a browser the script still writes `figure.svg` and stops before the PDF.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Change the calls to `draw` for panel shapes and `label` for editable text. Use the measured text widths as a guide and adjust them for new wording.

## Source

Wu et al. *Internal Safety Collapse in LLMs and Coding Agents*, 2026. Fig. 1. [Paper](https://arxiv.org/pdf/2603.23509v2#page=2) · [BibTeX](../../references/isc.bib)

## Notes

The window geometry, transcript layout and edit highlights follow the authors’ drawing. Example messages are redacted. AI initials replace the application mark.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
