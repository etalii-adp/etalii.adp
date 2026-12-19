# Tasks: Jupyter Notebook Editor, a Tool in Plicea That Shows, Edits, Checks and Runs Jupyter Notebooks

**Input**: [plicea-jupyter-notebook.spec.md](plicea-jupyter-notebook.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `jn/` is `plicea/src/tools/external/science-computation-jupyter-notebook/`; `lj/` is `plicea/src/tools/libraries/library-jupyter/`; `io/` is `plicea/src/tools/ide/ide-io/`; `science/` is `plicea/examples/atlas-platform/science/`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: parts A to F are one pull request into `develop` of `etalii.adp.ide.plicea`, G and H a second, I a third, J and K a fourth; each with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; the ticks are a pull request here. Full test runs on the Mac mini or in the pull request's checks. Every tool change keeps its agent functions and collaboration in step (tool parity); every error goes to Problems and nowhere else; the file is checked on the backend whenever it changes; agent parameters are typed and asserted and never named `item`; no menu item ends in an ellipsis; tabs and dropdowns are the shared ones; shared and external libraries are tools the editor declares as dependencies; no tool code outside the tool folders and no generated gatherer; every id a base36 UUID.

## Phase 1: Setup (part A)

- [ ] T001 `jn/tool.ts` with kind `{ name: 'jupyter-notebook', called: 'science-computation-jupyter-notebook', formerly: ['analysis-notebook'], label: 'Jupyter Notebook Editor', stored: '.ipynb', word: 'Editor', files: true, text: true }`, `at`, `needs` as plan.md; `document.ts`, `kind.ts`, `package.json`, `settings-schema.json`; icon and colour of the family Science in `plicea/src/tools/ide/ide-symbols/` (shared with specs 121 and 122) [FR-001, FR-002, FR-003]
- [ ] T002 Remove `plicea/src/tools/adp-users/analysis-notebook/`; its kind is read as the new one (`formerly`); `test/tools/removable.mjs`, checks and catalogue lists updated [FR-004]
- [ ] T003 [P] Add `ajv-draft-04` 1.0.0, `micromark-extension-math` 3.1.0, `mdast-util-math` 3.0.0 and `pyodide` 314.0.8 to `plicea/package.json` (exact versions), each used only inside its tool, their licences recorded [R2, R3, R5, R10]
- [ ] T004 `jn/disk/starter.ts`: `newExampleFile` (a Markdown cell and a Python code cell, nbformat 4.5, Python 3 kernelspec) and `newEmptyFile` (no cells), both valid against 4.5 [FR-006]

## Phase 2: Foundational (parts B and C; blocks every story)

- [ ] T005 Test first in `jn/tests/json.test.ts`: spans of every value and key, line and column, faults with their place, numbers and escapes kept [R1]
- [ ] T006 `jn/format/json.ts` [R1]
- [ ] T007 Test first in `jn/tests/round-trip.test.ts`: read and write without an edit is byte for byte for every notebook of the examples and of `jn/tests/corpus/` (50 public notebooks under permissive licences, of nbformat 4.0 to 4.5, with `jn/tests/corpus/PROVENANCE.md`) [FR-012, SC-001]
- [ ] T008 `jn/format/model.ts` and `write.ts` (splices; new values in nbformat's layout; source form kept) [FR-012, FR-017, data-model.md]
- [ ] T009 `jn/format/schemas/`: `nbformat.v4.0` to `v4.5.schema.json` unchanged from nbformat's repository at a release tag, its `LICENSE`, `PROVENANCE.md` with SHA-256 of each [FR-009, R2]
- [ ] T010 `jn/tests/invalid/*.ipynb` (one per kind of finding), `jn/tests/reference/validate.py` and its committed findings from `nbformat.validate` 5.10 [FR-018, R2]
- [ ] T011 Test first in `jn/tests/checks.test.ts`: Plicea's findings match the reference findings (count and JSON paths) for every invalid file, none for every valid one [FR-010, SC-003]
- [ ] T012 `jn/checks/validate.ts` (schema by version, Ajv draft-04, ids, readable JSON, `oneOf` narrowed) and `sentences.ts`; findings with cell, path, line, column and fix [FR-009, FR-010, FR-019]
- [ ] T013 `jn/format/upgrade.ts` and `ids.ts`: give missing ids, renew duplicate ids, upgrade 3 and 4.x to 4.5, each tested [FR-014, edge cases]
- [ ] T014 `jn/public.ts`: the reader, the checker and the schemas as the tool's public code [FR-016]
- [ ] T015 [P] CI job in `plicea/.github/workflows/build.yml` that runs `validate.py` with pip's nbformat and fails when the committed findings differ [FR-018]

## Phase 3: User Story 1, reading a notebook (P1), part D

**Goal**: an example notebook shows with its saved outputs, nothing runs. **Independent test**: quickstart steps 2 and 3.

- [ ] T016 [US1] `library-markdown`: math nodes as an option, drawn by a component the caller hands; test that `$a_1$` stays one formula [FR-022, FR-023, R3]
- [ ] T017 [US1] `jn/client/client.ts`, `view.ts`, `thumb.tsx`, `opened.ts`, `opened.tsx`, `view.css`, `cells.ts`, `cells.tsx`: the column of cells, prompts, Markdown with attachments and math (`library-math` `LoneFormula`), code coloured, raw cells, cells drawn in view only [FR-005, FR-020, FR-021, FR-022, FR-023, SC-002]
- [ ] T018 [US1] Test first in `jn/tests/outputs.test.ts`, then `jn/client/outputs.ts`, `outputs.tsx`, `ansi.ts`: every kind of FR-024, preference order, switch between kinds, ANSI and `\r` [FR-024]
- [ ] T019 [US1] `jn/client/sandbox.ts`: HTML in a sandboxed frame without scripts and with its own policy, SVG as an image, JavaScript and widgets as text with a line; page walk `notebook: sandbox` with a notebook built to try scripts and network (none runs, none is asked) [FR-025, SC-007]
- [ ] T020 [P] [US1] Collapse and expand of input and outputs from and into the notebook's fields; table of contents of the headings; kernel and language shown [FR-007, FR-026]
- [ ] T021 [US1] Light and dark: outputs with transparent images readable in both [FR-059]
- [ ] T022 [US1] Speed test `jn/tests/speed.test.ts`: 500 cells with 20 MB of outputs, first cells within 2 s on the reference machine [SC-002]

## Phase 4: User Story 2, findings in the Problems (P1)

**Goal**: what is wrong is listed with its place and fixed where certain. **Independent test**: quickstart step 6.

- [ ] T023 [US2] `jn/service/checks/checks.ts`: the checks on the service on every change of the file; the page's own check on every edit [FR-011]
- [ ] T024 [US2] Findings marked on their cells; picking one in Problems selects the cell; quick fixes in Problems; a file that is no JSON opens as a line with the text view editable [FR-014, FR-015, US2]
- [ ] T025 [US2] An edit that would make the schema refuse the notebook is refused with its reason in Problems [FR-013]

## Phase 5: User Story 3, editing (P1), part E

**Goal**: a person edits cells with the keys, the Toolbox and the Properties, each one step of Undo. **Independent test**: quickstart step 4 without running; SC-004 on every edit.

- [ ] T026 [US3] Test first in `jn/tests/edit.test.ts`, then `jn/format/edit.ts`: add, change source, change type, tags, hidden flags, metadata, move, split, merge, remove, clear outputs, each a splice that `checks` accepts [FR-033, FR-035, SC-004]
- [ ] T027 [US3] `jn/client/keys.ts`: command and edit mode and the keys of FR-028 through `keyScope`, shown in Settings > Keyboard; chords within 800 ms [FR-027, FR-028, R9]
- [ ] T028 [US3] Drag to reorder by the handle, alone or a selection; Move Up and Down [FR-029]
- [ ] T029 [P] [US3] `jn/client/toolbox.ts`: code, Markdown and raw cells, dragged between cells or chosen and placed [FR-030]
- [ ] T030 [P] [US3] `jn/client/properties.ts`: cell and notebook sheets with the shared editors, metadata as a tree [FR-031]
- [ ] T031 [US3] `jn/client/menus.ts`: the context menus of FR-032, no ellipsis [FR-032, FR-054]
- [ ] T032 [US3] Typing in a cell undone as typing is in Plicea's text editors; the text view and the editor in step [FR-033, edge cases]
- [ ] T033 [US3] Page walk `notebook: edit` over quickstart's editing steps, with the file checked by `checks` after each [SC-004]

## Phase 6: User Story 5, agent and collaboration (P2), part F

- [ ] T034 [US5] Test first in `jn/tests/agent.test.ts`, then `jn/service/agent/agent.ts` and `meta.ts`: the functions of contracts/agent.md, typed and asserted, `run_cells` only behind the setting "Let the agent run cells" (off) [FR-057, FR-058, SC-008]
- [ ] T035 [P] [US5] `jn/service/items/items.ts`: cells as items by id, Copy Link, a link opens the notebook at its cell [FR-055]
- [ ] T036 [P] [US5] `jn/service/collaborate/collaborate.ts` as text; test that two participants typing in different cells both land [FR-056]

## Phase 7: User Story 4, running (P2), parts G and H

**Goal**: a notebook runs with Python in the page in every host. **Independent test**: quickstart steps 4 and 5 in the online version.

- [ ] T037 [US4] `lj/tool.ts`, `package.json`, `public.ts`, `protocol.ts`, `kernel.ts` (contracts/kernel.md); test of the protocol client against a recorded exchange [FR-037, R4]
- [ ] T038 [US4] `jn/client/running.ts`, `picker.tsx`: the kernel picker by way, default choice of FR-040, the choice kept in the person's settings, status, `[*]`, run time, Interrupt, Restart, Shut Down; nothing runs on opening [FR-036, FR-038, FR-040, FR-041]
- [ ] T039 [US4] Run, Run All, Run Above, Run Below in order, stopping at the first error; each cell's outputs and count written when it ends as one step of Undo named for the cell; `clear_output` and `update_display_data` applied [FR-034, FR-051, FR-052]
- [ ] T040 [US4] `lj/pyodide/worker.ts`, `kernel.py`: Pyodide 314 in a worker; streams, results with MIME bundles, display, matplotlib figures, errors, `%pip`, `%matplotlib inline`; interrupt with a shared buffer or by restart; tested in Node [FR-042, FR-043, R5]
- [ ] T041 [US4] `lj/pyodide/assets.mjs`: the build copies Pyodide's files and the wheels of numpy, pandas, matplotlib and their dependencies (from the release archive, SHA-256 pinned, cached) into the built tool; `PROVENANCE.md`, `LICENSE-Pyodide` [FR-042, FR-062, R5, R10]
- [ ] T042 [US4] The project's files of the notebook's folder in the worker's file system; writing back only with "Let cells write files" on, as one step of Undo [FR-044]
- [ ] T043 [US4] In a collaboration, a run uses the runner's kernel alone; others see status and outputs [FR-050]
- [ ] T044 [US4] Page walk `notebook: run in the page` in the online version: the example runs to the end with the outputs it has saved (times and addresses aside), within SC-006's times [FR-062, FR-066, SC-006]

## Phase 8: User Story 4, Jupyter servers (P2), part I

- [ ] T045 [US4] Test first, then `io/service/public.ts` `processesOf(…).start` and `socketsOf(…).open` (contracts/core-faces.md), refused where not offered; `scripts/checks.mjs` keeps every other tool off `node:child_process` and sockets [FR-045, FR-049]
- [ ] T046 [US4] `jn/service/jupyter/local.ts`: find `jupyter`, start Jupyter Server on 127.0.0.1 with a token in `JUPYTER_TOKEN`, read its address, kernel specs, kernels in the notebook's folder, the channel to the page; stop on exit or ten minutes idle [FR-045, FR-046, R6]
- [ ] T047 [US4] `jn/service/jupyter/address.ts` and the picker's address and token, kept in the person's settings; the line naming `allow_origin` when the server refuses; the online version's policy for this feature [FR-047, R7]
- [ ] T048 [US4] A host instance offers no kernel on its server unless its processes are on [FR-048, R8]
- [ ] T049 [US4] CI job `notebook-jupyter`: `pip install jupyter_server ipykernel`, the program runs the example notebook with Jupyter on this computer, outputs compared [FR-037, FR-045]

## Phase 9: User Story 6 and the examples (P2), part J

- [ ] T050 [US6] `science/` area of the Atlas Platform example: `charging-load-analysis.ipynb` with Markdown, math, code, printed text, a table, a chart and an error cell, outputs saved from a real run; its data file and licence; `.adp` entries [FR-064, FR-065]
- [ ] T051 [US6] The Science area takes the MathML and OpenMath tools' kinds and holds their examples (made by specs 121 and 122's threads), and the notebook links to one of them [FR-067]
- [ ] T052 [US6] `data-analysis/notebooks/forecast-error-analysis.ipynb` made valid 4.5 and its entry's kind changed [FR-068]
- [ ] T053 [US6] Page walk `notebook: first use`: the online version, Science, open, change a cell, run it, Problems empty [FR-063, SC-005]

## Phase 10: Polish (part K)

- [ ] T054 `jn/docs/readme.md`: what it shows, edits and checks; per host, how a notebook runs and what each way needs; what the sandbox does not show; no commits, screenshots only illustrate [FR-008, FR-071, FR-072]
- [ ] T055 Screenshot `jn/docs/notebook.png` and `plicea/docs/screenshots/` by `capture.mjs` from the example [FR-069]
- [ ] T056 `etalii.adp.ide.akmeon`: catalogue row (Notion "Tools", origin `jupyter/notebook`), screenshot through the refresh procedure, documentation page; not on plicea.net [FR-070]
- [ ] T057 `record.md` in this folder: what was built, the differences, SC-001 to SC-008 [Plicea III]

## Dependencies

Setup → Foundational → US1 → US2 and US3 → US5; US4 (G, H) needs US1 and US3; part I needs G; part J needs Foundational and, for T051, specs 121 and 122's examples; Polish last. T016 needs `library-math` on `develop` (spec 121's pull request); until it is, math shows as its TeX text.
