# Research: The Causal Loop Diagram Run from Its Description in the Desktop Host

Read from `etalii.adp.ide.desktop` at `develop` on 2026-11-29 (after its pull request 223). `desktop` is `etalii.adp.ide.desktop`.

## R1. Where the host chooses a tool type's tool

- **Found**: `desktop/crates/adp-shell/src/canvas/mod.rs`, `DiagramHost::with_vendor`, builds the host's `DiagramTools` (`desktop/crates/adp-diagram/src/tool.rs`): the catalogue's tool types, each loaded the first time a document of it is opened by `DiagramTools::get(origin)`, which gives an `Rc<DiagramTool>` and keeps it in `loaded`. The causal loop diagram is the catalogue's `causal-loop-diagram.dis` with the module `adp_diagram_causal_loop::module()` registered for its origin, `systems/causal-loop-diagram`. That is the original tool.
- **Found**: the runtime gives the same type. `adp_atd_runtime::diagram_tool(description, symbols, host)` returns a `RuntimeTool` whose `tool` is an `Rc<DiagramTool>` with the runtime's own module. Validation opens documents with it through `DiagramWorkspace`, the same workspace the canvas uses.
- **Decision**: `DiagramTools` learns of a second tool for an origin, the described one, by a loader the shell hands it, and of which origins are switched to it. `get(origin)` gives the described tool for a switched origin and the original otherwise, each kept in a slot of its own, so that a document stays with the tool it was opened with (the specification's story 3, scenario 4). `adp-diagram` does not come to depend on the runtime: the loader is a closure, made in `adp-shell`, that checks the delivered description with `adp-atd-check` and builds the tool with `adp_shell::runtime_host()`.
- **Alternatives considered**: a second origin for the described tool (a file would then have to say which tool opens it, against FR-005); replacing the module by the runtime's (the original would no longer be intact).

## R2. Where the choice is kept and made

- **Found**: the host keeps per-user state in its state folder, as JSON written atomically (`desktop/crates/adp-core/src/state.rs`: `projects.json`, `layout.json`, the problem caches). It has no settings page and no settings file yet.
- **Decision**: a `settings.json` in the state folder, holding the origins switched to their described tool; absent or unreadable means none. The choice is made from the ribbon while a causal loop diagram is the active tab: one contextual entry that says which tool opens causal loop diagrams and switches it. It applies from the next opening (story 3, scenario 4). A settings page is not built for a pilot.
- **Alternatives considered**: an environment variable or a command-line switch (not a person's own choice kept between sessions, FR-001); a per-file "Open with" (left out by the specification's assumptions).

## R3. Telling the two tools apart on screen (FR-012)

- **Decision**: the tab of a diagram opened with a described tool carries a mark beside its name, with "Run from its description" as its tooltip and in its accessible name; a diagram opened with the original carries none, so nothing changes for a person who never turns the choice on (FR-003).

## R4. What "no code written for the causal loop diagram" leaves in play (FR-002, FR-010)

- **Found**: the module does five things: its plugin functions, the ring and self-organising positions, Arrange, the reader's findings, and the flow page export (`desktop/modules/diagrams/causal-loop-diagram/src/lib.rs`). The description states the first four itself or names them as capabilities the host provides (`arrange.selfOrganising`, `layout.ring`); its four cases pass with them.
- **Found**: the exports of every registered module are offered on any document (`DiagramTools::exports`), and the flow page export reads the document, not the module's state.
- **Decision**: the module stays registered, so the original tool and the export are untouched. The described tool takes nothing from it but the export, which is a feature of the host that reads a causal loop diagram from outside the tool (FR-010). The theme tokens the canvas takes from the module by origin (`canvas/mod.rs`, `tokens`) are a point to measure: the described tool is to take its colours from the description, and where it does not yet, that is a difference for the record.

## R5. What the recorded cases do not exercise (A2)

- **Found**: the cases replay gestures through `DiagramSession` and compare bytes, findings and drawings. They do not show the toolbox, the context menus or the property panel, a drag in progress, in-place label editing as the canvas does it, the two themes, or how long anything takes.
- **Decision**: the pilot compares the two tools on exactly those, in tests where a test can say it and by hand where only a person can:
  - a test that derives the toolbox, every element's context menu and every element's property rows from both tools over every example diagram, and compares them entry by entry (SC-005);
  - the canvas harness's existing causal loop scenario (`desktop/crates/adp-shell/src/canvas/tests/causal_loop.rs`) run a second time with the described tool, expecting the same bytes and scene;
  - the parity scripts of `systems/causal-loop-diagram` run through the shell's host with the described tool against the same goldens (SC-002);
  - both themes' drawings compared;
  - a session by hand on the Mac mini for what is left: drag feedback, the diagram arranging itself while one works, in-place editing, opening time.

## R6. Falling back (FR-011)

- **Decision**: when the loader fails (the description does not check, or requires a capability the host lacks), `get` gives the original tool and the reason, and the shell shows the reason once as a notice on the tab. A description that loads with findings of a missing capability counts as failing for the pilot: a person gets a whole tool or the original.

## R7. Keeping the original intact, shown (FR-003, SC-003)

- **Decision**: no file of `desktop/modules/diagrams/causal-loop-diagram/` and no line of the catalogue's `.dis` changes. Every existing test stays as it is and passes with the choice off, which is how the suite runs unless a test turns it on. One new test opens every causal loop example with the choice off before and after the feature's code paths have run and expects the same tool, the same scene and the same bytes.

## R8. The record (FR-013)

- **Decision**: `specs/094-desktop-cld-from-description/record.md` in etalii.adp: one table row per part of the tool (each toolbox entry, menu entry, property row, gesture, finding, theme, timing), saying "same" or what differed, and for a difference whether the description, the runtime or a language closes it. The comparison test of R5 prints the rows it can; the session by hand adds the rest.

## R9. Speed (SC-006)

- **Found**: a description is checked and lowered when its tool is first asked for; `DiagramTools` keeps the tool afterwards.
- **Decision**: measure the first opening and a later one with each tool on the largest example, and an edit's time to its new drawing, and write the numbers in the record. Nothing is tuned unless the first opening is more than twice the original's.
