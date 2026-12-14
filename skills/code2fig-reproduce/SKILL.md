---
name: code2fig-reproduce
description: Rebuild a specific paper figure from a PDF, editable source or image as runnable code and a verified PDF, optionally with editable slides. Use for 复刻原图、按图号还原、拆图、转可编辑 PPT. For new content in a reference style use code2fig-create.
---

# Reproduce a figure

The target is a rebuild that looks the same as the original when the two sit side by side. That comes from **measuring, not estimating**: every coordinate, string, color and stroke in the script is read from the source.

**Get the best source.** A screenshot or crop is a pointer, not the source. Find the paper (arXiv, publisher, author page) and use the figure as it sits in the PDF. Verify edition, page and figure number, and clip to the figure without its caption.

**Read every object before drawing.** For vector content, extract all paths and text runs from the clip: geometry, fill and stroke colors, widths, dashes, opacity, exact strings, font, size and baseline. For embedded bitmaps, measure on their native pixel grid at one scale and sample colors away from edges. Then view the whole at print size and enlarge each region until the smallest mark is legible. Note what extraction misses: outlined text, masks, shadows, gradients, layer order. [How to extract and what goes wrong](references/workflow.md#measured-redraw).

**Write the measurements into the code.** Keep the extracted geometry and text as data in the script, so the drawing is the source's own numbers. Pin each text run to its measured width, so a substitute font keeps the line breaks. Use any language, renderer or skill that reaches the look: SVG with a browser, Matplotlib, TikZ, generated vector icons, rendered illustrations, combined freely. Redraw icons and logos at their measured boxes. Leave photos, micrographs, structures, plots-as-images and other scientific evidence as empty frames of the same size, labelled. Never invent evidence.

**Compare until nothing is left to fix.** Render the original clip and the rebuild at equal width, side by side. Look at the whole, then zoom into every region: text, arrowheads, dashes, icons, edges, small labels. Fix each difference, rerender and compare again with a fresh comparison. Done when the remaining differences are only substitutions you can name. Rerun the delivered script from an empty folder.

Deliver runnable source, PDF, the paired comparison and a short list of substitutions and empty frames. Keep the paper and anything extracted from it private unless redistribution is authorized. For editable slides, see [Editable PowerPoint](references/workflow.md#editable-powerpoint).
