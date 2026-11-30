# Research: A Code or Definition Choice per Tool in the Visual Studio Code Host

Read from `etalii.adp.ide.vscode` at `develop` (after its pull request 148) and `etalii.adp.ide.desktop` at `develop` (after its pull request 226) on 2026-11-29. `vscode` is `etalii.adp.ide.vscode`, `desktop` is `etalii.adp.ide.desktop`.

## R1. How the host runs a description (FR-008, FR-010)

- **Found**: the extension already carries the desktop host's ATD language server as WebAssembly: `vscode/vendor/atd-lsp.lock` names a release of desktop (`atd-v0.2.3`), `vscode/scripts/fetch-atd-lsp.mjs` fetches and checks it, and `vscode/src/extension/atd/` runs it on a worker for `.atd` files.
- **Found**: that WebAssembly is the crate `desktop/crates/adp-atd-lsp`, which depends on `adp-atd-runtime`, `adp-atd-validate` and `adp-diagram`. The whole runtime that runs the causal loop diagram from its description in the desktop host (spec 094) is in the file the extension ships; only nothing asks it to open a person's document.
- **Found**: the host's own engines (`vscode/src/core/disl`, `desl`, `fbl`, `scene`) run specification and binding files, and the code of one tool type is in fifteen plugins (`vscode/src/core/plugins/`). They know nothing of ATD: no parser, no script functions, no capabilities.
- **Decision** (Peter, 2026-11-29, decision card "Spec 095: how the VS Code host runs a description", "Reuse the desktop runtime"): a Definition version is run by the desktop runtime in WebAssembly. The runtime gains calls that open a document from its text, say what it shows and offers, and apply an edit; the extension draws what it is told and applies the edits to the text document.
- **Alternatives considered**: lowering a description to specification files in WebAssembly and running those in the host's TypeScript engines, with the capabilities and script functions rebuilt in TypeScript: a second implementation of everything a description can say, which can drift from the first, and much more work per tool.

## R2. Where a Definition version meets the frame (FR-011)

- **Found**: every tool type is one contract, `ToolType<View, Request>` (`vscode/src/core/frame/toolType.ts`): given a `Source` (the document's text, its registration's, related files, the links index) it answers `findings`, `view`, `toolbox`, `fields`, `actions` and `edit`, the last with an `EditOutcome` of FBL splices, a refusal, a confirmation or a question. It is synchronous and keeps nothing between calls. `vscode/src/extension/toolEditor.ts` does everything of the platform with it: the custom text editor, the edit of the text document, undo, diagnostics, ADP Toolbox and ADP Properties.
- **Found**: `vscode/src/extension/toolTypes.ts` (`toolTypesAt`) reads the tool types from `definitions/` once, and `vscode/src/extension/extension.ts` registers one editor provider per type.
- **Decision**: a Definition version is a second implementation of `ToolType` for the same origin, in `vscode/src/core/described/`, whose every answer is one synchronous call into the WebAssembly. The frame is not changed: it is handed, per document as it opens, the version the tool's setting names. `src/core/described/` names no tool type and imports neither `vscode` nor the DOM; the WebAssembly is given to it as an interface, so its tests run on Node.
- **Decision**: the WebAssembly is loaded a second time, in the extension host itself, because the frame's contract is synchronous and the language server's worker is not. It is the same file; nothing more is shipped.

## R3. What the runtime answers with (desktop)

- **Found**: desktop's validation view opens a case's document from its bytes in a workspace of its own on the description's tool (`DiagramWorkspace::in_memory`, `open_bytes_beside`; `desktop/crates/adp-shell/src/validation/mod.rs`, `working_copy`), and `DiagramSession` answers what the frame asks: `toolbox`, `actions`, `properties`, `diagram_properties`, `problems`, `execute`, `answer`, `set_property`, `move_elements`, `resize_element`, `connect`, `edit_label`, `fold_group`, `set_filter` (`desktop/crates/adp-diagram/src/session.rs`). An edit is a `DocumentEdit` of FBL splices.
- **Found**: the scene a described diagram draws is `adp_scene::Scene`, a list of primitives (shapes, texts, edges, hooks) each with its owner and role (`desktop/crates/adp-scene/src/scene/mod.rs`). The webview of vscode draws another shape of scene: nodes with parts, labels, handles and anchors, and edges with ends (`vscode/src/core/scene/scene.ts`).
- **Decision**: a new crate in desktop, `adp-atd-host`, holds the calls, free of any transport: a described tool loaded from a description's files, and for a document given as text the findings, the scene, the toolbox, the rows, the actions and the outcome of a request, all as JSON in the frame's own shapes (`contracts/described-tool.md`). `adp-atd-lsp` exports them from its WebAssembly beside `WasmServer`. The scene is given in the shape the webview already draws, mapped in the crate from the primitives by owner and role, so the webview, hit testing and gestures of vscode stay as they are.
- **Decision**: the calls keep nothing a caller must manage: a tool is loaded once per origin and a document's reading is kept by its text, so the frame's many calls on one text read it once.
- **Risk**: the mapping of primitives onto the webview's nodes and edges is the least certain part. It is built and measured on the causal loop diagram first (tasks T010 to T016) before any other tool, and what a tool needs beyond it is found tool by tool.

## R4. The capabilities a description names (FR-010)

- **Found**: the runtime crate provides the layout, routing, arrange and Markdown capabilities itself (`desktop/crates/adp-atd-runtime/src/capabilities/`). Capabilities that read other formats are provided by the desktop shell from its modules (`adp_shell::capabilities()`), and are not in the WebAssembly.
- **Decision**: a task lists, per tool of vscode, the capabilities its description requires against what the WebAssembly provides (T009). A tool whose description needs one the WebAssembly lacks is not offered as Definition until it is provided, and its setting says so (FR-005); moving such a capability into the runtime is a task of that tool.

## R5. Exports, links and what else reads a file from outside (FR-012, edge cases)

- **Found**: in vscode an export, the links index, `related` files and the suggestions for shared extensions are members of `ToolType`. Spec 094 found that an export belongs to the tool type, not to the version that has the file open.
- **Decision**: a Definition version takes `claims`, `claimed`, `suggests`, `newDocument`, `newRegistration`, `exports`, `exported`, `indexed`, `related`, `retargeted` and `restoreRegistration` from the Code version of its tool type: they say which files are the tool's and what the host reads of one from outside, and must not differ by version. Everything a person sees and does in the editor comes from the description.

## R6. The settings (FR-001 to FR-006)

- **Found**: `vscode/package.json` contributes no configuration. The custom editors, commands and menus of the tool types are written into it by `vscode/scripts/sync-definitions.mjs` from the copies under `definitions/`, and `--check` holds them.
- **Found**: the editor's Settings show an extension's `contributes.configuration` under its title, a list of configurations as subsections, and a property `adp.tools.<name>` as "Adp › Tools: Name". A setting cannot be disabled there; an enumeration of one value cannot be set to anything else, and its description is shown.
- **Decision**: `sync-definitions` writes one configuration titled "Tools" with one property per tool, `adp.tools.<camelCasedLabel>`, an enumeration of `Code` and `Definition` with a description of each, default `Code`, scope `resource`. A tool that cannot be offered as Definition gets the enumeration of `Code` alone and a description that says why; that is the unchangeable state, and the Settings themselves refuse another value. Which tools can be offered follows from the descriptions copied into `definitions/<tool>/` and from `described.json` (R7), never from a list in code.
- **Decision**: the setting is read when a document opens. A value the Settings refuse, or `Definition` for a tool that cannot offer it, is read as `Code`.

## R7. The descriptions the host is delivered with (FR-009)

- **Found**: `sync-definitions` copies each tool type's files from git objects of etalii.adp, byte for byte, and writes `PROVENANCE.md` per folder.
- **Decision**: it also copies a tool type's description, the root `.atd` with its parts and the grammar files it names, into `definitions/<tool>/`, in the same record. `definitions/described.json`, written by hand in this feature's pull requests and nowhere else, lists the tools whose Definition version has been delivered with its checks (R8); a description that is copied but not listed there is not offered yet. This is how the feature is delivered tool by tool.

## R8. Holding a Definition version to its Code version (FR-017, FR-018)

- **Found**: vscode's tests run on the examples under `examples/` and the fixtures the hosts share; spec 094's comparisons were of this kind: open every example with both tools and compare.
- **Decision**: one test file, `vscode/test/core/described/versions.test.ts`, runs for every tool listed in `described.json` and every example of it: the findings, the toolbox, the actions and the rows of every element, the scene's elements with their boxes and labels, opening without an edit, and a script of edits per tool (`test/core/described/edits/<tool>.json`) whose text is compared after each step and undone. Differences left open are listed per tool in `test/core/described/listed/<tool>.json`, each with its reason; one not listed fails, and so does a listed one that no longer occurs. The record (`record.md`) is written from those lists.

## R9. Which version has a file open (FR-007)

- **Found**: the frame makes the editor's panel and the two ADP views (`vscode/src/extension/toolEditor.ts`, `toolboxView.ts`, `propertiesView.ts`); nothing of them says today how a tool is run.
- **Decision**: a document opened with the Definition version says "Definition" where the person is looking at the tool: at its editor and in the description of the ADP views while it is the active tool, with an accessible name. The Code version shows nothing new. The exact place at the editor is settled in the first tool's pull request, where it can be seen and tested in a real Visual Studio Code.

## R10. The fall-back (FR-016)

- **Decision**: a description that does not load, a WebAssembly that is not there (`vendor/atd-lsp` is fetched at build, and a build without it must still work), or a document the Definition version cannot read opens with the Code version, with an information message that says why, once per tool and session.

## R11. The three designer tools

- **Found**: three tools are designers with pages of their own: a table (Knowledge), boxes (Hierarchical Requirement Designer) and sections (Post-incident review designer); their views are `TableView`, `HierarchyView` and `SectionsView`. The runtime reads a designer's description and runs its operations (the validation of spec 035 replays their cases), but what a page shows has so far been made by desktop's designer modules, which are not in the WebAssembly.
- **Decision**: the three designer tools come last, after the nine diagrams, and start with a research task of their own (T030) that says what the runtime must answer for each page. Until a designer is delivered its setting is unchangeable and says so.

## R12. The release of the runtime

- **Found**: the WebAssembly reaches vscode only as a release of desktop (`release-atd.yml`, tags `atd-v…`), and a release tag is Peter's to approve.
- **Decision**: desktop's part ends in a release `atd-v0.3.0`, asked of Peter when its pull requests have merged. Until then vscode's work is developed against a WebAssembly built from desktop's `develop` (`ATD_RELEASE_DIR`), and no pull request of vscode that needs the new calls merges before the lock names the release.
