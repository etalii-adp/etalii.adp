# Tasks: The Knowledge Designer of the Solution IDE Concept, Kept in Its `.adp` File

**Input**: [hosted-knowledge-designer.spec.md](hosted-knowledge-designer.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/table-file.md](contracts/table-file.md)

**Tests**: written first and seen failing, against the code before the change or against the change taken out. Every path is in etalii.adp; `hosted` is `etalii.adp/hosts/_experiments/hosted`, and `table/` is `hosted/src/tools/adp/knowledge-designer/`. "The definition" is `etalii.adp/definitions/designers/knowledge.md`.

**Format**: `[ID] [P?] [Story] Description [requirements]`. A task is ticked only once the pull request it landed in has merged. `[P]` marks a task that touches no file of the tasks beside it in its phase.

**Amended**: Peter, 2026-12-04, in answer to the card on the other side of a relation: "skip that for now." (the specification's Amendments). No task shows a relation on the other table or asks its name there.

**Delivery**: one phase is one pull request into `develop`. Each leaves every check green and the showcase beside the table as it was, and the next is started only when it has merged. Every gesture a phase adds is built for the showcase and for a real workspace at once, and tried in a browser in both.

## Phase 1: The form of a table's file, in the showcase and on disk (pull request A)

- [x] T001 `hosted/project-format.md`: a document can be a file `<name>.adp`; the entry `{ id, file: <name>.adp }` as a form of `children` (section 4); a section for what a table's file holds, written from [contracts/table-file.md](contracts/table-file.md); `*.adp text eol=lf merge=union` and what a union merge leaves in a table (section 7); the errors (section 9); the table among the examples (section 10) [FR-002, FR-006]
- [x] T002 [P] Test first, then reading in `hosted/src/storage/disk/table.ts` (new), which knows neither Node nor a page: the text of a table's file into the table and what is wrong with it. The contract, sections 2 to 5: the keys `id`, `name`, `kind`, `icon`, `activeView`, `properties`, `views`, `rows` and no other; a property's `type` is one of `text`, `number`, `checkbox`, `date`, `dateTime`, `time`, `selection`, `multipleSelection`, `relation`, `link`; a `width` is "a whole number of pixels, at least 32"; a cell holds its value under the key of its type; `backlinkName` is "kept as written". Section 8: a list twice is one list, an entry under another list is what it is by its keys, the same line twice is one entry. Section 9: a file that is not YAML, is empty, holds an unknown key or an entry of no form, and two different lines with one id, are each an error with its line. `hosted/test/unit/table-file.test.ts` [FR-002, FR-005, FR-010]
- [x] T003 Test first, then writing in `hosted/src/storage/disk/table.ts`: a table as text in the one form of the contract. The contract, section 6: a file in that form that is read and written again "**MUST** be the same text, byte for byte"; a changed entry is "its line written anew in its place", an added one "one line added at its place in its list", a deleted one "its line taken out", and a table that was not changed "**MUST NOT** be written at all"; a key is written only when the tables say so, in their order; the lines of comment before the first key are kept; what a merge left is written clean at the next change. `hosted/test/unit/table-file.test.ts` [FR-002, FR-003]
- [x] T004 Test first, then the entry of a document that is an `.adp` in `hosted/src/storage/disk/level.ts`, read and written as `{ id, file }` with the name, kind and icon from the table's own file; a file `<name>.adp` nobody entered that reads as a table of a kind the level takes is an element after the entered ones; an entry whose file is gone and a file whose `id` is not the entry's are the errors spec 096 has for a folder (`hosted/src/storage/disk/errors.ts`). `hosted/test/unit/disk.test.ts`, `hosted/test/unit/levels.test.ts` [FR-001, FR-006]
- [x] T005 [P] Test first, then the pattern `*.adp` in `hosted/src/storage/disk/root-files.ts`: the line a new project gets, and the warning for a project that holds a table's file and whose `.gitattributes` does not give `*.adp` the attributes `text`, `eol=lf` and `merge=union`, naming the line; a project without a table's file is as it was. The test asks git itself (`git check-attr merge`) for `.adp`, `a/.adp` and `a/risks.adp`. The `.gitattributes` of every example gets the line [FR-004]
- [x] T006 `table/tools-document.ts`: the table as the definition has it (research R3, R4): a property with `id`, `name`, `type`, `title`, `options` (each `id`, `name`, `colour`), `target`, `limit`, `parent`; a view with `id`, `name`, `columns`, `sorts`, `filterMatch`, `filter`, `groupBy`, `hideEmptyGroups`, `freeze`, `groupOrder`, `hiddenGroups`, `collapsed`; a row with `id` and `cells`. `table/tools-kind.ts`: `stored: '.adp'`; the storage reads a kind that is kept so through `table.ts` and names no folder of one tool. `table/tools-starter.ts`: the small table the showcase gives a new one, in the new document. `hosted/test/unit/tools.test.ts` names the files of the table's folder [FR-001, FR-005]
- [x] T007 Test first, then a kind kept as an `.adp` in the storage of the page: `hosted/src/storage/stores/content.ts` and the storage in the page (`hosted/src/storage/backends/common/server/`) read such a document through `table.ts`, hand the tool the table without the keys that identify it, and write what the tool hands back under those keys; rename and icon of such an element write its own file. `hosted/test/unit/stores.test.ts`, `hosted/test/unit/write.test.ts` [FR-001, FR-003]
- [x] T008 Test first, then an element that is an `.adp` file in `hosted/workspace/hierarchy.ts` and `hosted/workspace/write.ts`: a new table is one new file with the starter and one new line of its level, and no second file; a rename changes its `name` line, its file's name and its entry's `file`; an icon changes its `icon` line; a move moves its file and its entry; a delete takes both; one Undo takes each back in every file it wrote. `hosted/test/unit/real-hierarchy.test.ts`, `hosted/test/unit/real-table.test.ts` [FR-001, FR-009]
- [x] T009 Test first, then the errors of a table's file in `hosted/workspace/project.ts`, each with the words of the contract's section 9: empty, not YAML, an unknown key, an entry of no form, two different lines with one id, an `id` that is not its entry's, the file gone, and git's conflict markers. For each the table is disabled and nothing writes it, "Open as Text" is on its row, and the error is gone when the file is repaired as text. The warning of T005 shows in a real workspace, and `hosted/workspace/create.ts` writes the line `*.adp` for a new project. `hosted/test/unit/real-table.test.ts` (new) [FR-004, FR-010]
- [x] T010 The showcase's table on the new document, with the functions it has today: `table/tools-view.ts` and `table/tools-view.tsx` read an option by its id, the title property by `title: true`, a view's hidden columns from `columns`, its first sort from `sorts` and its first condition from `filter`; the Toolbox and the Properties add and change a row, a property and a view as before. The showcase's tests of the table in `hosted/test/e2e/run.mjs` pass unchanged or are changed for the table alone [FR-029, FR-031]
- [x] T011 The four example tables converted (research R4, R5): `hosted/examples/smart-charging-strategy/knowledge/{technologies,stakeholders,milestones,risks}.adp` with the rows, properties and views they have today, their entries in `knowledge/.adp` as `{ id, file }`, the four `*.knowledge.yaml` gone, and the showcase's example data generated anew (`npm run generate`). A unit test reads each and writes it again and finds the file byte for byte the same, and holds each to the contract; `hosted/test/unit/examples-files.test.ts` names the files [FR-005, FR-006, SC-001]
- [x] T012 `hosted/test/merge/two-clones.mjs`: two clones that each add a row and a property to one table merge with git itself without a conflict and the table holds both, ten times; two clones that each change the same row give the error that names the row and its two lines [FR-004, SC-003]
- [x] T013 [P] `hosted/test/e2e/table-look.mjs` (new) and its record `hosted/test/golden/table-look.json`: the computed fonts, colours, spacing and radii of the table's parts (the tabs, a header, a cell of every type, a tag, a row) on "Risks" in the showcase, in the light and in the dark theme, written down before anything of the look is touched; the test compares with the record [FR-028, SC-005]
- [x] T014 `hosted/README.md` and `hosted/kinds.md`: the kind is kept as `<name>.adp`, and `table.ts` among the modules of the form on disk. Run `npm run check`, the unit tests, `npm run test:merge`, `npm run test:workspace`, the showcase's tests and the comparison with the stable state, whose differences are of the table alone; a knowledge table of a clone still opens as text, from its `.adp` file, and is added, renamed, moved and deleted as before; every other kind is as it was. Open pull request A [FR-031, FR-032]

## Phase 2: The table tool on real files (pull request B)

- [x] T015 [US1] Test first, then `files: true` in `table/tools-kind.ts`. `hosted/test/unit/real-files.test.ts` names the kinds that read real files; `hosted/test/unit/real-table.test.ts` opens each of the four tables of a clone of `examples/smart-charging-strategy` and finds the properties, rows and views of its file; a table whose file is an error of T009 draws no table from a part of it and its tool's write is refused with nothing written; a file `<name>.knowledge.yaml` put beside them opens as text [FR-007, FR-010, FR-032, SC-001]
- [x] T016 [US1] Test first, then a table's write in `hosted/workspace/stores/content.ts`: what the tool writes is the file in the form of the contract, which differs from the file before in the lines that changed, as one command; a write of a table that did not change writes nothing; what was written is what is held; the file holds the change within a second, and a program started again reads it. `hosted/test/unit/real-table.test.ts` [FR-003, FR-008, SC-002]
- [x] T017 [US1] Test first in `hosted/test/unit/real-table.test.ts`, then what it brings out: a write on a version of the file that changed meanwhile is refused with the reason and the table is read again; a change made as a terminal makes it shows in the open table; two windows on one table each see the other's change; a table under a link and a table whose file is read-only on disk are read, and their tool's write is refused with the reason [FR-009, FR-030]
- [x] T018 [US1] `hosted/test/e2e/tables.mjs` (new, in `npm run test:workspace`), in a browser on a clone. "opens": each of the four tables opens with the table tool and shows what the showcase shows. "one line": a row added, a cell changed, a property renamed and a view added are each in the file within a second, `git status` names the table's file alone and `git diff` one line; the program stopped and started again shows them; Undo takes each back and the clone is as it was. "cannot be read": a table left empty, cut short, with an unknown key, with two lines for one row and with the markers of a conflict is each a row in the Problems within two seconds, draws no table, and is repaired as text. "from outside": a line added in a terminal shows in the open table within two seconds. A new table added to a level makes one file [FR-007, FR-008, FR-009, FR-010, SC-001, SC-002]
- [x] T019 `hosted/README.md`: the row "Opens a knowledge table in its tool" of what a real workspace does, the errors of a table's file, and the new test files. Run the checks, the unit tests, `npm run test:workspace`, the showcase's tests and the comparison with the stable state; open pull request B [FR-031]

## Phase 3: The views (pull request C)

- [x] T020 [US2] Test first, then the operations of a view in `table/tools-operations.ts` (new), plain functions on a table, one per gesture of the definition's "Gestures and operations": `addView`, `renameView`, `duplicateView`, `deleteView` (refused on the only view), `moveView`, `switchView`; `addSort`, `setSortDirection`, `moveSort`, `removeSort`; `addCondition`, `setCondition`, `removeCondition`, `addFilterGroup` (refused deeper than three levels, counting the view's own list), `setMatch`; `groupBy`, `ungroup`, `hideEmptyGroups`, `setGroup`, `unsetGroup`, `moveGroup`, where grouping by another property or ungrouping removes the group settings; `setColumn` for a column shown or hidden, refused for the title property. An operation that is refused changes nothing and says why. `hosted/test/unit/table-operations.test.ts` (new) [FR-012, FR-015, FR-016, FR-030]
- [x] T021 [P] [US2] Test first, then what a view shows in `table/tools-query.ts` (new): the search ("only the rows with a value containing the typed text"); the filter, with the comparisons the definition's "Values" gives each type, `is-empty` and `is-not-empty` for every type, and groups that match all or any; the sorts, "the first sorts first", each type in the definition's order and "empty values sort last in both directions"; the groups, whose key is "the option's id, the related row's id, `true` or `false`, or `none` for rows without a value", a row with several values under each, `groupOrder`, `hiddenGroups`, `collapsed` and `hideEmptyGroups`; a sort, a condition, a grouping or a column that names a property that is gone is left out and not removed. `hosted/test/unit/table-query.test.ts` (new) [FR-013, FR-015, FR-016, FR-024]
- [x] T022 [US2] The view tabs in `table/tools-view.ts` and its template: the tabs end in a `+` that adds a view; pressing the tab of the view that shows opens its menu with Rename, Duplicate and Delete, and Delete is not offered on the only view; pressing another tab shows that view; a name is edited in its tab; a tab is moved by dragging, and by "Move left" and "Move right" of its menu [FR-012, FR-026]
- [x] T023 [US2] The bar: a search behind a magnifier that stays on a table that is read-only, is cleared by Escape, is gone when the table is left and is written nowhere; one settings control that lists Property visibility, Filter, Sort and Group, each opening its editor under the bar, one at a time; each sort and each filter of the view as an item in words with an × that removes it, and pressing an item opens its editor [FR-011, FR-013, FR-014]
- [x] T024 [US2] The four editors under the bar: the visible properties, each with a tick, the title property's tick staying set; the filter, with conditions and groups of conditions that match all or any, each condition with its property, its comparison and its value; the sorts in their order, each with its direction, reordered by dragging and by a menu, with a way to add one; the grouping, with the property to group by, hiding empty groups, the order of the groups, showing and hiding each group, and showing every hidden group again [FR-015, FR-016, FR-026]
- [x] T025 [US2] A group's heading: a fold, its label, as a tag where the group is an option, its count, and controls that move it up, move it down and hide it; what is folded and hidden is kept with the view [FR-024]
- [x] T026 [US2] The look of what phase 3 adds, in `table/tools-view.css`: the menu of a tab is the IDE's menu, an editor under the bar a panel of the table's sheet, an item of the bar and a tag the concept's chip. A unit test (`hosted/test/unit/tools.test.ts`) reads the styles of the table and refuses a colour value and a font name; `table-look.mjs` finds the parts it recorded unchanged. The Toolbox still adds a view and the Properties change the one that shows [FR-028, FR-029]
- [x] T027 [US2] `hosted/test/e2e/tables.mjs`, "views", on a clone, and the same gestures in the showcase in `hosted/test/e2e/run.mjs`: every acceptance scenario of user story 2, each compared with what the definition says the gesture leaves; a table that is read-only has the search and none of the controls that change it; each gesture is one step of Undo [FR-012, FR-013, FR-014, FR-015, FR-016, FR-024, FR-030, SC-004]
- [x] T028 `hosted/README.md`; the comparison with the stable state, whose differences are lines of `hosted/test/golden/allowed.json` for the table alone. Run the checks and the tests; open pull request C [FR-031]

## Phase 4: Columns and properties (pull request D)

- [ ] T029 [US3] Test first, then the operations of a property in `table/tools-operations.ts`: `addProperty` (after the column to its left), `renameProperty` (refused for a name another property has, ignoring case), `duplicateProperty`, `deleteProperty` (which takes its cells, columns, sorts, conditions, grouping and freeze with it, and is refused for the title property), `moveProperty`; `setColumn` for a width ("at least 32") and for wrapping, `moveColumn`, `resetColumn`; `freeze`, `unfreeze`. `hosted/test/unit/table-operations.test.ts` [FR-017, FR-018, FR-019, FR-030]
- [ ] T030 [US3] Test first, then `changePropertyType` in `table/tools-operations.ts`, by the definition's table "Changing a property's type", cell for cell: a text to a number "parsed", to a selection "the option of that name, ignoring case, created when there is none", a multiple selection to a text "the names, joined by `, `", and so on; "a value that has none keeps its old key"; options a conversion makes are made in the same step; the title property's type does not change. One test a pair of types [FR-020]
- [ ] T031 [US3] Test first, then the operations of an option in `table/tools-operations.ts`: `addOption`, `renameOption`, `recolourOption`, `moveOption`, `deleteOption`, which takes the values and the group settings that name it in the same step [FR-021]
- [ ] T032 [US3] A column's menu on pressing its header, in `table/tools-view.ts` and its template: Rename, Change type, Edit options where the type has them; Filter, Sort ascending, Sort descending, Group; Hide in view, Wrap text, Freeze up to column; Insert left, Insert right, Duplicate, Delete. An entry that does not apply is not offered: the title property has no Delete, Hide in view or Change type [FR-017]
- [ ] T033 [US3] A column moved by dragging its header, and by "Move left" and "Move right" of its menu; resized by dragging its header's right border, which follows the pointer and writes one width when it is let go, never below 32; the columns up to a frozen one stay in sight when the table scrolls sideways [FR-018, FR-026]
- [ ] T034 [US3] A `+` after the last header, and Insert left and Insert right, ask a new property's name and then its type, and add it there. The types are the nine of the definition and the concept's link to an item [FR-019]
- [ ] T035 [US3] The options panel of Edit options: each option renamed in place, given another colour of the concept's eight, reordered by dragging and by a menu, and deleted, with a question first where rows use it. An option's value is a rounded tag in its option's colour, in the light and in the dark theme, made of the concept's chip; `gray`, `brown` and `pink` of a file are drawn as `default` and kept as written [FR-021, FR-026, FR-028]
- [ ] T036 [US3] `hosted/test/e2e/tables.mjs`, "columns", on a clone, and the same in the showcase in `hosted/test/e2e/run.mjs`: every acceptance scenario of user story 3, each compared with what the definition says; each gesture is one line of the file where it changes one thing, and one step of Undo [FR-017, FR-018, FR-019, FR-020, FR-021, FR-030, SC-004]
- [ ] T037 `hosted/README.md`; the lines of `hosted/test/golden/allowed.json` for the table alone; `table-look.mjs` unchanged. Run the checks and the tests; open pull request D [FR-031]

## Phase 5: Rows and cells (pull request E)

- [ ] T038 [US4] Test first, then the operations of a row and a cell in `table/tools-operations.ts`: `addRow` (with the value that puts it in a group, and under a given row), `deleteRows`, `moveRow` (refused in a view with a sort); `setText`, `setNumber`, `setChecked`, `setDate`, `setDateTime`, `setTime`, `setOption`, `setNewOption` (the option made and chosen in one step), `addItem`, `removeItem`, `clearCell`; one property set for several rows, and several rows deleted, as one step. `hosted/test/unit/table-operations.test.ts` [FR-022, FR-023, FR-030]
- [ ] T039 [P] [US4] Test first, then the calculations in `table/tools-query.ts`, by the definition's "Views": `count-all`, `count-values`, `count-unique`, `count-empty`, `count-not-empty`, `percent-empty` and `percent-not-empty` "for every type"; `earliest`, `latest` and `date-range` "for dates and dates and times"; `sum`, `average`, `median`, `min`, `max` and `range` "for numbers"; of the rows in sight, and of each group; "a calculation that does not suit its property's type … shows nothing and is kept as written". `hosted/test/unit/table-query.test.ts`. The operations `calculate` and `removeCalculation` [FR-025]
- [ ] T040 [US4] A cell edited in place, over the cell, by the editor of its type, in `table/tools-view.ts` and its templates: a text, a number, a date, a date and a time, a time, a checkbox ticked in place, a link to an item; a selection and a multiple selection open a list of the options with a search that has the focus, and typing a name that is no option and confirming makes that option and chooses it. Enter keeps the value and Escape leaves it as it was; a cell that is being edited is written nowhere [FR-011, FR-022]
- [ ] T041 [US4] The keyboard: the arrow keys move between cells, Enter starts and keeps an edit, Escape leaves it, Tab moves to the next cell, Shift+Enter adds a row under the cell's row, and Delete deletes the selected rows; the table has the roles of a grid [FR-026]
- [ ] T042 [US4] The rows: a `+ New` line ends the table and every group, and a row added from a group's line gets the value that puts it there; no column of row numbers, the first column carries each row's handle and checkbox and its header a checkbox that selects every row; while rows are selected a bar says how many and offers to set one property for all of them, to delete them and to clear the selection; a row is moved by dragging its handle, and by "Move up" and "Move down" of its menu, except in a view with a sort [FR-023, FR-026]
- [ ] T043 [US4] The line of calculations under the rows and under every group: for each column its calculation and value, or a menu to choose one from the calculations of its type [FR-025]
- [ ] T044 [US4] Two thousand rows: the table draws the rows in sight and a margin. `hosted/test/unit/real-table.test.ts` reads, changes and writes a table of two thousand rows and finds one line differ; `hosted/test/e2e/tables.mjs`, "two thousand", opens it on a clone, scrolls to its end and changes a cell while a call that reads the hierarchy is answered; the times are written into the record [SC-006]
- [ ] T045 [US4] `hosted/test/e2e/tables.mjs`, "rows and cells", on a clone, and the same in the showcase in `hosted/test/e2e/run.mjs`: every acceptance scenario of user story 4, a cell of every type, each compared with what the definition says; each gesture is one step of Undo [FR-022, FR-023, FR-025, FR-026, FR-030, SC-004]
- [ ] T046 `hosted/README.md`; the lines of `hosted/test/golden/allowed.json` for the table alone; `table-look.mjs` unchanged. Run the checks and the tests; open pull request E [FR-031]

## Phase 6: Relations (pull request F)

- [ ] T047 [US5] Test first, then `Content.WriteSeveral` in the contract of the storage (`hosted/src/storage/contract/`, research R9): several documents, each with the version it was read as, written as one command or not at all, refused whole where one of them is refused, and taken back by one Undo. Both backends answer it: `hosted/src/storage/local.ts` and `hosted/workspace/stores/content.ts` with `hosted/workspace/write.ts`. `hosted/test/unit/contract.test.ts`, `hosted/test/unit/real-table.test.ts` [FR-027, FR-030]
- [ ] T048 [US5] Test first, then the operations of a relation in `table/tools-operations.ts`: `createRelation` with its table and its limit, `setParentRelation` (a relation to the table itself with the limit one), a row added to and taken from a relation cell, where picking a row in a relation limited to one replaces the one it holds, and a change that would make a row its own ancestor refused. A relation's `backlinkName` in a file is kept as written through every operation [FR-005, FR-027]
- [ ] T049 [US5] A new relation, from the types of a new property and from Edit relation of its column's menu: the person chooses the knowledge table of the project whose rows it names, this table first, and whether a cell holds one row or any number; nothing is written before it is confirmed, and it asks no name on the other table. The menu's "Nest rows by this" on a relation to the table itself [FR-017, FR-027]
- [ ] T050 [US5] A relation cell: each related row shows by its title, and pressing it opens that row's table with the row selected; it is edited in a list of the other table's rows that is searched by title; typing a title that is no row and confirming makes the row there and relates it here, as one `WriteSeveral` that one Undo takes back in both files; a related row that is gone shows what the cell names with a mark that it is not found, and the value is not removed [FR-027]
- [ ] T051 [US5] Deleting rows that rows of other tables of the project relate to first says how many do; their cells then show the mark of T050 and are not changed [FR-027]
- [ ] T052 [US5] A view grouped by the parent relation nests the rows under their parents to any depth, each parent with a fold in its title cell; what is folded is kept with the view (`collapsed`) [FR-024]
- [ ] T053 [US5] `hosted/test/e2e/tables.mjs`, "relations", on a clone, and the same in the showcase in `hosted/test/e2e/run.mjs`: every acceptance scenario of user story 5 that the amendment leaves, on "Risks" and "Milestones"; `git status` after a row made from a cell names the two tables' files, each with one line, and one Undo leaves the clone as it was [FR-027, FR-030, SC-004]
- [ ] T054 `hosted/README.md`; the lines of `hosted/test/golden/allowed.json` for the table alone; `table-look.mjs` unchanged. Run the checks and the tests; open pull request F [FR-031]

## Phase 7: The record (pull request G)

- [ ] T055 `hosted/test/e2e/table-look.mjs` on the finished table, on the same data and view as its record: the fonts, colours, spacing, tags and tabs are unchanged, and the unit test of T026 finds no colour value and no font name in the table's styles [FR-028, SC-005]
- [ ] T056 `specs/098-hosted-knowledge-designer/record.md`: every requirement and success criterion traced to the files and the tests that show it, with two traces read back to their files; the scenarios of [quickstart.md](quickstart.md) run on Linux and once on Windows on Peter's computer, with the results as they were; and how a person who is new starts with a table, from a new table in the Toolbox to its first property, row and view, with every error or hurdle met written down and none left [SC-004, SC-007]
- [ ] T057 `hosted/README.md` and `hosted/kinds.md`: the table's functions and the tests; the status of the specification; `python .github/scripts/thinkrail-specs.py`; run the checks; open pull request G and ask Peter to try the table on his clone [FR-031, SC-007]

## The user stories and their tasks

| Story | Tasks | Shown by |
| --- | --- | --- |
| 1. A knowledge table is one `.adp` file, and what is changed is kept in it (P1) | T001 to T019 | T012, T018 |
| 2. The views of a table work as in the VS Code host (P1) | T020 to T028 | T027 |
| 3. Columns and properties are worked with on the table itself (P1) | T029 to T037 | T036 |
| 4. Rows and cells (P2) | T038 to T046 | T045 |
| 5. Relations between tables (P2) | T047 to T054 | T053 |

The tasks of phase 1 carry no story label: they are the form every story stands on, and user story 1 is shown once phase 2 has merged.

## Requirements and the tasks that claim them

Every requirement and every success criterion of the specification is claimed by at least one task above; the claims are the bracketed references at the end of each task.

| Requirement | Tasks |
| --- | --- |
| FR-001 | T004, T006 to T008 |
| FR-002 | T001 to T003 |
| FR-003 | T003, T007, T016 |
| FR-004 | T005, T009, T012 |
| FR-005 | T002, T006, T011, T048 |
| FR-006 | T001, T004, T011 |
| FR-007 | T015, T018 |
| FR-008 | T016, T018 |
| FR-009 | T008, T017, T018 |
| FR-010 | T002, T009, T015, T018 |
| FR-011 | T023, T040 |
| FR-012 | T020, T022, T027 |
| FR-013 | T021, T023, T027 |
| FR-014 | T023, T027 |
| FR-015 | T020, T021, T024, T027 |
| FR-016 | T020, T021, T024, T027 |
| FR-017 | T029, T032, T036, T049 |
| FR-018 | T029, T033, T036 |
| FR-019 | T029, T034, T036 |
| FR-020 | T030, T036 |
| FR-021 | T031, T035, T036 |
| FR-022 | T038, T040, T045 |
| FR-023 | T038, T042, T045 |
| FR-024 | T021, T025, T027, T052 |
| FR-025 | T039, T043, T045 |
| FR-026 | T022, T024, T033, T035, T041, T042, T045 |
| FR-027 | T047 to T051, T053 |
| FR-028 | T013, T026, T035, T055 |
| FR-029 | T010, T026 |
| FR-030 | T017, T020, T027, T029, T036, T038, T045, T047, T053 |
| FR-031 | T010, T014, T019, T028, T037, T046, T054, T057 |
| FR-032 | T014, T015 |
| SC-001 | T011, T015, T018 |
| SC-002 | T016, T018 |
| SC-003 | T012 |
| SC-004 | T027, T036, T045, T053, T056 |
| SC-005 | T013, T055 |
| SC-006 | T044 |
| SC-007 | T056, T057 |

None is met by the shape of a document alone, so none is left without a task.

## How it is built

- **The form first.** Phase 1 changes how a table is kept and nothing of what it does: the showcase shows the four tables from their `.adp` files with the functions it has today, and the look is written down before it can change (T013).
- **Then a real workspace.** Phase 2 switches the table on for real files only after its file can be read, written a line at a time and an error when it cannot be read (T002, T003, T009).
- **Then one story a phase.** Each phase writes its operations and what a view shows as plain functions first, tested in Node against the definition (T020, T021, T029 to T031, T038, T039, T048), then the controls, then every gesture in a browser in the showcase and on a clone.
- **What can be written side by side.** `tools-operations.ts` and `tools-view.ts` are one file each, so their tasks are written in their order; `tools-query.ts`, `table.ts`, `root-files.ts` and `table-look.mjs` touch no file of the tasks beside them.
- **Where the runs go**: the checks and the tests run in the Build workflow's `hosted-experiment` job. The run on Windows (T056) is on Peter's computer.
