# Native PDF and manual reconstruction

The examples below run from the installed skill directory. Use absolute paths to your files when working elsewhere. The scripts use uv for dependencies and read local input.

## Read the source

Keep a small record of observations before implementing the drawing. Use a working note, an annotated sketch or coordinates alongside the source. Keep it separate from generated reports that a rerun can overwrite. The purpose is to catch details that disappear at page scale.

- Start with the visible page. Verify figure number, caption, crop, aspect ratio and reading order. Check the native objects against what actually prints, including overlays and masks.
- Enlarge one region at a time. Record bounds, gutters, repeated components, exceptions and unique labels. Keep units consistent. For vectors use the source coordinates. For a bitmap use its native pixel grid and distinguish measurements from estimates.
- Look inside each icon. Note silhouette, internal marks, outline weight, colors, badges and changes between states. Account for every occurrence, including tiny marks in corners and legends.
- Follow every connector from its origin to its destination. Record bends, crossings, which line passes behind, stroke width, dash and gap lengths, cap style and the shape, scale and fill of each end.
- Inspect text runs, line breaks, baselines, math and glyphs. Record font family, size and weight when known. Sample fills and strokes separately, away from softened edges. Note gradient stops, opacity, corner radii, clipping, shadow offset, blur and stacking where present.

Write only the observations that matter for this figure. For example, “Review cards ×3, tight title baseline. Only the last has a hollow check badge. Dashed return enters card 1 from below, behind the badge. Shadow applies to the plate alone.” Use actual measured values where available. Do not invent hidden data or a font name from pixels.

After rendering, revisit the same crops. Note which details match, which you corrected and which remain unresolved. Report any ambiguity that could change the meaning. The routes below are optional.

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

4. Compare at matching scale, inspect fine details, iterate, and record unresolved differences. Do not label this branch exact by default.

## Short report

Record the source edition and figure, route, which objects were reused, discrepancies, fixes and the final evidence. In the native route, `REPORT.md` and `report.json` contain the measured results. Add the visual findings separately. A passing check alone does not establish a correct figure selection.
