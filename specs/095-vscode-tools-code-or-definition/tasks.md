# Tasks: A Code or Definition Choice per Tool in the Visual Studio Code Host

**Input**: [vscode-tools-code-or-definition.spec.md](vscode-tools-code-or-definition.spec.md), [plan.md](plan.md), [research.md](research.md), [contracts/described-tool.md](contracts/described-tool.md)

**Tests**: written first and seen failing. Paths start with the repository they are in; `vscode` is `etalii.adp.ide.vscode`, `desktop` is `etalii.adp.ide.desktop`.

**Format**: `[ID] [P?] [Story] Description`. A task is ticked only once the pull request it landed in has merged.

## Phase 1: The settings page (vscode, pull request A)

- [x] T001 [US1] Test first, then `sync-definitions` writing the Tools configuration of `package.json` from the folders of `definitions/`: one property `adp.tools.<name>` per tool, an enumeration of Code and Definition with a description of each, default Code; a tool not in `definitions/described.json` with Code alone and the sentence that says why; `--check` holding it, in `vscode/scripts/sync-definitions.mjs` and `vscode/test/scripts/` (R6) [FR-001 to FR-005]
- [x] T002 [US1] `vscode/definitions/described.json`, empty, and the manifest written by T001: twelve settings, each unchangeable (R7) [FR-003, FR-005]
- [x] T003 [US4] Test first, then the setting read for a document as it opens, in its scope, a refused value and Definition for a tool that cannot offer it read as Code, in `vscode/src/extension/toolVersions.ts` (R6) [FR-005, FR-006]
- [x] T004 [US1] Test first, in a real Visual Studio Code: the twelve settings are there under ADP, Tools, each at Code, and every existing test passes, in `vscode/test/vscode/` [FR-001, FR-002, SC-002, SC-003]
- [x] T005 `README.md`, `docs/tools.md` and `CHANGELOG.md` say where the choice is and what it means; run the checks; open pull request A; turn on auto-merge

## Phase 2: The runtime's calls (desktop, pull requests B and C)

- [x] T006 [US2] Test first, then the crate `desktop/crates/adp-atd-host`: a described tool loaded from a description's files with what it is and which capabilities are missing, and a document's findings, toolbox, rows and actions from its text, as the contract's JSON, over the causal loop diagram's examples (R3) [FR-008]
- [x] T007 [US3] Test first, then `edit`: every kind of request of the contract answered with splices, a refusal, a confirmation or a question, the same request made again with its answer, and nothing kept between requests, over the causal loop diagram's parity scripts (R3) [FR-008, FR-012]
- [x] T008 [US2] Test first, then `view`: the runtime's scene in the shape the webview draws, nodes with their boxes, shapes, parts, labels and what may be done to them, edges with their ends, routes and labels, mapped by owner and role and naming no tool type (R3) [FR-008, FR-012]
- [x] T009 [P] The capabilities each of vscode's twelve descriptions requires against what the WebAssembly provides, as a table in `etalii.adp/specs/095-vscode-tools-code-or-definition/record.md`; a test in `desktop/crates/adp-atd-host/tests/` that holds it (R4) [FR-005, FR-010]
- [x] T010 [US2] The calls exported from the WebAssembly in `desktop/crates/adp-atd-lsp/src/transport.rs`, and `desktop/crates/adp-atd-lsp/tests/wasm/host.mjs` running them on Node against what the native crate answers, in the Build workflow (R3) [FR-008]
- [x] T011 Run the checks; open pull requests B (T006, T007, T009) and C (T008, T010); turn on auto-merge
- [x] T012 Ask Peter for the release `atd-v0.3.0` of desktop; once it is made, `vscode/vendor/atd-lsp.lock` names it (R12)

## Phase 3: The first Definition version (vscode, pull requests D and E)

- [x] T013 [US2] Test first, then `sync-definitions` copying each tool's description, its parts and grammar files, into `definitions/<tool>/` with their record (R7) [FR-009]
- [x] T014 [US2] Test first, then the Definition version of a tool type over an interface to the runtime, in `vscode/src/core/described/`: what a person sees and does from the description, what says whose a file is and what is read of it from outside from the Code version (R2, R5); `test/core/tool/words.test.ts` reads the folder too [FR-008, FR-010, FR-011]
- [x] T015 [US2] Test first, then the WebAssembly loaded in the extension host, `vscode/src/extension/describedRuntime.ts`, and none when `vendor/atd-lsp` is missing (R2, R10) [FR-008, FR-016]
- [x] T016 [US4] Test first, then the frame handed the version the setting names as a document opens, an open editor left as it is when the setting changes, and the fall-back with its message, in `vscode/src/extension/toolEditor.ts`, `extension.ts` and `toolVersions.ts` (R6, R10) [FR-006, FR-013, FR-016]
- [x] T017 [US2] Test first, then which version has a file open, shown at its editor and in the ADP views, with an accessible name (R9) [FR-007]
- [x] T018 [US5] Test first, then the comparisons of `vscode/test/core/described/versions.test.ts` for every tool in `described.json`: findings, toolbox, actions, rows, the scene's elements, opening without an edit, the tool's script of edits with undo, twenty edits by the two versions in turn, and the listed differences held both ways (R8) [FR-012, FR-014, FR-015, FR-018, SC-004 to SC-006]
- [x] T019 [US2] The causal loop diagram delivered: its script of edits, its listed differences, its entry in `described.json`, its setting changeable; what the comparisons show closed where it is the description's or the runtime's and small, the rest listed [FR-008, FR-012]
- [x] T020 [US2] Test first, in a real Visual Studio Code: a `.cld` set to Definition opens, an edit is one undo step, Problems shows its findings, and a file only looked at is not modified, in `vscode/test/vscode/` [FR-011, FR-015]
- [x] T021 [US5] `etalii.adp/specs/095-vscode-tools-code-or-definition/record.md` begun: the causal loop diagram's rows, differences and timings [FR-017, SC-008]
- [x] T022 Run the checks; open pull requests D (T013 to T017) and E (T018 to T020); turn on auto-merge; ask Peter to try it

## Phase 4: The other diagrams (vscode, one pull request each)

Each task is the tool's script of edits, its comparisons passing or listed, its entry in `described.json`, its part of the record, and what it needs of the description (in etalii.adp) or the runtime (in desktop, with a release).

- [x] T023 [P] [US2] Dependency graph
- [ ] T024 [P] [US2] Timeline diagram
- [ ] T025 [P] [US2] Mind map
- [ ] T026 [P] [US2] Gartner hype cycle graph
- [ ] T027 [P] [US2] Agent Behavior Modelling
- [ ] T028 [P] [US2] Agent activity diagram
- [ ] T029 [P] [US2] Value stream map, and SLO map

## Phase 5: The three designer tools

- [ ] T030 Research, written into `research.md`: what the runtime must answer for a table, a page of boxes and a page of sections, against what `TableView`, `HierarchyView` and `SectionsView` hold, and the contract extended (R11)
- [ ] T031 [US2] Knowledge: the runtime's part in desktop, then as a diagram's task
- [ ] T032 [US2] Hierarchical Requirement Designer: likewise
- [ ] T033 [US2] Post-incident review designer: likewise

## Phase 6: The record, by hand, and the ticks

- [ ] T034 [US5] The record completed: every tool, every part as same or differing, every difference classified, the timings [FR-017, SC-007, SC-008]
- [ ] T035 [US1] A session by hand in Visual Studio Code: find a tool's setting without instructions (SC-001), set three tools to Definition, work in each, set them back [SC-001]
- [ ] T036 Trace every FR and SC to the files and tests that satisfy it, record it here, and tick this feature in etalii.adp

## Coverage

FR-001, FR-002 (T001, T004), FR-003, FR-004 (T001, T002), FR-005 (T001 to T003, T009), FR-006 (T003, T016), FR-007 (T017), FR-008 (T006 to T008, T010, T014, T015, T019, T023 to T033), FR-009 (T013), FR-010 (T009, T014), FR-011 (T014, T020), FR-012 (T007, T008, T018, T019), FR-013 (T004, T016), FR-014, FR-015 (T018, T020), FR-016 (T015, T016), FR-017 (T021, T034), FR-018 (T018). SC-001 (T035), SC-002 (T004, T034), SC-003 (T004), SC-004 to SC-006 (T018), SC-007 (T034), SC-008 (T021, T034).
