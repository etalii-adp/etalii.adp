# Implementation Plan: A Code or Definition Choice per Tool in the Visual Studio Code Host

**Branch**: `claude/project-thread-sf0ube-…` (the cloud session's harness names it in every repository) | **Date**: 2026-11-29 | **Spec**: [vscode-tools-code-or-definition.spec.md](vscode-tools-code-or-definition.spec.md)

**Input**: the specification, approved by Peter on 2026-11-29 (decision card "Approve as written"), and his choice of the same day to reuse the desktop runtime (research R1).

## Summary

The extension already ships the runtime that runs a tool from its description: the desktop host's ATD server, as WebAssembly, used so far only to edit `.atd` files. This feature gives that runtime calls a host that draws can ask (a new crate in desktop, exported from the same WebAssembly), and gives the extension a second implementation of its one tool type contract that answers every question by such a call. Which implementation opens a file is the tool's setting, one per tool under ADP, Tools in the editor's Settings, written into the manifest by the script that already writes the tool types' entries. The Code versions are not touched. Delivery is tool by tool: the settings page and the causal loop diagram first, then the other eight diagrams, then the three designers; a tool not delivered yet has its setting unchangeable.

## Technical Context

- **Languages**: TypeScript in `etalii.adp.ide.vscode` (`vscode` below); Rust in `etalii.adp.ide.desktop` (`desktop`).
- **What changes in desktop**:
  - `crates/adp-atd-host/` (new): a described tool loaded from a description's files, and for a document given as text its findings, scene, toolbox, rows, actions and the outcome of a request, as JSON in the shapes of [contracts/described-tool.md](contracts/described-tool.md) (R3).
  - `crates/adp-atd-lsp/src/transport.rs`: the calls exported from the WebAssembly beside `WasmServer`; `tests/wasm/` runs them on Node.
  - `.github/workflows/build.yml`, `release-atd.yml`: the new test; the release `atd-v0.2.0` (R12).
- **What changes in vscode**:
  - `scripts/sync-definitions.mjs`: copies each tool's description; writes the Tools configuration of `package.json` (R6, R7).
  - `definitions/<tool>/`: the copied descriptions; `definitions/described.json`: the tools delivered as Definition (R7).
  - `src/core/described/` (new): the Definition version of a tool type over an interface to the runtime (R2, R5).
  - `src/extension/describedRuntime.ts` (new): the WebAssembly loaded in the extension host; `src/extension/toolVersions.ts` (new): the setting read per document, the fall-back and its message (R6, R10).
  - `src/extension/toolEditor.ts`, `extension.ts`, `toolboxView.ts`, `propertiesView.ts`: the version chosen as a document opens, and shown (R9). Nothing else of the frame changes.
  - `test/core/described/`: the comparisons, the edit scripts and the listed differences (R8); `test/extension/`, `test/vscode/`: the settings and the choice, the latter in a real Visual Studio Code.
  - `vendor/atd-lsp.lock`: the release with the new calls.
  - `docs/tools.md`, `docs/disl-support.md`, `README.md`, `CHANGELOG.md`: the choice, and that `src/core/described/` is code for no tool type.
- **What does not change**: `src/core/disl`, `desl`, `fbl`, `scene`, `tool`, `plugins`; the webviews; every existing test (FR-013).
- **What changes in etalii.adp**: this plan, its research, contract, tasks and record; a description where a comparison shows it must change, each through its own pull request.
- **Tests**: written first and seen failing (vscode principle IV, desktop principle IV).
- **Checks**: vscode as its Build workflow runs them: `npm run sync-definitions -- --check`, `npm run check`, `npm run test:unit`, `npm run test:vscode`, `node scripts/skipped-tests.mjs`; desktop `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`, `cargo test --workspace`, `atd record --check`, the sync check.
- **Constraints**: no network and nothing else installed at run time (the WebAssembly is in the package); a build without `vendor/atd-lsp` still works, with every tool as Code (R10); `src/core/` imports neither `vscode` nor the DOM and names no tool type.
- **Unknowns**: how the runtime's scene maps onto the webview's (R3, measured on the first tool); what a designer's page needs of the runtime (R11, a research task); which capabilities the WebAssembly lacks (R4, listed in T009).

## Constitution Check

| etalii.adp principle | How this feature meets it |
|---|---|
| I. One source of truth | A Definition version is the description etalii.adp holds, copied unchanged. |
| II. Implementable from the document alone | Tested for twelve tools in a second host; what does not hold is recorded. |
| III. Precise normative language | No language changes are planned; one that is needed goes to Peter. |
| IV. Versioned specifications | A changed description raises its version. |
| V. Simplicity | One contract, implemented a second time; one runtime for two hosts. |

| vscode principle | How this feature meets it |
|---|---|
| I. Native Visual Studio Code citizenship | The settings are the editor's own; a Definition version lives in the same custom text editor, and every change is an edit of the text document. |
| II. The text file is the source of truth | Edits are FBL splices from the runtime, applied as one edit; opening writes nothing (SC-004). |
| III. One frame, many tools | The frame is unchanged and learns of no tool; `src/core/described/` names none. |
| IV. Test-first, against real files | The comparisons run on the shared examples, and the choice is tested in a real Visual Studio Code. |
| V. Simplicity | No new dependency: the WebAssembly is already shipped. |

| desktop principle | How this feature meets it |
|---|---|
| No .NET, JavaScript, browser, web view or listener at run time | The desktop application gains none: the new crate is transport-free, and its WebAssembly export is for other hosts, as the language server's is. |
| The same bytes as the standalone host for the same edit | The calls run the same session the desktop canvas runs. |
| The core never depends on the UI toolkit | `adp-atd-host` depends on the runtime and the diagram core only. |
| Tests first; no clippy warnings | Part of the checks. |

No gate is failed. One deviation is recorded under Complexity.

## Complexity

| What | Why it is needed | The simpler way and why not |
|---|---|---|
| The WebAssembly is loaded twice in the extension, on the language server's worker and in the extension host | The frame's tool type contract is synchronous; the worker is not | Making the contract asynchronous would change every tool type and the frame (against FR-013) |

## Project Structure

```text
specs/095-vscode-tools-code-or-definition/
├── vscode-tools-code-or-definition.spec.md
├── plan.md
├── research.md
├── contracts/described-tool.md
├── tasks.md
├── record.md            (written tool by tool, FR-017)
└── checklists/requirements.md
```

## What a person sees

- **The settings**: Settings, Extensions, ADP, Tools: one entry per tool, "Adp › Tools: Causal Loop Diagram", a choice of Code and Definition with a sentence for each. A tool not delivered yet offers Code alone and says "The Definition version of this tool is not available yet."
- **The version**: an editor opened with the Definition version says so (R9).
- **The fall-back**: an information message, once per tool, when a file set to Definition opened with the Code version, with the reason.

## Delivery

- **Phase 1, vscode**: the settings page, with every tool unchangeable, and the choice read as a document opens. Visible, and harmless.
- **Phase 2, desktop**: `adp-atd-host`, its WebAssembly export, and the release Peter approves.
- **Phase 3, vscode**: the Definition version over the runtime, the comparisons, and the causal loop diagram delivered. Peter tries it.
- **Phase 4, vscode**: the other eight diagrams, one pull request each, each with its comparisons and its part of the record.
- **Phase 5**: the three designers, after their research task.
- **Phase 6**: the record completed, a session by hand, the trace.
