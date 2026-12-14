# AgentOccam · Aligning actions and observations

动作与观察空间对齐

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/agentoccam.webp"><img src="../../assets/ref/agentoccam.webp" width="100%" alt="AgentOccam · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/agentoccam.png"><img src="../../assets/rebuilt/agentoccam.png" width="100%" alt="agentoccam · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

[**Download ZIP · 下载单图包**](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/rebuild.zip) · [Source folder](https://github.com/wuyoscar/code2fig/tree/main/examples/agentoccam)

Unzip, open the `agentoccam/` folder and run the command below. [uv](https://docs.astral.sh/uv/) may download Python dependencies once. The drawing needs no paper, browser or system font installation.

```sh
uv run draw.py
```

Output · `figure.pdf`　This package rebuilds the right-hand PDF from the original figure layers.

<details>
<summary>Layers, typography and assets · 图层、字体与素材</summary>

1 drawing groups · 368 paths · 9 image placements

- Embedded fonts or glyphs · Arial-BoldMT, ArialMT, ComicSansMS, CourierNewPS-BoldMT
- Measured sizes in PDF points · 5.76, 6.48, 8.64, 9.36, 10.08, 10.8, 13.68
- `scene.json` stores editable commands in paint order. `resources.pdf` is a blank container for the original font subsets, graphics states and any embedded images.
- `inventory.json` lists text styles, image bounds and per-group command counts. Embedded glyphs cover the existing labels. New text may need a different font.

</details>

[Package runner](draw.py) · [Check results](../../assets/rebuilt/checks.json)

## Standalone template

[Preview this separate drawing](../../assets/agentoccam.webp). Run the following commands inside `template/`. This alternative may simplify details.


[Drawing code](template/draw.py) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/agentoccam/template/draw.py) · [SVG](template/figure.svg) · [PDF](template/figure.pdf)

### Run the template

```sh
uv run draw.py
```

Python 3.11+ · Matplotlib 3.10.8. The script uses the non-interactive Agg backend and needs no display server.

The script writes `figure.svg` and `figure.pdf` beside itself. The drawing grid is 1060 × 369, with its origin at the top left. Edit `connections()` to reroute the two paths. Edit `actions()`, `speech()` or `observations()` to change their contents.

## Source

AgentOccam · Fig. 1. [Paper](https://arxiv.org/abs/2410.13825)

## Notes

This vector adaptation follows the original panel proportions, color palette and feedback paths. The robot and browser windows are hand-coded illustrations. The observation excerpts are shortened to fit at seven inches. The script uses bundled DejaVu fonts.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
