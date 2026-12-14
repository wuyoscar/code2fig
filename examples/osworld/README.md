# OSWorld · Two desktop traces and a virtual machine

两条桌面轨迹与虚拟机

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Layer rebuild · 分层复刻</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/osworld.webp"><img src="../../assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="../../assets/rebuilt/osworld.png"><img src="../../assets/rebuilt/osworld.png" width="100%" alt="osworld · Layer rebuild · 分层复刻"></a></td>
</tr>
</table>

<a id="reproduce-from-the-original-pdf"></a>

## Layer rebuild

Save the cited edition as `paper.pdf`. Run from the repository root and check the selected figure against its caption. Page and object numbers can change between editions.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/osworld
```

The [PNG above](../../assets/rebuilt/osworld.png) comes from the rebuilt PDF using original fonts and images. Find `figure.pdf`, drawing commands and the comparison in `work/osworld/`. [Pixel checks](../../assets/rebuilt/checks.json) cover the source and rebuilt PDFs before preview compression.

## Standalone template

[Preview this separate drawing](../../assets/osworld.webp). The files below run without the original and may simplify details.


[JavaScript](draw.mjs) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/draw.mjs) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

Download just `draw.mjs`. Use Node.js 18+ and Chrome or Chromium. The script needs no npm packages.

```sh
node draw.mjs
```

Set `FIG_CHROME` to your browser executable if it is not found. Use `node draw.mjs --svg-only` for SVG without a browser. The script writes beside itself. The small `draw.py` launcher supports earlier commands when both files are present.

The SVG uses a 1060 × 654 grid. Edit `sheet`, `receipts` and `editor` for the six illustrated desktops. The two pointer paths are independent Bézier curves. Chrome prints live text and vector layers with the fonts available on your machine. The in-app text fragments are illustrative marks.

## Source

OSWorld · Fig. 1. [Paper](https://arxiv.org/abs/2404.07972)

## Notes

Two illustrated task sequences share one environment diagram.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
