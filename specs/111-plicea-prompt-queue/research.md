# Research: The Prompt Queue

Each decision closes a question the plan's Technical Context would otherwise leave open.

## R1. The kind, its set and its file ending

- **Decision**: a kind of ADP's set in Plicea, `adp/ai-prompt-queue@0.0.1`, folder `src/tools/adp/ai-prompt-queue/`, label "Prompt queue", word Designer, kept as one file ending in `.prompts.md`, `files` and `text` true (its tool reads and writes the file's text as it is), icon `list`, colour `orange` as the Prompt. It is placed in a solution, an area or a group.
- **Rationale**: the AI's kinds are `ai-*`; a queue is a document of prompts. A file that nobody entered goes to the kind with the longest ending that fits (`src/service/disk/level.ts`), so `x.prompts.md` is a queue, `x.prompt.md` a Prompt and `x.md` a Markdown document, with no shared code naming either.
- **Alternatives**: `.queue.md` (says nothing of prompts); a front-matter marker on any `.md` (a file's kind would then depend on its content, which Plicea's levels do not read).

## R2. The Markdown form

- **Decision**: [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md): the DED envelope on line 1, a `#` title, a legend comment, `- Name: value` fields, `## Prompts`, then one task-list item per entry: the box for the state, the type in bold, `(processing)` for that state, the prompt on the lines under it indented by two spaces.
- **Rationale**: GitHub and every common viewer show a task list as boxes, so Prepared and Processed read as unticked and ticked and Processing as its word (FR-008). Putting the prompt under its item, indented, makes every line of a prompt, lists and code blocks included, part of that item in CommonMark (FR-007) and lets an agent read the file with no tool. One entry is a run of whole lines, so a change splices only its lines (FR-009). The envelope is the one every designer document carries (DED section 2), as the post-incident review writes it in Markdown.
- **Alternatives**: a table of three columns (a prompt of several lines or with a code block does not fit a cell); YAML front matter for the header (Peter asked for "a header", which the title and fields are; front matter shows as a block of code in many viewers and is a second syntax); `[~]` or `[-]` for Processing (not a task list box anywhere, so viewers show it as text that reads as nothing).

## R3. Reading the file

- **Decision**: a line reader of its own in the tool's folder (`tools-queue.ts`), about 150 lines of plain functions: lines to header, fields, entries and notes with their line ranges, and an entry or field back to lines.
- **Rationale**: the form is line based and closed; the reader needs each entry's exact lines, which a CommonMark parser gives only through positions of nested nodes; no dependency is needed (principle V). The same functions serve the designer, Copy and the tests.
- **Alternatives**: micromark with mdast, as the Markdown document uses (correct but larger, and it would read a prompt's own list items as nested structure that the designer must flatten back).

## R4. The designer type in etalii.adp

- **Decision**: `definitions/designers/prompt-queue.des` (DESL 0.4), `prompt-queue.fbl` (FBL 0.7, `bullets` family, sections `header` and `prompts`, as `post-incident-review.fbl` binds its file), `prompt-queue.schema.json` (the JSON form, refining `ded.schema.json#/$defs/Definition`), `prompt-queue.md` (the companion: the description of why it is useful first, then the file form, the states, Copy), `examples/next-for-the-agent.md`, the ATD descriptions `prompt-queue.atd` and `prompt-queue.markdown.atd` with `prompt-queue.trace.json`, and `etalii/prompt-queue` added to `DESIGNERS` of `validate-examples.py` with a reader `queues_from_markdown`. Origin `etalii/prompt-queue`, as the designers defined there are named.
- **Rationale**: FR-030, following the post-incident review (spec 086), the last designer defined there in Markdown, so the validation, the ATD checks and the catalogue know it as they know that one.
- **Alternatives**: defining it in Plicea alone (the other hosts would have nothing to take it from, FR-034).

## R5. The Designer view

- **Decision**: a Preact template in the tool's folder: a header block with the title and the three fields, a header row of the columns, and a row per entry (status button, type input, prompt textarea that grows with its text), a line between rows (a border on each row), a note row for a note, an "Add entry" button under the last row, and a one-line hint in an empty queue. A row is a component that draws again only when its lines or its selection change (SC-004). The selection is kept by the template; the context menu is `host.ui.menu` with `MenuEntry` submenus; the count after Copy is `host.ui.toast`. Typing in a field is written when a typing run ends (on leaving the field, or a pause of a second), as one step of Undo, as the rich view of spec 107 writes a block.
- **Rationale**: the knowledge table is the nearest designer of rows, but its sheet, columns and cells serve a table of typed properties; a queue's three fixed columns are a list, and sharing the table's code would tie two tools together. The kit gives what every tool needs (menu, toast, undo, unwritable).
- **Alternatives**: the knowledge table's sheet with fixed columns (its cells are single line, and a cell of several lines is not one of its types).

## R6. The clipboard

- **Decision**: `navigator.clipboard.writeText` from the page, called within the gesture; Copy + Set state writes the states only after the write succeeded (FR-026), and says why when it failed. Ctrl+C, Ctrl+V and Delete act on rows only when no field of the view has the focus.
- **Rationale**: `writeText` is allowed in a user gesture in every browser Plicea runs in, the showcase and the program alike; Plicea's own `HostClipboard` holds objects between tabs of Plicea, not text for other programs.

## R7. Undo, read-only and a file changed elsewhere

- **Decision**: every gesture is one `host.documents.editSeveral(() => [{ item, doc: text, from }], label)`, with labels "Add entry", "Change prompt", "Set state to Processing" and so on; Undo and Redo are `host.documents.undo`. `host.items.unwritable(item)` gives the reason a queue cannot be changed: fields and rows are then read-only, Copy works, and Copy + Set state copies and shows the reason. When the document arrives anew, the rows are read again and the selection keeps the entries whose key (type and prompt) is still there.
- **Rationale**: the same as every text tool of Plicea (spec 107), so the showcase and a real workspace behave alike (principle I).

## R8. Where the tool is listed

- **Decision**: (1) Plicea: its kind in the catalogue (`at` after the Prompt) and a row in `kinds.md`; (2) Notion "Tools": a row named "Prompt queue", Kind Designer, the description of the spec's "Why it is useful", Plicea's column set to its state once the Plicea pull request is merged, every other host column "Not available"; written through the agent's own Notion connection, never a token; (3) Akmeon: the procedure "Refresh the tool catalogue" (`etalii.adp.ide.akmeon/procedures/refresh-catalogue.md`) run after the Notion row exists, which reads Plicea's state from Notion's `Plicea` column; its pull request merges by itself.
- **Rationale**: FR-031 to FR-033 and Akmeon's rule that nothing in `sources/` is written by hand.

## R9. Tests

- **Decision**: unit tests in the tool's folder (`src/tools/adp/ai-prompt-queue/tests/`): reading and writing the contract's every case, every change touching only its lines (SC-003) over a corpus, Copy's text (SC-001), a queue of 1,000 entries read and written within budget; a real-workspace test (`real-queue.test.ts`) as the other tools have; an e2e walk `test/e2e/prompt-queue.mjs` in the showcase (add, type, select, menu, clipboard, states, undo, read-only) with the new-user check of SC-005. Each test is seen failing first. Targeted runs in the cloud session; full runs on the Mac mini or the pull request's checks.
