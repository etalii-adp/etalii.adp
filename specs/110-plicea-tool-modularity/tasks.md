---

description: "Tasks of spec 110: tools that are added and removed by their folder alone in Plicea"
---

# Tasks: Tools That Are Added and Removed by Their Folder Alone in Plicea

**Input**: [plicea-tool-modularity.spec.md](plicea-tool-modularity.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Prerequisites**: spec 109's part 3 (its T041 to T053) merged into `develop` of etalii.adp.ide.plicea (owner, 2026-12-09). The paths below were read at `b0b2ef3`; where spec 109 part 3 moved a file, the task follows the file and the move is written to `record.md`.

**Tests**: the spec's independent tests and success criteria are checks the code must hold, so each part adds the guard that holds it, seen to fail before it is trusted.

**Organization**: by user story, as the spec has them. Each heading in brackets is one pull request in etalii.adp.ide.plicea; the parts A to H of the plan are named beside it. Paths are given with their repository as prefix.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task)
- **[Story]**: the user story of the spec the task serves (US1 to US6)

## Phase 1: Setup

- [x] T001 Confirm spec 109's part 3 has merged; branch `features/110-plicea-tool-modularity` (or the session's `claude/` branch) from `develop` of etalii.adp.ide.plicea, and create `specs/110-plicea-tool-modularity/record.md` in etalii.adp with the commit of etalii.adp.ide.plicea the work starts from
- [x] T002 Measure the baseline for SC-008 on Peters-Mac-mini: times of `npm run build`, `npm run test:unit` and `npm run test:e2e` in etalii.adp.ide.plicea at that commit; write them to `specs/110-plicea-tool-modularity/record.md`
- [x] T003 [P] Re-run the inventory of research.md against that commit (kind names outside `etalii.adp.ide.plicea/src/tools/`, importers of a set's gatherers, `etalii.adp.ide.plicea/test/tools/removable.json`, files left in `etalii.adp.ide.plicea/src/service/backends/_example/`) and record any difference from research.md in `record.md`

## Phase 2: Foundational (blocks every story) [PR A1, part A]

- [x] T004 Add to `ToolKind` in `etalii.adp.ide.plicea/src/tools/kind.ts` the fields of data-model.md: `system?: true`, `holdsFiles?: true`, `holdsGroups?: true`, `readsAsText?: true`, `startsEmpty?: true`, `lookup?: 'model'`, each with a comment saying what it means
- [x] T005 Create `etalii.adp.ide.plicea/src/tools/system.ts`: `SYSTEM` (`solution`, `area`, `group`, `file`, `link`, and the admin set's `admin-portal`), `SYSTEM_TYPES`, and `systemPlacement(parentKind, childKind): boolean | undefined` with the rules of research R7 (a solution in nothing; an area only in a solution; a file in a solution, an area, a group, a file or a kind with `holdsFiles`; a group in a solution, an area, a group or a kind with `holdsGroups`; a link wherever a group can be)
- [x] T006 Set `system: true` in `disk/tools-kind.ts` of `etalii.adp.ide.plicea/src/tools/adp/structure-solution`, `structure-area`, `structure-group`, `structure-file`, `structure-link` and `etalii.adp.ide.plicea/src/tools/admin/admin-portal`; set `holdsFiles: true` on the 17 kinds the file tool's `disk/tools-relations.yml` names as parents and `holdsGroups: true` on the 7 kinds the group tool's names
- [x] T007 Make `etalii.adp.ide.plicea/tools.mjs` refuse a build where a kind of `SYSTEM` has no folder or a tool says `system: true` and is not in `SYSTEM`; skip system tools in `etalii.adp.ide.plicea/test/tools/removable.mjs`
- [x] T008 Replace every literal `adp/structure-*` type and every structure kind name in the shared code with the constants of `etalii.adp.ide.plicea/src/tools/system.ts` (today in `src/service/workspace/nodes.ts`, `project.ts`, `hierarchy.ts`, `stores/catalogue.ts`, `src/service/disk/level.ts`, `settings.ts`, `errors.ts`, `src/storage/stores/catalogue.ts`, `src/storage/collaborate/*.ts`, `src/client/common/ide/*.ts(x)`, `src/service/common/wizard-plan.ts`, `src/client/wizard/wizard.ts`), leaving git's own uses of the word `file` alone
- [x] T009 Say which tools are system tools in `etalii.adp.ide.plicea/docs/tools.md` (or the page of `etalii.adp.ide.plicea/docs/` that lists the tools) and in the catalogue's description of a kind

**Checkpoint**: system tools say so and are named in one place; nothing a person sees has changed.

## Phase 3: User Story 1 - a tool is taken away and nothing else changes (Priority: P1)

**Goal**: removing any tool that is not a system tool leaves a system that builds, passes its tests and runs the wizard and the example without errors.

**Independent Test**: quickstart.md, parts A and B; `npm run test:tools` passes for every tool that is not a system tool with the runtime run of research R3.

### The checks see names [PR A2, part A]

- [x] T010 [US1] Move the test "what is shared by the tools names no kind" from `etalii.adp.ide.plicea/test/unit/tools.test.ts` into a rule of `etalii.adp.ide.plicea/checks.mjs` as [contracts/checks.md](contracts/checks.md) says: kind names, tool names (`tool:` of a kind) and types of tools that are not system tools, in quotes or imports, outside `src/tools/<set>/<tool>/` and `src/tools/<set>/_lib/`; ordinary words refused only where compared with, given as or listed as a kind; no blanket exemption of the wizard or the example
- [x] T011 [US1] Create `etalii.adp.ide.plicea/checks.names.json` with today's remaining exceptions, each with its file and reason, so that `node checks.mjs` passes at the start; every later task of US1 and US2 removes its lines, and the file is empty or gone by T031
- [x] T012 [US1] Guard: put `'datastore'` into `etalii.adp.ide.plicea/src/service/workspace/project.ts` in a scratch copy and see `node checks.mjs` refuse it naming the file and `platform-data-store`; write the observation to `record.md`
- [x] T013 [US1] Create `etalii.adp.ide.plicea/test/tools/run-without.mjs`: with the program's stores in Node on a temporary folder, make a project of every recipe of every size of the wizard and open every example of `etalii.adp.ide.plicea/examples/examples.yaml`, failing on any error the program logs
- [x] T014 [US1] Extend `etalii.adp.ide.plicea/test/tools/removable.mjs` to run, in each copy without a tool, `node test/unit/run.mjs --shared` and `node test/tools/run-without.mjs` beside the type check; add `--shared` to `etalii.adp.ide.plicea/test/unit/run.mjs` (the shared tests, not those of tools' folders)
- [x] T015 [US1] Guard: with a recipe still naming `ontology` in `wizard.ts`, see `npm run test:tools -- data-ontology` fail; write it to `record.md`
- [x] T016 [US1] Make a recipe, an example or a default that asks for a kind not in the build leave it out and log it (`log.warn`) in `etalii.adp.ide.plicea/src/service/common/wizard-plan.ts`, `etalii.adp.ide.plicea/src/client/wizard/wizard.ts` and the example's reader, instead of the silent `if (!kind) return` (FR-009)

### The wizard and the kinds say it themselves [PR B1, part B]

- [x] T017 [US1] Create the wizard part's types (`WizardPart`, `RecipeContribution`, `Language`) in `etalii.adp.ide.plicea/src/tools/kind.ts` as data-model.md has them
- [x] T018 [P] [US1] Move the `LANGUAGE` table of `etalii.adp.ide.plicea/src/service/backends/common/catalogue/wizard.ts` into `disk/tools-wizard.ts` of `source-csharp`, `source-python`, `source-tscript` and `source-file` under `etalii.adp.ide.plicea/src/tools/adp/`
- [x] T019 [P] [US1] Move the recipe elements and area memberships of the application, component, platform and web kinds (`csapp`, `pyproject`, `srcproject`, `service`, `webapp`, `mobileapp`, `component`, `page`, `theme`, `channel`, `platformservice`) into their tools' `disk/tools-wizard.ts`
- [x] T020 [P] [US1] Move the recipe elements and area memberships of the data, AI, analysis, delivery and quality kinds (`datastore`, `ontology`, `vocabulary`, `schema`, `pipeline`, `source`, `model`, `prompt`, `evalset`, `dashboard`, `notebook`, `environment`, `release`, `testsuite`, `procedure`) into their tools' `disk/tools-wizard.ts`
- [x] T021 [US1] Gather `disk/tools-wizard.ts` in `etalii.adp.ide.plicea/tools.mjs` and make `etalii.adp.ide.plicea/src/service/backends/common/catalogue/wizard.ts` build `AREAS` and the recipes from the gathered parts, keeping only the sizes, the steps, the order and icons of the areas and the system tools' part; remove its lines from `checks.names.json`
- [x] T022 [US1] Guard: the test "a project that starts empty, and one the wizard made of every recipe" of `etalii.adp.ide.plicea/test/unit/tools.test.ts` passes unchanged, and a snapshot of every recipe's plan before and after T021 is equal (write the snapshot test in `etalii.adp.ide.plicea/test/unit/wizard-recipes.test.ts`)
- [x] T023 [P] [US1] Replace the `'code'` special case with `readsAsText` in `etalii.adp.ide.plicea/src/storage/stores/content.ts`, `etalii.adp.ide.plicea/src/service/workspace/project.ts`, `etalii.adp.ide.plicea/src/service/workspace/stores/catalogue.ts`, `etalii.adp.ide.plicea/src/client/common/ide/kinds.ts`, `etalii.adp.ide.plicea/src/client/common/ide/document-area.ts` and `etalii.adp.ide.plicea/src/service/backends/_example/kept.ts`; set `readsAsText: true` on the kinds whose `tool` is `code`
- [x] T024 [P] [US1] Replace the `csharp`/`python`/`typescript` case of the starters (`etalii.adp.ide.plicea/src/service/common/starters.ts` and wherever spec 109 left it) with `startsEmpty`, set on those kinds
- [x] T025 [US1] Set `lookup: 'model'` on `data-ontology`; make `etalii.adp.ide.plicea/src/tools/adp/data-entity/client/tools-view.ts` find a model among `host.items.everyItem()` of kinds whose `lookup` is `'model'`; remove `modelNamed` from `etalii.adp.ide.plicea/src/client/common/tool/contract.ts`, `etalii.adp.ide.plicea/src/client/common/ide/model.ts` and `etalii.adp.ide.plicea/src/client/common/ide/tool-host.ts`

**Checkpoint**: no kind name in the shared code but the system tools' and the lines left in `checks.names.json` for tests (Phase 7).

## Phase 4: User Story 2 - a tool is added by adding its folder (Priority: P1)

**Goal**: everything a tool brings is in its folder; adding one changes no committed file outside it.

**Independent Test**: T034.

### The example data's folder [PR B2, part B]

- [x] T026 [US2] Move `agent.yaml`, `status.yaml`, `hosting.yaml`, `workbench.yaml` and `workspace.yaml` from `etalii.adp.ide.plicea/src/service/backends/_example/` to `etalii.adp.ide.plicea/examples/source/` with `git mv`, and write a JSON Schema beside each from `shape.ts`
- [x] T027 [US2] Move `kept.ts`, `others.ts` and `shape.ts` to `etalii.adp.ide.plicea/src/service/workspace/example/`; make the build write the generated modules from `examples/source/` into `etalii.adp.ide.plicea/src/service/workspace/example/gen/`; update every importer (`src/git/browser/remotes.ts`, `src/service/common/given.ts`, `src/service/backends/index.ts`, `src/service/backends/worker/index.ts`, `src/service/backends/common/catalogue/index.ts`, `src/client/worker/showcase.ts`, `src/client/worker/main.ts`, `src/service/workspace/fresh.mjs`, `build.mjs`, `checks.mjs`, tests)
- [x] T028 [US2] Move any file still specific to one tool into `etalii.adp.ide.plicea/src/tools/<set>/<tool>/service/example/` (none is expected after spec 109; record what was found)
- [x] T029 [US2] Make `etalii.adp.ide.plicea/examples/history.schema.json` refuse a path under `source/`, and check that `examples/examples.yaml` names no `source`; delete `etalii.adp.ide.plicea/src/service/backends/_example/`
- [x] T030 [US2] Guard: the showcase opens with the same workbench, conversations and runs (`npm run test:e2e` walk, on Peters-Mac-mini)
- [x] T031 [US2] Remove the example's lines from `checks.names.json`; remove the file if empty

### Relations by name removed [PR C1, part C]

- [x] T032 [US2] Make `placedIn` in `etalii.adp.ide.plicea/src/tools/relations.ts` read `systemPlacement` and then the parent's `accepts` (or its kind's `takes`, or the kinds marked `everywhere` where it says nothing); delete every `etalii.adp.ide.plicea/src/tools/*/*/disk/tools-relations.yml`, the generation of `tools-relations.ts` in `etalii.adp.ide.plicea/tools.mjs`, and `etalii.adp.ide.plicea/src/tools/adp/tools-relations-schema.json`
- [x] T033 [US2] Stop `etalii.adp.ide.plicea/tools.mjs` writing `accepts` enumerations into tools' `disk/tools-settings-schema.json` (an `accepts` is a list of kind types); write `tools-settings-all-schemas.json` into the build's output instead of committing it, and update the tests of `etalii.adp.ide.plicea/test/unit/tools.test.ts` that read the relations (the "relations" tests become tests of `placedIn` over the example and every recipe)
- [x] T034 [US2] Guard: `etalii.adp.ide.plicea/test/tools/addable.mjs` copies the sources, adds a sample tool's folder (kind, wizard part, starter, view), runs `node tools.mjs`, and fails if any committed file outside the folder differs (`git status --porcelain`); add it to `npm run test:tools`

**Checkpoint**: SC-003 holds.

## Phase 5: User Story 3 - a person decides what a container accepts (Priority: P2)

**Goal**: the context-menu entry and popup of [contracts/accepts-popup.md](contracts/accepts-popup.md).

**Independent Test**: quickstart.md part C.

### The storage call [PR C2, part C]

- [x] T035 [US3] Add `rpc SetAccepts(SetAcceptsRequest) returns (Done)` and its message to `etalii.adp.ide.plicea/src/storage/contract/adp/storage/v1/solution.proto`; `npm run generate`
- [x] T036 [US3] Implement `SetAccepts` in the program's solution store (`etalii.adp.ide.plicea/src/service/workspace/stores/`, beside `SetIcon`): write `accepts` of the level's settings, refuse what cannot be written with the reasons the others give, record one step of the hierarchy's undo, publish the change to a collaboration
- [x] T037 [US3] Add `setAccepts` to the page's solution store (`etalii.adp.ide.plicea/src/storage/stores/solution.ts`) and to the guest's side of a collaboration (`etalii.adp.ide.plicea/src/storage/collaborate/`)
- [x] T038 [US3] Unit tests in `etalii.adp.ide.plicea/test/unit/set-accepts.test.ts`: written to the `.adp`, undone in one step, refused on a read-only level and a linked one, a kind no longer in the catalogue kept on disk

### The popup [PR C3, part C]

- [x] T039 [US3] Add **Accepted tools…** to the context menus of a level in `etalii.adp.ide.plicea/src/client/common/ide/explorer.tsx` and on a canvas (`etalii.adp.ide.plicea/src/client/common/ide/canvas.tsx`), disabled with the reason of `lockedWhy`, `readOnlyBy` or `unwritable`
- [x] T040 [US3] Create the popup in `etalii.adp.ide.plicea/src/client/common/ide/accepts.tsx` with its template: the catalogue's kinds by area, icon and label with a check box, a filter field, the note for kinds the level holds items of, keyboard as the contract says; system tools with rules of their own not listed
- [x] T041 [US3] Make the Toolbox, the canvas's offers and the Explorer's "New" read the new accepts at once (`etalii.adp.ide.plicea/src/client/common/ide/kinds.ts` `acceptsOf`)
- [x] T042 [US3] Browser test `etalii.adp.ide.plicea/test/e2e/accepts.mjs` and add it to `npm run test:e2e`: add a group, check Scribbles, see it offered, undo, uncheck a held kind, see the note; a second page in a collaboration sees the change; the entry disabled on a linked level

**Checkpoint**: US3 complete; quickstart.md part C passes.

## Phase 6: User Story 4 - the shared code is put together from the sets it is given (Priority: P2)

**Goal**: [contracts/tool-statement.md](contracts/tool-statement.md) and [contracts/tool-set.md](contracts/tool-set.md).

**Independent Test**: quickstart.md part D.

### Typed statements [PR D1, part D]

- [x] T043 [US4] Declare `ToolShared`, `ToolClient`, `ToolService` in `etalii.adp.ide.plicea/src/tools/kind.ts` (or `etalii.adp.ide.plicea/src/tools/statement.ts`) as the contract has them
- [x] T044 [P] [US4] Write `tool.ts`, `client/tool.ts` and `service/tool.ts` for the tools of `etalii.adp.ide.plicea/src/tools/adp/` whose names begin with a to d, importing their existing files
- [x] T045 [P] [US4] The same for the tools of `etalii.adp.ide.plicea/src/tools/adp/` from e to z and `etalii.adp.ide.plicea/src/tools/github/github-spec-kit`
- [x] T046 [P] [US4] The same for the five tools of `etalii.adp.ide.plicea/src/tools/admin/`
- [x] T047 [US4] Make `etalii.adp.ide.plicea/tools.mjs` gather every set folder of `etalii.adp.ide.plicea/src/tools/` from the statement files alone, write each set's gatherers into its own folder, replace the hand-written gatherers of the admin set, and skip folders beginning with `_`; remove the regular-expression discovery
- [x] T048 [US4] Add `"prepare": "node tools.mjs"` to `etalii.adp.ide.plicea/package.json`; guard: a fresh clone runs `npm install && npm run typecheck` green; a misspelt field in a tool's `client/tool.ts` fails the type check naming the tool

### Sets handed in [PR D2, part D]

- [x] T049 [US4] Create `etalii.adp.ide.plicea/src/tools/set.ts` with `ToolSetShared`, `ToolSetClient`, `ToolSetService` and `merged`, as [contracts/tool-set.md](contracts/tool-set.md) has them
- [x] T050 [US4] Service side: pass the sets into the constructors that import gatherers today (`etalii.adp.ide.plicea/src/service/workspace/project.ts`, `etalii.adp.ide.plicea/src/service/workspace/admin/data-folder.ts`, `etalii.adp.ide.plicea/src/service/disk/document.ts`, `etalii.adp.ide.plicea/src/service/disk/folder.ts`, `etalii.adp.ide.plicea/src/service/backends/common/catalogue/kinds.ts`, `admin.ts`, `wizard.ts`, `etalii.adp.ide.plicea/src/service/common/starters.ts`, `etalii.adp.ide.plicea/src/storage/collaborate/forms.ts`, `etalii.adp.ide.plicea/src/storage/documents.ts`), given by `etalii.adp.ide.plicea/src/service/workspace/main.ts` and `etalii.adp.ide.plicea/src/client/worker/main.ts`
- [x] T051 [US4] Page side: `providePage(sets)` called by `etalii.adp.ide.plicea/src/client/ide/main.ts`, `etalii.adp.ide.plicea/src/client/admin/main.ts` and `etalii.adp.ide.plicea/src/client/collaborate/main.ts`; the page's modules read the sets from it
- [x] T052 [US4] Add the "Gatherers" rule of [contracts/checks.md](contracts/checks.md) to `etalii.adp.ide.plicea/checks.mjs` and see it refuse an import of a gatherer from `src/service/workspace/project.ts`

**Checkpoint**: SC-004 holds.

## Phase 7: User Story 6 - the tests of a tool travel with it (Priority: P3)

**Goal**: SC-002 for every tool; the shared tests name no tool.

**Independent Test**: quickstart.md part E.

### The neutral test tool [PR E1, part E]

- [x] T053 [US6] Create the test set `etalii.adp.ide.plicea/test/support/tools/` with the tool `test-note` (kind `testnote`, type `test/test-note`): its statement, a JSON document `{ notes: { id, text }[] }`, an `.adp` form, a folder form and a collaboration form; gathered by `tools.mjs` only with `PLICEA_TEST_TOOLS=1`
- [x] T054 [US6] Create `etalii.adp.ide.plicea/test/support/for-tools.ts` with the helpers tools' tests use (`on-disk`, `on-project`, `no-git`, `example-seed`, `support` of `test/unit/`) and change every tool's test to import from it; add the "Tests" rule of [contracts/checks.md](contracts/checks.md)

### The shared tests on the test tool [PR E2, part E]

- [x] T055 [P] [US6] Change `etalii.adp.ide.plicea/test/unit/disk.test.ts`, `examples-files.test.ts` and `real-create.test.ts` to use `test-note` where they use the knowledge table as the `.adp` document of its own
- [x] T056 [P] [US6] Change `etalii.adp.ide.plicea/test/unit/real-create.test.ts`, `real-hierarchy.test.ts` and `stores.test.ts` to use `test-note` where they use the web page or a data schema as the document that is the files of a folder
- [x] T057 [P] [US6] Change the collaboration tests `etalii.adp.ide.plicea/test/unit/collaborate-*.test.ts` to share a `test-note` document; move what they test of Scribbles into `etalii.adp.ide.plicea/src/tools/adp/knowledge-scribbles/tests/`
- [x] T058 [P] [US6] Move `etalii.adp.ide.plicea/test/unit/real-tools.test.ts`'s parts and `text-documents.test.ts` into the `tests/` folders of `analysis-map`, `data-geojson`, `data-knowledge-graph`, `knowledge-mind-map`, `document-html` and `document-markdown`
- [x] T059 [US6] Remove the tests' lines of `checks.names.json`; delete `etalii.adp.ide.plicea/test/tools/removable.json` and its reading in `removable.mjs`; run `npm run test:tools` on Peters-Mac-mini and see every tool that is not a system tool pass

**Checkpoint**: SC-001 and SC-002 hold.

## Phase 8: User Story 5 - tools build on shared parts, not on each other's insides (Priority: P3)

**Goal**: public faces, libraries, designers as building blocks, a contract that serves every tool.

**Independent Test**: quickstart.md parts F and G.

### Public faces and libraries [PR F, part F]

- [x] T060 [US5] Create `etalii.adp.ide.plicea/src/tools/adp/_lib/graph-query/` from `data-knowledge-graph`'s `client/tools-graph.tsx`, `tools-query.ts`, `tools-shared.ts` and `tools-lark.ts`, and `etalii.adp.ide.plicea/src/tools/adp/_lib/geo/` from `data-geojson`'s `client/tools-geo.ts`, `tools-map.tsx` and `tools-feature.ts`; change `data-knowledge-graph`, `data-graph-view`, `data-graph-query`, `data-geojson` and `analysis-map` to import them, and name them in `needs`
- [x] T061 [US5] Add `public.ts` to `data-geojson`, `data-knowledge-graph`, `data-ontology` and `analysis-query` for what other tools still import of them, and change those imports
- [x] T062 [US5] Add the "Public face" rule to `etalii.adp.ide.plicea/checks.mjs`; make `etalii.adp.ide.plicea/test/tools/removable.mjs` remove a library with the last tool whose `needs` name it; guard: an import of `data-knowledge-graph/client/tools-query.ts` from `data-graph-view` is refused

### Designers as building blocks [PR G, part G]

- [x] T063 [US5] Move `etalii.adp.ide.plicea/src/client/common/ide/tools/form.ts(x)`, `flow.ts(x)`, `check.ts(x)` and `code.ts(x)` into `etalii.adp.ide.plicea/src/tools/designers/<name>/`, with `FormDocument`, `FlowDocument`, `CheckDocument` from `etalii.adp.ide.plicea/src/storage/documents.ts`; each reaches the page only through the tool contract; add `src/tools/designers/` to the rules of `checks.mjs` as a library every set may import
- [x] T064 [US5] Change the 22 tools whose view calls `host.tools.form|code|check|flow` to import the designer and give their configuration in `client/tool.ts`; make the page's text editor use `designers/code`
- [x] T065 [US5] Remove `HostTools` from `etalii.adp.ide.plicea/src/client/common/tool/contract.ts` and `tool-host.ts`; write FR-026's rule into the contract's header; make `etalii.adp.ide.plicea/test/unit/tool-interface.test.ts` refuse a member used by one tool alone unless listed with a reason
- [x] T066 [US5] Guard: `npm run test:looks` and the walk show each generic designer (form, flow, check and code) as before (Peters-Mac-mini)

**Checkpoint**: SC-005 holds.

## Phase 9: Polish and what holds for everything

### Host, state, form on disk [PR H1, H2, part H]

- [x] T067 Change `Tool` in `etalii.adp.ide.plicea/src/client/common/tool/contract.ts` to `(area, item, host) => void` and `editor(...)` to hand the host to `View` and `sheet`; add `perView(area, make)` to `etalii.adp.ide.plicea/src/client/common/tool/kit.ts`
- [x] T068 [P] Change the tools of `etalii.adp.ide.plicea/src/tools/adp/` a to k to use the host they are given and `perView` for what they kept per module
- [x] T069 [P] Change the tools of `etalii.adp.ide.plicea/src/tools/adp/` l to z, `github/`, `admin/` and `designers/` the same way
- [x] T070 Remove `etalii.adp.ide.plicea/src/client/common/tool/host.ts` and `provideHost`; the page passes its host where it calls a tool; add the "Host" rule to `checks.mjs`; guard: one flow open in two tabs side by side keeps its selection per tab (`etalii.adp.ide.plicea/test/e2e/two-views.mjs`)
- [x] T071 Move `etalii.adp.ide.plicea/src/service/disk/` to `etalii.adp.ide.plicea/src/disk/` with `git mv`, update every import, and add the "Form on disk" rule to `checks.mjs`

### For everything

- [x] T072 [P] Update `etalii.adp.ide.plicea/architecture.md`, `etalii.adp.ide.plicea/docs/where-things-are.md`, `etalii.adp.ide.plicea/kinds.md` and the page of `etalii.adp.ide.plicea/docs/` that says how a tool is made, after each part (FR-041)
- [ ] T073 Amend `.specify/memory/repositories/etalii.adp.ide.plicea.md` in etalii.adp with `/speckit-constitution` (PATCH): principle II names `examples/source/` and the tools' folders for the example data; principle I names `src/client/common/tool/`
- [x] T074 Measure SC-008 on Peters-Mac-mini against T002 and write the result to `record.md`
- [x] T075 Tick the tasks of each merged pull request in this file, batched into one etalii.adp pull request; when the last of this feature's pull requests has merged, tell the thread "Restructure Plicea repository folders" that it can start

## Dependencies

- Phase 1 waits for spec 109's part 3. Phase 2 blocks everything.
- US1 (Phase 3) before US2 (Phase 4): the wizard parts of T017 to T021 are needed before relations go.
- US3 (Phase 5) needs T032 (`placedIn` reads `accepts`).
- US4 (Phase 6) after US1 and US2, so the statements include the wizard parts and no relations.
- US6 (Phase 7) needs US4's gatherers for the test set (T047).
- US5 (Phase 8) after US4 (the statements carry the configuration of each generic designer).
- Phase 9's part H last, as it touches every tool.

## Parallel work

- T018, T019, T020 (different tools' folders); T023, T024 (different files).
- T044, T045, T046 (statements per group of tools).
- T055 to T058 (different test files).
- T068, T069 (different tools).

## Implementation Strategy

- MVP: Phases 1 to 3 (system tools, the name rule, the runtime removal test, the wizard from the tools): the property the architecture claims becomes checked, and SC-001 holds for production code.
- Then Phase 4 and 5 (adding by folder, the popup), Phase 6 (statements and sets), Phase 7 (tests, which completes SC-002), Phase 8, and Phase 9.
- Every pull request: `npm run check` green; full `npm test` on Peters-Mac-mini or in the pull request's checks; auto-merge with a merge commit; its description names `specs/110-plicea-tool-modularity` and the etalii.adp commit its tasks were taken from.
