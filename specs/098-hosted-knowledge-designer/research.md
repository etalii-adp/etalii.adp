# Research: The Knowledge Designer of the Solution IDE Concept, Kept in Its `.adp` File

What had to be found out before the plan could be written, each with what was decided, why, and what was weighed against it. The paths are in `hosts/_experiments/hosted/` unless they say otherwise.

## R1. How a level names a table that is a file `<name>.adp`

- **Decision**: the level's `.adp` enters a table as `{ id: <id>, file: risks.adp }`: the id and the file's name and nothing else. The table's name, kind and icon are in its own file, whose `id` **MUST** be the one of the entry. This is the form a folder element has (`{ id, folder }`), with `file` in place of `folder`.
- **Why**: FR-001 asks that no second file holds anything of the table, and a level has to hold the order of its elements. A folder element already solves this: the entry carries the id, the folder's own `.adp` the rest. The same two errors apply as for a folder: an entry whose file is gone, and an entry whose id is not the one in the file.
- **Weighed**: the file entry of today, with `name` and `kind` beside `file`. A rename would then change two files, and a merge could leave the two names apart.
- **A file nobody entered**: a file `<name>.adp` beside the elements that is read as a table and whose kind the level takes is an element of the level, as a subfolder with an `.adp` is.

## R2. `.gitattributes`: the pattern `.adp` does not cover `risks.adp`

- **Found**, with git itself: with the line `.adp text eol=lf merge=union`, `git check-attr merge` answers `union` for `.adp` and `a/.adp` and `unspecified` for `a/risks.adp`. With `*.adp text eol=lf merge=union` it answers `union` for all three, and for `.user.adp`, which git ignores anyway.
- **Decision**: the root folder's `.gitattributes` holds the line `*.adp text eol=lf merge=union`. A project that holds the older line alone and has a document that is an `.adp` gets the warning spec 096 gives a root folder that lacks a line, naming the line that is missing; a project without such a document is as it was. A program that makes a project writes the new line. The examples get it.
- **Why**: FR-004. Without the line git merges a table as any text and stops at a conflict where two people added a row at the same place.
- **Weighed**: a second line beside the first. One pattern that covers both is one line fewer to get wrong.

## R3. What the file of a table holds

- **Decision**: one YAML document in the rules of `project-format.md`, section 3: the keys that identify it first (`id`, `name`, `kind`, `icon`), then `activeView`, then `properties`, `views` and `rows`, each a list in block style whose entries are one line each in flow style. The names and their meaning are the definition's (`definitions/designers/knowledge.md`, "The table", "Values", "Views"): a property has `id`, `name`, `type` and, where it has them, `title`, `options` (each `id`, `name`, `colour`), `target`, `limit` and `parent`, and `backlinkName`, which is kept as written and not used (R9); a view has `id`, `name`, `columns`, `sorts`, `filterMatch`, `filter`, `groupBy`, `hideEmptyGroups`, `freeze`, `groupOrder`, `hiddenGroups` and `collapsed`; a row has `id` and `cells`, each cell `property` and its value under the key of its type (`text`, `number`, `checked`, `date`, `dateTime`, `time`, `option`, `options`, `rows`). A key is written only where it differs from its default, as the definition says. [contracts/table-file.md](contracts/table-file.md) has all of it.
- **Why**: FR-002, FR-003 and FR-005. A line a thing is what a union merge keeps readable; the definition's names are what lets a later feature open the same table in another host.
- **Beside the definition**, kept as FR-005 says: a property of type `link`, whose cell holds `item`, the id of an item of the project; and a relation's `target`, which is the id of the item that holds the table, where the definition has a link `$<document-id>@<file name>`. A related row is `row: <row id>`, where the definition has a link to the row. Links are out of scope (spec 089, spec 092).
- **Not there**: DED's envelope (`ded`, `designer`). The file is an `.adp` of the concept, identified by its `kind`. Out of scope, as the specification says.
- **Weighed**: the definition's YAML as it is, with a mapping of several lines for every property and row. It is the form the other hosts read; it is not a line a thing, and a union merge of it leaves mappings that cannot be read.

## R4. Options by id

- **Found**: the concept's table names an option by its name (`severity: "High"`), so renaming an option has to change every row that has it. The definition names it by id.
- **Decision**: an option has an id, and a cell names the option by it. The examples are converted once: an option's id is made from its name (`high`), a property of type `title` becomes `type: text, title: true`, a view gets an id made from its name, `hidden` becomes `columns` with `visible: false`, the one `sort` becomes the first of `sorts`, and the one `filter` the first condition of `filter` with the operator `is`.
- **Why**: FR-005, and FR-021: renaming an option in its panel is then one line.

## R5. Colours

- **Found**: the definition has ten colour names (`default`, `gray`, `brown`, `orange`, `yellow`, `green`, `blue`, `purple`, `pink`, `red`). The concept draws eight (`blue`, `green`, `orange`, `purple`, `teal`, `yellow`, `red`, `muted`).
- **Decision**: the file holds the definition's name where the concept has that colour (`orange`, `yellow`, `green`, `blue`, `purple`, `red`), `default` for the concept's `muted`, and `teal`, which only the concept has. `gray`, `brown` and `pink` are read, kept as written and drawn as `default`; the options panel offers the concept's eight.
- **Why**: FR-028 and SC-005 forbid a colour the concept did not have; FR-005 asks for the definition's names where it has them.

## R6. What a union merge can leave, and how it is read

- **Decision**, as section 7 of `project-format.md` does for a level:

| Found | Read as |
| --- | --- |
| `properties`, `views` or `rows` more than once | One list each, in the order of the file |
| An entry under another list | What it is by its keys: `type` a property, `cells` a row, otherwise a view |
| The same line twice | One entry |
| Two different lines with one id, in one list | An error that names the list and the id, which a person repairs by taking one line out |
| Any other key twice, an entry that is none of the forms, or a document that is not YAML | An error |

- **Why**: FR-004 and the specification's edge cases. `test/merge/two-clones.mjs` is extended to a table: two clones that each add a row and a property, merged ten times (SC-003).
- **What a merge cannot give**: two people who change the same row get the error of two lines for one row, where git by itself would have stopped at a conflict. It is the same trade spec 096 made for an element of a level.

## R7. Where the form is read and written

- **Decision**: `src/storage/disk/table.ts` reads the text of a table's file into what it holds and what is wrong with it, and writes what a table holds in the one form of the contract, as `settings.ts` writes a folder's `.adp`: a file in that form that is read and written again is the same text, so a change differs in the lines of what changed and in no other. It knows neither Node nor a page, as the other modules of that folder, and the storage in the page and the program both use it. The kind says how it is kept (`stored: '.adp'`), and the storage reads every kind that is kept so through `table.ts`, so that it does not name the folder of one tool.
- **The page's content store** (`src/storage/stores/content.ts`) holds a document as what its tool reads, and today that is always JSON. It asks the catalogue whether the kind is kept as an `.adp` and reads and writes such a text with `table.ts`. What the tool is handed is the table without the keys that identify it; what the tool writes back is put under those keys as they are in the file.
- **Why**: the tools are built on one function, `editor<T>()`, that reads a document and writes it whole; keeping that is what keeps the tool small. The lines that changed are found when the text is written, not by the tool.
- **Weighed**: the tool writing lines itself. Every operation would then know the file.

## R8. A table's name, kind and icon are in its own file

- **Found**: the commands of the hierarchy (`workspace/hierarchy.ts`: add, rename, move, delete, icon) write the level's `.adp` for a file element and the folder's own `.adp` for a folder element.
- **Decision**: for an element that is an `.adp` file they write that file, as for a folder: a rename changes its `name` line and the file's name with the entry's `file`, an icon its `icon` line, and a new table is a new file with the starter and one new line in the level. The showcase's storage does the same in `src/storage/backends/common/server/`.
- **Why**: FR-001 and FR-009.

## R9. One step over two tables, and the other side of a relation

- **Found**: the contract of the storage writes one document a call (`Content.Write`), and a command of the program is the steps of one call (`carryOut`). A row made from a relation cell changes two tables, the one that gets the row and the one whose cell relates to it, and must be one step of Undo (FR-027).
- **Decision**: the contract gets one method, `Content.WriteSeveral`: several documents, each with the version it was read as, written as one command or not at all. It is refused whole where one of them is refused, and one Undo takes all of them back. Both backends answer it.
- **Why**: two calls would be two commands, and the second could be refused after the first was written.
- **Put off**, by Peter's amendment of 2026-12-04 ("skip that for now."): that the other table shows a relation too. A new relation asks its table and its limit and no name on the other side, and no table shows a column for a relation of another table. A file that holds `backlinkName` keeps it as written and nothing reads it.
- **For when it is built**: the definition's backlink column is computed from the relations that name a table and stored in neither file, so making or deleting such a relation writes one table. `WriteSeveral` is then still needed for the row made from a cell alone.

## R10. The functions, and where the VS Code host has them

- **Found**: the VS Code host builds the table from the definition's operations (`etalii.adp.ide.vscode/src/core/plugins/knowledge-views/`: `gestures.ts`, `settings.ts`, `relations.ts`) and draws it in a webview. Nothing of its code can be taken as it is: it works on FBL splices of a DED file and draws with the editor's theme.
- **Decision**: the concept builds the same operations as functions on its own document, one per gesture of the definition's table "Gestures and operations", in `tools-operations.ts` of the tool's folder, and what a view shows (the search, the filter, the sorts, the groups and the calculations) in `tools-query.ts`. Both are plain functions without a page, tested in Node against the definition's rules: the comparisons per type, the conversions of a change of type, the keys of a group, the calculations per type. The templates call them.
- **Why**: SC-004 asks that each gesture leaves what the definition says. Functions that can be asked without a browser are what makes that checkable for every type.

## R11. The look

- **Found**: the concept draws menus (`body > .menu`), panels, lists, chips (`.chip`), tabs (`.km-view`) and the table (`.km-sheet`) with classes in `tools-view.css` and the IDE's own styles.
- **Decision**: every new control is made of those: a column's menu is the IDE's menu, the editors under the bar are a panel of the table's own sheet, a tag is the chip in the option's colour class (`c-<colour>`). No new colour and no new font is declared. A unit test reads the feature's styles and refuses a colour value and a font name; the comparison of SC-005 is a test in a browser that reads the computed styles of the table's parts on the same data before and after.
- **Why**: FR-028, SC-005.

## R12. Two thousand rows

- **Decision**: the table draws the rows in sight and a margin, as the Explorer does for a long level, and a change to one row differs in one line of the file whatever its size; the file is written whole, as every `.adp` is. Measured in a test with a table of two thousand rows (SC-006).

## R13. The file `<name>.knowledge.yaml`

- **Decision**: the kind is no longer kept under that ending, so such a file in a real project is a file beside the elements and opens as text (the specification's edge cases). Nothing converts it; the examples are converted in the repository.
