# StegoMemory · Fig. 3 · Attacks and benchmarks targeting agent memory

StegoMemory

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/stegomemory.webp"><img src="../../assets/ref/stegomemory.webp" width="100%" alt="StegoMemory · Fig. 3 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/stegomemory.png"><img src="../../assets/rebuilt/stegomemory.png" width="100%" alt="StegoMemory · Fig. 3 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/stegomemory/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/stegomemory)

Unzip, open the `stegomemory/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 3 paths · 1 image placements

- Embedded fonts or glyphs · Inter-Bold-Identity-H, Inter-Regular-Identity-H
- Measured sizes in PDF points · 6.29
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 5. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/stegomemory.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit `WP` for the road, `PINS` and `BOXES` for pins and labels, `ROWS` for the table.

## Source and citation

Mukhopadhyay and Nair. *StegoMemory: Agentic Memory Acts as Covert Steganographic Channel*. arXiv:2610.04589, 2026. Fig. 3. [Paper](https://arxiv.org/abs/2610.04589)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{mukhopadhyay2026stegomemoryagenticmemoryacts,
  title = {StegoMemory: Agentic Memory Acts as Covert Steganographic Channel},
  author = {Snehasis Mukhopadhyay and Arun Nair},
  year = {2026},
  eprint = {2610.04589},
  archivePrefix = {arXiv},
  primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2610.04589}
}
```

## Differences in the alternative template

- The road, pins, labels and dotted lines are one bitmap in the paper. They are redrawn as vectors in that bitmap's pixel grid (1774 x 887); no bitmap is embedded.
- The road follows 70 measured waypoints; sleepers, rails, rail spacing and shading are approximate, and sleeper positions do not match one to one.
- Label and citation text use Arial Rounded MT Bold (original: a rounded sans), fitted to the measured widths. Table text uses Helvetica in place of Inter, fitted to the measured widths.
- The crop includes the table's bottom rule; page size is 452.9 x 321.1 pt after browser rounding.

[All figures](../../README.md#reproductions)
