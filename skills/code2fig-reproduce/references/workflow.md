# Native PDF and manual reconstruction

Use absolute paths for inputs and outputs. Resolve script paths relative to the installed skill. uv reads dependencies from each script. The scripts never download the paper.

## Native drawings

```sh
uv run scripts/layers.py paper.pdf --figure 2 --out drawing
uv run drawing/draw.py --check
```

For a standalone diagram, omit `--figure 2`. For a caption match that is ambiguous or missing, inspect the page, then explicitly choose the correct named vector group. Page numbers count PDF pages from 1. The form name below is an example.

```sh
uv run scripts/layers.py paper.pdf --page 4 --list
uv run scripts/layers.py paper.pdf --page 4 --form Im5 --out drawing
```

Check the visual match to the displayed paper. The native group can include hidden margins, omit a separately placed overlay, or differ from the visible crop. An exact rendering comparison to the isolated group proves reconstruction of that group only.

The compiler translates paint operations into `scene.json`. It empties the page and form streams in `resources.pdf`, which still carries the original embedded fonts, color profiles, pictures, transparency states and masks. Keep the folder private. The script recreates the PDF without reading the original paper. It reads `reference.pdf` only for comparison. Preserve the original when making variations.

Edit the coordinate values, `fill_rgb`, `stroke_rgb`, `line_width`, `dash` or a `text` string in a copy. Preserve numeric precision. Encoded glyph IDs need the original font mapping. Do not guess Unicode strings. Run `uv run drawing/draw.py` after an intentional edit. Expect a nonmatching report. Use `--check` to require exact agreement. The two default scales are capped at 6,000 pixels on the longest edge.

## Editable PowerPoint

```sh
uv run scripts/powerpoint.py drawing/figure.pdf --render
```

Uses native text boxes, editable Bézier paths and individual media objects. LibreOffice on PATH enables the print check. If absent, export the saved slide to PDF with the available PowerPoint application. Inspect `figure_compare.pdf`, correct line wrapping and clipping, and reopen the PowerPoint to test an edit. Document visual review in `figure_QA.md`. Font fallback, transparencies, rotations, gradients and complex clipping may differ. Images remain pictures. Use the PDF for exact appearance.

## Image or unsupported PDF

1. Look for the corresponding original PDF or SVG. If unavailable, record original pixel dimensions and define one coordinate transform. Segment the reference into bounding boxes. Transcribe the words and verify the row and column counts before drawing.
2. Measure label baselines, edge and fill colors, radii, connector endpoints, dashes and shadow offsets. Build named vector components. Rebuild each icon in SVG when possible. Keep missing source photographs blank with reserved dimensions and record them. Never invent scientific imagery or numeric results.
3. Generate a single-page PDF from code. Use the accompanying comparison script on a standalone reference figure. A reference image can be displayed in a comparison PDF without adding detail to its pixels.

```sh
uv run scripts/pair.py reference-image.jpg drawing/figure.pdf --out drawing/compare.pdf
```

4. Compare at matching scale, inspect fine details, iterate, and record unresolved differences. Do not label this branch exact by default.

## Short report

Record the source edition and figure, route, which objects were reused, discrepancies, fixes and the final evidence. In the native route, `REPORT.md` and `report.json` contain the measured results. Add the visual findings separately. A passing check alone does not establish a correct figure selection.
