# TextGrad · Backpropagation with language feedback

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/textgrad.webp"><img src="../../assets/ref/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/textgrad.webp" width="100%" alt="TextGrad · Fig. 1 — Code output"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/textgrad)

Unzip, open the `textgrad/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 882 paths · 2 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold, DejaVuSansMono, DejaVuSansMono-Bold, DejaVuSerif
- Measured sizes in PDF points · 6.25, 6.45, 6.95, 7.8
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/textgrad/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The canvas uses a 2166 × 2360 design grid with the origin at the top left. At a print width of seven inches the smallest label is 6.25 pt. Edit `networks()` for panels a–b and `analogy()` for the table and feedback loop. Panels d–g each have their own function.

## Source and citation

Yuksekgonul et al. *Optimizing generative AI by backpropagating language model feedback*. Nature 639, 609-616, 2025. Fig. 1. [Paper](https://www.nature.com/articles/s41586-025-08661-4)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@article{yuksekgonul2025optimizing,
  title = {Optimizing generative AI by backpropagating language model feedback},
  author = {Yuksekgonul, Mert and Bianchi, Federico and Boen, Joseph and Liu, Sheng and Lu, Pan and Huang, Zhi and Guestrin, Carlos and Zou, James},
  journal = {Nature},
  volume = {639},
  number = {8055},
  pages = {609--616},
  year = {2025},
  doi = {10.1038/s41586-025-08661-4},
  url = {https://doi.org/10.1038/s41586-025-08661-4}
}
```

## Differences from the original

Panel f now includes the original dose maps. Molecular outlines, code snippets and feedback text remain approximations.

[All figures](../../README.md#gallery)
