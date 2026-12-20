# Research: OpenMath Designer

## R1 The file and its extension

- **Decision**: XML-encoded OpenMath 2.0 in `.omt` files.
- **Rationale**: the OpenMath Standard 2.0 revision 2 (July 2019) defines XML, binary and JSON encodings and names no file extension or media type; GAP's OpenMath package, the most used reader and writer, keeps the XML encoding in `.omt` (and the binary one in `.bin`). XML is the encoding every OpenMath tool reads.
- **Alternatives**: `.om` (no documented use); the JSON encoding (a newer part of the Standard, little used, offered as an export); the binary encoding (not readable as text, no merge in git).

## R2 One file per sheet

- **Decision**: the file holds one `OMOBJ` whose object is `list1.list` applied to the cards; each card is an `OMATTR` whose attributions by `plicea_sheet1` symbols give its id (the `id` attribute), place, label, numbering, definition flag, frame and branch, and whose object is `list1.list` of its steps; each step is an `OMATTR` with its id, its relation to the previous step (`plicea_sheet1.relation` → a relation symbol) and its reason (`plicea_sheet1.why` → `OMSTR`), around the formula. Frames are attributions of the outer list (`plicea_sheet1.frames`). A file of one object, or a stream of objects, opens as one card per object.
- **Rationale**: Peter's card (2026-12-19, "One file per sheet"); every OpenMath reader accepts it as it is and reads a list of formulas; attributions by an unknown CD leave the formulas' meaning as it is, as the Standard says of attributions.
- **Alternatives**: a non-OpenMath wrapper element (refused by other tools); one file per formula (refused on the card).

## R3 Notation both ways

- **Decision**: a table per symbol (`cd.name` → form: infix with precedence and associativity, prefix, postfix, function, fraction, power, script, root, big operator with limits, fence, matrix, piecewise, binder, constant), used to turn an object into the library's edit tree and, inverted, to turn an edit tree back. Every token written for a symbol carries `data-cd` and `data-name`, every variable `data-om="v"`, so that a formula read and turned back is the same object. Typed tokens without those attributes are resolved by the table (names and operators) and the CD index (names); what has two readings is marked (FR-016). A symbol without a notation is drawn as function application with its CD.
- **Rationale**: one table cannot drift from itself; the library edits presentation, the file keeps meaning.
- **Alternatives**: editing the meaning tree directly (loses the shared keyboard); keeping MathML presentation as a parallel annotation in the file (two truths to keep in step).

## R4 Writing

- **Decision**: splices of the elements an edit changes, found by the library's XML spans; a new card or step is written in the indentation of its neighbours; the namespace and declaration are kept.
- **Rationale**: FR-005, FR-006 (byte for byte, foreign parts kept), merges in git, Collaborate sends text.

## R5 Content dictionaries

- **Decision**: the 39 official `.ocd` files of github.com/OpenMath/CDs (`cd/Official/`) and their `.sts` signatures, copied verbatim with the commit recorded in a `PROVENANCE.md`; `plicea_sheet1.ocd` of our own. Groups from the repository's `.cdg` files. Their own examples (348 objects) are the test corpus, read from the files.
- **Rationale**: the licence of each CD permits verbatim copies freely and sets conditions only on derived works; nothing is changed, so nothing is derived. The CDs carry their own names, descriptions and examples.
- **Alternatives**: fetching CDs from openmath.org at run time (fails offline, FR-060).

## R6 Popcorn

- **Decision**: a Lark grammar of Popcorn on `@etalii/lark` (LALR), with the infix operators and precedences of the Society's `om2popcorn.xsl`, `$x` variables, `cd.name` symbols, `[...]` binders, `{...}` attributions, `#id` references, `:id` ids; reader to objects, writer from objects.
- **Rationale**: the project's grammar rule (Lark packages), the Society's own linear syntax, shown on every CD page.

## R7 Keys aligned with the MathML designer

- **Decision**: the library's keys as they are (build-up, `\` commands, shortcuts with Tab variants, placeholders, Ctrl+Shift+Up/Down, Enter next step, Ctrl+Enter branch, Alt+arrows between cards); this tool supplies the `\` completion list from the CD index.
