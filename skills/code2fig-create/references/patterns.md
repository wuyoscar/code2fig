# What published figures have in common

Measured from the original vector layers of 44 figures in the [gallery](examples.md) (agent, safety, benchmark and ML papers, 2023–2026), with `scripts/style.py` at a 7 in placement width. Ranges are the middle half (25th–75th percentile) of the figures. Ratios do not depend on the placement width, so prefer them.

Use these as defaults when the user gives no reference. A user reference always wins: measure it with `uv run scripts/style.py ref.pdf --width <in>` and follow its numbers. Measure your draft the same way and compare.

A figure that reads as machine-made usually breaks several of these at once: one geometric sans everywhere, a steep size ladder, grey or coloured body text, saturated fills, pill-shaped boxes, hairline connectors with tiny heads, and placeholder content.

## Type

| Measure | Typical | Range |
|---|---|---|
| Font families carrying text | 2 | 1–2 (plus math or mono for a few spans) |
| Distinct sizes | 4 | 3–6 |
| Largest size ÷ body size | 1.4 | 1.24–1.69 |
| Smallest size ÷ body size | 0.8 | 0.62–1.0 |
| Body size at 7 in | 7 pt | 6–8.5 pt |
| Share of characters in bold | 14% | 3–32% |
| Share of characters in black | 91% | 63–100% |

- **One text face from the authoring tool.** The faces are the ones PowerPoint, Keynote, draw.io and matplotlib ship: Times New Roman in 12 figures, Comic Sans MS in 10, Helvetica or Nimbus Sans in 7, then Avenir, Calibri, Gill Sans, Futura, Candara, Palatino, DejaVu Sans. A serif text face is as common as a sans. Inter-style UI faces appear once.
- **Second faces have a job.** Monospace (Consolas, Courier New, Google Sans Code) only for actions, code, file names, prompts and model output. A math face (Cambria Math, STIX) or italic serif for symbols such as *a*<sup>t</sup>, π<sub>θ</sub>, *M*<sup>t+1</sup>. Typeset symbols as math, with real sub- and superscripts.
- **A flat ladder.** Panel titles are about 1.4 × body, not 2–3 ×. Hierarchy comes from weight, a header strip or a number badge before size. Sub-captions under panels, "(a) …", "(b) …", use the paper's serif at body size or slightly above.
- **Keep the 6.2 pt floor.** Many originals print their smallest labels at 4–5.5 pt. Match their ratios from 6.2 pt upward instead: a new figure keeps every word readable.
- **Black text.** Colour text marks one role: red for the attack or the failure, green for success, a module's hue for its own title. Grey is for secondary notes, not for body labels.

## Lines, corners and arrows

| Measure | Typical | Range |
|---|---|---|
| Stroke width ÷ body size | 0.08 | 0.05–0.12 (≈ 0.55 pt at a 7 pt body) |
| Corner radius ÷ short side of the box | 0.17 | 0.11–0.33 |
| Corner radius ÷ body size | 0.4 | 0.24–0.48 |
| Arrowhead length ÷ stroke width | 8 | 5–10 |
| Figures with dashed strokes on > 5% of strokes | 11 of 44 | |

- **Gently rounded boxes.** A radius about a sixth of the box height. Full pills are kept for tags and action chips (`click`, `type`, `go_back`).
- **One stroke weight for borders, one heavier for the main flow.** Borders thin (about 0.08 × body), the forward pass or a feedback loop visibly heavier, heads solid and proportional to their line. One arrowhead style per figure.
- **Dashed means grouping or "optional".** Dashed outlines wrap a sub-system, a pool of examples or a skipped path, while the boxes inside stay solid. Dotted or wavy lines mark a different kind of step and are listed in the legend.

## Colour

| Measure | Typical | Range |
|---|---|---|
| Lightness of large coloured fills (HLS) | 0.89 | 0.70–0.95 |
| Large coloured fills that are pale tints (L > 0.8) | 129 of 196 | |
| Mid-tone (0.45–0.8) / dark (< 0.45) large fills | 56 / 11 | |
| Distinct fill colours per figure | 18 | 11–43 |

- **Pale panels, a few saturated anchors.** Panels and module boxes sit on tints of one hue each; the same hue at full strength draws the header strip, the border, the badge or the selected item. Pastel fills with black text are the default; a solid dark fill appears only for one hero element or a dark UI.
- **Colour follows role, then family.** Each module or stage gets one hue family and every element of that module uses tints of it. Trained/frozen, attack/defence, input/output pairs get contrasting families and a legend or label. The count of distinct fills (18) comes from tints, not from more hues.
- **Flat colour.** Gradients are rare and used for a meaning (a dry-to-wet scale, a heat map). Transparency shows up in 18 of 44 figures, mostly for overlapping highlights and soft shadows behind stacked cards.

## Content and pictures

- **Real material is the texture.** 29 of 44 figures put images over more than 5% of the area: real screenshots, app and provider logos, colour icons from one set, emoji or robot mascots for agents and users. Text is equally concrete: real action names, file trees, prompt excerpts in monospace, model names with versions, and exact counts (5,684 trajectories; 240 instances; 16k tools).
- **Speech is quoted.** Agent thoughts and user requests appear as italic text or speech bubbles in the speaker's colour, with the actual words.
- **Stacks show plurality.** Two or three offset copies of a card or window say "many trajectories" or "many environments" without a counter.
- **Numbered stages.** Pipelines label stages with filled circles or "1 — Trajectory Collection" headers, and the reading order is left to right, then top to bottom.

## Layout

- **Wide.** Median aspect 1.8 (1.4–2.6); 18 of 44 are wider than 2:1, because most are full-width figures with a short height budget.
- **Panels share edges.** Sub-panels align on a common top and bottom, gutters are equal, and panel labels sit at the same offset in each.
- **Dense.** Boxes are only a little larger than their text. Empty bands appear between groups, not inside boxes.

## Using this when you build

In step 3, write the body size first, then fill in the rest from the ratios above (or from the reference's measurements): sizes, stroke, corner radius, arrowhead, palette lightness. Put them at the top of the drawing script as named constants, as the gallery redraws do, so a later change is one edit. In step 5, run `style.py` on the draft next to the reference and explain every ratio that falls outside the reference's value or the ranges here.
