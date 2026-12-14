# Drawing the two workflows

[Open the PDF](figure.pdf) · [Source](draw.py) · [Editable SVG](figure.svg)

The upper row follows a reference. Read the whole figure, then enlarge each region and record what must survive. Rebuild it with suitable tools and compare the actual export against that record. The lower row starts from a research question and plans the picture around its message.

## An example of visual notes

For this revision we kept the original two-row structure and inspected the small marks before drawing.

- The 504 × 224 pt canvas has two rows, rust `#a4492b` above teal `#09665b`. Each has three 94 pt cards. DejaVu Serif distinguishes the row titles from the sans-serif labels.
- The paper icon has four colored bars inside a dashed selection. The method icon merges two curved paths into a third node.
- Four solid arrows carry each row forward. A shorter arrow returns from the check to the middle card. Only the cards and paper cast a soft shadow.

The revision adds six small vector icons and makes the choice of tools explicit. Run `uv run draw.py` to rebuild this example. It reuses Matplotlib helpers from CUA-Lite and needs no external artwork.
