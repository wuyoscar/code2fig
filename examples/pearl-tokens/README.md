# PEARL · Fig. 2 · Cached prefixes and sampled tokens

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/pearl-tokens.webp"><img src="../../assets/ref/pearl-tokens.webp" width="100%" alt="PEARL · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/pearl-tokens.png"><img src="../../assets/rebuilt/pearl-tokens.png" width="100%" alt="pearl-tokens · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/pearl-tokens)

Unzip, open the `pearl-tokens/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 148 paths · 0 image placements

- Embedded fonts or glyphs · CMMI7, CMSY7, Dingbats, EURM7, NimbusSanL-Bold, NimbusSanL-Regu, NimbusSanL-ReguItal
- Measured sizes in PDF points · 4.98, 6.97, 8.97
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/pearl-tokens/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

He et al. *Suppressing Misaligned Behaviors in Language Models, Durably*. arXiv:2611.05358, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2611.05358v1)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{he2026suppressingmisalignedbehaviorslanguage,
  title = {Suppressing Misaligned Behaviors in Language Models, Durably},
  author = {Luxi He and Pengcheng Jiang and Jifan Zhang and Jiawei Han and Danqi Chen},
  year = {2026},
  eprint = {2611.05358},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2611.05358}
}
```

## Differences from the original

- Fully vector, nothing cropped; opacity is taken from the PDF transparency groups.
- Nimbus Sans maps to Helvetica and Computer Modern math to STIX Two, embedded as small TrueType subsets (SIL Open Font License). Arrow tips and the ∼ and π glyphs differ slightly.

[All figures](../../README.md#gallery)
