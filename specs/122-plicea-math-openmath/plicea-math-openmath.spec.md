# Feature Specification: The OpenMath Designer, a Designer That Writes the Meaning of Mathematics on an Infinite Canvas

**Feature Branch**: `features/122-plicea-math-openmath` (written on a cloud session's branch, `claude/project-thread-c60ii4`)

**Created**: 2026-12-19

**Status**: Approved by Peter on a card (2026-12-19, 23:20 UTC, "Approve as written"). Built beside spec 121, the MathML designer (`science-math-mathml`), which it shares a core with (see "Shared with the MathML designer").

**Input**: Peter, 2026-12-19: "add a tool that allows math algebra notations to be edited and stored as MathML files (.mml extension if i remember correctly). add another tool that allows math algebra notations to be edited and stored as OpenMath files (find the extension). Do desk research on how the editing and typing can be done best for both. Both need to work on an infinite canvas. Think beyond flat, sequential lines of text in terms of layouting, and find a recipe that works in terms of writing these using the keyboard. Both need tools and editing capabilities that fit with their purpose best. Share what can be reused but specialize according to the purpose of the tools. Both need collaboration, agent, undo/redo and linking. Spec them and then build them in two threads, but keep them aligned." Then: "tool id's should be "science-math-mathml" and "science-math-openmath"", and "also grab screenshots and update the documentation accordingly."

## Context

OpenMath is a standard of the OpenMath Society for writing down what a mathematical expression *means*, not how it looks. Every operator, constant and function in it is a symbol from a **content dictionary** (CD): `arith1.plus`, `transc1.sin`, `calculus1.int`, `relation1.eq`. A content dictionary is itself a published document that names its symbols, says what each one means, and gives examples; the society keeps 39 official ones (arithmetic, relations, logic, sets, lists, linear algebra, calculus, limits, transcendental functions, number sets, intervals, quantifiers, piecewise functions, statistics and more) and many more experimental and contributed ones. Small type system (STS) signatures say how many arguments each symbol takes and of which kind. Because the meaning is written down, an OpenMath object can be sent to a computer algebra system, checked, evaluated or translated, which a picture of a formula cannot.

Where MathML's presentation markup says "a fraction with *a* over *b*", OpenMath says "`arith1.divide` applied to *a* and *b*". Its objects are trees of a few kinds: symbols, variables, integers, floating-point numbers, strings and byte arrays as leaves; **applications** (a symbol applied to arguments); **bindings** (a binder such as `fns1.lambda`, `quant1.forall` or `calculus1.int` that binds variables in a body); **attributions** (key-value annotations on any object, such as a type or a name); errors; foreign objects (another format embedded); and references (`OMR`) to another object by its `id`, so a shared part is written once.

### The file and its extension

The OpenMath Standard 2.0, revision 2 (July 2019), defines three encodings: XML, binary and JSON. It names no file extension and no media type. In practice XML-encoded OpenMath is kept in **`.omt`** files: the OpenMath package of the GAP computer algebra system reads and writes `.omt` for the XML encoding (and `.bin` for the binary one). `.om` is not in documented use, and OMDoc (`.omdoc`) is a different, document-level format. This designer therefore keeps its documents as **XML-encoded OpenMath 2.0 in `.omt` files**, the encoding every OpenMath tool reads.

An OpenMath XML file holds one object (`OMOBJ`). A canvas holds many formulas, so a document is one object that every OpenMath reader accepts as it is: a list of formulas (`list1.list`), each formula carrying its place on the canvas and its connections as attributions under a content dictionary of Plicea's own. The meaning of every formula is unchanged by these attributions, as the Standard allows. Peter chose this form for both math designers on a card (2026-12-19, 22:56 UTC, "One file per sheet"): one file holds a whole sheet with every card, its canvas facts kept where the format tolerates them, and other readers still see a readable list of formulas.

### How formulas are typed: research

Semantic formula editors (the MathDox formula editor, Sentido, WIRIS OM Tools, Gemse, MathEdit) found that people do not want to build trees by clicking palettes, and do not want to type XML; the ones that work let a person type a short linear form and show the structure as they go. The OpenMath Society publishes such a linear form, **Popcorn** (Horn and Roozemond, "OpenMath in SCIEnce: SCSCP and POPCORN", 2009), and every content dictionary page on its site shows each example in Popcorn beside its XML: `arith1.plus($x, 1)` may be written `$x + 1`, `prog1.assign($a, 125)` as `$a := 125`, a binding as `fns1.lambda[$x -> $x ^ 2]`, an attribution as `$x{ sts.type -> setname1.R }`, and a reference as `#id`. Popcorn is precise (every symbol named by its CD), short where it matters (infix operators for the common ones), and readable without Plicea.

The recipe this designer follows (the keyboard engine itself is shared with the MathML designer, its OpenMath meaning is this designer's own):

- **Type the meaning, see the mathematics.** A person types Popcorn, or a lighter form of it, into a formula; the formula is drawn in two dimensions as they type (`/` gives a fraction, `^` a superscript, `sqrt` a radical), because the drawing follows from the meaning.
- **Names find symbols.** A word typed after `\`, or any word not yet known, opens a symbol list drawn from the content dictionaries: `sin` offers `transc1.sin`, `int` offers `calculus1.int` and `calculus1.defint`, `forall` offers `quant1.forall`; each entry shows its CD, its description and its number of arguments, and Tab takes it. A word that is no symbol becomes a variable.
- **Slots, not characters.** A symbol that takes arguments leaves empty places; Tab and Shift+Tab move between them; a binder asks for its variables first.
- **Move by structure.** Because the formula is a tree, selection is a subterm: Ctrl+Shift+Up grows the selection to the enclosing term, Ctrl+Shift+Down shrinks it again, and arrows move through the drawn formula. Typing an operator with a subterm selected wraps it (`x` selected, type `^2`, gives `x^2`). Inline shortcuts (`<=`, `->`, `!=`) become their relation symbols, and Tab right after one cycles its variants.
- **Ambiguity is asked once, then remembered.** Where typed text has two meanings (`e` as a variable or as `nums1.e`, `i` as a variable or `nums1.i`, a juxtaposition as multiplication or application) the designer takes the more common one, marks it, and lets the person switch it from the Properties; the choice is kept per document.

### Beyond lines of text

A sheet of mathematics on paper is rarely one line after another; it is derivations, definitions used further on, and side calculations. On the infinite canvas this designer offers:

- **Formulas as cards** placed anywhere, sized to their content, grouped in frames.
- **Derivation chains**: from a formula a person makes its next step; the steps are joined by arrows that carry the relation between them (`=`, `≤`, `⇒`, `⇔`) and an optional reason ("by parts", "substitute u = x²"), so a derivation reads down or across the canvas and can branch.
- **Definitions used elsewhere**: a subterm can be lifted into a definition card of its own (`f := ...`); where it was, a reference to it remains, drawn as its name with a link line to the definition. These are OpenMath references (`OMR`), so the shared part is one object in the file.
- **The tree beside the formula**: any formula can show its expression tree as a node-link drawing next to it, symbols labelled with their CD, so the structure that OpenMath stores is visible and editable directly.

### Example formulas

The examples are written for this designer (no third-party mathematics is copied into them): the quadratic formula, Euler's identity, the Pythagorean theorem with a derivation from similar triangles, the derivative of a product with each rule step joined, the Gaussian integral, the binomial theorem with the sum binder, the definition of a limit with its quantifiers, a 2 by 2 matrix inverse, and a piecewise function. The official content dictionaries themselves are taken verbatim, as their licence allows ("The copyright holder grants you permission to redistribute this document freely as a verbatim copy"), to give the symbols their names, descriptions and argument counts, and their own example objects serve as the test corpus.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A new tool, id `science-math-openmath`, storing OpenMath files with their extension found | FR-001 to FR-008 |
| C2 | Desk research on editing and typing | Context; FR-009 to FR-018 |
| C3 | An infinite canvas, with layout beyond flat lines | FR-019 to FR-026 |
| C4 | Tools and editing that fit OpenMath's purpose; shared with MathML where it can be | FR-027 to FR-036, "Shared with the MathML designer" |
| C5 | Collaboration, agent, undo/redo and linking | FR-037 to FR-044 |
| C6 | Kept aligned with the MathML designer, built in its own thread | FR-045 to FR-047 |
| C7 | Screenshots and documentation | FR-048 to FR-050 |
| C8 | Everything a tool of Plicea does (Problems, backend checks, dependencies, shared look, onboarding) | FR-051 to FR-060 |

## Shared with the MathML designer

The two designers are one family, Science, and look and type alike. The shared desk research on typing mathematics and laying it out beyond lines is the MathML designer's (spec 121, section "Shared with the OpenMath designer", FR-060 to FR-066a); this specification adds what is OpenMath's own. What both use lives in one library tool that both declare as a dependency, so neither holds a copy:

- the meaning tree (application, symbol, variable, number, string, binding, attribution, error), which is OpenMath and Strict Content MathML alike, and the layout tree the engine draws; this designer turns a meaning tree into a layout tree by a notation per symbol;
- the two-dimensional layout and drawing of formulas (fractions, scripts, radicals, matrices, large operators, brackets that grow);
- the keyboard engine (typing, slots, moving by structure, wrapping a selection) and the symbol list;
- formula cards, derivation arrows and definition links on the canvas.

What each holds of its own: this designer reads and writes OpenMath, knows content dictionaries, draws each symbol by a notation of its own, and checks meaning (arguments, bound variables, references); the MathML designer reads and writes MathML, and its tools are about how a formula looks. Where one needs something of the library, it is added for both, and both specifications say so.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person writes a formula by typing its meaning (Priority: P1)

A person adds an OpenMath document to a project and clicks on the empty canvas. A formula card opens with the cursor in it. They type `\int`, take `calculus1.defint` from the list, type `0`, Tab, `1`, Tab, `x^2`, Tab, `x`. The card shows the definite integral of x² from 0 to 1 with dx, drawn as a textbook would.

**Why this priority**: writing a formula is what the designer is for, and the typing recipe is the heart of Peter's ask.

**Independent Test**: type each formula of the examples from an empty document using the keyboard only, and compare the saved file with the example's.

**Acceptance Scenarios**:

1. **Given** an empty canvas, **When** the person clicks or presses Enter on it, **Then** a formula card opens at that place, ready for typing.
2. **Given** a formula being typed, **When** the person types a word after `\` or a word that is no variable yet, **Then** a list of matching symbols from the content dictionaries opens, each with its CD, description and number of arguments, and Tab or Enter takes the highlighted one.
3. **Given** a symbol taken that has arguments, **When** it is placed, **Then** its empty places show, the cursor is in the first, and Tab and Shift+Tab move between them.
4. **Given** typed Popcorn, such as `arith1.divide($a, $b)` or `$a / $b`, **When** it is typed, **Then** the formula is drawn in two dimensions as it grows.
5. **Given** a subterm selected, **When** the person types an operator, **Then** the subterm becomes that operator's first argument.
6. **Given** text with two meanings (`e`, `i`, two terms side by side), **When** it is typed, **Then** the more common meaning is taken and marked, and the Properties offer the other.

---

### User Story 2 - A person opens an OpenMath file and reads it (Priority: P1)

A person opens an `.omt` file made by another OpenMath tool, a single object with no canvas places. It opens as one formula card at the middle of the canvas, drawn in common notation; hovering a symbol shows its CD, name and description.

**Why this priority**: the files must be OpenMath's, readable and writable by other OpenMath tools, or the designer stores nothing of value.

**Independent Test**: open every example object of the official content dictionaries, saved as a file of its own, and check that each is drawn with no gap and saved back unchanged.

**Acceptance Scenarios**:

1. **Given** an `.omt` file with one object and no Plicea attributions, **When** it opens, **Then** it shows as one formula card, and saving without an edit leaves the file byte for byte as it was.
2. **Given** a symbol of an official CD, **When** it is drawn, **Then** it is drawn by its notation (FR-028); **Given** a symbol of a CD the designer does not know, **Then** it is drawn as `name(arguments)` with its CD in small type, and the Problems has one information entry for that CD.
3. **Given** a foreign object, a byte array or an error object, **When** it is drawn, **Then** it shows as a marked box with its kind, never dropped.
4. **Given** a document saved by the designer, **When** another OpenMath tool reads it, **Then** it reads a valid OpenMath 2.0 object whose formulas mean what they meant in Plicea.

---

### User Story 3 - A person works out a derivation across the canvas (Priority: P1)

A person writes `d/dx (x sin x)`, then from its context menu chooses New Step. A new card opens below, joined by an `=` arrow, holding a copy to rewrite; they rewrite it as `sin x + x cos x` and type "product rule" as the arrow's reason. They branch from the first step to try another way, and lift `x sin x` into a definition `f := x sin x` used in both branches.

**Why this priority**: Peter asked to think beyond flat lines; a derivation that reads across the canvas, with its reasons and shared definitions, is that.

**Independent Test**: build the product-rule example from nothing, reopen it, and check the steps, relations, reasons and definition link survive saving and that the file is still valid OpenMath.

**Acceptance Scenarios**:

1. **Given** a formula, **When** the person chooses New Step, **Then** a copy opens beside it in the chosen direction, joined by an arrow whose relation defaults to `=` and can be changed to any relation symbol of the CDs.
2. **Given** a step arrow, **When** the person types on it, **Then** the text is kept as its reason and drawn on the arrow.
3. **Given** a selected subterm, **When** the person chooses Make Definition, **Then** a definition card opens holding the subterm with a name, and every place it was shows the name joined to it by a link line.
4. **Given** a formula, **When** the person chooses Show Tree, **Then** its expression tree is drawn beside it, and selecting a node in one selects it in the other.

---

### User Story 4 - A person finds the right symbol (Priority: P2)

A person does not know the CD of the binomial coefficient. They open the Toolbox, which lists the content dictionaries by group (arithmetic, calculus, linear algebra, logic, sets, ...), type "binomial" in its filter, and find `combinat1.binomial`. Its description and argument count show; double-clicking it adds it at the cursor, or as a new formula when nothing is selected. A content dictionary file of their own in the project appears in the Toolbox as well.

**Independent Test**: from the Toolbox alone, find and add a symbol of each official CD.

**Acceptance Scenarios**:

1. **Given** the Toolbox, **When** it opens, **Then** it lists the symbols of the official content dictionaries, grouped by their CD groups, with a filter over names and descriptions.
2. **Given** a `.ocd` file in the project, **When** the Toolbox opens, **Then** its symbols are listed under its name and are known to the checks.
3. **Given** a symbol in the Toolbox, **When** the person double-clicks it or drags it onto the canvas, **Then** it is added with empty places at the cursor, or as a new formula.

---

### User Story 5 - A person inspects and changes a term in the Properties (Priority: P2)

A person selects a term. The Properties show what it is: for a symbol its CD, name, role and description, and a picker to change it to another symbol of the same arity; for a variable its name and every place it is bound or used; for a number its value and kind; for a binding its binder and variables; for any term its attributions (type, name), which they can add and remove; and its id, used by links.

**Independent Test**: change a symbol, a variable name, a number and an attribution through the Properties alone, and check the file.

**Acceptance Scenarios**:

1. **Given** a variable bound by a binder, **When** the person renames it in the Properties, **Then** it is renamed in the binder and everywhere it is bound, and nowhere else.
2. **Given** a symbol, **When** the person changes it to another symbol, **Then** its arguments are kept, and a warning appears in the Problems if their number no longer fits the new symbol.

---

### User Story 6 - A person and the agent work on the same sheet, others join (Priority: P2)

A person asks the agent to "add the next step and simplify". The agent reads the sheet, adds a step joined by `=`, and the person undoes it with one Undo. Later a colleague joins through Collaborate and edits another formula while the person edits the first; both edits land, and each sees the other's cursor in the formula they are in.

**Independent Test**: drive the examples through the agent's functions alone; collaborate with two windows on one sheet.

**Acceptance Scenarios**:

1. **Given** the agent, **When** it is asked about the sheet, **Then** it can read every formula as Popcorn and as its terms, with places, steps and definitions, and make every edit a person can.
2. **Given** an edit of the agent, **When** the person presses Undo, **Then** that edit is taken back in one step.
3. **Given** two participants editing different formulas, **When** both edit, **Then** both edits land in the file.

---

### User Story 7 - A person links a formula to other items (Priority: P3)

A person links the formula "the energy balance" to a requirement in the Hierarchical Requirement Designer and to a note in a mind map, through Plicea's Link dialog. Hovering the link shows the formula drawn; following it opens the sheet with that formula selected.

**Acceptance Scenarios**:

1. **Given** a formula or a definition, **When** the person links it, **Then** it can be the source or target of Plicea's item links, by its id, and following a link selects it.

---

### User Story 8 - A person new to Plicea opens the examples (Priority: P2)

A person who never used OpenMath opens the example sheet from the Atlas example, reads the derivations, clicks a symbol to learn what it is, and types a formula of their own with the help of the symbol list, with no setting, install or problem in the way.

### Edge Cases

- A file that is no well-formed XML, or not OpenMath: it opens as text, with the fault in the Problems, never as an empty canvas.
- A file with several `OMOBJ` elements in sequence (a stream, as some systems write): each opens as a formula, and saving writes the canvas form, with an information entry saying so.
- A reference (`OMR`) to an id that does not exist, or a cycle of references: an error in the Problems; the reference is drawn as a marked box.
- A variable bound twice in one binder, or a binder with no variables: a warning.
- A symbol whose number of arguments does not fit its signature: a warning naming the symbol and both counts.
- Floating-point numbers written as hexadecimal IEEE bytes: drawn as their decimal value, written back as they were.
- Very large integers: kept exactly, drawn with digit grouping.
- A formula far wider than the screen: the card wraps at operators by the notation's line-breaking, and can be widened by hand.
- The content dictionaries of an older version, or a symbol marked obsolete: an information entry; still drawn.
- Two participants edit the same formula at once: both edits land when they touch different terms; when they touch the same term, the later wins and the earlier participant sees it change.

## Requirements *(mandatory)*

### Functional Requirements

**The tool and its files**

- **FR-001**: Plicea **MUST** offer a new designer, id `science-math-openmath`, named **OpenMath Designer**, in a family Science shared with the MathML designer.
- **FR-002**: A document **MUST** be kept as an `.omt` file holding XML-encoded OpenMath 2.0 that validates against the Standard's schema.
- **FR-003**: A document of several formulas **MUST** be one OpenMath object, a list of the formulas, each carrying its place, size, frame and connections as attributions by symbols of a content dictionary of Plicea's own; the meaning of every formula **MUST NOT** depend on those attributions.
- **FR-004**: Plicea's content dictionary for these attributions **MUST** be published with the tool as an `.ocd` file of its own, under a name that cannot be mistaken for one of the society's.
- **FR-005**: A file written by another OpenMath tool **MUST** open, whether one object or a sequence of objects, and an unedited file **MUST** be saved byte for byte as it was.
- **FR-006**: An edit **MUST** change only the part of the file it is about; comments, ids, attributions it does not know, foreign objects and the order of the rest **MUST** be kept.
- **FR-007**: The designer **MUST** export a sheet or a formula as OpenMath's JSON encoding, as Content MathML, as LaTeX and as an image (SVG and PNG), and copy a formula as Popcorn.
- **FR-008**: A new document **MUST** offer an example sheet when a person adds it and an empty sheet when the agent adds it, as every tool's starters do.

**Typing**

- **FR-009**: A person **MUST** be able to write every formula of the examples with the keyboard alone.
- **FR-010**: Typing **MUST** accept Popcorn as the OpenMath Society publishes it, read through a grammar on Plicea's Lark packages, together with the shorter forms of FR-011.
- **FR-011**: Common operators and functions **MUST** be typed infix or by their usual name (`+ - * / ^ = < <= and or not`, `sin`, `sqrt`, `int`, `sum`, `lim`) and become their content dictionary symbols; a variable **MUST** be typed without `$`.
- **FR-012**: The symbol list (User Story 1) **MUST** find symbols by name and by words of their description, across every content dictionary the document can use, and show each one's CD, description and arguments.
- **FR-013**: Empty places of a symbol's arguments and of a binder's variables **MUST** be shown, reached by Tab and Shift+Tab, and kept in the file as valid OpenMath when a formula is saved unfinished, with a warning in the Problems for each.
- **FR-014**: Arrow keys **MUST** move the cursor through the drawn formula; Ctrl+Shift+Up and Ctrl+Shift+Down **MUST** grow and shrink the selection by the tree.
- **FR-015**: Typing an operator with a term selected **MUST** wrap the term; Delete on a selected term **MUST** leave an empty place.
- **FR-016**: Where typed text has more than one meaning, the designer **MUST** take the more common, mark it until the person moves on, and offer the other in the Properties; the choice **MUST** be remembered for the document.
- **FR-017**: Brackets **MUST** be drawn where the notation needs them and **MUST NOT** be stored; typed brackets only group.
- **FR-018**: The keyboard engine **MUST** be the one shared with the MathML designer (FR-045), with OpenMath's meaning given by this designer.

**The canvas**

- **FR-019**: Formulas **MUST** sit as cards on an infinite canvas that pans and zooms with Plicea's one mouse map and gesture settings.
- **FR-020**: A card **MUST** size itself to its formula, and a formula wider than a set width **MUST** break at operators as the notation says.
- **FR-021**: A person **MUST** be able to make a next step of a formula (User Story 3), joined by an arrow carrying a relation symbol and an optional reason, and to branch; while editing, Enter **MUST** add the next step aligned on its relation sign and Ctrl+Enter **MUST** start a branch, and outside editing, Alt with the arrow keys **MUST** move to the nearest card, as in the MathML designer.
- **FR-022**: A person **MUST** be able to lift a subterm into a definition card, leaving a reference to it where it was, drawn as its name with a link line, and to put a definition back in place.
- **FR-023**: A person **MUST** be able to show a formula's expression tree beside it; selection **MUST** follow between the two, and the tree **MUST** be editable (change a node, add or remove an argument).
- **FR-024**: Cards **MUST** be groupable in frames with a title.
- **FR-025**: The canvas **MUST** draw a document of 200 formulas without a noticeable delay (SC-003).
- **FR-026**: Steps, definitions and frames **MUST** be stored in the file (FR-003) and survive a round trip through another OpenMath tool that keeps attributions.

**Drawing and the tools of the designer**

- **FR-027**: Formulas **MUST** be drawn in common mathematical notation, in two dimensions, by the layout shared with the MathML designer.
- **FR-028**: Every symbol of the official content dictionaries **MUST** have a notation (infix, prefix, postfix, fraction, script, radical, large operator with limits, bracketed, matrix, piecewise or function application); a symbol without one **MUST** be drawn as function application with its CD in small type.
- **FR-029**: Hovering a symbol **MUST** show its CD, name and description; hovering a variable **MUST** highlight where it is bound and every use.
- **FR-030**: The Toolbox **MUST** list the symbols by content dictionary group with a filter (User Story 4), and offer the binders and the step and definition gestures.
- **FR-031**: The Properties **MUST** show and edit the term selected, as User Story 5 says, and a step arrow's relation and reason.
- **FR-032**: Renaming a bound variable **MUST** rename it where it is bound and nowhere else.
- **FR-033**: Content dictionaries in the project (`.ocd` files) **MUST** add their symbols to the Toolbox, the symbol list and the checks of every OpenMath document of that project.
- **FR-034**: The context menu **MUST** offer New Step, Make Definition, Put Definition Back, Show Tree, Copy as Popcorn, Copy as LaTeX and Export; no item ends in "..." or "…".
- **FR-035**: The official content dictionaries **MUST** be included verbatim, each with its own licence text, and **MUST NOT** be changed.
- **FR-036**: The two themes of Plicea **MUST** both draw the formulas, the cards and the arrows legibly.

**Undo, collaboration, the agent and links**

- **FR-037**: Every edit, by a person or the agent, **MUST** be one step of Plicea's undo and redo, and a typed word **MUST** be one step, not one per letter.
- **FR-038**: In a collaboration the sheet **MUST** be shared, edits of two participants to different formulas or terms **MUST** both land, and each participant **MUST** see where the others are; collaboration **MUST** change with the tool.
- **FR-039**: The agent **MUST** be able to read a sheet's formulas (as Popcorn and as terms), steps, definitions, frames and problems, and to find and describe symbols in the content dictionaries.
- **FR-040**: The agent **MUST** be able to make every edit a person can: add, replace and remove a formula or a term, add a step with its relation and reason, make and put back a definition, rename a variable, set an attribution, move and group cards.
- **FR-041**: Every agent function **MUST** carry a title and an effect, and take typed, checked parameters: a formula by its id, a term by its id or its path, a formula's content as Popcorn text checked by the grammar with any fault told back; never a JSON or XML string, and never a parameter named `item`. The functions **MUST** change with the tool.
- **FR-042**: Every formula, definition and step **MUST** have an id kept in the file, and **MUST** be able to be the source and target of Plicea's item links.
- **FR-043**: Following a link to a formula **MUST** open the sheet with the formula selected and in view; hovering a link **MUST** show the formula drawn.
- **FR-044**: A term inside a formula **MUST** be able to be selected by its id from outside (agent, link), even when it is not a formula of its own.

**Aligned with the MathML designer**

- **FR-045**: What both designers use (the expression tree, the layout and drawing, the keyboard engine, the symbol list, the cards, step arrows and definition links) **MUST** live in one library tool that both declare as a dependency.
- **FR-046**: The two designers **MUST** use the same keys, gestures, Toolbox and Properties layout and canvas behaviour for the same things, and **MUST** convert a formula from one to the other by copy and paste where the meaning allows; a MathML formula with only presentation markup **MUST** paste as its nearest OpenMath meaning, with a warning where that meaning was guessed.
- **FR-047**: A change to the shared library **MUST** be checked against both designers' tests, and against the Jupyter Notebook tool's (spec 123), which draws formulas through it too.

**Screenshots and documentation**

- **FR-048**: The designer **MUST** be listed in the ADP catalogue on akmeon.net with a screenshot, and its page there **MUST** describe how to type a formula, find a symbol, make steps and definitions, and what the files are.
- **FR-049**: Plicea's own documentation of its tools **MUST** list the designer.
- **FR-050**: Screenshots **MUST** be taken by Plicea's screenshot procedure in both themes, illustrate the designer, and never be presented as evidence; documentation **MUST NOT** refer to commits.

**Everything a tool of Plicea does**

- **FR-051**: The file **MUST** be checked on the backend whenever it changes: XML and the OpenMath schema (errors), references and ids (errors), unknown content dictionaries and symbols (information), argument counts against the symbols' signatures and empty places (warnings), and variables bound twice (warnings).
- **FR-052**: Every error and warning of the tool **MUST** go to the Problems panel and nowhere else, never as a notification, each with the formula it is about selectable from it.
- **FR-053**: Tabs, dropdowns and menus **MUST** be Plicea's shared ones.
- **FR-054**: All of the tool's code **MUST** be in its tool folder; no code of it elsewhere under the tools and no generated gatherer.
- **FR-055**: What it uses of shared or external libraries (the shared math library, the Lark packages, an XML reader) **MUST** come from tools it declares as dependencies, each packaged as a Plicea tool, under licences compatible with Apache-2.0.
- **FR-056**: A person new to Plicea **MUST** be able to open the example sheet and type a formula without help, an install, a setting or a problem (User Story 8).
- **FR-057**: The online version of Plicea **MUST** offer the tool and its examples in full.
- **FR-058**: Example data **MUST** be data: no formula of an example in the tool's code.
- **FR-059**: The Atlas example **MUST** gain a Science area holding the OpenMath example sheet beside the MathML designer's examples.
- **FR-060**: The designer **MUST** work in the online version and the desktop program alike, with no install and no network access for its content dictionaries.

### Key Entities

- **Sheet**: one `.omt` document; a list of formulas with their places, steps, definitions and frames.
- **Formula**: one OpenMath object on the canvas, with an id, a place and a size.
- **Term**: a part of a formula: symbol, variable, number, string, bytes, application, binding, attribution, error, foreign object or reference.
- **Content dictionary**: a published set of symbols with descriptions, examples and signatures; official ones included, the project's own added.
- **Symbol**: a CD name and a symbol name, with a role, a description, a notation and a number of arguments.
- **Step**: an arrow from one formula to another, with a relation symbol and an optional reason.
- **Definition**: a formula with a name, referred to from the places a subterm was lifted from.
- **Frame**: a titled group of formulas.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All 348 example objects of the 39 official content dictionaries open with no gap and, unedited, save byte for byte as they were; edited and saved, each still validates against the OpenMath 2.0 schema.
- **SC-002**: Every formula of the example sheet can be typed from an empty sheet with the keyboard alone, and the result equals the example's formula.
- **SC-003**: A sheet of 200 formulas opens and pans without a frame taking longer than 50 ms; a keystroke in a formula is drawn within 50 ms.
- **SC-004**: Every symbol of the official content dictionaries is drawn by a notation of its own, not by the fallback.
- **SC-005**: A person new to Plicea types the definite integral of User Story 1 within two minutes, without help (Peter's own trial).
- **SC-006**: Driven by the agent's functions alone, the example sheet can be rebuilt from an empty one.
- **SC-007**: Two participants editing different formulas of one sheet for five minutes lose no edit.
- **SC-008**: A sheet saved by the designer is read by GAP's OpenMath package with every formula equal to what Plicea shows.

## Assumptions

- The extension is `.omt`, as GAP's OpenMath package uses for the XML encoding; the Standard names none. The binary encoding is not read or written; the JSON encoding is only exported (FR-007).
- "Math algebra notations" covers the official content dictionaries (arithmetic, algebra, relations, logic, sets, calculus, linear algebra, functions and the rest); symbols outside them come from content dictionaries a person adds to the project.
- Evaluating, simplifying or solving formulas is not asked; the agent may do it, and a later feature may connect a computer algebra system.
- Editing content dictionaries themselves is out of scope; `.ocd` files in the project are read, not edited by this designer.
- The derivation steps and definitions are Plicea's layout: OpenMath carries them as attributions, and a tool that drops attributions keeps the formulas but loses the layout.
- The shared library is specified with the MathML designer (spec 121) and built once; whichever thread builds it first builds it for both.
