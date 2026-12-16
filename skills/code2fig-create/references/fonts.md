# Choosing type for a figure

Published figures differ a lot in type from paper to paper and stay consistent inside each figure ([patterns](patterns.md#type)). Variety belongs across figures and across text roles, never as a mix of faces for the same role. No face is the universal default: choose the personality first, then the face.

## Personalities

Each set has a main face for most text and a second face with a narrow job. Choose between installed faces and faces under the SIL Open Font License saved beside the script by fit, not by availability alone. Font files belong in `fonts/` next to `draw.py`, with their license file.

| Set | Main face | Second face and its job | Suits |
|---|---|---|---|
| Classical | Source Serif 4, STIX Two Text (static files), Times New Roman | a symbol face, see [below](#getting-the-intended-face-into-the-pdf) | algorithms, theory, RL objectives, formal agent loops |
| Hand-drawn | Comic Sans MS, Comic Neue | IBM Plex Mono or Menlo for actions, tools and code | agent safety scenarios, attacks, multi-agent stories; may carry all the text |
| Engineering | IBM Plex Sans, Avenir Next | IBM Plex Mono or Menlo for commands, fields and APIs | coding agents, tool calling, system architecture |
| Swiss | Helvetica, Nimbus Sans, Source Sans 3 | a symbol face, as above | training pipelines, ablations, model comparisons |
| Editorial | Source Serif 4, Charter, Palatino | Source Sans 3 for counts, tags and legends | benchmark construction, annotation, taxonomies |
| Humanist | Lato, Seravek, Fira Sans | Comic Neue, or Kalam for short quotations, for human feedback | GUI agents, user studies, human–agent interaction |
| Compact | Fira Sans, IBM Plex Sans Condensed, Avenir Next Condensed | Fira Mono | long module names, dense tool lists, layered architectures |
| Legible | Atkinson Hyperlegible, Verdana | IBM Plex Mono for IDs | dense category grids, labels with confusable characters (Il1, O0) |

A hand-drawn face is a full option for the main text. Many agent and safety papers set the whole figure in Comic Sans.

## Deciding

1. Follow the user's face, or the type of the paper's other figures.
2. Name what the figure mainly communicates and pick the personality for it:
   - Classical: mathematical relations, algorithms, formal states, symbolic reasoning.
   - Hand-drawn: concrete agent behaviour, attack scenarios, conversations, worked examples.
   - Engineering: executable systems, tool interfaces, commands, software components.
   - Swiss: quantitative comparisons, training dynamics, experimental procedure.
   - Editorial: dataset construction, annotation, category hierarchies, research workflows.
   - Humanist: user experience, human decisions, interaction with real environments.
   - Compact: architectures that are short of space and full of long technical labels.
   - Legible: dense small labels, identifiers, easily confused characters.
3. Render two genuinely different personalities with the figure's real labels at print size: a module title, body text, the longest label, and any math or code.
4. Reject candidates with poor legibility, awkward spacing, heavy wrapping or missing glyphs. Among the rest, keep the one whose character best fits the subject. Familiarity, availability and compactness alone are not reasons.
5. Times New Roman and Helvetica are valid choices, not starting points.
6. Record the personality, the face and a one-line reason at the top of the script, and keep them through later edits unless the figure's purpose changes.

Figures in one paper share a type language; a different personality needs a different job, for example a hand-drawn motivating example beside a classical method figure.

## Roles inside one figure

- Main face: carries the prose, headings and module labels; these differ by size and weight, not by face. Code, math or literal prompts may outweigh it when they are the figure's main content.
- Monospace: literal actions, code, commands, file names and structured model output. A model's natural-language reply stays in the main face unless the distinction matters.
- Math: italic scalar variables, upright named operators, true sub- and superscripts at 70–75% of the base size. Scripts also keep the 6.2 pt floor: pick a base and ratio that satisfy both at placement size, such as 8.5 pt at 75% or 9 pt at 70%.
- A third face only for a role the reader must tell apart, such as a human's handwritten comment.
- Letter spacing stays at the font default. Short all-caps labels may take 0.02–0.06 em. Never squeeze a long label with `textLength`.

## Getting the intended face into the PDF

A fallback chain is a safeguard, not a list of interchangeable faces: a substitute that looks similar can still change widths, spacing and vertical metrics. End it in a generic family:

```
"Times New Roman", "Liberation Serif", serif
Helvetica, "Nimbus Sans", Arial, "Liberation Sans", sans-serif
"Comic Sans MS", "Comic Neue", cursive
"IBM Plex Mono", Menlo, "Courier New", "Liberation Mono", monospace
```

For a face that is not installed everywhere, load the saved file with `@font-face` (regular, bold and italic registered separately) and wait for `document.fonts.ready` before printing. `scripts/proof.py` compares the faces the SVG asks for with the faces in the PDF and lists text runs set in any other face, which catches single glyphs such as ✓ or → that fell back. Resolve each before delivery: load the face, or declare the substitute on purpose and measure again. A swap changes widths, so measure line breaks and box sizes again after every font change.

Name the face that is really drawn first in each chain. In a redraw, keep the paper's own face later in the chain and record the substitution in the notes.

Chrome writes variable fonts and OpenType fonts with CFF outlines (most `.otf` files) as Type 3, which `proof.py` rejects. In tests on macOS the installed STIX Two Text, STIX Two Math, STIXGeneral, JetBrains Mono, Gill Sans and parts of Futura all came out as Type 3. Text with a stroke or a gradient fill becomes Type 3 in any face: for a heavier label use a real medium or bold weight, and for a fade draw a gradient shape over plain text. `@font-face` alone does not help with the fonts above. Save a static TrueType file instead: an instance per weight from a variable `.ttf` (`fontTools.varLib.instancer`), or the family's static `.ttf` release.

Text faces often lack math symbols and arrows: Times New Roman has no ∈, ℝ or ⊤, and Georgia has no →. Wrap such a symbol in its own `<tspan>` with a face that has it. On macOS, Apple Symbols covers ∈ ⊤ ∝ and Menlo covers ℝ, with DejaVu Sans next in the chain for Linux. Look at the result at 400%: symbol faces differ in size and side spacing.
