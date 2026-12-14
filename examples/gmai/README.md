# GMAI-MMBench · Anatomy callouts across two banks

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/gmai.webp"><img src="../../assets/ref/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/gmai.webp" width="100%" alt="GMAI-MMBench · Fig. 2 — Code output"></a></td>
</tr>
</table>

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [media/](media/) beside the script.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/gmai/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

```sh
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Chen et al. *GMAI-MMBench: A Comprehensive Multimodal Evaluation Benchmark Towards General Medical AI*. arXiv:2408.03361, 2024. Fig. 2. [Paper](https://arxiv.org/abs/2408.03361)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{chen2024gmaimmbenchcomprehensivemultimodalevaluation,
  title = {GMAI-MMBench: A Comprehensive Multimodal Evaluation Benchmark Towards General Medical AI},
  author = {Pengcheng Chen and Jin Ye and Guoan Wang and Yanjun Li and Zhongying Deng and Wei Li and Tianbin Li and Haodong Duan and Ziyan Huang and Yanzhou Su and Benyou Wang and Shaoting Zhang and Bin Fu and Jianfei Cai and Bohan Zhuang and Eric J Seibel and Junjun He and Yu Qiao},
  year = {2024},
  eprint = {2408.03361},
  archivePrefix = {arXiv},
  primaryClass = {eess.IV},
  url = {https://arxiv.org/abs/2408.03361}
}
```

## Differences from the original

- The paper embeds this figure as one bitmap, so boxes, text lines and highlights are measured from pixels.
- Panels, frames, titles, all question lines and highlights are redrawn; the 16 thumbnails and the body illustration are cropped from the paper.
- Calibri falls back to Carlito or Helvetica Neue, with widths pinned.

[All figures](../../README.md#gallery)
