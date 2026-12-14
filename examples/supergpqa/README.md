# SuperGPQA · Table 14 · Top five models per subfield

SuperGPQA

<table>
<tr><th width="50%">Paper original</th><th width="50%">Layer rebuild</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/supergpqa.webp"><img src="../../assets/ref/supergpqa.webp" width="100%" alt="SuperGPQA · Table 14 — Paper original"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/supergpqa.png"><img src="../../assets/rebuilt/supergpqa.png" width="100%" alt="SuperGPQA · Table 14 — Layer rebuild"></a></td>
</tr>
</table>

## Layer rebuild

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/supergpqa/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/supergpqa)

Unzip, open the `supergpqa/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 282 paths · 0 image placements

- Embedded fonts or glyphs · URWPalladioL-Bold, URWPalladioL-Roma
- Measured sizes in PDF points · 8.97
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

PDF page 81. Only this portion of Table 14 is included. Only the page 81 portion of Table 14 is included. [Runner](draw.py) · [Checks](../../assets/rebuilt/checks.json)

## Standalone template

Run the separate design script inside [template/](template/). [Preview](../../assets/supergpqa.webp)

[Drawing code](template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · PyMuPDF · Chrome, Chromium or Edge for the PDF (set `FIG_CHROME` if not found). Edit the `TEXTS` list for cell strings and `PATHS` for fills and rules.

## Source and citation

M-A-P Team. *SuperGPQA: Scaling LLM Evaluation across 285 Graduate Disciplines*. arXiv:2502.14739, 2025. Table 14. [Paper](https://arxiv.org/abs/2502.14739)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{pteam2025supergpqascalingllmevaluation,
  title = {SuperGPQA: Scaling LLM Evaluation across 285 Graduate Disciplines},
  author = {{M-A-P Team} and Xinrun Du and Yifan Yao and Kaijing Ma and Bingli Wang and Tianyu Zheng and King Zhu and Minghao Liu and Yiming Liang and Xiaolong Jin and Zhenlin Wei and Chujie Zheng and Kaixin Deng and Shawn Gavin and Shian Jia and Sichao Jiang and Yiyan Liao and Rui Li and Qinrui Li and Sirun Li and Yizhi Li and Yunwen Li and David Ma and Yuansheng Ni and Haoran Que and Qiyao Wang and Zhoufutu Wen and Siwei Wu and Tyshawn Hsing and Ming Xu and Zhenzhu Yang and Zekun Moore Wang and Junting Zhou and Yuelin Bai and Xingyuan Bu and Chenglin Cai and Liang Chen and Yifan Chen and Chengtuo Cheng and Tianhao Cheng and Keyi Ding and Siming Huang and Yun Huang and Yaoru Li and Yizhe Li and Zhaoqun Li and Tianhao Liang and Chengdong Lin and Hongquan Lin and Yinghao Ma and Tianyang Pang and Zhongyuan Peng and Zifan Peng and Qige Qi and Shi Qiu and Xingwei Qu and Shanghaoran Quan and Yizhou Tan and Zili Wang and Chenqing Wang and Hao Wang and Yiya Wang and Yubo Wang and Jiajun Xu and Kexin Yang and Ruibin Yuan and Yuanhao Yue and Tianyang Zhan and Chun Zhang and Jinyang Zhang and Xiyue Zhang and Xingjian Zhang and Yue Zhang and Yongchi Zhao and Xiangyu Zheng and Chenghua Zhong and Yang Gao and Zhoujun Li and Dayiheng Liu and Qian Liu and Tianyu Liu and Shiwen Ni and Junran Peng and Yujia Qin and Wenbo Su and Guoyin Wang and Shi Wang and Jian Yang and Min Yang and Meng Cao and Xiang Yue and Zhaoxiang Zhang and Wangchunshu Zhou and Jiaheng Liu and Qunshu Lin and Wenhao Huang and Ge Zhang},
  year = {2025},
  eprint = {2502.14739},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2502.14739}
}
```

## Differences in the alternative template

- Only the part of Table 14 on page 81 (through the "Landscape Plants and Ornamental Horticulture", "Poromechanics and Reservoir Physics" and "Nutrition and Food Hygiene" groups, third row); the table continues on the next page. The caption line is not included.
- URW Palladio L is replaced by Palatino; each text run keeps its measured width.
- No bitmaps in the original; nothing left as a frame.

[All figures](../../README.md#reproductions)
