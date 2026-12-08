# Tasks: GitHub Spec Kit, a Designer in Plicea That Shows a Repository's Spec Kit Features

**Input**: [plicea-github-spec-kit.spec.md](plicea-github-spec-kit.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/spec-kit-reading.md](contracts/spec-kit-reading.md)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `sk/` is `plicea/src/tools/github/github-spec-kit/`. "The contract" is [contracts/spec-kit-reading.md](contracts/spec-kit-reading.md).

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: phases 1 to 9 one pull request into `develop` of `etalii.adp.ide.plicea`; phase 10's documentation a pull request into `etalii.adp.ide.plicea.site`; phase 11 the ticks in etalii.adp. Each with auto-merge (merge commit) on, naming this folder and the etalii.adp commit its tasks were taken from. Full test runs on the Mac mini or the pull request's checks.

## Phase 1: The GitHub set (Plicea)

- [x] T001 `plicea/tools.mjs`: the sets of the user portal are `src/tools/adp` and `src/tools/github`; tools of both are gathered into the gatherers it writes now, a GitHub tool imported from `../github/<tool>/` (`../../github/<tool>/` from `client/` and `service/`), types `adp/<folder>`, a folder name used in both sets refused, and settings schemas of both sets kept in step (research R3) [FR-003, FR-027]
- [x] T002 `plicea/test/tools/removable.mjs`: removes and checks every tool of both sets [FR-027]

## Phase 2: Foundational (Plicea; blocks every story)

- [x] T003 `sk/disk/tools-kind.ts` (name `speckit`, called `github-spec-kit`, label "Spec Kit", icon `clipboard`, stored `.speckit.yaml`, tool `speckit`, word `Designer`, `files: true`, `text: true`), `sk/disk/tools-starter.ts` (contract section 1), `sk/disk/tools-relations.yml` (solution, area, group), `sk/disk/tools-settings-schema.json`, `sk/tools-document.ts`, `sk/client/tools-language.ts` (YAML); `node tools.mjs` [FR-001, FR-002, FR-003, R1]
- [x] T004 `HostStores.file` and `HostStores.saveFile` in `plicea/src/client/common/tool/contract.ts`, provided in `src/client/common/ide/tool-host.ts` and `src/client/common/collaborate/hosted.ts` from the content store's `file` and `save` (research R2) [FR-005, FR-034]
- [x] T005 [P] Test first, then `sk/client/tools-speckit.ts`: the root from the item's text, the project from the level's file paths (contract section 2), the stage (section 3), the specification's title, status line and branch, `.spec-context.json`; `sk/tests/speckit-read.test.ts` [FR-009, FR-010, FR-012, FR-013, FR-015, FR-022]
- [x] T006 [P] Test first, then `sk/client/tools-tasks.ts`: tasks, phases, marks and files of `tasks.md` (section 4), the tick as one character, Copy prompt's text (section 5); `sk/tests/speckit-tasks.test.ts` [FR-017, FR-018, FR-035, SC-005]
- [x] T007 `sk/tests/speckit-etalii.test.ts`: over etalii.adp's `specs/` from the clone beside Plicea, every feature's stage and counts as counted from its files, and every task line of every `tasks.md` read (skipped with a note where no clone is there) [SC-001, SC-002]

## Phase 3: User Story 1 - where every feature stands (P1) 🎯 MVP

- [x] T008 [US1] `sk/client/tools-view.ts` (`later`, `shows = ['text', 'designer']`, `thumb`), `sk/client/tools-thumb.tsx`, `sk/client/tools-opened.ts`: the item's text, the level's files, reading by path with the last text kept (research R7), redraw on arrival [FR-002, FR-023]
- [x] T009 [US1] `sk/client/tools-view.tsx` and `sk/client/tools-view.css`: the navigation (Overview, Features, Tasks, Constitution), the Overview's counts and last changed features, the feature cards with stage, document marks and progress bar, search, stage filter, sort, the done switch and the done features apart, groups; light and dark from Plicea's tokens [FR-007 to FR-012, FR-026]

## Phase 4: User Story 2 - a feature's documents (P1)

- [x] T010 [US2] The detail view in `sk/client/tools-view.tsx`: its head (number, name, stage, status line, branch, companion step), a tab per document, Markdown rendered with the shared rich view kit and a table of contents, other files highlighted, links between documents and features (research R4) [FR-013 to FR-016]
- [x] T011 [US2] The Text view shows the item's file as text; Designer brings the view back [FR-002]

## Phase 5: User Story 3 - tasks and Copy prompt (P1)

- [x] T012 [US3] The Tasks tab: phases with bars, rows (checkbox, id, marks, text, files), text lines in place, selection, filters by status, phase and story, search, counts; the context menu Copy prompt, Copy id, Mark done, Mark open, Open in tasks.md [FR-017 to FR-019, FR-021]
- [x] T013 [US3] The navigation's Tasks: the open tasks of every feature in progress, grouped by feature, with the same rows, filters and Copy prompt [FR-020]

## Phase 6: User Story 4 - the constitution (P2)

- [x] T014 [US4] Constitution: the constitution rendered and the other memory documents listed and openable; one line where there is none [FR-022]

## Phase 7: User Story 5 and User Story 7 - following the files, ticking (P2)

- [x] T015 [US5] What is shown follows changes, keeping view, feature, tab, scroll, selection and filters; the look kept per item in the browser [FR-023, FR-024]
- [x] T016 [US7] Ticking by the checkbox and Mark done/Mark open: one save of `tasks.md` over its version per gesture, one step of Undo, refused with its reason in a level that cannot change; a conflict reads the file again [FR-034 to FR-037, SC-007]

## Phase 8: The example (Plicea)

- [x] T017 `plicea/examples/atlas-platform/`: `.specify/memory/constitution.md`, four features in `specs/` at the stages Specified, Planned, Implementing and Done with research, a contract, a checklist and tasks in several phases, and `spec-kit.speckit.yaml` entered in the solution's `.adp`; `npm run generate`; `plicea/test/golden/allowed.json` [FR-029]

## Phase 9: Checks and record (Plicea)

- [x] T018 `plicea/test/e2e/spec-kit.mjs` (new, in `test:e2e`): US1 to US7 in the showcase, including the new-user path of US6 [SC-004 to SC-006, SC-008]
- [x] T019 `plicea/kinds.md` (written again), `plicea/docs/tools.md` (a row, under a GitHub set) [FR-030]
- [x] T020 Open the pull request into `develop` of Plicea with auto-merge on [SC-008]

## Phase 10: plicea.net

- [x] T021 `etalii.adp.ide.plicea.site/docs/tools/index.html`: a section for GitHub Spec Kit, what it shows and why it is useful, as a person using it reads it [FR-030]

## Phase 11: Ticks

- [x] T022 Tick the tasks whose pull requests merged, and write `record.md` with what was built and any difference [—]

## Phase 12: Add as Spec Kit (added 2026-12-08)

- [x] T023 `plicea`: a kind says it adopts files (`adopts` in `src/tools/kind.ts`, the catalogue's `Kind`, `KindInfo`); `AddItemRequest.file`; `adopt` in `src/service/workspace/hierarchy.ts` (the showcase refuses); "Add as <kind>" in the Explorer's menu of a plain file; the Spec Kit kind adopts; `tests/spec-kit-real.test.ts` and `test/e2e/write.mjs` [FR-038, FR-004, FR-006]
