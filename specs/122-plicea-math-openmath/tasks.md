# Tasks: OpenMath Designer, a Designer in Plicea That Writes the Meaning of Mathematics on an Infinite Canvas

**Input**: [plicea-math-openmath.spec.md](plicea-math-openmath.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `om/` is `plicea/src/tools/external/science-math-openmath/`; `lm/` is `plicea/src/tools/libraries/library-math/`; `sci/` is `plicea/examples/atlas-platform/science/`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: the parts of the plan go in pull requests into `develop` of `etalii.adp.ide.plicea` (A to E together, then F and G, then H and I), each with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; `lm/` changes wait for or build on spec 121's library pull request; the ticks are a pull request here. Every tool change keeps its agent functions and collaboration in step; every error goes to Problems and nowhere else; the file is checked on the backend whenever it changes; agent parameters are typed and asserted, none named `item`; no menu item ends in an ellipsis; tabs and dropdowns are the shared ones; the canvas uses the one mouse map; shared code only through `library-math`; no tool code outside the tool folders and no generated gatherer; `disk/starter.ts` exports `newExampleFile` and `newEmptyFile`.

## Phase 1: Setup

- [ ] T001 `om/tool.ts` with kind `{ name: 'openmath-sheet', called: 'science-math-openmath', label: 'OpenMath Designer', stored: '.omt', word: 'Designer', files: true, text: true }`, an icon and the colour of the family Science agreed with spec 121, `needs` as plan.md (`library-math` among them); `package.json`, `document.ts`, `settings-schema.json`; `tool-interface`, `kinds` and `removable` tests pass [FR-001, FR-002, FR-055]
- [ ] T002 [P] `om/cd/`: the 39 official `.ocd`, their `.sts` and the `.cdg` groups copied verbatim from github.com/OpenMath/CDs with `PROVENANCE.md` (commit, paths, SHA-256) and a check that they are unchanged; `om/cd/plicea_sheet1.ocd` [FR-004, FR-035, R5]

## Phase 2: Foundational (parts A to E)

- [ ] T003 Test first in `lm/tests/math-meaning.test.ts`: every OpenMath element read with its span and attributes, written back equal; ids; paths; a stream of objects [FR-002, FR-005]
- [ ] T004 `lm/meaning.ts`: the objects of data-model.md, read from the library's XML, written as XML, equality, walking, ids, references [FR-045, R2]
- [ ] T005 Test first in `om/tests/openmath-dictionaries.test.ts`, then `om/format/dictionaries.ts`: CDs and signatures read (role, description, arity), groups, a search over names and descriptions, the project's `.ocd` files added [FR-012, FR-030, FR-033]
- [ ] T006 Test first in `lm/tests/math-notation.test.ts`, then `lm/notation.ts`: object to edit tree and back by a table the designer passes; tokens carry `data-cd`/`data-name`; typed tokens resolved; empty places; ambiguity marks [FR-011, FR-013, FR-016, FR-017, R3]
- [ ] T007 `om/format/notations.ts`: the notation of every official symbol; a test over every symbol and the 348 CD examples: drawn by its own notation, object to tree to object equal [FR-027, FR-028, SC-001, SC-004]
- [ ] T008 [P] Test first, then `om/format/popcorn.ts`: grammar on `@etalii/lark`, reader and writer; the Popcorn shown on the CD pages for each example reads to the example's object [FR-007, FR-010, R6]
- [ ] T009 Test first in `om/tests/openmath-sheet.test.ts`, then `om/format/sheet.ts`: `.omt` to the library's sheet (canvas form, one object, a stream), changes written as splices, byte for byte without an edit [FR-003, FR-005, FR-006, FR-026, R2, R4]
- [ ] T010 `om/disk/starter.ts`: `newExampleFile` (one derivation) and `newEmptyFile` [FR-008]

## Phase 3: User Stories 1 to 3 (P1), part F

- [ ] T011 [US1] `om/client/`: client.ts, view.ts, opened.ts/opened.tsx on the library's `SheetPlane`; cards drawn by notation; typing with the library's keys, `\` completions from the CD index; empty canvas typing starts a card [FR-009, FR-012, FR-014, FR-015, FR-018, FR-019, FR-020]
- [ ] T012 [US1] Ambiguity marks drawn and switched in the Properties, remembered per document [FR-016]
- [ ] T013 [US2] Hover of symbols (CD, name, description) and of variables (binder and uses); foreign, bytes and error objects as marked boxes [FR-029, US2]
- [ ] T014 [US3] Steps with relation symbols and reasons, branches, frames, Make Definition and Put Definition Back by `OMR`, Show Tree with selection following [FR-021 to FR-024]
- [ ] T015 [US3] Context menu (New Step, Make Definition, Put Definition Back, Show Tree, Copy as Popcorn, Copy as LaTeX, Export); exports in `om/format/export.ts`: OpenMath JSON, Content MathML, LaTeX, SVG, PNG [FR-007, FR-034]
- [ ] T016 [US4] Toolbox: the CDs by group with a filter; double-click or drag adds [FR-030, US4]
- [ ] T017 [US5] Properties of the selected term (symbol picker of the same arity, variable rename where bound, number, binding, attributions, id) and of a step arrow [FR-031, FR-032, US5]
- [ ] T018 Page walks in `plicea/test/e2e/` for typing the definite integral, a step, a definition, the tree view and an export [SC-002, SC-005]

## Phase 4: User Stories 6 and 7, part G

- [ ] T019 [US6] `om/service/checks/`: XML and schema, references and ids, unknown CDs and symbols, arity by signature, empty places, variables bound twice, each to Problems with its formula [FR-051, FR-052]
- [ ] T020 [US6] `om/service/agent/agent.ts` and `meta.ts` as contracts/agent.md; a test rebuilds the example sheet from an empty one by the functions alone [FR-039 to FR-041, SC-006]
- [ ] T021 [US6] `om/service/collaborate/` and a with-collaborate test: two participants editing different formulas both land [FR-038, SC-007]
- [ ] T022 [US7] `om/service/items/`: formulas, steps and definitions as items with their ids for links; following a link selects [FR-042 to FR-044]
- [ ] T023 Undo: one step per edit, a typed word one step [FR-037]

## Phase 5: Examples and documentation, parts H and I

- [ ] T024 `sci/`: the OpenMath example sheet (formulas written for it) beside the MathML designer's; atlas counts in the e2e and agent tests [FR-058, FR-059, US8]
- [ ] T025 [P] `om/docs/readme.md` and the screenshot by `docs/screenshots/capture.mjs`, both themes; `plicea/docs/ide-page.md` entry [FR-049, FR-050]
- [ ] T026 akmeon.net: catalogue entry with the screenshot mapping and the tool's page (typing, symbols, steps, definitions, files); Notion Tools row [FR-048, FR-050]
- [ ] T027 `record.md`: SC-001 to SC-008, differences from the spec

## Record of the build

- Plicea [PR 372](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/372) carries parts A to I; Akmeon [PR 44](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/44) the catalogue row (Notion origin `openmath/math-notation`).
- Left for a later change: SVG and PNG export of a card; a tooltip naming a symbol on hover (the Properties show its meaning instead); marks for an ambiguous Popcorn reading; showing a reference by the name it points to.
- Beside the 39 official content dictionaries the Toolbox reads Plicea's own `plicea_sheet1` (sheet attributions and the empty place).
