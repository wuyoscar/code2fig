# Reviewing complex paper figures

Before coding, record the intended reading order and the details that carry meaning. When borrowing a style, inspect the reference at full size and in close-ups. For instance, a hollow arrowhead may mark a proposed step, a filled one a completed step. Check the caption before adopting that convention. Use the plan again when inspecting the export.

| Inspect | How to check | Typical fix |
|---|---|---|
| File under review | Rebuild from the same script a reader downloads or extracts from the bundle. | Compare that PDF with the intended reference. A separate native reconstruction only verifies its own code. |
| Silhouette | Put the source and drawing side by side at equal width. Compare aspect ratio, gutters, major divisions and the outside contour. | Move panel boundaries before nudging individual labels. |
| Reading order | Follow each arrow from origin to tip. Check whether it passes behind a label, stops short, or points to the wrong nested panel. | Route feedback paths separately from the forward pass. Shorten the final segment to the receiving boundary. |
| Repetition | Count windows, branches, rows, subpanels and legend items. Check the first and last instances. | Build one parameterized component per family. Keep exceptions like a selected row or failed test explicit. |
| Icons | Compare silhouettes, internal strokes, badges and state changes at a readable zoom. | Group repeated shapes while retaining distinct marks and exceptions. |
| Type | Inspect baselines, line breaks, heading weights, scripts and code indentation. Select a word in the PDF. | Reserve width for badge and number columns. Reflow long strings. Use live text instead of converting labels into paths. |
| Export | Open both the SVG and the PDF in independent viewers. Zoom in on script capitals, subscripts and symbols. | If a viewer replaces math with empty boxes, outline only the affected labels in the SVG. Keep the formula in code and embed fonts in the PDF. |
| Palette | Compare the paper colors of headers, fills, active states and borders separately. Check values at the centers of flat shapes, away from anti-aliased edges. | Match dominant hues first. Keep an accent tied to one role. Inspect a grayscale rendering for distinctions that rely on color alone. |
| Depth | Zoom into shadow offsets, corner radii, title strips and layered pages. | Put the shadow behind the plate. A blur on a whole SVG group can rasterize its text in the PDF. |
| Evidence | Read every number, equation and UI state against its source. Identify invented examples in the folder notes. | Use a redrawn mock interface only when the case allows it. Preserve real evidence when required and authorized. |
| Print | At the actual paper width, check the smallest word, line endings, borders and bottom edge. | Aim for 6.2 pt or larger. Reflow instead of blindly scaling. Verify again in the typeset paper when available. |

Useful measurements are fractions of the source width. For a 1,400-pixel reference printed at 7 inches, a 20-pixel label corresponds to 7.2 points. A 2-point arrow corresponds to about 5.6 source pixels. Preserve the measurement units in the drawing code.
