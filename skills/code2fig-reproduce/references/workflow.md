# Native PDF and manual reconstruction

The examples below run from the installed skill directory. Use absolute paths to your files when working elsewhere. The scripts use uv for dependencies and read local input.

## Read the source

Keep a small record of observations before implementing the drawing. Use a working note, an annotated sketch or coordinates alongside the source. Keep it separate from generated reports that a rerun can overwrite. The purpose is to catch details that disappear at page scale.

- Start with the visible page. Verify figure number, caption, crop, aspect ratio and reading order. Check the native objects against what actually prints, including overlays and masks.
- Enlarge one region at a time. Record bounds, gutters, repeated components, exceptions and unique labels. Keep units consistent. For vectors use the source coordinates. For a bitmap use its native pixel grid and distinguish measurements from estimates.
- Look inside each icon. Note silhouette, internal marks, outline weight, colors, badges and changes between states. Account for every occurrence, including tiny marks in corners and legends.
- Follow every connector from its origin to its destination. Record bends, crossings, which line passes behind, stroke width, dash and gap lengths, cap style and the shape, scale and fill of each end.
- Inspect text runs, line breaks, baselines, math and glyphs. Record font family, size and weight when known. Sample fills and strokes separately, away from softened edges. Note gradient stops, opacity, corner radii, clipping, shadow offset, blur and stacking where present.

Write only the observations that matter for this figure. For example, “Review cards ×3, tight title baseline. Only the last has a hollow check badge. Dashed return enters card 1 from below, behind the badge. Shadow applies to the plate alone.” Use actual measured values where available. Record any detail the automatic inventory cannot explain, even a tiny badge or an extra line. Do not invent hidden data or a font name from pixels.

After rendering, revisit the same crops. Note which details match, which you corrected and which remain unresolved. Report any ambiguity that could change the meaning. The routes below are optional.

## Measured redraw

Use the highest-quality matching source available. A standalone redraw can embed measured geometry and text as data. For exact reuse of original fonts, paths and images in a private working folder, see [native drawings](#native-drawings).

An optional local helper records path commands, stroke settings, text runs with baselines, and image placements. Choose a new output name for each source revision.

```sh
uv run scripts/measure.py figure.pdf --out measurements.json
uv run scripts/measure.py paper.pdf --page 4 --clip 36 49 566.7 471.2 --out region.json
```

The second command illustrates a crop in unrotated page points, measured from the top left. Use the actual page and bounds. Subtract the crop origin once when converting to local coordinates. Objects crossing the boundary retain their complete geometry. Inspect the visible result for clipping, gradients, masks and objects hidden behind other layers. A bitmap placement gives its bounds and resolution, not its internal objects. Keep this extraction private.

Transfer the measurements into the drawing, keeping original path commands, fill rules, joins, dashes, opacities, text strings, font metrics and baseline positions. For a bitmap, sample solid colors away from edges and measure in the original pixel grid. Match the printed page size, check at full scale and enlarge the smallest labels. A renderer can round page dimensions by a fraction of a point. Check crop bounds before shifting the artwork.

## Lessons from failed redraws

| Symptom | What to check and change |
|---|---|
| A total becomes another category | Count semantic roles as well as boxes. In LITMUS, the total sits beside five categories. Preserve it and the return path separately. |
| Arrowheads float, plus signs vanish | A horizontal or vertical centerline has a zero-area box. Expand only the intersection test. Preserve the original endpoints, joins, dash phase and width. |
| Parts drift or labels wrap | Keep transform precision, including tiny shears. Fit each run to its original baseline and measured advance. For SVG, try `textLength` with `lengthAdjust="spacingAndGlyphs"`. Check ligatures, Type 3 fonts and math in every export. |
| Text or lines appear missing | Look for outlines, masks and faint hairlines at high zoom. For outlined text, verify individual glyph boxes before restoring live labels. Check page rounding before changing colors or dimensions. |
| Icons lose detail or gradients become boxes | Inspect the silhouette and internal marks, clipping paths, parent opacity and shadow offsets. Try another renderer or isolate the problematic element as SVG. |
| A fix seems to do nothing | Rebuild the delivered script, refresh the comparison, and check the same region. A different reconstruction is not evidence about the file being shipped. |

For a named brand, prefer its verified vector mark when available. For an illustrative asset, use the original when available and permitted. Otherwise draw the icon, render a component or generate a separate illustration if useful. Match its measured box and lighting. Save the final asset with the code so rebuilding needs no generation service. Identify approximations. If a photo, plot, observation or other evidence is unavailable, keep its footprint and report the gap. Never generate a substitute result.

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

1. Look for the corresponding original PDF or SVG. If unavailable, map the recorded pixel grid to the target page with one consistent scale.
2. Build editable components from the notes. Preserve the original bounds of missing photos and identify empty slots. Never invent scientific imagery or numeric results.
3. For source-dependent tiles, record each crop and its destination. Check the edition, size and alignment before placing individual images. Run the default mode without the paper too, and identify empty slots. Generate a single-page PDF from code. Use the accompanying comparison script on a standalone reference figure. A reference image can be displayed in a comparison PDF without adding detail to its pixels.

```sh
uv run scripts/pair.py reference-image.jpg drawing/figure.pdf --out drawing/compare.pdf
```

4. Add `--grid 3 2` to the comparison command for an overview plus six matched close-ups, or choose a grid suited to the figure. Use `--force` only to replace your own previous comparison after rendering a fix. A pair is for inspection and does not certify a match. Repeat until the remaining differences are documented and cannot be resolved from available evidence.

## Short report

Record the source edition and figure, route, which objects were reused, discrepancies, fixes and the final evidence. In the native route, `REPORT.md` and `report.json` contain the measured results. Add the visual findings separately. A passing check alone does not establish a correct figure selection.

## Exact comparison

Run the actual delivery command in a clean folder. Keep the reference outside the drawing inputs unless the workflow explicitly requires source assets. Compare isolated figures with identical visible bounds.

```sh
uv run scripts/pair.py reference.pdf drawing/figure.pdf --exact --grid 3 2 --out drawing/check.pdf
```

The comparison PDF is saved even on mismatch. Exit status 1 means the page dimensions or rendered RGB samples differ. The check uses PyMuPDF with the longer edge at 900 and 2200 pixels. Use a fresh output name or add `--force` to refresh your own check.

Inspect the changed regions. If text drifts, compare the embedded font, baseline and line breaks. If an interface looks different, inspect screenshot crops, stacking, clipping and shadows. If a line vanishes, check hairlines, dash phase and foreground masks. Rebuild and repeat.

Report the inputs, renderer, scales and result separately for each format. A pixel match cannot establish editability. Change a label or a path and render again. A source-dependent reconstruction only verifies that route.
