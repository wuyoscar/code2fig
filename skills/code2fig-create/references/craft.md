# Craft: building blocks and close-up detail

Draw each object as what it represents, then check its edges, baselines, gaps and connections at 400%.

Three strengths apply. **Must** items are checked every time and fixed before delivery. **Default** values hold unless the reference or the content says otherwise. **Contextual** devices are used only when the content calls for them: hand-drawn type, screenshots, mascots, stacked cards, token strips, dashed groups, step numbers, shadows, gradients, 3D.

## Measurement conventions

- F is the body text size; W is the actual stroke width of the path being measured.
- Optical sizes are relative to F or W, both in the same coordinate system.
- Absolute limits (the 6.2 pt floor) are physical points at the placement width, after viewBox scaling, transforms, PDF export and any LaTeX scaling. `proof.py --width` reports them that way.
- Gaps and clearances are measured between visible boundaries, strokes and markers included.

## Draw each object as what it is

Shape mainly shows the kind of object; colour mainly shows its category or state. The same meaning keeps the same encoding; another instance of the same thing does not get a new colour or shape. When a state changes (attacked, frozen, failed), keep the base shape and show the change with a badge, border, fill or highlighted content.

| Object | Common in published figures | Reads as machine-made |
|---|---|---|
| LLM or agent | robot or model logo with the model name; π<sub>θ</sub> in a box with input and output ports | the same glowing brain for every model |
| User | person icon with a speech bubble that holds the actual request | a large avatar in the middle of the flow |
| Attacker | a third party outside the trust boundary; a red path for the injected input | skulls and warning decoration everywhere |
| Tool | an identifiable icon per tool type with its name, else a labelled tool node; repeats reuse the icon | one gear icon for every tool |
| Environment | a browser or OS window, an app logo, a real screenshot | an empty blue box labelled "Environment" |
| Memory | stacked records or a database with entries visible | the LLM drawn as a database |
| Prompt or instruction | the actual text when it matters, with a role label and only the responsible words highlighted | the word "Prompt" with no content |
| Trajectory or rollout | an action–observation sequence, a token strip, a numbered path | one large box labelled "Rollout" |
| Dataset or benchmark | stacked samples, trajectories or screenshots with counts | a database icon for everything |
| Judge or evaluator | an LLM judge with its rubric, a rule checker, an expert icon | a balance scale for every evaluator |
| Reward or score | the measured value with its unit or scale; bars only when lengths match stated values; illustrative values marked schematic | an up arrow or trophy without data |
| Safety violation | a cross or red mark on the exact action or output that failed | the whole panel tinted red |

Use the simplest representation that keeps what the reader needs. Show an object's inside only when the method reads, changes or compares it: an environment can be a browser glyph in an overview, a window with ports in a method figure, a real screenshot in a case study.

## Constructing common primitives (default)

- **Stacked records**: 2–5 visible layers offset 0.25–0.45 F; rear layers simplified. Arrows meet the collection boundary or the front record.
- **Sequences and token strips**: equal cells with gaps of 8–20% of the cell width, in the real order, with consistent state colours.
- **Stage headings**: above their content with a 0.4–0.8 F gap; numbered only when the order matters.
- **Header strips**: start at 1.4–1.9 F tall and grow to fit the heading's visible bounds and padding; aligned with the body; the shared outer outline is drawn once.
- **Highlights**: 0.1–0.2 F beyond the glyph bounds of the relevant span; the text stays readable.
- **Group boundaries**: 0.7–1.2 F clearance around the contents, except ports and attached labels.
- **Screenshots**: aspect ratio kept; crop or magnify the part that matters instead of shrinking the whole interface.
- **State badges**: attached at the same place on every affected entity, clear of its name and ports.

## Layout choices

- Name the main contribution before the layout and make it recognisable with one or two cues: position, area, fill, type or enclosure. Equal weight is right for genuinely equivalent components or conditions; otherwise it means the hierarchy is missing.
- Matched comparison panels reuse the geometry of unchanged objects (size, panel-local position, ports); corresponding centres stay within 0.25 F after the panels are aligned. Only a meaningful difference changes the geometry, and it is highlighted.
- Highlight the smallest span that carries the difference. Above 30% highlighted characters in a block, consider a separate example or another emphasis.
- A local legend sits beside its region, a shared legend outside the repeated panels; both reuse the exact fill, marker, line and glyph drawn. A colour already named by its label needs no legend.
- Boxes fit their content: padding 0.5–0.9 F horizontal and 0.35–0.6 F vertical, line height 1.15–1.3 F. Peers can share a width; different kinds of objects keep their own sizes.
- Number stages when their order matters or the text refers to them.

## Overlaps (must)

Every overlap stands for a known relation: containment, stacking, attachment, annotation or deliberate occlusion. Unrelated elements do not intersect; a parent and its children are not a collision. Paint backgrounds first, then content, borders, connectors and annotations, and check that no later layer hides text, an arrowhead, a name or a needed detail.

## Lines and corners by role

| Role | Stroke ÷ F | Corner radius ÷ short side |
|---|---|---|
| Group or system boundary | 0.045–0.08 | 0.03–0.10 |
| Ordinary component | 0.05–0.09 | 0.06–0.22 |
| Data flow arrow | 0.07–0.11 | |
| Emphasised path (contextual) | 0.10–0.16 | |
| Reference or guide line | 0.035–0.06 | |
| Algorithm step, equation, document | | 0–0.08 |
| Speech bubble | | 0.15–0.35 |
| Status tag or action chip | | 0.5 |

Use the ratio to choose a starting radius, then share that absolute radius across boxes of one kind (never more than half the short side). In a dense layout, cap heavy arrowheads so they do not swallow the target.

## Close-up checks (zoom to 400%)

| Detail | Strength | How |
|---|---|---|
| Arrow ends | Must | Anchor to the source and target boundary or an explicit port. The rendered tip sits 0–1 W from the visible target edge and never inside it. Put the marker's `refX` at the tip, use `markerUnits="strokeWidth"` and `stroke-linecap="butt"`. |
| Arrowheads | Default | 6–9 W long and 4–6 W wide at the connector's own stroke width; one head style per connector meaning. |
| Crossings | Must | Connectors avoid labels and nodes they do not serve; they may cross a group boundary to reach an inner port. An unavoidable crossing gets a bridge or a break; junction dots only at real branches. |
| Font fallback | Must | Resolve every glyph-level substitution `proof.py` reports: intended face, weight and style. Keep a substitute only on purpose. |
| Baselines | Must | Text in one row shares a baseline. For peer boxes, compute one baseline offset from representative text so labels do not jump. Centre a lone label by its measured glyph box (`measureText` ascent and descent; cap height for all caps), not by putting `y` at the box centre. Lay out multi-line text first, then centre the block. |
| Icon with label | Default | Measure the icon's visible bounds (not its viewBox), the gap and the text advance; centre the group. Gap 0.3–0.5 F; inline icons 1.0–1.3 × the cap height of the adjacent font. |
| Arrow labels | Default | Beside the longest clear segment that fits the whole label; 0.2–0.35 F from the visible text bounds to the stroke; at least 0.5 F from the head's visible bounds; horizontal unless rotation clearly reads better. |
| Line breaks | Default | Break at phrase boundaries ("Long-term Memory" stays together). Flag a last line holding one short word under 35% of the block's longest line. Module titles take one or two lines: try a better break, a wider box or an equivalent shorter label before a smaller size. |
| Dashes | Default | Dash 3–6 W, gap 2–4 W. On closed paths adjust period and phase so the seam and corners look even; one density per meaning. A title in a dashed border removes the border under the title's bounds plus 0.2–0.4 F each side. |
| Numbers | Default | Comparable values share displayed precision and unit, never with invented digits. Right-align equal precision; align decimal points otherwise. Format at render time; keep raw values in the data. |
| Scripts | Must | Sub- and superscripts use 70–75% of the base size and stay at 6.2 pt or more: raise the base, never shrink the script. The following text does not inherit the shift. Fractions, nested scripts, matrices and radicals go through a math engine. |

## Whole-figure checks

| Check | What passes |
|---|---|
| Print size | Every authored text run, scripts included, is 6.2 pt or more at the placement width. Text inside a depicted interface may be smaller if anything the reader needs is legible or shown in a readable inset. |
| Grayscale | What colour encodes stays recoverable from labels, shape, position, pattern or lightness. Red versus green never carries opposite outcomes alone. |
| Thumbnail | At 250 px wide, the layout, the direction of flow and the focal region are recognisable without reading labels. |
| Three seconds | At placement size, the apparent focus is the intended component, comparison or result. If not, revise the hierarchy. |
| Read back | Reconstruct the process from the rendered figure and compare it with the method: edge directions, branch conditions, training boundaries, data provenance, and nothing used at inference that only exists in training. Without a method description, say semantic correctness was not verified. |

## Signs of a machine-made figure

These are warnings, not automatic failures, except where a row restates a must check or the 6.2 pt floor: revise when the content does not justify the pattern.

| Sign | Check |
|---|---|
| Dashboard look | Over 70% of first-level elements share one card template while representing different kinds of object (repeated samples and matched panels excepted) |
| Pills everywhere | Ordinary components with a radius above 0.25 of the short side (tags, bubbles and round entities excepted) |
| Small text | Any authored run under 6.2 pt at placement width (interface text excepted) |
| Rainbow palette | More than five meaningful hue families in the authored graphics; tints of one category count once; logos and screenshots excluded |
| Everything is a text box | Identical boxes for objects whose structure, behaviour or data type matters to the figure |
| Floating or crossing arrows | A tip more than 1 W off its target, inside it, or crossing unrelated text or nodes |
| Uneven spacing | In an aligned peer group, an edge-to-edge gap above 2.5 × the group's median, or an unintended clearance under 0.3 F |
| Flat hierarchy | Fails the three-second check |
| Filler text | Headings that repeat the caption or a nearby label |
| Effects as decoration | Gradient, glow, glass or 3D on ordinary components that encode no quantity, depth or grouping |
