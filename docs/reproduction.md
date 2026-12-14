# Reproduction checks

The reference workflow reconstructs drawing operations from a supplied PDF. This differs from creating a new diagram with the gallery code. Comparisons use the selected vector group as the reference. Check the figure boundary against the paper before accepting a result.

## Run one package

Download the ZIP under a figure, extract it and run `uv run draw.py` inside the named folder. It needs Python packages once. Drawing commands, embedded glyphs, graphics states and any images travel with the package. The PDF resource container renders blank on its own.

**Layer rebuild** packages target the original source layers. In a checkout, run `draw.py` beside `rebuild.zip` to unpack missing resources without overwriting edits. The alternative design scripts live in `template/`.

**Code output** packages target the gallery PDF, including any documented substitutions. The original high-level drawing scripts stay in their example folders.

Run `uv run tests/check_packages.py` from a trusted checkout to unpack every ZIP into a fresh directory and compare each result at two scales. The pixel hashes use the recorded renderer. Check edits separately.

## What failed and what fixed it

| Observed failure | Correction | Check |
|---|---|---|
| A total cell was drawn as a sixth category in LITMUS. The return arrow, counts, dashes and typeface also changed. | Recover the source group and count its elements before editing. Keep the total distinct from the five operational categories. | Compare the labels, all paths and the original geometry. |
| Small shears rounded to zero in AgentFlow and the GUI agent diagram. | Preserve the decimal tokens through parsing and serialization. | Compare the full pixel grids at two scales. |
| The cell-fusion figure lost tissue images. Gradient arrows became rectangles in PowerPoint. | Reuse the source image resources in local reconstruction. Convert the clipped arrows to paths and apply parent opacity. | Inspect arrowheads and image boundaries in the exported slide. |
| A font fallback changed a ligature in the slide print. | Preserve the original run, select a font with the glyph, and check the printed text separately. | Reopen the slide, move a vector object, edit a label in a copy and print again. |
| Enlarging a contact sheet blurred fine details. | Place PDF pages in the comparison PDF at equal width. | Zoom in the PDF viewer. A bitmap source still has finite resolution. |

## Which output was checked?

The [gallery](../README.md#gallery) labels source-dependent previews as **Layer rebuild**. These PNGs show the output from PDF drawing commands with the original resources. The [checks](../assets/rebuilt/checks.json) record matching RGB hashes at two scales. The differences below refer to the standalone templates linked separately.

| Template | Detail to inspect | Remaining difference |
|---|---|---|
| [OSWorld](../examples/osworld/) | JavaScript, layered SVG desktops, dashed pointer paths | Illustrated screens and shortened text |
| [Flow-GRPO](../examples/flow-grpo/template/tikz.pdf) | Native TeX indices, return arc, vector flame and ice | TeX substitutes for the original font |
| [AgentOccam](../examples/agentoccam/) | Dual observation paths and action chips | Redrawn robot, browsers and shortened text |
| [Website atlas](../examples/site-atlas/) | Nested sectors and six linked site examples | Fictional pages and category labels |
| [SAFE-PRO 2](../examples/safepro-stages/) | Six cards, alternating direction and paired replies | Condensed labels and redrawn icons |
| [SAFE-PRO 4](../examples/safepro-loops/) | Threshold branches, sampling tree, equations and return arrows | Illustrated input and substitute type |
| [MMJailBench](../examples/mmjailbench/) | Four construction groups and five evaluation groups | Neutral examples and illustrated thumbnails |
| [TextGrad](../examples/textgrad/) | Seven panels, gradient arrows and aligned code changes | Shortened excerpts and two optional media slots |
| [GMAI-MMBench](../examples/gmai/) | Two banks of eight callouts and 20 media slots | Schematic body, shorter annotations and optional local images |

## Reproduction trial

In the local trial, 30 diagrams had accessible vector sources. The decoded commands were rebuilt with native fonts and image resources. Extracted text and rendered RGB matched their isolated references at both requested scales, 100 and 216 dpi. Large renders were capped at 6,000 pixels per side. Two-scale equality does not imply that the source was independently redrawn.

The following two diagrams were also checked through editable PowerPoint and a fresh print export. Text was verified on reopening and after printing, with Unicode and whitespace normalization. A sample edit changed only the title area in the LITMUS PDF. Both slides passed an edit-and-reopen test.

| Source | PDF objects painted | PowerPoint text boxes | PowerPoint paths | Placed images |
|---|---:|---:|---:|---:|
| [LITMUS, Fig. 2](https://arxiv.org/abs/2605.10779) | 4,047 paths | 118 | 4,047 | 1 |
| [Cell synergy, Fig. 1](https://www.nature.com/articles/s42256-026-01328-3) | 143 paths | 100 | 151 | 16 |

The cell slide uses substitute fonts and eight editable solid-color arrow paths in place of clipped gradients. Photos remain pictures. The PowerPoint export is verified for editability with the PDF as the visual master.

## Source availability

The 25 inputs below passed the automatic figure-number lookup on the editions used in the trial. A later paper revision may change pagination, graphics or object names. Four other inputs were tested as standalone drawing PDFs.

| Example | Physical page | Form |
|---|---:|---|
| [airbench](../examples/airbench/) | 2 | `Im2` |
| [agentflow](../examples/agentflow/) | 3 | `Im6` |
| [agentoccam](../examples/agentoccam/) | 2 | `Im1` |
| [browsesafe](../examples/browsesafe/) | 1 | `Im3` |
| [blenderworld](../examples/blenderworld/) | 2 | `Im2` |
| [cua-lite](../examples/cua-lite/) | 2 | `Im2` |
| [cell-synergy](https://www.nature.com/articles/s42256-026-01328-3) (trial input; the example folder now holds a measured redraw) | 3 | `Fm2` |
| [dtap](../examples/dtap/) | 2 | `Im2` |
| [deception](../examples/deception/) | 3 | `Im1` |
| [epireal](../examples/epireal/) | 1 | `Im1` |
| [gui-agents](../examples/gui-agents/) | 2 | `Im1` |
| [osworld](../examples/osworld/) | 2 | `Im1` |
| [pearl-overview](../examples/pearl-overview/) | 2 | `Im1` |
| [pearl-tokens](../examples/pearl-tokens/) | 5 | `Im2` |
| [refuse](../examples/refuse/) | 2 | `Im1` |
| [reflexion](../examples/reflexion/) | 3 | `Im1` |
| [saver](../examples/saver/) | 4 | `Im3` |
| [swebench](../examples/swebench/) | 1 | `Im1` |
| [energy](../examples/energy/) | 2 | `Im1` |
| [trustvau](../examples/trustvau/) | 2 | `Im1` |
| [wildteaming](../examples/wildteaming/) | 2 | `Im3` |
| [asb](../examples/asb/) | 20 | `Im5` |
| [flow-grpo](../examples/flow-grpo/) | 5 | `Im8` |
| [obligation](../examples/obligation/) | 7 | `Im6` |
| [webthinker](../examples/webthinker/) | 4 | `Im3` |

The available references for PACE, GMAI-MMBench, MMJailBench, both SAFE-PRO diagrams and TextGrad were raster-only. Their templates are independent layout studies with remaining differences. The left column shows a reduced preview from the cited paper where available. For these raster inputs the right column shows the default script output. PACE shows only that output. The standalone scripts do not depend on the left-hand previews. The website atlas uses an earlier public PDF as its reference. The unverified PACE screenshot, full papers and private review files are excluded.

## Measured redraws

The [paper reproductions](../README.md#reproductions) labeled Code output are independent scripts. Each one reads positions, sizes, colours and text from the source PDF with PyMuPDF, then draws them again in SVG and prints a vector PDF. No paper bitmap is embedded: photos and screenshots stay as labelled frames, and each example README lists what differs from the original. Compare a rebuild with `skills/code2fig-reproduce/scripts/pair.py`; pass `--force` when a comparison file already exists, or it will show the previous render. The method and its pitfalls are in [the reproduce workflow](../skills/code2fig-reproduce/references/workflow.md).

## Rerun a check

```sh
uv run skills/code2fig-reproduce/scripts/layers.py paper.pdf --figure 2 --out work/figure
uv run work/figure/draw.py --check
uv run skills/code2fig-reproduce/scripts/powerpoint.py work/figure/figure.pdf --render
```

Inspect `compare.pdf` and `figure_compare.pdf`. Record the case, discrepancy, correction and new result. Move a rule into the skill when it recurs.
