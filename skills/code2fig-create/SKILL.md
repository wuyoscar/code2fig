---
name: code2fig-create
description: Turn a research idea, method description or paper draft into a new editable scientific diagram. Reuse structural patterns from 36 standalone Python examples. Use for 画论文框架图、根据想法作图、新方法图、Figure 1 or Figure 2. For an exact copy use code2fig-reproduce.
---

# Create a figure

1. State the reader’s question. Derive panels, relationships and exact labels from the user's material. Keep unverified data out.
2. Choose by structure in [the gallery](references/examples.md). Open the closest example and its code. Borrow component geometry and visual detail. Replace all example content, numbers, logos and terminology that do not apply.
3. Start a fresh folder with `python3 scripts/start.py <slug> --out /path/to/new-figure` from this skill. The templates are bundled. Edit the copied code or choose another stack if it fits better. Set the intended print width before positioning type.
4. Run `uv run /path/to/new-figure/draw.py`. Inspect the PDF using [the detail checks](references/detail.md) and `uv run scripts/proof.py /path/to/new-figure --width 7` at the actual width. Follow arrows, inspect icon details, check labels and colors, fix and rerender.
5. Deliver the code, editable SVG, vector PDF and a short note with the command and remaining limitations. For editable slides use the installed code2fig-reproduce skill’s PowerPoint exporter on the final PDF.
