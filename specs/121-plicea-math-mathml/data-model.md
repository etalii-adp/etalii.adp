# Data model: The MathML Math Notation Designer

## Formula (library-math, formula.ts)

- **Row**: a list of items.
- **Token**: `mi`, `mn`, `mo`, `mtext`, `ms` or `mspace`, its text and its attributes.
- **Box**: one of `frac`, `sqrt`, `root`, `sup`, `sub`, `subsup`, `under`, `over`, `underover`, `multiscripts`, `fence` (open and close signs), `table` (rows of cells), `group` (an `mrow` with attributes, such as `intent` or a colour), `fold` (a group with a name); its attributes; its slots, each a Row. An empty slot is a placeholder.
- **Raw**: markup the editor does not edit, kept as written.
- **Caret**: a path of (item index, slot index) pairs to a row, and an offset in it. **Selection**: a caret and an anchor offset in the same row.

## Sheet (library-math, sheet.ts)

- **Sheet**: cards and frames.
- **Card**: id, place (x, y), optional label, numbered or not, definition mark, frame it is in, `from` (the step it branches from), steps.
- **Step**: id, formula, optional justification (text, whose `(n)` and labels are links to cards).
- **Frame**: id, place, size, title, collapsed.
- **Definitions and uses**: derived, not stored: a step whose formula is `name = …` (or every step of a card marked as a definition) defines `name`; every token `mi` with that text elsewhere is a use.

## MathML file (science-math-mathml)

See [contracts/mml-file.md](contracts/mml-file.md).
