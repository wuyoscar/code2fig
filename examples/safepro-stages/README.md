# SAFE-PRO · Fig. 2 · Six stages read in alternating directions

<table>
<tr><th width="50%">Paper original</th><th width="50%">Code output</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/safepro-stages.webp"><img src="../../assets/ref/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Paper original"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/safepro-stages.webp" width="100%" alt="SAFE-PRO · Fig. 2 — Code output"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/safepro-stages)

Unzip, open the `safepro-stages/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output: `figure.pdf`. This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets</summary>

1 drawing group · 468 paths · 5 image placements

- Embedded fonts or glyphs · ComicSansMS, ComicSansMS-Bold, STIXGeneral-Italic, STIXGeneral-Regular
- Measured sizes in PDF points · 6.28, 6.38, 6.47, 6.72, 6.88, 7.5, 8.1, 9.0, 9.12, 9.24
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/safepro-stages/draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script contains the drawing inputs. It writes or replaces the SVG and PDF in its own folder. Start at the figure layout. Coordinates are measured from the top left. Geometry, labels and color values live in the same file.

## Source and citation

Cai et al. *When Reasoning Is Not Enough: Proactive Inquiry for Cross-Modal Safety in Multimodal Large Language Models*. arXiv:2610.22068, 2026. Fig. 2. [Paper](https://arxiv.org/abs/2610.22068)

If you reuse or adapt this figure, cite the original paper. All entries are in [references/papers.bib](../../references/papers.bib).

```bibtex
@misc{cai2026reasoningenoughproactiveinquiry,
  title = {When Reasoning Is Not Enough: Proactive Inquiry for Cross-Modal Safety in Multimodal Large Language Models},
  author = {Wei Cai and Jian Zhao and Yuchen Yuan and Xuelong Li},
  year = {2026},
  eprint = {2610.22068},
  archivePrefix = {arXiv},
  primaryClass = {cs.AI},
  url = {https://arxiv.org/abs/2610.22068}
}
```

## Differences from the original

The user portraits, reviewer, curator and clarifier come from the original. Card content, some icons and line breaks differ.

[All figures](../../README.md#gallery)
