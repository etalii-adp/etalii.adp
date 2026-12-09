# Research: Tools That Are Added and Removed by Their Folder Alone in Plicea

The code was read at etalii.adp.ide.plicea `develop` `b0b2ef3` (9 December 2026), after spec 109's parts 1 and 2 had merged. Several findings of the analysis of 8 December changed with spec 109, and the decisions below start from what is there now:

- `src/service/backends/_example/` now holds only `agent.yaml`, `status.yaml`, `hosting.yaml`, `workbench.yaml`, `workspace.yaml`, `kept.ts`, `others.ts` and `shape.ts`; the per-kind YAML of forms, checks, flows and code is gone, because the examples are now read as files under `examples/`.
- `test/unit/tools.test.ts` already holds a test, "what is shared by the tools names no kind", which refuses kind names in quotes outside the tools, with two blanket exemptions: a list of kind names that are also ordinary words, and the wizard, the wizard's plan, the example and the empty project as content.
- `src/tools/relations.ts` (`placedIn`) is asked before an element is added or moved, from `tools-relations.ts` that `tools.mjs` writes from each `disk/tools-relations.yml`.
- A kind already has `takes` (what a new item of it takes) and `everywhere` (taken by a level that says nothing), and a level's `accepts` falls back to `catalogue.defaultAccepts`.

## R1. How a system tool says it is one

- **Decision**: a field `system: true` in the tool's `ToolKind` (`disk/tools-kind.ts`), on solution, area, group, file and link. `src/tools/system.ts` exports `SYSTEM` (their kind names) and `SYSTEM_TYPES` (their `adp/structure-*` types) as constants, and every place in the shared code that names them imports these. `tools.mjs` refuses a build where a kind of `SYSTEM` has no folder or a folder with `system: true` is not in `SYSTEM`.
- **Rationale**: FR-001 to FR-003; the kind file is where a tool already says what it is, and the constants give FR-003's "one place".
- **Alternatives considered**: a list in `tools.mjs` alone (the tool's folder would not say it, against FR-001); `needs` of every tool on the structure tools (65 entries saying the same).
- **Admin set**: `admin-portal` is the root of the administration portal as `structure-solution` is of a project. It gets `system: true` in the admin set. No ADP tool besides the five is one.

## R2. The kind-name rule

- **Decision**: the test "what is shared by the tools names no kind" moves into `checks.mjs` and becomes stricter: it reads every source outside the tools' folders, including the wizard and the example, and refuses a kind name, a tool name (`tool:` of a kind, such as `onto` or `code`) or a type (`adp/<folder>`) of a tool that is not a system tool, in quotes or in an import. The list of ordinary words stays, but only for names that are words in the code's own sense (`file`, `link`, `source`, `service`, `page`, `theme`, `environment`, `release`, `agent`, `doc`), and a quoted ordinary word is still refused where it is compared with a kind (`kind === '…'`, `kind: '…'`, an `accepts` list). Exceptions are lines of `checks.names.json`, each with its file and reason.
- **Rationale**: FR-010; the current blanket exemptions are exactly where the coupling is (the wizard), and the rule is cheaper in `checks.mjs`, which runs before every build, than in a unit test.
- **Alternatives considered**: keeping the rule as a unit test (it runs later and does not stop the build); an allow-list per file (larger and staler than an allow-list per name and reason).

## R3. Taking a tool away, tried while running

- **Decision**: `test/tools/removable.mjs` keeps its copy of the sources without the tool, and in that copy also runs (1) the unit tests of the shared code (`test/unit/run.mjs --shared`), and (2) a new script `test/tools/run-without.mjs` that, with the program's stores in Node on a temporary folder, makes a project of every recipe of every size of the wizard and opens every example of `examples/examples.yaml`, failing on any error the program logs. Tools are tried in batches (`TOOLS_AT_ONCE`) as today. `test/tools/removable.json` is deleted once empty (part E).
- **Rationale**: FR-011; the stores in Node are the one server since spec 109, so a run without a browser is enough to see the wizard and the example fail.
- **Alternatives considered**: a Playwright walk per removed tool (65 walks, about an hour); type checking alone (what exists, and what let F1 through).

## R4. The New Project wizard's knowledge of tools

- **Decision**: `wizard.ts` keeps the sizes, the steps, the order and icons of the areas, and what a system tool contributes (groups, areas). Everything else a recipe makes comes from `disk/tools-wizard.ts` in the tool's folder, gathered like the other statements: the areas the tool's items go in (the existing `areas` of `ToolKind`, extended to every tool), its recipe elements per technology option (`recipes: { option, elements }`), and for the source tools their language (`language: { id, label, console, project, file, main, named }`, now the `LANGUAGE` table). A recipe element names another tool only through that tool's public face or by kind name in the tool's own folder, which the rule of R2 allows inside tools.
- **Rationale**: FR-005; the knowledge-management tools already contribute through `areas` and `offer`, so the shape exists and is completed.
- **Alternatives considered**: a YAML file of recipes in `examples/source/` (still a central file that names every tool, against SC-003).

## R5. Kinds that behave differently

- **Decision**: three properties of `ToolKind` replace names: `readsAsText` (the kind's document is the file's text, now `tool === 'code'` in `storage/stores/content.ts`, `service/workspace/project.ts`, `stores/catalogue.ts`, `ide/kinds.ts`, `ide/document-area.ts` and `_example/kept.ts`), `startsEmpty` (now the `csharp`/`python`/`typescript` case of the starters), and `lookup` on the ontology tool: the entity tool finds a model with `host.items.ofKind(...)` of the kinds whose `lookup` is `'model'`, and `modelNamed` leaves the contract.
- **Rationale**: FR-007, FR-008.
- **Alternatives considered**: the entity tool importing the ontology tool's public face for the lookup (possible, and allowed by part F, but the lookup only needs the items, which the contract already offers).

## R6. The example data's folder

- **Decision**: the YAML files go to `examples/source/` unchanged (`agent.yaml`, `status.yaml`, `hosting.yaml`, `workbench.yaml`, `workspace.yaml`), with their JSON Schemas beside them as `history.schema.json` is; `kept.ts`, `others.ts` and `shape.ts` go to `src/service/workspace/example/`, beside `agent.ts` and `environment.ts` that read them; the build's generated modules (`gen/`) are written from `examples/source/` into `src/service/workspace/example/gen/`. `kept.ts`'s `TEXT = new Set(['code'])` becomes `readsAsText` (R5). After spec 109 no remaining file is specific to one tool; should part 3 leave one, it goes to `src/tools/<set>/<tool>/service/example/`.
- **`examples/source/` is no project**: the wizard and the showcase list examples from `examples/examples.yaml` only, so a folder it does not name is not offered. `examples/history.yaml` builds the example repository from the files of `examples/`; its paths are listed, so `source/` enters the repository only if a commit names it. It is named in no commit, and `history.schema.json` refuses a path under `source/`, so it is never part of an example repository.
- **Rationale**: FR-035 to FR-037, and the owner's ask of 2026-12-08.
- **Alternatives considered**: `examples/_showcase/` (offered in the thread; the owner chose `source`).

## R7. What a container accepts

- **Decision**:
  - Every `disk/tools-relations.yml`, the generated `tools-relations.ts`, the `accepts` enumerations `tools.mjs` writes into other tools' `tools-settings-schema.json`, and the committed `tools-settings-all-schemas.json` go. A settings schema says `accepts` is a list of kind types, without enumerating them; the combined schema is written by the build into `dist/` where it is published.
  - A container's default accepted tools are its kind's `takes` (FR-013), as they are for a new item today; a level that says nothing still takes the kinds marked `everywhere`.
  - `placedIn(parent, child)` becomes: the system rules of `src/tools/system.ts`, which replace what the five structure tools' relations say today (a solution is placed in nothing; an area only in a solution; a file in a solution, an area, a group, another file, and an item whose kind says `holdsFiles: true`, which the 17 kinds that the file tool names today get; a group in a solution, an area, a group, and an item whose kind says `holdsGroups: true`, which the 7 application and component kinds that allow groups today get; a link wherever a group can be), and otherwise whether the parent's `accepts` (or its defaults) includes the child. It is still asked before every add and move.
  - The popup lists every kind of the catalogue that is not a system tool with rules of its own, grouped by the catalogue's areas, each with a check box. A change calls the new `SolutionService.SetAccepts(project, item, accepts)` ([contracts/accepts-popup.md](contracts/accepts-popup.md)), which the program implements like `SetIcon`: it writes the level's settings file, is one step of the hierarchy's undo, and is published to collaborators as a level change.
- **Rationale**: FR-013 to FR-019 and the owner's ruling that replaced R4.
- **Alternatives considered**: keeping the relations as an upper bound on the popup (keeps the file in every tool that F3 is about); roles (R4, declined by the owner).

## R8. The tool statement and the gatherers

- **Decision**: a tool states what it offers in up to three typed files: `tool.ts` (what both sides read: the kind, the document, the disk form, the wizard part), `client/tool.ts` (`ToolClient`: view, shows, thumb, reads, properties, language) and `service/tool.ts` (`ToolService`: collaborate, inside, example). Each exports `tool = { … } satisfies ToolX`. `tools.mjs` gathers by the existence of these files, with no regular expressions, for every set folder under `src/tools/` (ADP with GitHub, admin, and the test set of part E), and writes each set's gatherers into the set's own folder. The existing `disk/tools-*.ts`, `client/tools-*.ts` and `service/*/tools-*.ts` files stay where they are and are imported by the statement, so the move is one file per side per tool.
- **Fresh checkout**: the gatherers stay out of git, and `package.json` gets `"prepare": "node tools.mjs"`, which npm runs after `npm install`, so the type check works without a manual step (FR-023).
- **Rationale**: FR-021 to FR-023; F11.
- **Alternatives considered**: committing the gatherers (every tool added changes them, against SC-003); one statement file per tool (the page and the service are built into different bundles and must not import each other's side).

## R9. Handing the sets to the shared code

- **Decision**: `src/tools/set.ts` declares `ToolSet` ([contracts/tool-set.md](contracts/tool-set.md)). The entry points (`src/client/ide/main.ts`, `src/client/admin/main.ts`, `src/client/collaborate/main.ts`, `src/client/worker/main.ts`, `src/service/workspace/main.ts`) import their sets' gatherers and pass them on. On the service side the sets go into the constructors that need them (the project, the stores, the disk readers, the catalogue and the wizard). On the page side `providePage(sets)` is called once by each entry point; `checks.mjs` refuses a call anywhere else and refuses an import of a gatherer outside an entry point.
- **Rationale**: FR-020; the 13 files that import gatherers today are listed in the plan's scope.
- **Alternatives considered**: constructor injection on the page side too (recorded under Complexity Tracking).

## R10. Neutral test tool and the place of tests

- **Decision**: `test/support/tools/test-note/` is a tool folder of a test set (`test/support/tools/`), gathered by `tools.mjs` only when `PLICEA_TEST_TOOLS=1`, never in a build of the pages. It keeps a small JSON document with ids, a folder form and a collaboration form, so the shared tests of disk, creation, hierarchy, stores and collaboration use it instead of the knowledge table, the web page and Scribbles. Tests of one tool (`test/unit/real-tools.test.ts`'s parts, `text-documents.test.ts`, the Scribbles collaboration tests) move into the tools' `tests/` folders. Helpers tools' tests use (`on-disk`, `on-project`, `no-git`, `example-seed`, `support`) move to `test/support/for-tools.ts`, and `checks.mjs` refuses an import of `test/unit/` from a tool's test.
- **Rationale**: FR-029 to FR-031; SC-002.
- **Alternatives considered**: keeping real tools as fixtures with `needs` declared by tests (keeps the coupling, only makes it visible).

## R11. Public faces, libraries and designers

- **Decision**:
  - A tool's `public.ts` re-exports what other tools may use; `checks.mjs` refuses an import of another tool's file that is not its `public.ts`.
  - `src/tools/<set>/_lib/<name>/` is a library of a set; `tools.mjs` skips folders that start with `_`. `graph-query` takes `data-knowledge-graph`'s `client/tools-graph.tsx`, `tools-query.ts`, `tools-shared.ts` and `tools-lark.ts`; `geo` takes `data-geojson`'s `client/tools-geo.ts`, `tools-map.tsx` and `tools-feature.ts`. The removability test removes a library with the last tool whose `needs` name it.
  - `src/tools/designers/<form|flow|check|code>/` hold the generic designers (form, flow, check and code) now in `src/client/common/ide/tools/`, with their documents' shapes from `src/storage/documents.ts`. A designer reaches the page only through the tool contract, as a tool does; the page itself uses the code designer for the text editor through the same building block. `HostTools` leaves the contract; a tool imports `designers/form` and calls it with its configuration ([contracts/tool-statement.md](contracts/tool-statement.md)).
  - A contract member that only one tool uses must be listed with a reason in `test/unit/tool-interface.test.ts`, which already counts uses; the contract's header states the rule of FR-026.
- **Rationale**: FR-024 to FR-028.
- **Alternatives considered**: designers as tools of a set of their own (they have no kind, no file and no place in the catalogue).

## R12. The host as a parameter, state per view, the form on disk

- **Decision**: `Tool` becomes `(area, item, host) => void`, and `editor(...)` passes the host into `View` and `sheet`. A tool's module-level state (23 declarations today) moves into a `WeakMap` keyed by the view's area element, made by a helper of `kit.ts` (`perView(area, () => state)`). `host.ts` and `provideHost` go; the page passes its host where it calls a tool. `src/service/disk/` moves to `src/disk/`; `checks.mjs` lets the page's storage, the program, the worker and the tools' `disk/` folders import it, and nothing of it imports the service.
- **Rationale**: FR-032 to FR-034; part H comes last because it touches every tool, and after spec 109 part 3 has settled the window state.
- **Alternatives considered**: a Preact context for the host (only reaches the parts drawn by Preact; tools also draw into plain elements).
