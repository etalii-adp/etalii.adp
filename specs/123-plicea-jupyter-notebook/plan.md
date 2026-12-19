# Implementation Plan: Jupyter Notebook Editor, a Tool in Plicea That Shows, Edits, Checks and Runs Jupyter Notebooks

**Branch**: `claude/project-thread-8ifqt8` (a cloud session's branch; the feature's name is `123-plicea-jupyter-notebook`) | **Date**: 2026-12-19 | **Spec**: [plicea-jupyter-notebook.spec.md](plicea-jupyter-notebook.spec.md)

**Input**: Feature specification from `specs/123-plicea-jupyter-notebook/plicea-jupyter-notebook.spec.md`, approved by Peter on a card on 2026-12-19 (23:19 UTC, "Approve as written"), with `analysis-notebook` replaced (23:19 UTC, "Replace it") and the agent running cells only behind a setting that is off (23:19 UTC, "Only behind a setting, off"). Made against etalii.adp.ide.plicea `develop` at `d807535`.

## Summary

The editor `science-computation-jupyter-notebook` (kind `adp/science-computation-jupyter-notebook`, file `.ipynb`, family Science) opens a Jupyter notebook as one column of cells. Its document is the text of the file. A small JSON reader of the tool's own keeps the place of every value, so that every edit is a splice of that text, written in the layout nbformat writes, and a notebook read and written without an edit comes back byte for byte (research R1). Every change is checked against the official nbformat JSON Schema of the notebook's own version, vendored unchanged with its licence, through Ajv's draft-04 support, plus the checks `nbformat.validate` adds (R2). Markdown is drawn by `library-markdown`, math by `library-math` (spec 121), code coloured by the languages the tools already declare, and saved outputs drawn without ever running: HTML in a sandboxed frame with no script, SVG as an image (R3).

Running goes through one kernel interface that speaks the Jupyter messaging protocol (R4). Two kinds of kernel stand behind it: Python in the page, a Pyodide 314 kernel in a Web Worker, its runtime and packages served by Plicea itself (R5); and Jupyter kernels of a Jupyter server, reached through the tool's service, either a Jupyter the program starts on the person's own computer (R6) or a server the person names (R7). The library tool `library-jupyter` holds the protocol client, the kernel interface and the in-page kernel; `ide-io` gains a face for a long-lived process and one for a socket to the loopback or a declared host (contracts/core-faces.md).

| Part | What it does | Spec |
| --- | --- | --- |
| A | The tool's folder, kind, needs, starter, settings schema; `analysis-notebook` removed and its kind read as the new one (`formerly`), its example moved; icon and colour of the family Science | FR-001 to FR-004, FR-006, FR-068 |
| B | The format: the JSON reader with places, the model of data-model.md, the writer of splices in nbformat's layout, the round trip on the examples and on a test set of public notebooks | FR-002, FR-012, FR-017, SC-001 |
| C | The checks: the vendored schemas 4.0 to 4.5, Ajv draft-04, the extra checks, findings with cell, JSON path, line and column, readable sentences, quick fixes, the invalid test set compared with `nbformat.validate` | FR-009 to FR-019, SC-003 |
| D | Showing: the column of cells, Markdown with attachments and math, code coloured, every output kind of FR-024 with the sandbox of FR-025, collapse, table of contents, cells drawn only in view | FR-005, FR-007, FR-020 to FR-026, FR-059, SC-002, SC-007 |
| E | Editing: command and edit mode, the keys through the one keyboard mechanism, drag to reorder, Toolbox, Properties, context menus, ids, Undo, the text view in step | FR-027 to FR-035, SC-004 |
| F | Service: checks on every change, agent functions with meta, items for links, collaboration as text | FR-011, FR-053, FR-055 to FR-058, SC-008 |
| G | `library-jupyter`: the messaging protocol, the kernel interface, the kernel picker, status, `[*]`, interrupt and restart, outputs written as a run arrives (one step of Undo per run, FR-034 as amended) | FR-036 to FR-041, FR-050 to FR-052 |
| H | Python in the page: Pyodide 314 in a worker, a small kernel in Python (display, streams, errors, `_repr_*_`, matplotlib figures, `%pip`), the project's files beside the notebook, writing only where allowed; runtime and wheels served by Plicea | FR-042 to FR-044, FR-062, SC-006 |
| I | Jupyter servers: `ide-io` long-lived process and socket faces; Jupyter on this computer started on the loopback with a token kept on the service; a server by address with the person's token; a host instance's rules | FR-045 to FR-049 |
| J | The examples: area Science in the Atlas Platform example with the notebook and its data, links to the MathML and OpenMath examples; `data-analysis/notebooks/` made valid 4.5 | FR-064 to FR-068 |
| K | Documentation, screenshot, akmeon.net catalogue entry and page, `record.md` | FR-008, FR-069 to FR-072 |

A first; B beside A; C needs B; D needs B; E needs D; F needs B and E; G beside D; H needs G; I needs G; J beside B (it needs only C to check the examples); K last. Parts A to F are one pull request, G and H a second, I a third, J and K a fourth.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24, as CI; Python 3.14 inside Pyodide for the in-page kernel's own module.

**Primary Dependencies**: Preact, esbuild and the mdast packages as today; new: `ajv-draft-04` 1.0 (MIT) beside `ajv` 8.20 for the schemas of nbformat; `micromark-extension-math` 3.1 and `mdast-util-math` 3.0 (MIT) for math in Markdown, inside `library-markdown`'s options; `pyodide` 314.0.8 (MPL-2.0, used unmodified) inside `library-jupyter`. The nbformat schemas (BSD-3-Clause) are files of the tool, not a package. Tools it needs: `ide-shell`, `ide-hierarchy`, `ide-symbols`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-settings`, `ide-links`, `ide-collaboration`, `ide-io`, `library-markdown`, `library-math`, `library-jupyter`; optional `ide-agent`, `collaborate`.

**Storage**: the `.ipynb` file the item names, read and saved through `ide-hierarchy`. The chosen way of running and kernel per notebook and person, and a server's address and token, are the person's settings (`toolOwn.science-computation-jupyter-notebook.*`), never a project's.

**Testing**: `npm run check`; `node test/unit/run.mjs <file>` for the reader, the round trip, the writer, the checks against `nbformat.validate`'s recorded findings, the edits, the agent functions, the protocol client against a recorded exchange, the in-page kernel in Node (Pyodide runs in Node); page walks `node test/e2e/run.mjs '<names>'` for opening, editing, the keys, the sandbox and a run with Python in the page; a job `notebook-jupyter` that installs `jupyter_server` and `ipykernel` with pip on the runner and runs the program's Jupyter on this computer end to end. Full runs on the Mac mini or in the pull request's checks.

**Target Platform**: the program on a person's own computer and the desktop app (all three ways), a host instance (in the page and by address), the online version (in the page and by address).

**Project Type**: web pages plus a local program, one repository.

**Performance Goals**: SC-002 (500 cells, 20 MB of outputs, first cells within 2 s, cells drawn only in view); SC-006 (the example runs to the end within 30 s of the first Run in the online version, under 5 s the second time).

**Constraints**: Plicea II: the example's data and words only in its files. Plicea IV: saved outputs never run script (sandbox without `allow-scripts`, no network from the frame); the Jupyter the program starts listens on 127.0.0.1 only, with a token made by the program that no page, log or project sees; a host instance runs no kernel unless its processes are on; the in-page kernel reads only the project's files the notebook's folder holds and writes only where the person allows. Plicea V: four new packages, each justified (Complexity Tracking). Constitution VIII: one folder, meta for every agent function, problems only through `ide-problems`, the file checked on the service, no generated gatherer, shared code in library tools.

**Scale/Scope**: the tool about 45 files; `library-jupyter` about 15 files plus the Pyodide runtime and wheels copied by the build (about 40 MB on plicea.net, fetched once per visitor and cached); `ide-io` two new faces; the example one notebook with its data.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types; checks in `checks.mjs`; one logger | Pass |
| Constitution VIII, tools taken away | One folder; needs with ranges; agent meta for every function; problems through `ide-problems`; the file checked on the service; Pyodide, the protocol client and math only through library tools; taking the tool away leaves `.ipynb` files opened as text | Pass |
| Plicea I, one set of pages | One editor in every host; what differs per host is only which ways of running `ide-io` offers (FR-049) | Pass |
| Plicea II, example data is data | The notebook, its data and licence are files of the example; tests read them from there | Pass |
| Plicea III, specified here | Differences go to `record.md`; FR-034 amended by Peter's card | Pass |
| Plicea IV, safe on a computer | Outputs sandboxed; Jupyter on the loopback with a hidden token; no kernel on a host instance's server by default; no code runs on opening; the agent runs code only behind a setting that is off | Pass |
| Plicea V, simplicity | Own JSON reader and protocol client (small, no JupyterLab packages); four packages justified below | Pass with Complexity Tracking |
| Licences | MIT, BSD-3-Clause and MPL-2.0 (Pyodide unmodified, its licence beside it) in what ships; the example's data CC0 or of the Atlas story | Pass |
| Spec Kit process | Plan and tasks after approval; tasks ticked only once their plicea pull request merged | Pass |

Re-checked after Phase 1: the contracts add a long-lived process and a socket to `ide-io`, both for every tool, refused where a host does not offer them; the stored form is nbformat's own. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/123-plicea-jupyter-notebook/
├── plicea-jupyter-notebook.spec.md
├── plan.md              # this file
├── research.md          # R1 to R10
├── data-model.md        # notebook, cell, output, finding, kernel
├── quickstart.md        # how to see it work
├── contracts/
│   ├── core-faces.md    # ide-io: process and socket
│   ├── kernel.md        # the kernel interface of library-jupyter
│   └── agent.md         # the agent functions
├── tasks.md             # made by /speckit-tasks
└── record.md            # written while it is built
```

### Source Code (etalii.adp.ide.plicea)

```text
src/tools/external/science-computation-jupyter-notebook/
├── tool.ts, kind.ts, document.ts, package.json, settings-schema.json, language.ts? (none: JSON is known)
├── public.ts                    # the reader, the checks, the schemas for other tools (FR-016)
├── disk/starter.ts              # newExampleFile, newEmptyFile
├── format/
│   ├── json.ts                  # reader with places (R1)
│   ├── model.ts                 # notebook, cells, outputs from the tree
│   ├── write.ts                 # splices in nbformat's layout
│   ├── edit.ts                  # operations: add, change, move, split, merge, remove, type, tags, metadata, outputs
│   ├── ids.ts                   # cell ids (base36 UUID cut to the schema's 64)
│   ├── upgrade.ts               # nbformat 3 and 4.x to 4.5
│   └── schemas/                 # nbformat.v4.0 … v4.5.schema.json, LICENSE, PROVENANCE.md
├── checks/
│   ├── validate.ts              # Ajv draft-04 + extra checks → findings
│   └── sentences.ts             # schema errors as sentences
├── client/
│   ├── client.ts, view.ts, thumb.tsx, opened.ts, opened.tsx, view.css
│   ├── cells.tsx, cells.ts      # the column, drawn in view only
│   ├── outputs.tsx, outputs.ts  # every kind of FR-024; ansi.ts; sandbox.ts
│   ├── keys.ts                  # command and edit mode through keyScope
│   ├── toolbox.ts, properties.ts, menus.ts, contents.tsx
│   └── running.ts, picker.tsx   # the kernel picker and status, via library-jupyter
├── service/
│   ├── service.ts
│   ├── checks/checks.ts
│   ├── agent/agent.ts, agent/meta.ts
│   ├── items/items.ts
│   ├── collaborate/collaborate.ts
│   └── jupyter/                 # Jupyter on this computer and by address (R6, R7)
├── docs/readme.md, docs/notebook.png
└── tests/

src/tools/libraries/library-jupyter/
├── tool.ts, package.json, public.ts, LICENSE-Pyodide, PROVENANCE.md
├── protocol.ts                  # messages of the Jupyter messaging protocol 5.3
├── kernel.ts                    # the kernel interface (contracts/kernel.md)
├── remote.ts                    # a kernel over a socket the service hands
└── pyodide/
    ├── worker.ts                # Pyodide in a worker
    ├── kernel.py                # the small kernel in Python
    └── assets.mjs               # the build step that copies the runtime and wheels (R5)

src/tools/ide/ide-io/service/public.ts      # processesOf(…).start, socketsOf(…) (contracts/core-faces.md)
src/tools/base/library-markdown/client/     # math nodes, drawn by what the caller hands (R3)
src/tools/adp-users/analysis-notebook/      # removed (FR-004)
examples/atlas-platform/science/            # the notebook, its data, the math examples' place (J)
examples/atlas-platform/data-analysis/notebooks/  # kind changed, notebook made valid 4.5
```

**Structure Decision**: the tool goes under `src/tools/external/` beside the other tools of formats that others own (chemistry, music), as the math tools of specs 121 and 122 do. What runs a kernel is a library tool, so that a later tool (a console, a Python file run as cells) can use it.

## Complexity Tracking

| Addition | Why it is needed | Simpler alternative rejected because |
| --- | --- | --- |
| `ajv-draft-04` | nbformat's schemas are draft-04; Ajv 8 reads 2019-09 and 2020-12 only | Rewriting the schemas into 2020-12 changes the official files FR-009 asks to keep unchanged |
| `micromark-extension-math`, `mdast-util-math` | `$…$` and `$$…$$` in Markdown cells are math, and the parser must know so before it reads `_` and `*` inside them | Finding math after parsing breaks formulas with `_` (subscripts) into emphasis |
| `pyodide` | Python in the page with no install (FR-042), the runtime JupyterLite uses | xeus-python needs its own build of packages and conda-forge's emscripten channel; Pyodide is on npm and its packages are released with it |
| `ide-io` process and socket faces | Jupyter on this computer is a process that keeps running and is spoken to over a WebSocket; `ide-io` today only runs a command to its end and asks https | Letting the tool use `node:child_process` and `ws` itself breaks principle I's rule that only `ide-io` reaches the computer |
