# Tasks: Map Documents in a Real Workspace of the Solution IDE Concept

**Input**: [hosted-map-documents.spec.md](hosted-map-documents.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/map-documents.md](contracts/map-documents.md)

**Tests**: written first and seen failing, against the code before the change or against the change taken out. Every path is in etalii.adp; `hosted` is `etalii.adp/hosts/_experiments/hosted`.

**Format**: `[ID] [P?] [Story] Description [requirements]`. A task is ticked only once the pull request it landed in has merged. `[P]` marks a task that touches no file of the tasks beside it in its phase.

**Delivery**: one phase is one pull request into `develop`. Each leaves the showcase as it was and every check green, and the next is started only when it has merged. Phase 1 is etalii.adp #973, merged on 2026-12-04 at `a63b4fad`, before these tasks were written: Peter asked for it on 2026-12-04 and chose on the approval card that it lands first. Its tasks are written down as what was done, and are ticked.

## Phase 1: The map view and its GeoJSON data (etalii.adp #973, merged)

- [x] T001 [US1] `files: true` in `hosted/src/tools/adp/analysis-map/tools-kind.ts` and `hosted/src/tools/adp/data-geojson/tools-kind.ts`, so that the catalogue of a real workspace keeps their tools; `hosted/test/unit/real-files.test.ts` names the kinds that read real files [FR-001, FR-014]
- [x] T002 [US2] Test first, then what a tool writes to a real file in `hosted/src/storage/stores/content.ts`: `JSON.stringify(document, null, 2)` and a line end, over the version the document was read as, and what was written is what is held; the showcase writes as it did. `hosted/test/unit/real-tools.test.ts`, "what a tool writes one right after the other lands each on the one before, as the lines that changed, and Undo takes it back" [FR-004, FR-005, FR-006, SC-003]
- [x] T003 [US2] Test first, then a tool's write as a command of its own in `hosted/workspace/stores/content.ts`, where a text that is typed stays one command with what was typed before it; the same test, which takes three changes back with three times Undo [FR-003, FR-008]
- [x] T004 [US4] Test first, then a document a tool shows held while its file is read again, read once more when it changed meanwhile, and the first change a page is told of taken as no gap, in `hosted/src/storage/stores/content.ts`. `hosted/test/unit/real-tools.test.ts`, "a document that changes again while it is read again goes on showing, and ends as what the file holds" [FR-002, FR-010]
- [x] T005 [US4] Test first, then a file that is not JSON as the error "A file its tool cannot read" in `hosted/workspace/project.ts`, with "Open as Text" on its row (`hosted/workspace/stores/status.ts`), the tool's own write refused and the write as text let through (`hosted/workspace/stores/content.ts`), the tool saying that it cannot read the file in place of an empty document (`hosted/src/ide/tools/shared.ts`, `shared.tsx`), and the file opened as text beside its item (`hosted/src/ide/open.ts`). `hosted/test/unit/real-tools.test.ts`, "a file its tool cannot read is an error that names it, shows as no document, is not written by its tool and is repaired as text" [FR-011, FR-012]
- [x] T006 [US3] `hosted/test/e2e/maps.mjs` in `npm run test:workspace`, in a browser on a clone of the Atlas example: a map view draws its layers while the level of its data is closed, a colour changed in the Properties is one line of the map's file, the map is never gone meanwhile, Undo leaves the clone as it was, a value typed in the table is one line of the data's file and shows on the open map within a second, as a change in a terminal does, and a map whose file is cut short is repaired as text [FR-007, FR-009, FR-010, SC-002]
- [x] T007 `hosted/README.md`: the row "Opens a map view and its GeoJSON data in their tools" and the two test files; the showcase compared with the stable state, 0 differences [FR-013]

## Phase 2: The mind map, the Wardley map, and the shape of a file (pull request B)

### What every story needs

- [ ] T008 [P] Test first, then `hosted/src/tools/adp/knowledge-mind-map/tools-reads.ts`: one function that takes what was parsed and answers what keeps the tool from reading it, or nothing. The contract, section 2: `root` "**MUST** be there"; of a node `text` "A string, **MUST** be there", `note` and `link` strings where they are there, `children` "A list of nodes". The answer names the first member that is wrong by its path, as `root.children[2].text is not a text` [FR-011, FR-012]
- [ ] T009 [P] Test first, then `hosted/src/tools/adp/knowledge-wardley-map/tools-reads.ts`. The contract, section 3: `components` and `needs` "**MUST** be there"; of a component `name` a string, `visibility` and `evolution` "A number from 0 to 1", `evolving` the same where it is there, `user` `true` or `false`; of `needs` "Each number **MUST** be the place of a component in `components`, counted from 0" [FR-011, FR-012]
- [ ] T010 [P] Test first, then `hosted/src/tools/adp/analysis-map/tools-reads.ts`. The contract, section 4: `layers` "**MUST** be there"; of a layer `name` and `colour` strings that "**MUST** be there", `data` and `filter` strings, `hidden` and `labels` `true` or `false`; `at` "A pair of numbers", `zoom` a number, `shows` `"map"` or `"table"` [FR-011, FR-012]
- [ ] T011 [P] Test first, then `hosted/src/tools/adp/data-geojson/tools-reads.ts`. The contract, section 5: `type` is `"FeatureCollection"`, `features` a list; of a feature `type` is `"Feature"`, `id` a string, `geometry` with `type` "one of `"Point"`, `"LineString"` and `"Polygon"`" and the coordinates that type has, `properties` "An object whose values are strings, numbers, `true` or `false`" [FR-011, FR-012]
- [ ] T012 `hosted/src/tools/adp/tools-reads.ts`, which gathers the four by the name of their kind as `tools-starters.ts` gathers the starters, and `hosted/test/unit/tools.test.ts`, which names the files of a tool's folder: a kind with `files: true` whose tool is not the text editor has a `tools-reads.ts`. A unit test holds every example file of the four kinds and every starter to its function, and to the layout of the contract's section 1, byte for byte [FR-005, FR-006, SC-003]
- [ ] T013 Test first, then `hosted/workspace/project.ts`: a file of a kind whose tool reads real files is the error "A file its tool cannot read" when it is empty, is not JSON, or is JSON that its `tools-reads.ts` refuses, each with its own words after the file's name; this replaces #973's "a file that holds nothing is no error". `hosted/test/unit/real-tools.test.ts` tries the three on each of the four kinds, and the repair as text of each [FR-011, FR-012, SC-005]

### User Story 1: a map looks as it does in the showcase (P1)

- [ ] T014 [US1] Test first, then `files: true` in `hosted/src/tools/adp/knowledge-mind-map/tools-kind.ts` and `hosted/src/tools/adp/knowledge-wardley-map/tools-kind.ts`; `hosted/test/unit/real-files.test.ts` and `real-tools.test.ts` name the four kinds, on a clone of `examples/smart-charging-strategy` for these two [FR-001, FR-014]
- [ ] T015 [US1] `hosted/test/e2e/maps.mjs`: "Charging options" opens as the mind map with its central topic and branches, and "Charging value chain" as the Wardley map with its components and needs, each with its toolbar and Toolbox, and none as text; a link of a branch or a component leads to the item it names [FR-001, FR-002, FR-003]

### User Story 2: what is changed in a map is kept in its file (P1)

- [ ] T016 [US2] `hosted/test/e2e/maps.mjs`, the mind map: a branch added from the Toolbox, a text and a note typed in the Properties, a branch removed; after each the file holds it within a second, `git status` names that file alone and `git diff` the lines of that branch; Undo takes each back [FR-003, FR-004, FR-006, FR-007, FR-008, SC-002, SC-003]
- [ ] T017 [US2] `hosted/test/e2e/maps.mjs`, the Wardley map: a component and a user added, a name, an evolution and "evolving to" set in the Properties, a need added and removed, a component moved on the map and removed, with the needs that named it; the same is held of the file, of git and of Undo [FR-003, FR-004, FR-006, FR-007, FR-008, SC-002, SC-003]
- [ ] T018 [US2] `hosted/test/e2e/maps.mjs`, the map view and the GeoJSON data, beyond what T006 tries: a layer added, renamed, given data, a filter and labels, hidden, moved up and down and removed, the map shown as a table, and a point, a line and an area added to the data, a value and a name typed, and a feature removed [FR-003, FR-004, FR-007, SC-002]
- [ ] T019 [US2] `hosted/test/e2e/maps.mjs`: the program is stopped and started again on the same clone, and each of the four documents shows what was changed; a change that was typed and not left is not lost when the tab or the window is closed [FR-007, SC-002]
- [ ] T020 [US2] Test first in `hosted/test/unit/real-tools.test.ts`, then what it brings out: a new mind map, Wardley map, map view and GeoJSON data added to a level each get a file with their starter, laid out as the contract's section 1 says, and the level's `.adp` names it; a map is renamed, moved to another level and deleted, with its file and the `.adp` changed together and its layers still finding their data after the data is renamed and moved [FR-008, FR-009, FR-015]
- [ ] T021 [US2] Test first in `hosted/test/unit/real-tools.test.ts`, then what it brings out: two pages hold one map open; a change in one shows in the other, and a change the second makes on the document as it was before is refused with a reason, with neither version lost and the document read again [FR-008]

### User Story 3: a map view finds its data (P1)

- [ ] T022 [US3] `hosted/test/e2e/maps.mjs`: each of the four map views of the Atlas example draws every layer the showcase draws, with the level "Map data" never opened; the Properties of a layer offer the five GeoJSON documents of the project and no other item, and choosing another draws it [FR-009]
- [ ] T023 [US3] Test first in `hosted/test/unit/real-tools.test.ts`, then what it brings out: a layer whose data is deleted, and one whose data's file cannot be read, draw nothing, the map itself is no error, and the data's file is the error in the Problems [FR-009, FR-011]

### User Story 4: a map follows its file, and a file it cannot read is an error (P2)

- [ ] T024 [US4] Test first, then a file that is read-only on disk in `hosted/workspace/stores/content.ts`: the document is read with the reason, a write is refused with code `read-only` and nothing written, the tool is locked (`hosted/src/ide/tools/shared.ts`) and the reason shows where the reason of linked content shows; the same holds for a text in the text editor. `hosted/test/unit/real-tools.test.ts` and `hosted/test/unit/real-write.test.ts` [FR-011]
- [ ] T025 [US4] `hosted/test/e2e/maps.mjs`, "cannot read": a mind map left empty, cut short and as JSON that is not a mind map is each a row in the Problems that names the file and what is wrong, shows no document, and is repaired as text; a map whose file holds conflict markers is the conflict of spec 096 and is resolved as one; a map whose file is gone is the error spec 096 gives a missing file [FR-011, FR-012, SC-005]

### The delivery of phase 2

- [ ] T026 `hosted/README.md`: the row of the tools on real files names the four kinds, the empty file and the shape as errors, the file that is read-only on disk, and `tools-reads.ts` among the files of a tool's folder; `hosted/project-format.md` is left as it is. Run `npm run check`, the unit tests, `npm run test:workspace`, the showcase's tests and the comparison with the stable state; open pull request B [FR-013, FR-014]

## Phase 3: Beside the showcase, and the record (pull request C)

- [ ] T027 [US1] `hosted/test/e2e/maps-same.mjs` (new, in `npm run test:workspace`): each of the eleven map and GeoJSON documents of the examples (two in Smart Charging Strategy, nine in Atlas Platform) is opened in the showcase and in a real workspace on a clone, with the tiles of the map answered by the test in both, and what the document area draws is compared element for element; it names each document and fails on a difference [FR-002, FR-013, SC-001]
- [ ] T028 [US4] `hosted/test/e2e/maps.mjs`, "from outside": a map's file is changed ten times as a terminal changes it and the open map is timed, within two seconds in at least nine and never more than five; a file broken on disk is in the Problems within two seconds [FR-010, SC-004, SC-005]
- [ ] T029 [P] [US2] `hosted/test/unit/real-tools.test.ts`: a mind map of three thousand branches is read, changed and written, and a call that reads the hierarchy is answered while it is; the times are written into the record [FR-007]
- [ ] T030 `specs/097-hosted-map-documents/record.md`: every requirement and success criterion traced to the files and the tests that show it, with two traces read back to their files; the scenarios of [quickstart.md](quickstart.md) run on Linux and once on Windows on Peter's computer, with the results as they were [SC-006]
- [ ] T031 `hosted/README.md`: the new test and the timings; the status of the specification; `python .github/scripts/thinkrail-specs.py`; run the checks; open pull request C and ask Peter to try the four documents on his clone [FR-013, SC-006]

## The user stories and their tasks

| Story | Tasks | Shown by |
| --- | --- | --- |
| 1. A map looks as it does in the showcase (P1) | T001, T014, T015, T027 | T027 |
| 2. What is changed in a map is kept in its file (P1) | T002, T003, T016 to T021, T029 | T016 to T019 |
| 3. A map view finds its data (P1) | T006, T022, T023 | T022 |
| 4. A map follows its file, and a file it cannot read is an error (P2) | T004, T005, T008 to T013, T024, T025, T028 | T025, T028 |

## Requirements and the tasks that claim them

Every requirement and every success criterion of the specification is claimed by at least one task above; the claims are the bracketed references at the end of each task.

| Requirement | Tasks |
| --- | --- |
| FR-001 | T001, T014, T015 |
| FR-002 | T004, T015, T027 |
| FR-003 | T003, T015 to T018 |
| FR-004 | T002, T016 to T018 |
| FR-005 | T002, T012 |
| FR-006 | T002, T012, T016, T017 |
| FR-007 | T006, T016 to T019, T029 |
| FR-008 | T003, T016, T017, T020, T021 |
| FR-009 | T006, T020, T022, T023 |
| FR-010 | T004, T006, T028 |
| FR-011 | T005, T008 to T011, T013, T023 to T025 |
| FR-012 | T005, T008 to T011, T013, T025 |
| FR-013 | T007, T026, T027, T031 |
| FR-014 | T001, T014, T026 |
| FR-015 | T020 |
| SC-001 | T027 |
| SC-002 | T006, T016 to T019 |
| SC-003 | T002, T012, T016, T017 |
| SC-004 | T028 |
| SC-005 | T013, T025, T028 |
| SC-006 | T030, T031 |

None is met by the shape of a document alone, so none is left without a task.

## How it is built

- **What is merged first.** Phase 1 is in `develop`: the map view and its data work on a clone today.
- **Then the shape of a file, before a second tool is switched on.** T008 to T013 make a file its tool cannot read an error for the four kinds; T014 switches the mind map and the Wardley map on only after that, so that neither is ever drawn from a file that is not one.
- **Then one story at a time**, each tried in a browser on a clone. T008 to T011 touch a folder each and can be written side by side; the tasks of `maps.mjs` are one file and are written in their order.
- **Where the runs go**: the checks and the tests run in the Build workflow's `hosted-experiment` job. The run on Windows (T030) is on Peter's computer.
