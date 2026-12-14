# MetaGPT · Fig. 1 · Agents collaborating along a developing SOP

MetaGPT · 图 1 · 智能体沿开发 SOP 协作

[![MetaGPT Fig. 1 redrawn](../../assets/metagpt-sop.webp)](figure.pdf)

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the label tables and the connector lists in `build()` to change text or routing.

## Source

Hong et al. *MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework*. ICLR, 2024. Figure 1. [Paper](https://arxiv.org/abs/2308.00352)

## Differences from the original

- The original is one embedded bitmap; coordinates are measured on its 4320 × 2524 pixel grid and the page is its printed size (5.5 in wide, Chrome rounds the height to 230.9 pt).
- Font: Times New Roman Bold stands in for the original serif face; each line is stretched to the measured width.
- Role avatars, the human characters and the coin are simplified vector redraws, not copies of the 3D renders.
- The OpenAI badge is drawn as six rounded loops; the PDF, image, document-clock and Python icons are redrawn by hand.
- Arrowheads, corner radii and the gradient bars were measured; the diagonal gradient dash line is approximate.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
