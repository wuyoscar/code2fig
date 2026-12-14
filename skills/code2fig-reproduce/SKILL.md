---
name: code2fig-reproduce
description: Reproduce a paper figure or table from a PDF, editable file or screenshot. Measure type hierarchy, spacing, layout, dimensions and rendering layers before coding. Rebuild the figure, run the delivered code and compare the PDF at two scales. Use for redrawing an original figure, rebuilding a figure by number, splitting a figure into layers, or converting it to editable PowerPoint. For new designs use code2fig-create.
---

# Reproduce a figure

Work through the six steps in order without asking the user to review each draft. Each step ends on its **done** line.

What separates a faithful rebuild from a loose one is the source and the loop. In this repo's gallery, rebuilds measured from the vector PDF and compared side by side until nothing moved look like the paper. Rebuilds eyeballed from a raster preview, with shortened text, generic icons and a new palette, read as a different figure. These steps force the first kind.

## 1. Get the best source and pick tools

Match edition, page, figure number and visible bounds. Prefer, in order: editable original (SVG, PPTX, TikZ), vector PDF page, high-resolution raster, screenshot. Look for the paper PDF before accepting a crop.

| Element | Inspect with | Build with |
|---|---|---|
| Vector PDF figure | `scripts/measure.py` (paths, strokes, text runs with baselines, image boxes); `scripts/layers.py --list` to find the figure group; PyMuPDF crops at 4× | SVG written by Python from the measured data, printed to PDF by Chrome; or `layers.py` native replay for a private exact copy |
| Raster or screenshot | Crops at native resolution; colours sampled from flat centres; one pixel-to-point scale for the whole figure | SVG from Python, values marked as estimates |
| Plot or table | Numbers from the paper text or table, not from pixels | matplotlib, or an SVG table built from the data |
| Icons and illustrations | Each one zoomed: silhouette, inner marks, colours | Vector redraw, a bundled mark, or a generated asset saved with the code |

Use any language, library, renderer or image generation the figure needs, and combine them. **Done** when you have the source file, the figure's bounds in page points, and a tool for every element type in it.

## 2. Measure and inventory

Run the measurement tool on the figure region and save its output. Look at the whole figure, then enlarge every region in turn. Record in a working note: panel bounds and gutters; every text run verbatim with size, weight and baseline; fills and strokes by role; every connector from tail to tip with width, dash and head; icons, badges, shadows, masks and stacking order. Count repeated parts and note each exception. Check [what extraction misses](references/workflow.md#lessons-from-failed-redraws): zero-area lines, outlined text, faint hairlines, masks.

Map typography by role before coding. Compare titles, module labels, body text, legends and notes against the same body size. Record size ratios, family, weight, tracking, line height, baseline shifts and inter-block gaps. Preserve exceptions such as subscripts and mixed scripts. Check glyph widths, wrapping and alignment after export at the same figure width. Report font substitutions.

**Done** when every visible object maps to a line in the note or the measurement file, and the counts match what you see.

## 3. Build from the measurements

Carry coordinates, text, colours and line widths into the code as data. Keep the original wording, palette and layout. Pin substitute-font text to its measured width (SVG `textLength`). Keep labels and geometry editable. Photos, plots and other evidence you cannot redraw stay as frames of the original size with a short label. Never invent a result or embed a flattened screenshot as the drawing.

**Done** when the delivered script writes the PDF from a clean folder.

## 4. Compare and correct (loop)

1. Pair the new PDF with the reference at equal width: `uv run scripts/pair.py reference.pdf figure.pdf --grid 3 2 --out compare.pdf --force`.
2. Go through the overview and every close-up. List each difference: missing or extra object, position, size, wrap, colour, line, arrowhead, icon detail.
3. Fix from large to small: canvas and panel bounds, shapes, connectors, text, decoration. Rebuild from the delivered script and return to 1.

A pass that shows no change usually means a stale render: rebuild and pair again. **Done** when a full pass finds nothing fixable from the available evidence, and each remaining difference has a reason (missing photo, substitute font, raster-only source).

## 5. Verify the delivery

Run the delivered command in a clean copy. Check the PDF at print size and zoomed. Edit one label or path in a copy and render again. For an [exact match](references/workflow.md#exact-comparison), require identical bounds and zero differing pixels at two stated scales. Verify [editable slides](references/workflow.md#editable-powerpoint) separately when asked.

For a portable figure, keep one runnable folder per figure. Include the commands, permitted font subsets, images, masks and an inventory of groups and type styles. Test the unpacked folder without the paper or any prebuilt output. State missing assets and limits on new glyphs. Verify the actual download against the displayed figure.

**Done** when every claim in the report has a check behind it.

## 6. Deliver

Runnable source, required assets, PDF, the paired comparison and a short report: source edition and figure, route, reused assets, fixes, remaining differences. Keep original resources private unless redistribution is authorized.

Commands and pitfalls for each route: [workflow](references/workflow.md).
