# OSWorld · Two desktop traces and a virtual machine

两条桌面轨迹与虚拟机

<table>
<tr><th width="50%">Paper original · 论文原图</th><th width="50%">Code output · 代码生成</th></tr>
<tr>
<td align="center" valign="middle"><a href="../../assets/ref/osworld.webp"><img src="../../assets/ref/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Paper original · 论文原图"></a></td>
<td align="center" valign="middle"><a href="figure.pdf"><img src="../../assets/osworld.webp" width="100%" alt="OSWorld · Fig. 1 — Code output · 代码生成"></a></td>
</tr>
</table>

[JavaScript](draw.mjs) · [Raw script](https://raw.githubusercontent.com/wuyoscar/code2fig/main/examples/osworld/draw.mjs) · [SVG](figure.svg) · [PDF](figure.pdf)

## Run

Download just `draw.mjs`. Use Node.js 18+ and Chrome or Chromium. The script needs no npm packages.

```sh
node draw.mjs
```

Set `FIG_CHROME` to your browser executable if it is not found. Use `node draw.mjs --svg-only` for SVG without a browser. The script writes beside itself. The small `draw.py` launcher supports earlier commands when both files are present.

The SVG uses a 1060 × 654 grid. Edit `sheet`, `receipts` and `editor` for the six illustrated desktops. The two pointer paths are independent Bézier curves. Chrome prints live text and vector layers with the fonts available on your machine. The in-app text fragments are illustrative marks.

## Reproduce from the original PDF

With the matching paper saved as `paper.pdf`, run this from the repository root. Check that the detected figure belongs to the correct edition.

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 1 --out work/osworld
```

This separate route retains original font and image resources locally. [How to inspect and edit the result](../../skills/code2fig-reproduce/references/workflow.md).

## Source

OSWorld · Fig. 1. [Paper](https://arxiv.org/abs/2404.07972)

## Notes

Two illustrated task sequences share one environment diagram.

[All figures](../../README.md#gallery) · [中文图库](../../README.zh.md#gallery)
