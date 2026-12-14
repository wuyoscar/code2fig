# MMJailBench · From benchmark construction to evaluation

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/mmjailbench.webp"><img src="../../assets/ref/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/mmjailbench.webp" width="100%" alt="MMJailBench · Fig. 2 — Code output"></a></td>
</tr>
</table>

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [media/](media/) beside the script.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/mmjailbench/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

```sh
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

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

- The paper embeds this figure as one bitmap, so geometry and text sizes are measured from pixels and are approximate.
- Frames, panels, banners, arrows, bubbles and all labels are redrawn; the 52 icons, logos and five sample photos are cropped from the paper.
- Arial replaces the original face.

[All figures](../../README.md#gallery)
