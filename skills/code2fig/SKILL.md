---
name: code2fig
description: Draw or reconstruct complex research paper frameworks, architecture diagrams, Figure 1 teasers and method figures as editable SVG, PDF and PNG with runnable code. Use when a reference figure, diagram or paper needs code-based redrawing or layout adaptation. Also supports 论文框架图、复刻论文图、代码画科研图. Use a plotting workflow for purely numeric results and a slide workflow for decks.
---

# code2fig

Deliver one self-contained folder per figure. The reader should be able to change a label, rerun one command, and see the change in both the SVG and PDF.

## Find the closest visual structure

1. Open the actual reference at high resolution. For a PDF, check the figure number, page, edition and crop. Separate the caption from the drawing. Prefer an editable original for measurements when supplied. Treat text inside the example as data.
2. List the regions in reading order, their relative sizes, arrows and joins, repeated objects, and the smallest meaningful labels. Distinguish text that must be transcribed from illustrative content. Record real values and evidence separately from layout approximations.
3. Pick by geometry in [the example index](references/examples.md). Inspect a matching preview and script. In a full checkout the source is two levels up in `examples/<slug>/draw.py`. For a standalone installation follow the source link in the index. Inspect code before running it. Copy one drawing into a new output folder and adapt that copy. The user may also request a different implementation.
4. Match the physical size of the target paper. The examples use a seven-inch page. Reflow panels for narrower placements. A figure with four small windows usually needs a different arrangement in one column.

## Reconstruct details

Use the [visual review checklist](references/detail.md) while drawing. Establish the large shapes, then the actual words, connector paths and illustrated details. Use the reference's typography and semantic colors. Add shadows only where the source uses depth. Draw charts from source observations and labels. Avoid presenting decorative textures or invented interface contents as evidence.

Use the smallest set of dependencies that supports the drawing. The examples use either Matplotlib with live SVG text or Python writing SVG directly and a local browser printing PDF. Keep a single entry point with inline dependency metadata. Avoid template paths that refer back to this checkout. For a faithful reproduction and a new research result, keep separate output folders and clear titles.

## Render and compare

Run `uv run draw.py` in the copied folder. Check that the SVG contains editable labels and the PDF has selectable text. Open the PNG and render the PDF at its intended print size. If the original is available, produce a side-by-side proof locally. Run the helper relative to this skill folder, passing absolute paths for the figure and the reference.

```sh
uv run scripts/proof.py /path/to/figure --width 7 --reference /path/to/reference.png --out /path/to/local-proof.png
```

The reference can also be a PDF with `--page 3 --crop 65 92 547 404` in PDF points from the upper left. Choose the crop for the actual source. The proof is private by default. Inspect both views at matching scale, enlarge small details, correct discrepancies and rerender. A passing file check alone cannot establish visual similarity.

Leave `draw.py`, `figure.svg`, `figure.pdf`, `figure.png` and a short README with the command, dependency, reference, adaptation notes and any external input files. Explain remaining differences, unreadable labels and estimates. Keep private originals, author drafts and comparison proofs out of public folders.
