# Tasks: The Causal Loop Diagram Run from Its Description in the Desktop Host

**Input**: [desktop-cld-from-description.spec.md](desktop-cld-from-description.spec.md), [plan.md](plan.md), [research.md](research.md)

**Tests**: written first and seen failing, as desktop principle IV asks. Paths start with the repository they are in; `desktop` is `etalii.adp.ide.desktop`.

**Format**: `[ID] [P?] [Story] Description`. A task is ticked only once the pull request it landed in has merged.

## Phase 1: Two tools for one tool type (pull request A)

- [x] T001 [US3] Test first, then `DiagramTools` holding a described tool for an origin beside the original: a loader by origin, the origins switched to it, a slot for each tool, `get` giving the described tool for a switched origin and the original otherwise, and a tool already given staying what it was when the switch changes, in `desktop/crates/adp-diagram/src/tool.rs` (R1) [FR-001, FR-004]
- [x] T002 [US3] Test first, then the fall-back: a loader that fails gives the original tool and the reason, in `desktop/crates/adp-diagram/src/tool.rs` (R6) [FR-011]
- [x] T003 [P] [US1] Test first, then the state folder's `settings.json` with the origins switched to their described tool, absent and unreadable both read as none, in `desktop/crates/adp-core/src/state.rs` (R2) [FR-001]
- [x] T004 [US1] Test first, then the loader for `systems/causal-loop-diagram` from the delivered description and `runtime_host()`, registered in `DiagramHost::with_vendor` and `ProjectDiagrams`, the switched origins read from the settings, in `desktop/crates/adp-shell/src/canvas/mod.rs` and `project_diagrams.rs`; a description that loads with a missing capability counts as failing (R1, R6) [FR-002, FR-011]
- [x] T005 [US3] Test first: with the choice off, every causal loop example opens with the same tool, scene and bytes as before, and every other tool type's examples open as before whatever the choice is, in `desktop/crates/adp-shell/src/canvas/tests/` (R7) [FR-003, FR-004, SC-003]
- [x] T006 [US1] Test first: with the choice on, each causal loop example opens with the described tool and shows the elements and findings the original shows, and opening and closing it leaves its folder byte for byte, in `desktop/crates/adp-shell/src/canvas/tests/` [FR-002, FR-006]
- [x] T007 Run fmt, clippy, the tests, `atd record --check` and the sync check; open pull request A naming this folder and the etalii.adp commit; turn on auto-merge

## Phase 2: The choice and the mark (pull request B)

- [x] T008 [US1] Test first, then the ribbon's contextual entry on a causal loop diagram that shows and switches the choice, saved to the settings, applying from the next opening, with its role, name and state for accessibility, in `desktop/crates/adp-shell/src/ribbon.rs` and `shell.rs` (R2) [FR-001]
- [x] T009 [US1] Test first, then the mark on the tab of a diagram opened with a described tool, with its tooltip and accessible name, and none on the original's, in `desktop/crates/adp-shell/src/shell.rs` (R3) [FR-012]
- [x] T010 [US3] Test first, then the notice on a tab that fell back to the original, shown once with the reason, in `desktop/crates/adp-shell/src/shell.rs` (R6) [FR-011]
- [x] T011 Run the checks; open pull request B; turn on auto-merge

## Phase 3: The comparisons and the record (pull request C)

- [x] T012 [US2] Test first: the parity scripts of `systems/causal-loop-diagram` run through the shell's host with the described tool against their goldens, every write byte for byte, undo and redo included, in `desktop/crates/adp-shell/tests/` (R5) [FR-007, FR-008, SC-002]
- [x] T013 [US2] Test first: the toolbox, every element's context menu and every element's property rows derived from both tools over every example, compared entry by entry with their labels, in `desktop/crates/adp-shell/tests/` (R5) [FR-007, SC-005]
- [x] T014 [P] [US2] Test first: the canvas harness's causal loop scenario run with the described tool, expecting the bytes and scene the original gives, in `desktop/crates/adp-shell/src/canvas/tests/causal_loop.rs` (R5) [FR-006, FR-009]
- [x] T015 [P] [US1] Test first: each example drawn by both tools in the light and the dark theme, compared, in `desktop/crates/adp-shell/src/canvas/tests/themes.rs` (R4, R5) [FR-006]
- [x] T016 [US3] Test first: a diagram edited alternately with the two tools over twenty edits, each tool opening what the other wrote with no finding the edits do not call for, in `desktop/crates/adp-shell/tests/` [FR-005, SC-004]
- [x] T017 [US2] Test first: the flow page export, a link to an element, the hierarchy's entry and search give the same with either tool, in `desktop/crates/adp-shell/tests/` (R4) [FR-010]
- [x] T018 [US4] Close what T012 to T017 show that is the description's to close, each change to `etalii.adp/definitions/diagrams/causal-loop-diagram.atd` through its own pull request and vendored; close what is the runtime's and small; list every difference left open in its test by name with its reason [FR-013]
- [x] T019 [US4] Measure the first and a later opening of the largest example with each tool, and an edit's time to its new drawing (R9) [SC-006]
- [x] T020 [US4] Write `etalii.adp/specs/094-desktop-cld-from-description/record.md`: one row per part of the tool as same or differing, each difference with what was expected, what happened and whether the description, the runtime or a language closes it, and the timings (R8) [FR-013, SC-005, SC-006]
- [x] T021 Run the checks; open pull request C; turn on auto-merge

## Phase 4: By hand, and the ticks

- [ ] T022 [US1] A session on the Mac mini with the described tool turned on: open a diagram, add, link, rename in place, drag, let it arrange itself, undo, switch back; time a new person's first minute (SC-001); add what only a person sees to the record [FR-009, SC-001]
- [ ] T023 Trace every FR and SC to the files and tests that satisfy it, record it here, and tick this feature in etalii.adp

## Coverage

FR-001 (T001, T003, T008), FR-002 (T004, T006), FR-003 (T005), FR-004 (T001, T005), FR-005 (T016), FR-006 (T006, T014, T015), FR-007 (T012, T013), FR-008 (T012), FR-009 (T014, T022), FR-010 (T017), FR-011 (T002, T004, T010), FR-012 (T009), FR-013 (T018, T020). SC-001 (T022), SC-002 (T012), SC-003 (T005), SC-004 (T016), SC-005 (T013, T020), SC-006 (T019, T020).

## Trace

Recorded on 2026-11-30, with desktop pull requests 224, 225 and 226 merged. Paths are in `etalii.adp.ide.desktop`.

| Requirement | Satisfied by | Tests |
|-------------|--------------|-------|
| FR-001 | `DiagramTools::switch` (`crates/adp-diagram/src/tool.rs`), `Settings` (`crates/adp-core/src/state.rs`), the ribbon's Run from description (`crates/adp-shell/src/ribbon.rs`, `shell.rs`) | `described_tools.rs`, `state.rs` settings tests, `a_causal_loop_diagram_is_switched_to_its_described_tool_from_the_ribbon_and_marked_on_its_tab` |
| FR-002 | `described_tool` (`crates/adp-shell/src/canvas/mod.rs`) | `canvas/tests/described.rs`: the delivered description gives a tool; every example opens with it |
| FR-003, FR-004, SC-003 | The original's slot in `DiagramTools`, untouched module and `.dis` | `with_the_choice_off_every_example_opens_with_the_original`, `another_tool_types_examples_open_as_before_whatever_the_choice_is`, `the_original_is_given_until_the_origin_is_switched` |
| FR-005, SC-004 | The described tool's binding | `a_diagram_edited_by_the_two_tools_in_turn_is_the_one_the_original_alone_gives` |
| FR-006 | The ATD runtime | The elements, findings and untouched folder of every example; the scene in both themes |
| FR-007, FR-008, SC-002, SC-005 | The ATD runtime, `adp_parity::replay_with` | `the_parity_scripts_replay_with_the_described_tool_to_their_goldens`, `the_toolbox_the_menus_and_the_property_rows_are_the_same_from_both_tools` |
| FR-009 | The ATD runtime on the canvas | `the_canvas_scenario_gives_the_same_scene_and_bytes_with_the_described_tool`; the session by hand (T022) is open |
| FR-010 | `Shell::active_exports` by tool type | `the_flow_page_export_gives_the_same_page_with_either_tool`, `the_elements_a_link_may_name_are_the_same_with_either_tool` |
| FR-011 | `DiagramTools::fell_back`, the shell's notice | `a_described_tool_that_cannot_be_built_gives_the_original_and_says_why`, `a_described_tool_that_cannot_be_built_opens_the_original_and_says_why_once` |
| FR-012 | The tab's mark (`DESCRIBED_MARK`) | The ribbon test above |
| FR-013, SC-005, SC-006 | `record.md` | `timings_of_the_two_tools` (a measurement) |
| SC-001 | | Open: the session by hand (T022) |
