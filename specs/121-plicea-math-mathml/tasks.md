# Tasks: The MathML Math Notation Designer

**Input**: [plicea-math-mathml.spec.md](plicea-math-mathml.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/mml-file.md](contracts/mml-file.md)

Paths are prefixed with their repository. A task is ticked only once the pull request that holds it is merged.

## Phase 1: The library (shared with spec 122)

- [x] T001 [US1] Create the library tool `etalii.adp.ide.plicea/src/tools/libraries/library-math/` (tool.ts, package.json, public.ts, docs/readme.md) with no kind (FR-060)
- [x] T002 [US5] Span-keeping XML reader, splices and indentation in `library-math/xml.ts` (FR-006, R4)
- [x] T003 [US1] Edit tree, paths and MathML presentation read and write in `library-math/formula.ts` (FR-007, FR-008, FR-061, R2)
- [x] T004 [US1] Symbols: commands, words, shortcuts and variants, palettes in `library-math/symbols.ts`, with a list a tool may extend (FR-015, FR-016, FR-035)
- [x] T005 [US1] Keyboard engine in `library-math/keys.ts`: build-up, commands with completion, shortcuts and Tab variants, placeholders, arrows, selection, structural growth, wraps (FR-013 to FR-021, FR-063)
- [x] T006 [US1] Linear text in `library-math/linear.ts` (FR-012, FR-021, FR-066a, R3)
- [x] T007 [US2] [US3] The sheet and its operations in `library-math/sheet.ts`: cards, steps, branches, frames, folds, labels and numbering, definitions and uses (FR-025 to FR-034, FR-050, FR-051, FR-064)
- [x] T008 [US1] [US3] The formula view and the sheet canvas in `library-math/client/` (formula.tsx/.ts, sheet.tsx/.ts, math.css): native MathML drawing, caret and selection geometry, chains aligned on the relation, branch lines, frames, folds, definition and use marks, tree and linear views (FR-010, FR-024, FR-025 to FR-034, R1)
- [x] T009 Tests of T002 to T007 in `library-math/tests/`

## Phase 2: The designer

- [x] T010 [US1] Tool folder `etalii.adp.ide.plicea/src/tools/external/science-math-mathml/` (tool.ts, document.ts, package.json, settings-schema.json, docs/readme.md), family Science, icon `sigma` in `src/tools/ide/ide-symbols/client/icons.ts`, `docs/kinds.md` (FR-001, FR-002, FR-005)
- [x] T011 [US1] `disk/starter.ts` with `newExampleFile` and `newEmptyFile` (FR-004)
- [x] T012 [US5] `format/read.ts` and `format/write.ts`: the `.mml` file to the sheet and back by splices of card rows; plain MathML files (FR-003, FR-006, FR-007, contracts/mml-file.md)
- [x] T013 [US1] [US2] [US3] `client/opened.ts(x)`: the designer on the sheet canvas, keys, context menus, Collaborate presence (FR-013 to FR-034, FR-044)
- [x] T014 [US4] `client/toolbox.ts(x)` and `client/properties.ts` (FR-035 to FR-037)
- [x] T015 [US5] `format/findings.ts` and `service/checks/checks.ts` (FR-038 to FR-042)
- [x] T016 [US6] `service/agent/agent.ts` and `meta.ts` (FR-045 to FR-047)
- [x] T017 [US6] `service/collaborate/collaborate.ts` and `service/items/items.ts` (FR-044, FR-048 to FR-050)
- [x] T018 Tests in `science-math-mathml/tests/`: format round trip byte for byte, edits, findings, agent, items, collaborate (SC-003, SC-005, SC-006) — items and Collaborate are held by the repository-wide tool tests (tool-interface, tools, agent-schemas) rather than tests of their own.
- [x] T019 [US7] Atlas Platform area Science in `etalii.adp.ide.plicea/examples/atlas-platform/science/` with Kinematics, Quadratic formula, Linear algebra and MathML from elsewhere; counts in `examples/examples.yaml` and the tests that count Atlas items (FR-055)
- [x] T020 Screenshot: `etalii.adp.ide.plicea/docs/screenshots/capture.mjs` entry, image and readme row (FR-053)

## Phase 3: Documentation

- [x] T021 akmeon.net: catalogue row (Notion Tools), screenshot mapping and note in `etalii.adp.ide.akmeon/scripts/refresh/procedures/config/screenshots.json` and `src/content/catalogue/screenshot-notes.json` (FR-053)
- [x] T022 akmeon.net: the tool's documentation page in `etalii.adp.ide.akmeon/` (FR-054) — the catalogue has no hand-written page per tool (akmeon src/content/catalogue/README.md): the page comes from the Notion row and the screenshot of T021.

## Dependencies

T001 to T009 before T010 to T020; T021 and T022 after T020. Spec 122 builds on T001 to T009.

Code merged in etalii.adp.ide.plicea PR 371 and etalii.adp.ide.akmeon PR 43 (2026-12-20).
