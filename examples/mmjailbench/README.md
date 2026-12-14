# MMJailBench · From benchmark construction to evaluation

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/mmjailbench.webp"><img src="../../assets/ref/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Code output"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/mmjailbench)

Unzip, open the `mmjailbench/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 638 paths · 5 image placements

- Embedded fonts or glyphs · DejaVuSans, DejaVuSans-Bold
- Measured sizes in PDF points · 6.25, 6.6, 7.4
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

Run the script to write `figure.svg` and `figure.pdf` beside it. The 1200 × 585 grid starts at the upper left. Edit `diagram()` to rearrange the four construction stages and five evaluation stages. Each stage has its own function. The smallest label is 6.25 pt at a print width of seven inches.

## Source and citation

Wang et al. *MMJailBench: A Factorized Benchmark for Disentangling Multimodal Jailbreak Vulnerabilities*. arXiv:2608.25490, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2608.25490)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{wang2026mmjailbenchfactorizedbenchmarkdisentangling,
  title = {MMJailBench: A Factorized Benchmark for Disentangling Multimodal Jailbreak Vulnerabilities},
  author = {Tianshi Wang and Jingsong Wang and Yafei Huang and Fengling Li and Xin Li and Lei Zhu},
  year = {2026},
  eprint = {2608.25490},
  archivePrefix = {arXiv},
  primaryClass = {cs.CR},
  url = {https://arxiv.org/abs/2608.25490}
}
```

## Differences from the original

The five visual samples come from the paper. Icons and response labels remain simplified.

[All figures](../../README.md#gallery)
