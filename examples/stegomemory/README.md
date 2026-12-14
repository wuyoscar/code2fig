# StegoMemory · Fig. 3 · Attacks and benchmarks targeting agent memory

StegoMemory · 图 3 · 针对智能体记忆的攻击与基准

[![Representative attacks and benchmarks targeting memory](../../assets/stegomemory.webp)](figure.pdf)

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit `WP` for the road, `PINS` and `BOXES` for pins and labels, `ROWS` for the table.

## Source

Mukhopadhyay et al. *StegoMemory: Agentic Memory Acts as Covert Steganographic Channel*. arXiv, 2026. Figure 3. [Paper](https://arxiv.org/abs/2610.04589)

## Differences from the original

- The road, pins, labels and dotted lines are one bitmap in the paper. They are redrawn as vectors in that bitmap's pixel grid (1774 x 887); no bitmap is embedded.
- The road follows 70 measured waypoints; sleepers, rails, rail spacing and shading are approximate, and sleeper positions do not match one to one.
- Label and citation text use Arial Rounded MT Bold (original: a rounded sans), fitted to the measured widths. Table text uses Helvetica in place of Inter, fitted to the measured widths.
- The crop includes the table's bottom rule; page size is 452.9 x 321.1 pt after browser rounding.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
