---
name: code2fig-create
description: Draw a new editable paper figure from an idea, method or draft, planning type hierarchy and spacing at print size, with or without a style reference. Use for framework diagrams, figures drawn from an idea, and new figures in a reference style. To preserve the same figure and content use code2fig-reproduce.
---

# Create a figure

Work through the six steps in order. Each step ends on its **done** line.

## 1. Pin down the content

Write one sentence: what the reader should see. List what the figure must contain (modules, order and links, numbers, examples) and where each item comes from in the user's material. Nothing outside the list goes in; nothing on it is left out. Never invent experimental evidence.

**Done** when the sentence and the list exist and every item has a source.

## 2. Pick a reference and tools

With a user reference, study the whole, then zoom into each region. Without one, look through the [gallery](references/examples.md) for the closest structure; `python3 scripts/start.py --list` lists the bundled sources and `start.py <slug> --out <dir>` copies one. Note what to carry over: proportions, type hierarchy, colours by role, icon construction, line styles, arrowheads, shadows, layering. For a vector reference, `uv run scripts/style.py ref.pdf --width <in>` measures its fonts, size ladder, stroke, corner radius and fill lightness. Without a reference, start from the measured defaults in [patterns](references/patterns.md). Keep the new figure's content and logic its own.

Choose the medium per element and combine freely: SVG from Python printed by Chrome for diagrams, matplotlib for data, TikZ when the paper needs it, a generated illustration saved with the code when useful. For a named model or provider, check the [vector icons](references/examples.md#vector-icons) first. Try the hardest detail early.

**Done** when you can name, for each element, the reference it borrows from and the tool that will draw it.

## 3. Plan the layout

Write three lines: skeleton from which reference, palette, emphasis. Sample colours from the reference artwork and reinforce each role with labels or shapes. Set the canvas to the placement width (for example 7 in for a two-column paper) and write type sizes in print points, 6.2 pt or larger. Fix the body size, then derive the rest from the reference's ratios or [patterns](references/patterns.md): about four sizes with the largest near 1.4 × body, strokes near 0.08 × body, corners near a sixth of the box height, pale fills with black text. Keep them as named constants at the top of the script.

Design a type hierarchy at the final column width. Set body labels first, then relate panel titles, module names, annotations and legends to that size. Reuse styles for peers. Group related text with closer spacing, align baselines across panels and reserve stronger weight for emphasis. Choose compatible math, code and multilingual faces. Check real strings and line breaks before fixing box sizes.

**Done** when the plan fixes width, grid, palette and the reading order.

## 4. Build

Draw from the plan with labels and connectors editable. Keep data and text as values in the code so they can change. Save any generated asset beside the script so reruns need no service.

**Done** when the delivered script writes the SVG and PDF from a clean folder.

## 5. Compare and correct (loop)

1. Measure at the actual publication width with `uv run scripts/proof.py <folder> --width <inches>`. Check the visual reading order, fallback glyphs, line spacing and clipping at that size.
2. Put the PDF beside the reference at equal width and read both at print size, then zoomed. Run `scripts/style.py` on both and explain each ratio that differs. Check the content list from step 1 and every row of the [review table](references/detail.md): silhouette, reading order, repetition, icons, type, palette, depth, evidence, print.
3. List each problem, fix from large to small (canvas and panels, shapes, connectors, text, decoration), rebuild from the delivered script and return to 1.

If the same spot fails three passes, the layout is wrong: go back to step 3. **Done** when a full pass finds nothing to fix and `proof.py` reports no errors.

## 6. Deliver

Runnable source, PDF, requested editable formats and a short note: references used, checks run, dependencies and remaining limits.
