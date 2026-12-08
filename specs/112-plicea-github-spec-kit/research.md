# Research: GitHub Spec Kit (spec 112)

## R1. How a Spec Kit item gets into the hierarchy

- **Decision**: an ordinary kind kept as one file, `<name>.speckit.yaml`, made from the Toolbox and the New menu on a solution, area or group, and found by its ending where nobody entered it, as every single-file kind is. The file names the folder of the Spec Kit project from its own folder (`root: .` by default). Peter is asked on a card (2026-12-08); this is the recommended answer.
- **Rationale**: Plicea finds an element by an `.adp` or by a file's ending (`src/service/disk/level.ts`, `readLevel`). Finding one by a folder that has no `.adp` (`.specify/`) is a new way of keeping a kind: it reaches the catalogue's `Kind` message of the storage contract and the 17 files that read `storedSuffix`, `storedFiles` and `storedInside` across the program, the showcase's example world, git and the agent, and it would move under specs 109 and 110, which reshape the same files now. A file kind needs none of that, can point at a Spec Kit in a subfolder or at the repository's root from an area, and is removed with its file.
- **Alternatives considered**: a `storedMarker` of the kind read by `readLevel` (the specification's FR-004 as written; the second option of the card); an `.adp` of its own (`spec-kit.adp`), which says less than YAML and is read by the form on disk, where nothing of this tool needs to be.

## R2. Reading and ticking the Spec Kit's files

- **Decision**: the designer reads the files of the item's level that are beside its elements (`Item.files` of the parent, paths from the level's folder, which hold every file of a folder that has no `.adp`, as `.specify/` and `specs/` are), through two calls added to `HostStores`: `file(owner, path)`, the content store's `file`, and `saveFile(owner, path, text, version)`, its `save` of a file beside the items. A tick is saved over the version the file was read as; a conflict reads the file again and says so.
- **Rationale**: the content store already reads and writes these files for the text editor of the File System view, in the program, the clone and the showcase alike, and a save of a file is a step of the project's history, so Undo takes it back. The contract is where a tool's needs of the page are added, to every tool.
- **Alternatives considered**: a folder form of the kind (`FolderForm`), whose `files` are a fixed list; reading the files with `fetch`, which the showcase cannot answer.

## R3. A second set of the user portal

- **Decision**: `tools.mjs` gathers the tools of `src/tools/adp/` and `src/tools/github/` together into the gatherers it writes now (`src/tools/adp/tools-*.ts`, `client/`, `service/`), importing a GitHub tool from `../github/<tool>/...`. Every type stays `adp/<folder>`, as the administration portal's types are (`adp/admin-*`), so nothing that reads a type changes. Folder names are unique across the sets, which `tools.mjs` checks. `test/tools/removable.mjs` removes each tool of both sets.
- **Rationale**: fourteen files import the gatherers by their path; spec 110 (User Story 4) will hand the sets to the shared code where a page is put together, and moving the gatherers now would only be undone by it.
- **Alternatives considered**: gatherers of their own under `src/tools/github/` and a third file joining the two (the same fourteen imports change, and spec 110 changes them again); a type `github/github-spec-kit`, which `src/service/disk/errors.ts` and the catalogue refuse.

## R4. Rendering a document

- **Decision**: Markdown is rendered with the Markdown document's block reader and the shared rich view kit (`shared/rich.tsx`, `shared/safe-html.ts`), read-only; headings give the table of contents; a relative link is resolved against the feature's folder. A document that is not Markdown is shown with `host.tools.highlight`.
- **Rationale**: one renderer of Markdown in Plicea, already safe against harmful HTML (spec 107).
- **Alternatives considered**: a Markdown package of its own (a new dependency, and a second idea of what is safe).

## R5. Reading a Spec Kit project

- **Decision**: one pass over the level's file paths gives the features (`specs/NNN-name/` and `specs/<group>/NNN-name/`) and their documents by name; per feature the Overview reads the specification's first heading and `**Status**:` line, `tasks.md` and `.spec-context.json`. The stage follows from those alone ([contracts/spec-kit-reading.md](contracts/spec-kit-reading.md), section 3).
- **Rationale**: etalii.adp's 122 features and about 900 files stay within SC-003 when only three files per feature are read up front.
- **Alternatives considered**: reading every document up front (seconds on etalii.adp).

## R6. Tasks, ticks and Copy prompt

- **Decision**: a task is a line `- [ ] T001 [P] [US1] text` in Spec Kit's form; its phase is the nearest `## ` heading above it; the files it names are the back-quoted paths in its text. A tick replaces the one character between its brackets. Copy prompt's text is fixed by the contract (section 5).
- **Rationale**: the form Spec Kit's `tasks` template writes and etalii.adp's features use.

## R7. Keeping up with the files

- **Decision**: the designer redraws on `host.stores.onArrive` and when the level's `files` change; what it read is kept by path, and a path is read again when the store lets it go (the store clears its files on each change of the project). The view, feature, tab, filters and the done-features switch are kept per item in the browser (`host.window.looked`/`look`).
- **Rationale**: the store's files are cleared on every change, so keeping the last text avoids a blank view while a file is read again.

## R8. Tests

- **Decision**: unit tests of the reader and the tasks against hand-made projects and against etalii.adp's own `specs/` (from the clone beside Plicea, as `test/unit/etalii-adp.ts` reads it; SC-001, SC-002); an end-to-end test in the showcase on the example (US1 to US7); every test seen failing first.
