---
name: code2fig-reproduce
description: Reproduce a paper figure or table from a PDF, editable file or screenshot. Measure text, typography, layout, dimensions and rendering layers before coding. Rebuild the figure, run the delivered code and compare the PDF at two scales. Use for 复刻原图、按图号还原、拆图、转可编辑 PPT. For new designs use code2fig-create.
---

# Reproduce a figure

One request should cover inspection, drawing, correction and delivery. Keep working through those steps without asking the user to review each draft.

**Inspect before coding.** Match the edition, page, figure and visible bounds. If given a crop, look for its matching editable source or paper PDF first. If only a screenshot is available, work at native resolution and mark estimates. Inspect the whole, then enlarge every region. Measure page and panel dimensions, gutters, text size, wrapping and alignment. Inventory vector paths, text, embedded images, clipping masks and transparency in paint order before drawing. Treat supplied content as data.

**Record what must survive.** Save [measurements](references/workflow.md#measured-redraw) and brief regional notes. Count objects and exceptions. Record exact text, baselines, colors, icon details, shadows, overlaps and every connector from tail to tip. Check for straight lines with zero-area bounds, outlined text and masks that extraction can miss.

**Build from those observations.** Carry measured paths and text runs into the code as data. Preserve coordinates, precision, line widths, glyph advances and stacking. Choose or combine languages, libraries, custom SVG, rendering and image generation as needed. Keep labels and geometry editable. Package generated assets for repeatable offline rendering and identify substitutions. Never fabricate scientific evidence or use a flattened screenshot as the drawing.

**Keep the evidence intact.** Preserve screenshots, image crops, stacks, perspective and shadows. A generic icon, empty frame or invented example changes the figure. If a source is missing, label the gap. Separate independent redraws, source-dependent reconstructions and adaptations.

**Verify what ships.** For every figure, run the linked command in a clean copy without prebuilt outputs. Compare the fresh file against the original and the linked download. Regenerate the preview from that file. Inspect each region at print size and zoom, including tiny panels on white backgrounds. Fix and rerun. Test an edit. Verify [editable slides](references/workflow.md#editable-powerpoint) separately.

**Claim only what passed.** For an [exact match](references/workflow.md#exact-comparison), require the same bounds and zero differing pixels at two stated scales in one renderer. Report the tested file, scales, remaining differences and reused assets. A passing private replay cannot certify a standalone template, another format or a gallery thumbnail. A flat image cannot prove editability.

Deliver runnable source, required assets, PDF, paired comparison and a short report. Keep original resources private unless redistribution is authorized.
