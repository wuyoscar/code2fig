# OSWorld · Two desktop traces and a virtual machine

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/osworld.webp"><img src="../../assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/osworld.png"><img src="../../assets/rebuilt/osworld.png" width="100%" alt="osworld · Layer rebuild"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/osworld)

Unzip, open the `osworld/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing groups · 117 paths · 58 image placements

- Embedded fonts or glyphs · ArialMT, Consolas, Consolas-Bold, GillSans, GoogleSans18pt-Bold, GoogleSans18pt-Regular, Montserrat-Bold, Montserrat-Regular
- Measured sizes in PDF points · 7.0, 8.0, 9.0, 10.0, 11.0, 12.0
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Code redraw

An independent redraw measured from the paper PDF: coordinates, text, colours and line widths are data in the script, text stays live and shapes stay vector. Keep [template/media/](template/media/) beside the script.

[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

```sh
cd template
uv run draw.py
```

Needs Python 3.11+, [uv](https://docs.astral.sh/uv/) and Chrome or Chromium to print the PDF (set `FIG_CHROME` if it is not found). The script writes `figure.svg` and `figure.pdf` beside itself.

## Source and citation

Xie et al. *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*. arXiv:2404.07972, 2024. Fig. 1. [Paper](https://arxiv.org/abs/2404.07972)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{xie2024osworldbenchmarkingmultimodalagents,
  title = {OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments},
  author = {Tianbao Xie and Danyang Zhang and Jixuan Chen and Xiaochuan Li and Siheng Zhao and Ruisheng Cao and Toh Jing Hua and Zhoujun Cheng and Dongchan Shin and Fangyu Lei and Yitao Liu and Yiheng Xu and Shuyan Zhou and Silvio Savarese and Caiming Xiong and Victor Zhong and Tao Yu},
  year = {2024},
  eprint = {2404.07972},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2404.07972}
}
```

## Differences from the original

- Cropped from the paper: the six screenshots, the app and OS logos, the input-device icons and the pointer cursors. `crop_media.py` records how; it needs the paper PDF and is optional.
- Helvetica Neue, Menlo, Avenir Next and Seravek replace Google Sans, Consolas, Montserrat and Gill Sans, each run pinned to its measured width. The small blur shadows under the icons are omitted.

[All figures](../../README.md#gallery)
