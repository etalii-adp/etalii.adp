# Feature Specification: The MathML Math Notation Designer, Mathematics Typed by Keyboard on an Infinite Canvas and Kept as MathML

**Feature Branch**: `features/121-plicea-math-mathml` (written on a cloud session's branch, `claude/project-thread-jfye4a`)

**Created**: 2026-12-19

**Status**: Approved by Peter on a card (2026-12-19, 22:58 UTC, "Approve as written"). On a card (2026-12-19, 22:56 UTC, "One file per sheet") Peter chose that one `.mml` file holds a whole sheet (FR-003).

**Input**: Peter, 2026-12-19: "add a tool that allows math algebra notations to be edited and stored as MathML files (.mml extension if i remember correctly). add another tool that allows math algebra notations to be edited and stored as OpenMath files (find the extension). Do desk research on how the editing and typing can be done best for both. Both need to work on an infinite canvas. Think beyond flat, sequential lines of text in terms of layouting, and find a recipe that works in terms of writing these using the keyboard. Both need tools and editing capabilities that fit with their purpose best. Share what can be reused but specialize according to the purpose of the tools. Both need collaboration, agent, undo/redo and linking. Spec them and then build them in two threads, but keep them aligned." And: "tool id's should be "science-math-mathml" and "science-math-openmath"". And: "also grab screenshots and update the documentation accordingly." And: "in the same line of the math tools, add a tool to view or edit "Jupyter Notebook" files with. [...] And for all three tools add an example to the atlas showcase."

## Context

Mathematics is written in two dimensions: fractions stack, scripts rise and sink, roots and matrices enclose, and a derivation runs down the page with its equals signs aligned. Plain text flattens all of this, and the editors that keep it two-dimensional mostly show one formula on one line of a page. A person working through a problem does something else: they put formulas down where there is room, derive one from another, branch into cases, define a symbol once and use it in several places, and come back to a step to fix it.

MathML is the W3C's markup for mathematics, with two vocabularies: *presentation* markup says how a formula looks, *content* markup says what it means. Browsers render its core (MathML Core) natively, MathML 4 adds `intent` to state the meaning of presentation markup, and its files carry the extension `.mml` and the media type `application/mathml+xml`. This feature brings MathML into Plicea as a designer by ADP's terminology: the **MathML Math Notation Designer**, `science-math-mathml`, the first tool of a new family, Science. It is built together with a sibling, the OpenMath designer `science-math-openmath` (spec 122), which keeps mathematics by meaning rather than by look. The two share one library of mathematics (this spec's "Shared with the OpenMath designer") and differ where their formats differ.

The desk research behind this specification (2026-12-19) is kept beside the specs of both tools in the project files as `math-tools/research.md`; its conclusions are stated here as requirements:

- **Typing**: formulas are typed linearly and build up into two dimensions at once (MathQuill, MathLive), with commands and shortcuts completed as they are typed, look-alike symbols cycled with Tab (GNU TeXmacs), empty slots visited with Tab, arrows that move by the layout, a selection that grows and shrinks by the structure of the formula (MathCAT), and a linear text form of a formula one key away (Word's UnicodeMath linear format).
- **Layout**: a sheet is a canvas of formula cards; a card holds a derivation, a chain of steps aligned on their relation sign, each with an optional justification, which can branch; symbols are linked from where they are defined to where they are used; a sub-term can be folded into a named box; a formula can also be seen as its expression tree and as linear text (Graspable Math, LaTeX's `align`, TeXmacs).

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A tool, id `science-math-mathml`, that edits mathematics and stores it as MathML `.mml` files | FR-001 to FR-012 |
| C2 | Desk research on editing and typing, and a keyboard recipe | Context, FR-013 to FR-024 |
| C3 | An infinite canvas, with a layout beyond flat sequential lines | FR-025 to FR-034 |
| C4 | Toolbox and editing fit for the purpose; shared with the OpenMath tool where reusable, specialized where not | FR-035 to FR-042, FR-060 to FR-066 |
| C5 | Collaboration, agent, undo/redo and linking | FR-043 to FR-052 |
| C6 | Built in two threads, aligned | FR-060 to FR-066, Assumptions |
| C7 | Screenshots and documentation | FR-053 to FR-055 |
| C8 | Everything a tool of Plicea does (Problems, backend checks, dependencies, shared look, gestures, onboarding, examples) | FR-056 to FR-059 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person types a formula without leaving the keyboard (Priority: P1)

A person adds a MathML document to their project; it opens as an empty canvas. They start typing on the canvas: a card appears where they typed. They type `x = (-b +- sqrt(b^2 - 4ac))/(2a)`: as they type, `+-` becomes ±, `sqrt` a root whose slot they fill, `^2` a raised 2 that the cursor leaves at once, and the `/` after the closing bracket turns the bracketed numerator into a fraction with an empty denominator, which they fill. Escape leaves the formula; the card stays selected.

**Why this priority**: typing mathematics quickly is what the tool is for, and every other story builds on it.

**Independent Test**: type each formula of a list of thirty (quadratic formula, sums, integrals, limits, matrices, piecewise definitions, nested fractions, scripts on scripts) with the keyboard alone, and compare the file with the expected MathML.

**Acceptance Scenarios**:

1. **Given** an empty canvas, **When** the person types a character on an empty spot, **Then** a card starts there with the character in it.
2. **Given** a formula being edited, **When** the person types `/`, `^`, `_`, a bracket, a command after `\` or a known word (`sqrt`, `sum`, `int`, `lim`, `pi`, `alpha` …), **Then** the structure or symbol is made at once, with empty slots shown as placeholders.
3. **Given** a typed shortcut such as `<=`, `->`, `!=`, `+-`, **When** the person presses Tab right after it, **Then** the symbol cycles through its look-alikes (≤ ⩽ ≦), and any other key keeps the one shown.
4. **Given** a formula with empty slots, **When** the person presses Tab or Shift+Tab, **Then** the cursor moves to the next or previous empty slot.
5. **Given** a formula, **When** the person presses Ctrl+Shift+Up or Down, **Then** the selection grows to the enclosing term or shrinks to the part the cursor is in, and a structural command (wrap in a fraction, root, power, brackets) applies to the selection.
6. **Given** a formula, **When** the person opens its linear text, **Then** it shows the formula as text that can be edited and builds up again on leaving it.

---

### User Story 2 - A person derives step by step on the canvas (Priority: P1)

The person selects the card with `2x + 6 = 10` and presses Enter at its end: a new step starts below, aligned on the `=`. They type `2x = 4` and add a justification "subtract 6". Another Enter, `x = 2`. Back on the first step they press Ctrl+Enter: a branch starts to the right, where they try another way. The chain shows as steps joined downwards with the branch beside it.

**Why this priority**: Peter asked for a layout beyond flat sequential lines; derivations are where mathematics needs it most.

**Independent Test**: build a derivation of six steps with one branch by keyboard, close and reopen the document, and compare.

**Acceptance Scenarios**:

1. **Given** a card being edited, **When** the person presses Enter at the end of a step, **Then** a new step starts below it, aligned on the step's relation sign (`=`, `<`, `≤`, `≈`, `⇔`, `⇒` …).
2. **Given** a step, **When** the person adds a justification, **Then** it shows beside the step, in text, and may link to another card or step ("by (3)").
3. **Given** a step, **When** the person presses Ctrl+Enter, **Then** a branch starts from that step, drawn to the right of the chain, and each branch can be extended on its own.
4. **Given** a long step, **When** the person presses Shift+Enter, **Then** the step breaks onto a further line, indented under its right-hand side.

---

### User Story 3 - A person arranges a sheet of mathematics (Priority: P1)

The person's sheet holds a definition, a lemma with its derivation, and a worked example. They drag cards into place, put the lemma and its derivation in a frame, label the key equation "(1)", and fold the long right-hand side of a step into a box named `A`, whose definition shows beside it. They select the symbol `k` in the example and see a line to the card where `k` is defined. They switch a card to its tree view, then back.

**Why this priority**: a canvas is only worth it if it holds the relations between formulas.

**Independent Test**: on the "Kinematics" example, find the definition of each symbol from one of its uses, fold and unfold three sub-terms, and check the file is still valid MathML after each.

**Acceptance Scenarios**:

1. **Given** a canvas, **When** the person drags, pans or zooms, **Then** it behaves as every Plicea canvas does (one mouse map), with no edge.
2. **Given** cards, **When** the person moves the selection with Alt+arrows, **Then** it moves to the nearest card in that direction; Ctrl+arrows nudge the selected card.
3. **Given** a symbol defined in one card (a step of the form `name = …`, or a card marked as a definition), **When** the person selects a use of it, **Then** its definition and other uses are marked, and lines to them can be shown.
4. **Given** a selected sub-term, **When** the person folds it under a name, **Then** the step shows the name, the sub-term shows as its definition beside it, and unfolding restores the step; the meaning of the file is unchanged either way.
5. **Given** a card, **When** the person switches it to its tree view or its linear text, **Then** the same formula shows that way, and edits in any of the views are the same edits.
6. **Given** cards, **When** the person puts them in a frame with a title, **Then** the frame moves them together and can be collapsed.

---

### User Story 4 - A person refines how a formula looks and what it means (Priority: P2)

The person selects `sin` in a formula: the Properties show it as an operator name, upright. They make a vector bold, colour a term, set a matrix's columns to align right, and give the formula an `intent` that reads it as "the derivative of f with respect to x" for a screen reader. From the Toolbox they drag a matrix template into a step and a summation from the big operators.

**Why this priority**: MathML is a language of presentation; its own properties are what this tool specializes in.

**Independent Test**: change each listed property on the examples and check the file for the expected attributes and nothing else changed.

**Acceptance Scenarios**:

1. **Given** a selected element, **When** the Properties show, **Then** they show the presentation properties that MathML gives it (FR-036) and changing one changes the drawing and the file at once, as one step of Undo.
2. **Given** the Toolbox, **When** the person drags a template or a symbol onto a step or a card, or onto the canvas, **Then** it is inserted at that place, or a new card is made with it.
3. **Given** a formula, **When** the person gives it or a part of it an `intent`, **Then** it is kept in the file and checked (FR-041).

---

### User Story 5 - A person opens MathML made elsewhere (Priority: P2)

The person adds an `.mml` file exported from another program: one `<math>` with presentation markup and a content annotation. It opens as one card; the drawing matches what a browser shows for it; nothing of the file is lost when they edit one symbol.

**Why this priority**: MathML is an exchange format; files from other tools must open and survive edits.

**Independent Test**: open the MathML test files of the Atlas example's "MathML from elsewhere" folder, edit one token in each, and compare the files before and after outside the edit.

**Acceptance Scenarios**:

1. **Given** any well-formed MathML 3 or 4 file, **When** it opens, **Then** every formula in it shows as a card, and what the designer does not draw shows as a marked gap with a warning in the Problems.
2. **Given** an opened file, **When** the person edits one part, **Then** only the text of that part changes in the file; comments, spacing, annotations and markup the designer does not edit are kept byte for byte.
3. **Given** a formula with both presentation and content markup, **When** the person edits the presentation, **Then** the Problems warns that the content annotation may no longer agree, and the Properties offer to drop or keep it.

---

### User Story 6 - A person and the agent work on the same sheet (Priority: P2)

The person asks the agent to "solve 3x - 7 = 11 for x as a derivation next to the given equation, and label the result". The agent reads the sheet, adds a card with the steps and their justifications, and the person sees it appear and can undo it. Later a colleague joins a collaboration and adds a step to one chain while the person edits another card; each sees the other's work.

**Why this priority**: the agent and collaboration are part of every Plicea tool and must stay in step with what the designer can do (tool parity).

**Independent Test**: run every agent function on an example and check the file; edit one sheet in two windows of a collaboration and compare.

**Acceptance Scenarios**:

1. **Given** the agent, **When** it is asked about a sheet, **Then** it can read the cards, chains, steps, labels, frames, folds and links, read a formula as linear text and as MathML, and make every edit the keyboard, the Toolbox and the Properties make, through functions with titles, effects and typed, asserted parameters (FR-047).
2. **Given** two participants, **When** both edit different cards or different steps of one chain, **Then** both edits land and both see both, within the time collaboration gives every tool.

---

### User Story 7 - A person new to Plicea opens a sheet (Priority: P2)

A person opens the online version of Plicea for the first time, opens the Atlas Platform example, finds Science, and opens "Kinematics". The sheet shows without an install, a sign-in or a setting. They click into a formula, type, and see it build up.

**Why this priority**: a tool that needs help to start with fails its first user.

**Independent Test**: a person who has never used Plicea does this without help, and the Problems stays empty.

**Acceptance Scenarios**:

1. **Given** the online version and the program, **When** a person opens any example sheet, **Then** it shows with no install, no setting and no problem in the Problems, and a short hint on an empty canvas says how to start a formula.

### Edge Cases

- A file is not well-formed XML: the Problems lists each error with its line; the designer shows what it could read and editing is refused, with a line that says why, until the text is fixed.
- A file has several `<math>` elements, or a `<math>` that holds HTML or SVG through `semantics`: each formula is a card; foreign content is kept and shown as a marked gap.
- A file uses deprecated MathML (`mfenced`, `mstyle` attributes outside Core, `mathvariant` on non-tokens): it is read and drawn as MathML 4 says, and the Problems gives a hint to modernize, offered as a quick fix.
- The same file is open as text and in the designer: an edit in either shows in the other at once.
- A sheet of hundreds of cards: cards out of view are not laid out until they come into view, and the first view shows within SC-002's time.
- A typed command is unknown (`\foo`): it stays as text in red until completed or removed, and is never written to the file as a command.
- A symbol has no glyph in the font: it is drawn from a fallback font, with a hint in the Problems.
- An edit of the canvas layout (moving a card) by one collaborator while another edits the formula in it: both are kept.

## Requirements *(mandatory)*

### Functional Requirements

**The tool**

- **FR-001**: Plicea **MUST** offer a designer, the MathML Math Notation Designer, of the kind `adp/science-math-mathml`, in the set of ADP's own tools, as the first tool of a new family, Science, with its own icon and icon colour.
- **FR-002**: A document of it **MUST** be kept as one MathML file with the extension `.mml`, and an `.mml` file **MUST** open in it.
- **FR-003**: The file **MUST** stay valid MathML 4 that a MathML reader outside Plicea opens and shows readably; whatever the designer adds for the canvas (positions, chains, frames, folds, labels, links) **MUST** be kept in a form MathML allows and other readers ignore. One file holds one whole sheet, every card of it (Peter, card of 2026-12-19 22:56 UTC, "One file per sheet"): a reader outside Plicea **MUST** show the cards as a readable list of formulas.
- **FR-004**: It **MUST** be offered wherever documents are offered (Toolbox, New menu); `newExampleFile` **MUST** give a short sheet with a labelled formula and a three-step derivation, and `newEmptyFile` an empty sheet.
- **FR-005**: Its file **MUST** be shown as text, in the row of views, beside the designer, with XML's syntax coloured.
- **FR-006**: Reading and writing a file without an edit **MUST** give it back byte for byte; an edit **MUST** change only the text it is about, in the file's own indentation and prefix style.
- **FR-007**: The designer **MUST** read MathML 3 and MathML 4, presentation and content markup and `semantics` with its annotations, and **MUST** write MathML 4 presentation markup, keeping any content markup and annotations it reads.
- **FR-008**: It **MUST** draw at least: tokens (`mi`, `mn`, `mo`, `mtext`, `ms`, `mspace`) with `mathvariant`; rows; fractions (with `linethickness`); square and n-th roots; sub-, super- and sub-superscripts; under-, over- and under-overscripts, accents and limits; prescripts (`mmultiscripts`); stretchy fences and operators; tables with alignment, spanning and lines (`mtable`, `mtr`, `mlabeledtr`, `mtd`); `mpadded`, `mphantom`, `menclose`, `merror`, `mstyle`; and `semantics` by its presentation.
- **FR-009**: Anything outside FR-008 **MUST** be shown in its place as a marked gap, with one warning in the Problems naming it and its line, and **MUST** be kept in the file unchanged.
- **FR-010**: The drawing **MUST** follow the rules of mathematical typesetting MathML Core states (operator spacing and stretching by the operator dictionary, script shifts, fraction and radical rules from the font's math table), so that a formula looks as a browser that renders MathML Core shows it.
- **FR-011**: The drawing **MUST** follow Plicea's light and dark appearance, and an Export **MUST** give a selected card or the sheet as SVG and PNG, and a formula as MathML and as LaTeX text on the clipboard.
- **FR-012**: Paste **MUST** accept MathML, and LaTeX or linear text, as a new card or into the formula being edited.

**Typing: the keyboard recipe** (shared with the OpenMath designer, FR-060)

- **FR-013**: Typing on an empty spot of the canvas **MUST** start a card there; Enter on a selected card **MUST** start editing it at its end; Escape **MUST** leave the formula and keep the card selected.
- **FR-014**: Typing **MUST** build up at once: `/` makes a fraction whose numerator is the operand before the cursor or the selection; `^` and `_` enter a super- or subscript; `(`, `[`, `{`, `|` and their closers make stretchy fences that wait for their partner; the cursor leaves a script after a single digit or symbol where nothing else is likely to follow.
- **FR-015**: `\` **MUST** start a command with completion as it is typed (structures such as `\frac`, `\sqrt`, `\sum`, `\int`, `\lim`, `\matrix`, `\cases`, `\vec`, `\hat`; Greek and other symbols by name), and the common words (`sqrt`, `sum`, `int`, `lim`, `sin`, `cos`, `log`, `pi`, `alpha` …) **MUST** build up without the `\` where that is unambiguous.
- **FR-016**: Inline shortcuts **MUST** turn character pairs into symbols (`<=` ≤, `>=` ≥, `!=` ≠, `->` →, `=>` ⇒, `<=>` ⇔, `+-` ±, `inf` ∞ …), and Tab right after one **MUST** cycle the symbol through its look-alikes.
- **FR-017**: New structures **MUST** show their empty slots as placeholders; Tab and Shift+Tab **MUST** move to the next and previous empty slot, and on from the last to the next card's.
- **FR-018**: Arrows **MUST** move by the layout: Left and Right through a row and into and out of structures, Up and Down between numerator and denominator, base and scripts, and rows of a table; Home and End to the ends of the step.
- **FR-019**: Shift with an arrow **MUST** select by character; Ctrl+Shift+Up **MUST** grow the selection to the enclosing term (operand, operation, side of a relation, step, card) and Ctrl+Shift+Down shrink it back.
- **FR-020**: Structural commands **MUST** act on the selection with a key each and from the context menu: wrap in a fraction, root, power, subscript, brackets; turn into a matrix; swap the sides of a relation; delete the structure but keep its content.
- **FR-021**: Each card **MUST** offer its linear text (a plain-text form of the formula close to LaTeX) one key away, editable, building up again on leaving.
- **FR-022**: Every key of FR-013 to FR-021 **MUST** be listed in Plicea's keyboard shortcuts, through its one keyboard-shortcut mechanism, and **MUST** be the same in the OpenMath designer.
- **FR-023**: A touch or pen user **MUST** be able to do everything with the Toolbox, the Properties and the context menu, without the keyboard recipe.
- **FR-024**: The cursor's enclosing structure **MUST** be shown (a faint frame around the structure the cursor is in), and placeholders and unknown commands **MUST** be visible as such.

**The canvas and its layout**

- **FR-025**: The sheet **MUST** be an infinite canvas with pan, zoom, fit and select, by Plicea's one mouse map for every canvas.
- **FR-026**: A card **MUST** hold one formula or one derivation chain; it **MAY** carry a label (a number such as "(1)" or a name), shown beside it and usable as a link target.
- **FR-027**: A chain's steps **MUST** be drawn one below the other, aligned on their relation sign; a step **MAY** start with its relation sign alone (continuing the previous right-hand side); a step **MAY** carry a justification in text with links (FR-050).
- **FR-028**: A step **MAY** branch: each branch is a chain of its own, drawn to the right of the step it starts from, joined to it by a line; branches **MAY** branch again.
- **FR-029**: Enter at the end of a step **MUST** start the next step, Shift+Enter **MUST** break the step onto a further line, Ctrl+Enter **MUST** start a branch.
- **FR-030**: Alt+arrows **MUST** move the selection to the nearest card in that direction; Ctrl+arrows **MUST** nudge the selected cards; cards **MUST** snap to align with their neighbours.
- **FR-031**: A definition (a step `name = …` or a card marked as one) **MUST** be found for every use of its name on the sheet; selecting a name **MUST** mark its definition and its uses, and lines to them **MUST** be shown on request.
- **FR-032**: A sub-term **MUST** be foldable under a name: the step shows the name, the folded sub-term shows as `name = …` beside it, and unfolding restores the step; folding **MUST** keep the meaning of the file.
- **FR-033**: A card **MUST** be switchable between its notation, its expression tree (operators and functions as nodes, operands as children, editable by dragging subtrees) and its linear text.
- **FR-034**: Cards **MUST** be groupable into titled frames that move together and collapse.

**Toolbox and Properties**

- **FR-035**: The Toolbox **MUST** offer templates (fraction, root, n-th root, scripts, prescripts, under/over, accents, fences, matrix of a chosen size, cases, aligned system, big operators with limits, integral with bounds, limit, derivative, binomial) and symbol palettes by group (relations, operators, arrows, Greek, letter-like, sets and logic, calculus, miscellaneous), searchable by name, and a card, a chain and a frame for the canvas.
- **FR-036**: The Properties **MUST** show for a token its text, `mathvariant` and, for an operator, its form, stretchiness, spacing and whether it is large or moves its limits; for any element its colour, background, size and `displaystyle`, and its `intent`; for a fraction its line thickness; for a table its column and row alignment, spacing and lines; for a card its label and whether it is a definition; for a step its justification.
- **FR-037**: Changing a property **MUST** change the drawing and the file at once, as one step of Undo; a property left at its default **MUST NOT** be written.

**Checks**

- **FR-038**: The program **MUST** check an `.mml` file on the backend whenever it changes, and list every finding in the Problems, with line and column; findings **MUST NOT** be shown any other way.
- **FR-039**: The checks **MUST** report: XML that is not well-formed; elements and attributes MathML 4 does not know; elements with the wrong number of children (`mfrac`, `mroot`, `msub` and the rest); deprecated markup, with a quick fix where one exists; an `intent` that does not parse; presentation that no longer agrees with its content annotation (User Story 5).
- **FR-040**: The checks **MUST** also report, for the canvas: a name used but not defined on the sheet (a hint, since many names need no definition), a name defined twice, a link that leads nowhere, and placeholders left empty.
- **FR-041**: Each check **MUST** be offered to the agent too (FR-047), so the agent sees the findings a person sees.
- **FR-042**: A file with an error **MUST** still open as far as it can be read; editing in the designer **MUST** be refused only while the XML is not well-formed.

**Undo, collaboration, agent and linking**

- **FR-043**: Every edit (a typed key, a structural command, a Toolbox drop, a property, a move, a fold, a branch) **MUST** be one command on Plicea's history and one step of Undo and Redo; typing within one slot **MUST** merge into one step until the cursor leaves the slot or pauses.
- **FR-044**: The sheet **MUST** take part in Collaborate as every Plicea tool does: participants see each other's cursors and selections in formulas and on the canvas, and edits to different cards, steps or slots merge.
- **FR-045**: The tool **MUST** have an agent with functions, each with a title and an effect in its metadata, and typed parameters that are asserted, with no parameter holding JSON as a string and none named `item`.
- **FR-046**: The agent **MUST** be able to: list the cards, chains, steps, frames, folds, labels and links of a sheet; read a formula as linear text, as MathML and as its tree; add a card from linear text or MathML at a place or next to a card; add, replace and remove a step, a branch and a justification; replace a sub-term chosen by its path in the tree; set a property; fold and unfold; label and frame; run the checks.
- **FR-047**: The agent functions, the Collaborate model and the tool **MUST** stay in step: every edit the person can make, the agent can make, and every edit either makes is shared in a collaboration (tool parity).
- **FR-048**: Cards, steps and labelled formulas **MUST** be items that other Plicea documents can link to through Plicea's item links, and the tool **MUST** list them in the items index with their label or linear text.
- **FR-049**: A step's justification and a card **MAY** link to items of other documents (a requirement, a note, a card of another sheet), shown as links that open their target.
- **FR-050**: A link from a justification to a card or step of the same sheet **MUST** follow it when it is moved, relabelled or renumbered.
- **FR-051**: Numbered labels **MUST** renumber in reading order when cards are added or removed, unless the person fixed a label by hand.
- **FR-052**: Collaboration, the agent and linking **MUST** behave the same in the online version and the program.

**Documentation, screenshots and examples**

- **FR-053**: The tool **MUST** have a row in akmeon.net's tool catalogue with a one-line purpose and a screenshot of an example sheet, taken by Plicea's screenshot script.
- **FR-054**: akmeon.net **MUST** document the tool: what it draws and edits of MathML, the keyboard recipe as a table, the canvas, the Toolbox and Properties, and what it keeps but does not draw; the pages **MUST NOT** refer to commits and **MUST NOT** present screenshots as evidence.
- **FR-055**: The Atlas Platform example **MUST** gain an area Science holding at least: "Kinematics" (definitions linked to their uses, a derivation with justifications), "Quadratic formula" (a derivation by completing the square, with a branch for the discriminant's cases), "Linear algebra" (matrices, a system of equations aligned in columns), and a folder "MathML from elsewhere" of MathML files written by other programs, each under a licence that allows it, refusing share-alike.

**Everything a Plicea tool does**

- **FR-056**: The tool's code **MUST** live in its own tool folder, with no tool-specific code outside it; what it shares with the OpenMath designer **MUST** come from a library tool both declare as a dependency (FR-060).
- **FR-057**: Every tab strip of the tool **MUST** be Plicea's shared tab strip; no menu item **MUST** end in an ellipsis; every menu command **MUST** have an icon; every colour and size **MUST** come from Plicea's shared style.
- **FR-058**: A person new to Plicea **MUST** be able to open an example and type a formula with no install, no setting and no help (User Story 7).
- **FR-059**: The tool **MUST** work the same in the online version of Plicea and in the program, with no external program installed.

**Shared with the OpenMath designer** (spec 122)

- **FR-060**: The parts that both designers need **MUST** be one library tool, `library-math`, that both declare as a dependency; neither designer **MUST** copy them.
- **FR-061**: The library **MUST** hold a *meaning tree* (application, symbol, variable, number, string, binder with bound variables, attribution, error) that OpenMath objects and strict content MathML both map to, and a *layout tree* (row, token, fraction, radical, scripts, under/over, fences, table, text, space, padding, enclosure) that MathML presentation markup maps to, with conversions from meaning to layout for the symbols both designers know.
- **FR-062**: The library **MUST** lay out and draw the layout tree (FR-010) and give the geometry the cursor, the selection and the canvas need.
- **FR-063**: The library **MUST** hold the keyboard recipe (FR-013 to FR-024), so the same keys do the same thing in both designers.
- **FR-064**: The library **MUST** hold the canvas of cards, chains with branches, frames, folds, labels, definition and use links and the tree and linear views (FR-025 to FR-034), with their commands for undo, collaboration and the agent, and the MathML and OpenMath designers **MUST** each only add what its format needs.
- **FR-065**: The MathML designer and the OpenMath designer **MUST** each keep its own reading and writing of its format, its own Toolbox and Properties, its own checks and its own agent functions for what only it does; the MathML designer specializes in presentation (look, attributes, `intent`), the OpenMath designer in meaning (content dictionaries and symbols).
- **FR-066a**: The library **MUST** also draw a formula given as LaTeX math text or as MathML on its own, without a canvas, for other tools that show mathematics inside their documents (the Jupyter Notebook tool's Markdown cells).
- **FR-066**: A change to the library **MUST** keep both designers' tests passing; the two specs **MUST** agree on the library, and where they differ this spec's FR-060 to FR-065 decide until both are amended.

### Key Entities

- **Sheet**: one `.mml` document; an infinite canvas of cards and frames.
- **Card**: a placed formula or derivation chain, with an optional label and a definition mark.
- **Chain / Step / Branch**: a sequence of steps aligned on their relation signs; a step is one formula with an optional justification; a branch is a chain starting from a step.
- **Frame**: a titled group of cards.
- **Fold**: a named sub-term shown apart from the step that uses it.
- **Definition / Use**: a name bound by a step or card, and the places that name appears.
- **Formula**: MathML presentation markup, with any content markup and annotations kept.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person who knows the recipe types each of the thirty test formulas (User Story 1) in no more keystrokes than its LaTeX source, and without the mouse.
- **SC-002**: A sheet of 200 cards opens and shows its first view within 2 seconds in the online version on a typical laptop; a typed key shows within 50 ms.
- **SC-003**: Every example of the Atlas area Science and every file of "MathML from elsewhere" opens with no error in the Problems, and reading and writing each without an edit gives it back byte for byte.
- **SC-004**: For every formula of the examples, the drawing differs from a MathML Core browser's rendering of the same formula by no more than a stated tolerance in the position of each glyph.
- **SC-005**: Every agent function, run on an example, makes the same file as the same edit made by hand.
- **SC-006**: Two participants editing different cards of one sheet for five minutes end with the same file, holding both sets of edits.
- **SC-007**: A person new to Plicea opens "Kinematics" and types a formula of their own within two minutes, without help.

## Assumptions

- MathML 4 is still a Working Draft; the designer follows its latest draft and MathML Core, and reads MathML 3, which is a Recommendation.
- Sound, speech output and handwriting recognition are out of scope; `intent` is kept and checked so a screen reader can use it, and pen input can come later on the same trees.
- Computing with the mathematics (simplifying, solving, checking that a step follows from the previous one) is out of scope for this feature; the agent derives steps itself and writes them through the functions of FR-046.
- The OpenMath designer (spec 122) is built in a thread of its own at the same time; the library (FR-060) is built once, by whichever thread reaches it first, and both threads review each other's changes to it.
- Examples taken from elsewhere keep their licence file beside them; share-alike is refused.
