# MetaGPT · Fig. 3 · Role outputs of a 2048 game run

MetaGPT · 图 3 · 2048 游戏运行中各角色的输出

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/metagpt-roles.webp"><img src="../../assets/ref/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/metagpt-roles.webp" width="100%" alt="MetaGPT · Fig. 3 — Code output · 代码生成"></a></td>
</tr>
</table>

## Portable PDF

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/metagpt-roles/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/metagpt-roles)

Unzip, open the `metagpt-roles/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the gallery drawing. Its differences from the paper remain.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing group · 97 paths · 11 image placements

- Embedded fonts or glyphs · AvenirNext-Bold, AvenirNext-Italic, AvenirNext-Regular, TimesNewRomanPS-BoldItalicMT, TimesNewRomanPS-BoldMT, TimesNewRomanPSMT
- Measured sizes in PDF points · 3.77, 3.91, 3.94, 4.62, 4.75, 4.76, 4.77, 4.83, 4.84, 4.85 …
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

## Editable drawing source

Keep [media/](media/) beside the script. The ZIP already contains the rendered assets.

[Drawing code](draw.py) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

```sh
uv run draw.py
```

Python 3.11+ · pymupdf · Chrome, Chromium or Edge (set `FIG_CHROME` if not found). Edit the `ln(...)` calls in `build()` to change text, position or size.

## Source

Hong et al. *MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework*. ICLR, 2024. Figure 3. [Paper](https://arxiv.org/abs/2308.00352)

## Differences from the original

The diagrams, quadrant chart, game screenshot and avatars are individual assets. The fonts, keyboard and arrows remain approximations.

[All figures](../../README.md#reproductions) · [中文](../../README.zh.md#reproductions)
