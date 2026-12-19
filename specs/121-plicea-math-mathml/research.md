# Research: The MathML Math Notation Designer

The desk research on typing and laying out mathematics is in the project files (`math-tools/research.md`) and is summarised in the spec's Context. This file holds the decisions of the plan.

## R1 Drawing: the browser's MathML Core

- **Decision**: a formula is drawn as MathML elements in the page; Chromium lays them out by MathML Core. The caret, the selection and the hit boxes are measured from the drawn elements (`getBoundingClientRect`), each element carrying the path of its node.
- **Rationale**: FR-010 and SC-004 ask for the look of a MathML Core browser; drawing by that browser meets them by construction, and leaves no layout engine to keep. Both the online version and the program run Chromium.
- **Alternatives**: a TeX-like box layout of our own (thousands of lines, and SC-004 would then be a comparison to keep up); MathLive (reads no MathML, so cannot edit an `.mml` file; its model is LaTeX).

## R2 The edit tree

- **Decision**: a formula is a row of items; an item is a token (`mi`, `mn`, `mo`, `mtext`, `ms`, `mspace`) or a box with slots (fraction, square root, root, scripts, under/over, prescripts, fence, table, group, fold), or raw markup kept as written. Every slot is a row. A caret is a path of (item, slot) pairs and an offset in the row.
- **Rationale**: every keyboard command is then a small, pure change of rows, testable without a page.
- **Alternatives**: editing the XML element tree directly (slots of `mfrac` are any element, so a caret has nowhere to stand).

## R3 Linear text

- **Decision**: a LaTeX subset (`\frac{}{}`, `\sqrt[]{}`, `^`, `_`, `\left( \right)`, `\begin{matrix}`, `\begin{cases}`, Greek and symbol names, `\operatorname`), read by a small hand-written reader into the edit tree and written from it.
- **Rationale**: people and agents know LaTeX; it is the paste format of most sources; Jupyter's Markdown cells hold it.

## R4 The file and its splices

- **Decision**: one `<math>` whose `mtable` has one row per card; canvas facts in `data-adp-*` attributes, which MathML Core allows on every element (contracts/mml-file.md). An edit re-writes only the rows of the cards it changed, in the file's indentation; added cards go before `</mtable>`, removed ones go out with their lines.
- **Rationale**: Peter's card "One file per sheet"; any MathML reader shows the cards as a list of formulas; unedited cards stay byte for byte.

## R5 Collaboration, undo, items

- **Decision**: as the Chemistry designer: the document is its text, shared as text (`textForm`), changed by `host.shell.editor`'s `change`, one command per gesture; cards and steps are linkable items by their ids.

## R6 Checks

- **Decision**: one reading of the file gives every finding (FR-039, FR-040): XML faults; unknown elements and attributes of MathML 4; child counts; deprecated markup; `intent` syntax; content annotations that disagree; empty slots; names defined twice; hints for names used but not defined. The same list serves the Problems and the agent.
