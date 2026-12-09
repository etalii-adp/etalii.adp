# Data Model: Tools That Are Added and Removed by Their Folder Alone in Plicea

The entities of the spec, with the fields this plan gives them in etalii.adp.ide.plicea. Types are TypeScript; nothing here changes the form of a project on disk except where said.

## ToolKind (extended), `src/tools/kind.ts`

What a tool says of its kind in `disk/tools-kind.ts`. New or changed fields:

| Field | Type | Meaning | Spec |
| --- | --- | --- | --- |
| `system` | `true?` | The tool is part of the system: it cannot be taken away, and shared code may name it through `src/tools/system.ts` | FR-001 to FR-003 |
| `takes` | `readonly KindName[]?` (exists) | What a new item of the kind accepts: the container's defaults | FR-013 |
| `holdsFiles` | `true?` | Files can be placed in an item of the kind (given to the 17 kinds the file tool names as parents today) | FR-019 |
| `holdsGroups` | `true?` | Groups and links can be placed in an item of the kind | FR-019 |
| `readsAsText` | `true?` | The kind's document is its file's text (replaces the `'code'` special case) | FR-007 |
| `startsEmpty` | `true?` | A new item of the kind starts with an empty file | FR-007 |
| `lookup` | `'model'?` | Items of the kind are what another tool looks up by name (the ontology model) | FR-008 |

Validation: `tools.mjs` refuses a `takes` entry that names a system tool with rules of its own, a `system: true` tool outside `SYSTEM`, and a `SYSTEM` name without a folder.

## System tools, `src/tools/system.ts`

`SYSTEM = ['solution', 'area', 'group', 'file', 'link']` and their types; the admin set's `admin-portal`. The placement rules of research R7 live here as one function, `systemPlacement(parentKind, childKind): boolean | undefined` (undefined: not a system rule, ask the container's accepts).

## Accepted tools of a container

Exists today as `accepts` in a level's settings (`src/service/disk/settings.ts`) and as `Item.accepts` in `solution.proto`.

- Starts as the kind's `takes` when the item is added (as today).
- Changed only by `SolutionService.SetAccepts` ([contracts/accepts-popup.md](contracts/accepts-popup.md)).
- A kind in it that the catalogue does not have is kept on disk and not shown (spec edge case).
- `placedIn(parent, child)` = `systemPlacement(...) ?? accepts(parent).includes(child)`.

State transitions: *defaults* (added) → *changed* (SetAccepts) → *changed* again or undone (one step each).

## Tool statement, `src/tools/<set>/<tool>/tool.ts`, `client/tool.ts`, `service/tool.ts`

Detailed in [contracts/tool-statement.md](contracts/tool-statement.md).

| Part | Fields |
| --- | --- |
| `ToolShared` (`tool.ts`) | `kind`, `at`, `offered?`, `needs?`, `document?`, `disk?` (form or folder, reader), `starter?`, `wizard?` |
| `ToolClient` (`client/tool.ts`) | `view?`, `shows?`, `thumb?`, `kept?`, `reads?`, `properties?`, `linked?`, `language?` |
| `ToolService` (`service/tool.ts`) | `collaborate?`, `inside?`, `example?` |

## Wizard part, `disk/tools-wizard.ts`

| Field | Type | Meaning |
| --- | --- | --- |
| `areas` | `readonly string[]` | The areas of a new project that take items of the kind (moves from `ToolKind.areas`) |
| `recipes` | `readonly { option: string; elements: RecipeElement[] }[]` | What the tool adds for a technology option of the wizard |
| `language` | `Language?` | For a source tool: how its projects and files are named (the former `LANGUAGE` table) |
| `offer` | `ToolOffer?` | Exists: what the wizard offers among the tools a team thinks with |

## ToolSet, `src/tools/set.ts`

Detailed in [contracts/tool-set.md](contracts/tool-set.md). One per set folder (`adp` with `github`, `admin`, and `test` in tests), each built by `tools.mjs` into the set's gatherers, merged by an entry point into the sets it serves.

## Designer building block, `src/tools/designers/<name>/`

| Designer | Document (moves from `src/storage/documents.ts`) | Configuration a tool gives |
| --- | --- | --- |
| form | `FormDocument` | none |
| flow | `FlowDocument` | `types: StepType[]` |
| check | `CheckDocument` | `column: string` |
| code | text | `language?: Language`, `laid?: boolean` |

## Library of a set, `src/tools/<set>/_lib/<name>/`

Code several tools share; named in the `needs` of the tools that use it; no kind, not gathered. `graph-query` and `geo` to start.

## Neutral test tool, `test/support/tools/test-note/`

Kind `testnote`, type `test/test-note`, a JSON document `{ notes: { id, text }[] }`, an `.adp` form of its own, a folder form, a collaboration form. Gathered only with `PLICEA_TEST_TOOLS=1`.
