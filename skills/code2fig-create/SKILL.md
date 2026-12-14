---
name: code2fig-create
description: Draw a new editable paper figure from an idea, method or draft, planning type hierarchy and spacing at print size, with or without a style reference. Use for framework diagrams, figures drawn from an idea, and new figures in a reference style. To preserve the same figure and content use code2fig-reproduce.
---

# Create a figure

Work through the six steps in order and meet each **done** condition before the next step. The linked references hold the working rules: read each one at the step that names it, also when you start from a gallery template, because a template carries none of this figure's decisions.

## 1. Pin down the content

Write one sentence: what the reader should see. List what the figure must contain (modules, order and links, numbers, examples) and where each item comes from in the user's material. Give each object its kind (model, user, tool, environment, memory, dataset, judge…) and its state (trained or frozen, attacked, failed), and each link its kind (data or control) and direction: every arrow drawn later must trace to this list. Nothing outside the list goes in; nothing on it is left out. Never invent experimental evidence.

**Done** when the sentence and the list exist and every item has a source.

## 2. Pick a reference and tools

With a user reference, study the whole, then zoom into each region. Without one, look through the [gallery](references/examples.md) for the closest structure; `python3 scripts/start.py --list` lists the bundled sources and `start.py <slug> --out <dir>` copies one. Note what to carry over: proportions, type hierarchy, colours by role, icon construction, line styles, arrowheads, shadows, layering. Keep the new figure's content and logic its own.

Read [patterns](references/patterns.md): what published figures share and how to use those numbers. For a vector reference, `uv run scripts/style.py ref.pdf --width <in>` measures its fonts, size ladder, stroke, corner radius and fill lightness; its numbers come before the measured defaults, and neither overrides the must checks or the 6.2 pt floor.

Choose the medium per element and combine freely: SVG from Python printed by Chrome for diagrams, matplotlib for data, TikZ when the paper needs it, a generated illustration saved with the code when useful. For a named model or provider, check the [vector icons](references/examples.md#vector-icons) first. Try the hardest detail early.

**Done** when you can name, for each element, the reference it borrows from and the tool that will draw it.

## 3. Plan the layout

Set the canvas to the placement width (for example 7 in for a two-column paper) and write type sizes in print points, 6.2 pt or larger. Write three lines: skeleton from which reference, palette, emphasis. Sample colours from the reference artwork and reinforce each role with labels or shapes.

Read [fonts](references/fonts.md) and follow its *Deciding* procedure: render two candidate personalities with the real labels at placement size and record the chosen personality, face and reason. When the user or the paper's other figures fix the face, keep it and check representative labels at placement size.

Sketch two or three rough layouts that organise the content differently (flow, loop, comparison, hierarchy, matrix, radial) and keep the one that best shows the contribution.

Read [craft](references/craft.md) through *Lines and corners by role*. Give every object on the content list a primitive from its table, and apply the construction rules, layout choices and role-specific strokes and radii; objects of different kinds keep different shapes.

Fix the body size, then relate titles, module names, annotations and legends to it: about four sizes with the largest near 1.4 × body, reused for peers, with weight reserved for emphasis. Check real strings and line breaks before fixing box sizes.

**Done** when the width and layout are fixed; the type has been tried with real labels at placement size; each object has its primitive; palette, emphasis and reading order are set; and sizes, strokes, radii and spacing by role are named constants at the top of the script.

## 4. Build

Read the *Close-up checks* in [craft](references/craft.md#close-up-checks-zoom-to-400) before writing the drawing code. Draw from the plan with labels and connectors editable: measure the actual text before sizing boxes and end connectors on measured boundaries. Keep data and text as values in the code so they can change. Save any generated asset and font file beside the script so reruns need no service.

**Done** when the delivered source regenerates the PDF and every promised editable output from a clean folder (for the Python and SVG route, both SVG and PDF).

## 5. Compare and correct (loop)

1. Run `uv run scripts/proof.py <folder> --width <inches>` for print size and font substitution. A clean report does not replace looking.
2. Inspect the render at print size, in grayscale, as a 250 px thumbnail and at 400% zoom, against the [close-up checks](references/craft.md#close-up-checks-zoom-to-400), the [whole-figure checks](references/craft.md#whole-figure-checks) and the [signs of a machine-made figure](references/craft.md#signs-of-a-machine-made-figure). With a reference, put both at equal placement width and run `scripts/style.py` on both; without one, compare the draft's numbers with [patterns](references/patterns.md). Check the content list from step 1 and every row of the [review table](references/detail.md). A route without SVG gets the equivalent check on its rendered output, and a check that could not run is reported.
3. List each problem, fix from large to small (canvas and panels, shapes, connectors, text, decoration), rebuild from the delivered script and return to 1. Any change to width, font, size, text, geometry or routing voids the affected measurements.

If the same spot fails three passes, the layout is wrong: go back to step 3. **Done** when the render after the last code change passes every must check, `proof.py` reports no errors and no unintended substitution, and each remaining warning is justified by the content.

## 6. Deliver

Runnable source, PDF, requested editable formats and a short note: references used, type choice and reason, placement width, checks actually run, dependencies and remaining limits.
