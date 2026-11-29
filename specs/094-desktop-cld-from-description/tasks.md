# Tasks: The Causal Loop Diagram Run from Its Description in the Desktop Host

**Input**: [desktop-cld-from-description.spec.md](desktop-cld-from-description.spec.md), [plan.md](plan.md), [research.md](research.md)

**Tests**: written first and seen failing, as desktop principle IV asks. Paths start with the repository they are in; `desktop` is `etalii.adp.ide.desktop`.

**Format**: `[ID] [P?] [Story] Description`. A task is ticked only once the pull request it landed in has merged.

## Phase 1: Two tools for one tool type (pull request A)

- [ ] T001 [US3] Test first, then `DiagramTools` holding a described tool for an origin beside the original: a loader by origin, the origins switched to it, a slot for each tool, `get` giving the described tool for a switched origin and the original otherwise, and a tool already given staying what it was when the switch changes, in `desktop/crates/adp-diagram/src/tool.rs` (R1) [FR-001, FR-004]
- [ ] T002 [US3] Test first, then the fall-back: a loader that fails gives the original tool and the reason, in `desktop/crates/adp-diagram/src/tool.rs` (R6) [FR-011]
- [ ] T003 [P] [US1] Test first, then the state folder's `settings.json` with the origins switched to their described tool, absent and unreadable both read as none, in `desktop/crates/adp-core/src/state.rs` (R2) [FR-001]
- [ ] T004 [US1] Test first, then the loader for `systems/causal-loop-diagram` from the delivered description and `runtime_host()`, registered in `DiagramHost::with_vendor` and `ProjectDiagrams`, the switched origins read from the settings, in `desktop/crates/adp-shell/src/canvas/mod.rs` and `project_diagrams.rs`; a description that loads with a missing capability counts as failing (R1, R6) [FR-002, FR-011]
- [ ] T005 [US3] Test first: with the choice off, every causal loop example opens with the same tool, scene and bytes as before, and every other tool type's examples open as before whatever the choice is, in `desktop/crates/adp-shell/src/canvas/tests/` (R7) [FR-003, FR-004, SC-003]
- [ ] T006 [US1] Test first: with the choice on, each causal loop example opens with the described tool and shows the elements and findings the original shows, and opening and closing it leaves its folder byte for byte, in `desktop/crates/adp-shell/src/canvas/tests/` [FR-002, FR-006]
- [ ] T007 Run fmt, clippy, the tests, `atd record --check` and the sync check; open pull request A naming this folder and the etalii.adp commit; turn on auto-merge

## Phase 2: The choice and the mark (pull request B)

- [ ] T008 [US1] Test first, then the ribbon's contextual entry on a causal loop diagram that shows and switches the choice, saved to the settings, applying from the next opening, with its role, name and state for accessibility, in `desktop/crates/adp-shell/src/ribbon.rs` and `shell.rs` (R2) [FR-001]
- [ ] T009 [US1] Test first, then the mark on the tab of a diagram opened with a described tool, with its tooltip and accessible name, and none on the original's, in `desktop/crates/adp-shell/src/shell.rs` (R3) [FR-012]
- [ ] T010 [US3] Test first, then the notice on a tab that fell back to the original, shown once with the reason, in `desktop/crates/adp-shell/src/shell.rs` (R6) [FR-011]
- [ ] T011 Run the checks; open pull request B; turn on auto-merge

## Phase 3: The comparisons and the record (pull request C)

- [ ] T012 [US2] Test first: the parity scripts of `systems/causal-loop-diagram` run through the shell's host with the described tool against their goldens, every write byte for byte, undo and redo included, in `desktop/crates/adp-shell/tests/` (R5) [FR-007, FR-008, SC-002]
- [ ] T013 [US2] Test first: the toolbox, every element's context menu and every element's property rows derived from both tools over every example, compared entry by entry with their labels, in `desktop/crates/adp-shell/tests/` (R5) [FR-007, SC-005]
- [ ] T014 [P] [US2] Test first: the canvas harness's causal loop scenario run with the described tool, expecting the bytes and scene the original gives, in `desktop/crates/adp-shell/src/canvas/tests/causal_loop.rs` (R5) [FR-006, FR-009]
- [ ] T015 [P] [US1] Test first: each example drawn by both tools in the light and the dark theme, compared, in `desktop/crates/adp-shell/src/canvas/tests/themes.rs` (R4, R5) [FR-006]
- [ ] T016 [US3] Test first: a diagram edited alternately with the two tools over twenty edits, each tool opening what the other wrote with no finding the edits do not call for, in `desktop/crates/adp-shell/tests/` [FR-005, SC-004]
- [ ] T017 [US2] Test first: the flow page export, a link to an element, the hierarchy's entry and search give the same with either tool, in `desktop/crates/adp-shell/tests/` (R4) [FR-010]
- [ ] T018 [US4] Close what T012 to T017 show that is the description's to close, each change to `etalii.adp/definitions/diagrams/causal-loop-diagram.atd` through its own pull request and vendored; close what is the runtime's and small; list every difference left open in its test by name with its reason [FR-013]
- [ ] T019 [US4] Measure the first and a later opening of the largest example with each tool, and an edit's time to its new drawing (R9) [SC-006]
- [ ] T020 [US4] Write `etalii.adp/specs/094-desktop-cld-from-description/record.md`: one row per part of the tool as same or differing, each difference with what was expected, what happened and whether the description, the runtime or a language closes it, and the timings (R8) [FR-013, SC-005, SC-006]
- [ ] T021 Run the checks; open pull request C; turn on auto-merge

## Phase 4: By hand, and the ticks

- [ ] T022 [US1] A session on the Mac mini with the described tool turned on: open a diagram, add, link, rename in place, drag, let it arrange itself, undo, switch back; time a new person's first minute (SC-001); add what only a person sees to the record [FR-009, SC-001]
- [ ] T023 Trace every FR and SC to the files and tests that satisfy it, record it here, and tick this feature in etalii.adp

## Coverage

FR-001 (T001, T003, T008), FR-002 (T004, T006), FR-003 (T005), FR-004 (T001, T005), FR-005 (T016), FR-006 (T006, T014, T015), FR-007 (T012, T013), FR-008 (T012), FR-009 (T014, T022), FR-010 (T017), FR-011 (T002, T004, T010), FR-012 (T009), FR-013 (T018, T020). SC-001 (T022), SC-002 (T012), SC-003 (T005), SC-004 (T016), SC-005 (T013, T020), SC-006 (T019, T020).
