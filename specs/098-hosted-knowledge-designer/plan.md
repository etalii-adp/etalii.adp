# Implementation Plan: The Knowledge Designer of the Solution IDE Concept, Kept in Its `.adp` File

**Branch**: `claude/project-thread-ds7a54` (the cloud session's harness names it; in place of `features/098-hosted-knowledge-designer`) | **Date**: 2026-12-04 | **Spec**: [hosted-knowledge-designer.spec.md](hosted-knowledge-designer.spec.md)

**Input**: the specification, approved by Peter on 2026-12-04 (decision card "Approve spec 098 for the knowledge designer kept in its .adp file?", option "One file <name>.adp per table"), and amended by him the same day in answer to the card on the other side of a relation: "skip that for now." (the specification's Amendments).

## Summary

The concept's knowledge table is a document `<name>.knowledge.yaml` that opens as text in a real workspace, and does a small part of what ADP's Knowledge designer does. This feature does three things with it:

1. **The table is one file, `<name>.adp`**, in YAML with a line for every property, view and row, in the names of the Knowledge designer's definition. The level names it by its id and its file; everything else of it is in its own file. The four tables of the examples are converted.
2. **In a real workspace it opens as the table**, and a change is one line of that file, kept through a restart, taken back by Undo and merged by git without a conflict.
3. **It does what the Knowledge designer of the VS Code host does**: view tabs, a search, editors for the filter, the sorts, the grouping and the visible properties, a menu on every column, options as coloured tags, cells edited in place, rows selected and moved, a line of calculations, and relations between the tables of a project. It keeps the look of the concept.

The functions are built as plain functions on the table, one per gesture of the definition, and the table is drawn with the parts the concept already has. That the other table shows a relation too is put off.

## Technical Context

- **Language**: TypeScript, as the concept. The pages run in a browser and draw through Preact templates; the program runs on Node.js 22 or newer.
- **Dependencies**: none new. A table's file is read with the `yaml` package the concept reads every `.adp` with (`src/storage/disk/settings.ts`), and written a line an entry by the concept's own writer.
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else. The VS Code host is read for what a gesture does (`etalii.adp.ide.vscode/src/core/plugins/knowledge-views/`) and nothing of it is copied: it works on splices of another form and draws with another theme.
- **Storage**: the files of the project. A table is its own file `<name>.adp` ([contracts/table-file.md](contracts/table-file.md)); the `.adp` of its level holds its id and its file's name.
- **What changes in the concept**:
  - `project-format.md`: a document can be a file `<name>.adp`; the third form of an entry of `children`; a section for what a table's file holds; `*.adp` in `.gitattributes`; the rows of the errors.
  - `src/storage/disk/table.ts` (new): reads the text of a table's file into the table and what is wrong with it, and writes a table in the one form of the contract, so that a change differs in the lines of what changed alone. `src/storage/disk/level.ts`, `root-files.ts`, `errors.ts`: the entry `{ id, file }` of a document that is an `.adp`, the pattern `*.adp`, the errors.
  - `src/tools/adp/knowledge-designer/`: `tools-kind.ts` (`stored: '.adp'`, `files: true`), `tools-document.ts` (the table as the definition has it), `tools-starter.ts`, `tools-operations.ts` (new: one function per gesture), `tools-query.ts` (new: what a view shows), `tools-view.ts`, `tools-view.tsx`, `tools-view.css`, and templates for the parts the table gets.
  - `src/storage/contract/`: `Content.WriteSeveral`, several documents written as one command. `src/storage/stores/content.ts`, `src/storage/local.ts`, `src/storage/backends/`: a kind kept as an `.adp` is read and written through `table.ts`; `WriteSeveral` in both backends.
  - `workspace/hierarchy.ts`, `workspace/project.ts`, `workspace/stores/content.ts`, `workspace/write.ts`: an element that is an `.adp` file is added, renamed, given an icon, moved and deleted in its own file and its level's; its errors; a write of several files as one command.
  - `examples/smart-charging-strategy/knowledge/`: the four tables as `<name>.adp`, the level's entries, and `.gitattributes` of every example; the generated example data of the showcase (`npm run generate`).
  - `test/unit/` (`table-file`, `table-operations`, `table-query`, `real-table`), `test/merge/two-clones.mjs`, `test/e2e/tables.mjs` (new, on a clone) and the showcase's tests in `test/e2e/run.mjs`, `test/golden/allowed.json` for the table alone.
  - `README.md`, `kinds.md`: the rows of what a real workspace does, the kind, and the tests.
- **What does not change**: every other kind and its tool; the form of a folder's `.adp` and of every other entry of a level; the look of the table and of every page (FR-028); the Toolbox and the Properties as ways to add and change (FR-029); a file `<name>.knowledge.yaml` of a real project, which is text.
- **Tests**: written first and seen failing, as in spec 096 (its research R20): each line of a change is taken out once and a test is seen to fail. The checks are the concept's own, `npm run check` and `npm test`. Each operation and each rule of a view is tested in Node against the definition's tables; each gesture is made in a browser, in the showcase and on a clone (SC-004).
- **Target platform**: Linux, macOS and Windows, as spec 096. The Build workflow runs Linux; the runs on Windows are on Peter's computer (SC-007).
- **Performance**: a change is in its file within a second (FR-008, SC-002); a change from outside shows within two seconds (FR-009); a table of two thousand rows opens, scrolls and takes a change of a cell while the IDE goes on answering (SC-006): the rows in sight are drawn, and one changed row is one written line.
- **Constraints**: one file a table and no second one (FR-001); a line a thing (FR-002, FR-003); a union merge without a conflict (FR-004); the definition's names (FR-005); no table drawn from a file that could only partly be read (FR-010); no colour, font or icon the concept did not have (FR-028); the showcase beside the table as it was (FR-031).
- **Unknowns**: none left open. What had to be found out is in [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of a project on disk stays `project-format.md`, which gets the table's file as a section; [contracts/table-file.md](contracts/table-file.md) is what that section is written from. What a gesture does is the Knowledge designer's definition, which this feature reads and does not change. No ADP specification is changed. |
| II. Implementable from the document alone | The contract gives the file key by key, how it is written, how it is read after a merge and its errors; the four example tables are its examples, and a unit test holds each to the contract byte for byte. |
| III. Precise normative language | The contract uses the RFC 2119 key words. |
| IV. Versioned specifications | The kind keeps its version in the file (`adp/knowledge-designer@0.0.1`). The form of a project on disk gets a form of entry and a section, and no version of its own, as before. |
| V. Simplicity | One reader and writer for the file, one function a gesture, and the parts the concept already draws with. The tools' one way of reading and writing a document whole is kept; the lines that changed are found where the text is written. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept has no principles file of its own under `.specify/memory/repositories/`. Its own rules, from its readme, are held: what one tool is, is in that tool's folder; a page imports only the storage's modules; a template holds no state; no page says of itself that it is a mockup; the storage names no folder of one tool (the kind names what reads it).

No gate is failed.

## Project Structure

```text
specs/098-hosted-knowledge-designer/
├── hosted-knowledge-designer.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── table-file.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── project-format.md                                   a document that is an .adp, and a table's file
├── src/storage/disk/table.ts                           reads and writes a table's file (new)
├── src/storage/disk/{level,root-files,errors}.ts       the entry { id, file }, *.adp, the errors
├── src/storage/contract/                               Content.WriteSeveral
├── src/storage/stores/content.ts, src/storage/local.ts a kind kept as an .adp; several documents as one command
├── src/tools/adp/knowledge-designer/
│   ├── tools-kind.ts                                   stored: '.adp', files: true
│   ├── tools-document.ts                               the table as the definition has it
│   ├── tools-operations.ts                             one function a gesture (new)
│   ├── tools-query.ts                                  search, filter, sorts, groups, calculations (new)
│   └── tools-view.ts, tools-view.tsx, tools-view.css   the table and its parts
├── workspace/{hierarchy,project,write}.ts              an element that is an .adp file; its errors
├── workspace/stores/content.ts                         a table's write; several files as one command
├── examples/smart-charging-strategy/knowledge/*.adp    the four tables, converted
├── test/unit/{table-file,table-operations,table-query,real-table}.test.ts
├── test/merge/two-clones.mjs                           a table merged ten times
└── test/e2e/tables.mjs                                 every gesture in a browser on a clone (new)
```

**Structure decision**: the concept's own folder, with what is of the table in the table's folder and what is of the form on disk in `src/storage/disk/`.

## How it is delivered

Seven pull requests into `develop`, each leaving every check green and the showcase beside the table as it was. After each of the first two the table does what it does today, on the new file, and the program is never left with an entry it cannot read or change; each later one adds the functions of one user story, in the showcase and in a real workspace at once.

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The form, in the showcase and on disk | `project-format.md`, `table.ts`, the entry `{ id, file }`, `*.adp` in `.gitattributes`, the table's document in the definition's names, the four examples converted, the merge test for a table, the look written down. The showcase shows the tables from the new files, with the functions it has today. The program reads a level that holds such an entry, adds, renames, moves and deletes such an element, and has the errors of its file; a table of a clone still opens as text | 1 | Each example table is one `.adp` file of a line a thing, and the showcase shows it as before |
| 2. The table tool on real files | `files: true`; what the tool writes is the lines that changed, as one command; a table whose file is an error draws nothing; Undo; a second window; a change from outside; a table that is read-only | 1 | A table of a clone opens as the table, and a change is one line of its file |
| 3. The views | View tabs with `+`, menu, rename in the tab and drag; the search; the settings control; the editors of the visible properties, the filter, the sorts and the grouping; the items of the bar; group headings | 2 | Every gesture of the view tabs and the bar leaves what the definition says |
| 4. Columns and properties | The column's menu, moving and resizing a column, freezing, the `+` after the last header, the change of type with its conversions, the options panel, tags in their colour | 3 | Every entry of the column's menu and the options panel works on the table itself |
| 5. Rows and cells | Editors in place for every type, the keyboard, `+ New` under the rows and under a group, selecting rows with the bar that sets and deletes, moving a row, the line of calculations, and two thousand rows | 4 | A cell of every type is edited over the cell, and a large table goes on answering |
| 6. Relations | A new relation with its table and its limit, the picker that searches and makes a row, `Content.WriteSeveral`, opening a related row in its table, the question before deleting related rows, a related row that is gone, the parent relation and its nesting | 5 | Two example tables relate, and a row made from a cell is one Undo over both files |
| 7. The record | The comparison of the look (SC-005), the readme and `kinds.md`, the record of every success criterion, and the runs on Windows | all | SC-001 to SC-007 are each shown by a test or a run that is written down |

## What changes for the showcase

FR-031 lets the table itself change and nothing beside it. Three things a person who knows the showcase will meet, said here so that nobody meets them as a surprise:

- **The table's document is another form.** An option is named by its id, a view has an id, a view's one sort and one filter become the first of its sorts and the first condition of its filter, and `hidden` becomes columns that are not visible. The examples are converted once, in the repository; what the tables show is the same.
- **The walk's record changes for the table.** The pages of the four tables differ once the bar and the tabs are the VS Code host's; the meant differences are lines of `test/golden/allowed.json`, for the table alone.
- **Adding from the Toolbox and changing in the Properties stay** (FR-029), beside the same gestures on the table.

## What the amendment of 2026-12-04 changes

Peter answered the card "Show a relation on the other knowledge table the way the VS Code host does?" with "skip that for now." For this plan:

- **A new relation asks two things**, its table and whether a cell holds one row or any number, and no name on the other side.
- **No table shows a column for a relation of another table.** A file that holds `backlinkName` keeps it as written.
- **`Content.WriteSeveral` stays**, for a row made from a relation cell, which writes two tables as one step (FR-027).
- **Step 6 is smaller by it**, and nothing of the other steps changes. When the other side is asked for, it is the definition's computed column, which writes no second file (research R9).

## Complexity

One thing is added to the contract of the storage, `Content.WriteSeveral`, because a row made from a relation cell must be one step over two files (FR-027) and two calls could leave one of them written. Nothing else is built beside what the specification asks, and no gate is failed.
