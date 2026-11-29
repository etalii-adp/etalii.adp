# Implementation Plan: The Causal Loop Diagram Run from Its Description in the Desktop Host

**Branch**: `claude/project-thread-sf0ube-…` (the cloud session's harness names it in every repository) | **Date**: 2026-11-29 | **Spec**: [desktop-cld-from-description.spec.md](desktop-cld-from-description.spec.md)

**Input**: the specification, approved by Peter on 2026-11-29 (decision card "Approve as written").

## Summary

The desktop host already has both tools as the same kind of thing: the original causal loop diagram is a `DiagramTool` loaded from the catalogue with its module, and the runtime of spec 035 builds a `DiagramTool` from a tool description. The host only ever asks for the first. This feature lets the host's tool types hold a second, described tool for an origin and a set of origins switched to it, keeps that set in the host's state folder, offers the switch on the ribbon of a causal loop diagram, marks a tab opened with a described tool, and falls back to the original with a reason when the described tool cannot be built. The original tool's module and definition are not touched. The pilot then compares the two tools where the recorded cases do not reach, and writes down what it finds.

## Technical Context

- **Language**: Rust, in `etalii.adp.ide.desktop` (`desktop` below).
- **What changes in desktop**:
  - `crates/adp-diagram/src/tool.rs`: `DiagramTools` gains a loader of a described tool by origin, the origins switched to it, and a slot for each of the two tools (R1); `get` falls back with a reason (R6).
  - `crates/adp-core/src/state.rs`: the state folder's `settings.json` (R2).
  - `crates/adp-shell/src/canvas/mod.rs`, `project_diagrams.rs`: the loader for `systems/causal-loop-diagram`, made from the delivered description and `runtime_host()`; the set read from the settings (R1, R2).
  - `crates/adp-shell/src/ribbon.rs`, `shell.rs`: the contextual entry that switches the choice, the mark on a described tool's tab, the notice of a fall-back (R2, R3, R6).
  - `crates/adp-shell/src/canvas/tests/`, `crates/adp-shell/tests/`: the comparisons of R5 and the test of R7.
  - Whatever the comparisons show the runtime lacks that is small enough to close in the pilot; anything larger is recorded (FR-013).
- **What does not change**: `modules/diagrams/causal-loop-diagram/`, the catalogue's `causal-loop-diagram.dis` and binding, every existing test.
- **What changes in etalii.adp**: this plan, its research, tasks and record; the description `definitions/diagrams/causal-loop-diagram.atd` where the pilot finds it must change to match the original, each change through its own pull request and vendored with `tools/sync-etalii-adp.py`.
- **Tests**: written first and seen failing (desktop principle IV). The comparisons of R5 run both tools over the same examples and expect equality; where a difference is found and left open, the test lists it by name with its reason, as the validation tests of spec 035 do, so that it is held both ways.
- **Checks**: `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`, `cargo test --workspace`, `atd record --check`, `python tools/sync-etalii-adp.py --check`.
- **Constraints**: with the choice off, no behaviour changes (FR-003); a file never says which tool wrote it (FR-005); `adp-diagram` does not depend on the runtime (the core never depends on what is built on it).
- **Unknowns**: how the described tool does where no case looks (R5). That is what the pilot measures, so the plan fixes how it is measured and recorded, not the answer.

## Constitution Check

| etalii.adp principle | How this feature meets it |
|---|---|
| I. One source of truth | The described tool is the delivered description, nothing copied from it into code. |
| II. Implementable from the document alone | The pilot tests exactly this for one tool type, and records where it does not yet hold. |
| III. Precise normative language | A language changes only by Peter's choice, card by card; none is planned. |
| IV. Versioned specifications | A change to the description raises its version as every change does. |
| V. Simplicity | One loader and one set of origins; no settings page, no per-file choice. |

| desktop principle | How this feature meets it |
|---|---|
| I. Native platform citizenship | The mark and the ribbon entry carry their role, name and state for accessibility; colours from the theme only. |
| II. The text file is the source of truth | Both tools write through FBL splices; SC-002 holds them to the same bytes. |
| III. One frame, many tools | The described tool opens in the same canvas, tabs, panels and history as every tool. |
| IV. Test-first, against real files | Each comparison is written first, on the tool type's real examples and parity goldens. |
| V. Simplicity | See above. |
| VI. No clippy warnings | Part of the checks. |

No gate is failed; nothing needs a justification.

## Project Structure

```text
specs/094-desktop-cld-from-description/
├── desktop-cld-from-description.spec.md
├── plan.md
├── research.md
├── tasks.md
├── record.md            (written by the pilot, FR-013)
└── checklists/requirements.md
```

The code is in `etalii.adp.ide.desktop`, in the crates the technical context names.

## What a person sees

- **The choice**: on the ribbon, while a causal loop diagram is the active tab, an entry "Run from description" that is shown as on or off and switches it. Its tooltip says that it applies to causal loop diagrams opened from then on, and that the original tool stays available.
- **The mark**: a described tool's tab shows a small mark beside the file's name; its tooltip and accessible name say "Run from its description".
- **The fall-back**: a tab opened with the original because the described tool could not be built shows a notice once, with the reason.

## Delivery

Three pull requests in desktop, each with etalii.adp's commit named, and the ticks in etalii.adp after each merges:

- **A**: the second tool in `DiagramTools`, the settings, the loader, the fall-back, with their tests (FR-001 to FR-005, FR-011). No visible change with the choice off.
- **B**: the ribbon entry and the tab's mark (FR-001, FR-012).
- **C**: the comparisons, what they close, and the record (FR-006 to FR-010, FR-013, the success criteria).

The session by hand on the Mac mini follows C and completes the record.
