# Feature Specification: Every Tool of Plicea Reaches Plicea Only Through Its System Tools

**Feature Branch**: `features/116-plicea-ide-tool-boundary` (written on a cloud session's branch, `claude/project-thread-gr3zoc`)

**Created**: 2026-12-13

**Status**: Approved (2026-12-13, "Approve, plan now"), its five open questions settled the same day. Plan and tasks beside it; nothing is built before they are approved.

**Analysed against**: `etalii.adp.ide.plicea` `develop` at `2726b8670d18fba9ed315157efd81ace17c01435` (2026-12-13 11:49 UTC).

**Input**: The owner's request of 2026-12-13, after two analyses of the tool boundary of Plicea (whether built-in tools can be loaded from a folder, and how type-safe the boundary is): "Create the spec kit specification for the rest: host.capability - should this be a tool? Should there be an ide-io system tool? The backend of the tools should also never interact with the core codebase directly but always through the ide-* tools. What code can/should be moved to the ide-* tools? What tools are missing? Is type safety completely applied?"

Two parts of the same request are built at the same time in other work and are **not** in this specification's scope; it takes them as given:

- **Tool dependencies**: every tool lists the other tools it depends on, each with a minimum and a maximum semantic version and whether the dependency is optional (by default it is not; a tool that also runs without collaboration names it as optional).
- **`ide-symbols`**: a system tool that holds every icon and symbol and what belongs to them.

This specification builds on constitution principles VII (TypeScript code) and VIII (tools that can be taken away, asked and checked), on spec 110 (tools removable by folder), spec 113 (store tools and page parts) and on the IDE system tools that exist today (`ide-shell`, `ide-hierarchy`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-agent`, `ide-git`, `ide-commit`, `ide-collaboration`).

## Context

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | Should `host.capability` be a tool? | FR-001 to FR-004 |
| C2 | Should there be an `ide-io` system tool? | FR-005 to FR-009 |
| C3 | A tool's backend never reaches the core directly, only through the `ide-*` tools | FR-010 to FR-017 |
| C4 | What code can and should move into the `ide-*` tools, and which tools are missing | FR-018 to FR-024 |
| C5 | Is type safety completely applied across the boundary, packaged versions included | FR-025 to FR-032 |
| C6 | Built-in tools loaded as packages (from the earlier analysis) | FR-033 to FR-038 |
| C7 | The core imports no tool: it reaches the system tools by being handed them (added 2026-12-13) | FR-039 to FR-043 |

## What the analysis found

The figures are of the commit named above, counted over every `.ts` and `.tsx` file under `src/tools/` outside `tests/` folders, by the relative imports that resolve into `src/core/`.

### The page side holds; the backend side is exempt

- A tool's page code imports of the core only the tool kit (`src/core/client/common/tool/kit`), and `scripts/checks.mjs` refuses anything else. The one exception is the `collaborate` tool, whose page imports eight modules (14 imports) of `src/core/storage/collaborate/` (protocol, host, guest, wire, forms, link, patch, canvas).
- The kit is wider than the contract: besides `contract.ts` it re-exports page primitives (`dom`, `drag`, `keys`, `popups`) and storage helpers (`storage/text`, `storage/rules`, `storage/remotes`, `storage/changes`, `storage/backend`). In practice the rule is "host plus kit", not "host only".
- Every `host.*` face a tool uses is served by an `ide-*` system tool, except `host.capability(name)`, through which the five tools of the administration portal reach `accounts` and `administration`.
- The files that `BACKEND_TOOL` in `scripts/checks.mjs` names (a tool's `service/` and `disk/` folders, its `kind.ts`, and the set-level gatherers) are not held to that rule. They import the core **157** times, 63 of them for types only:

| Importing tool | Imports into `src/core/` | What it reaches |
| --- | --- | --- |
| `base/git-storage` | 91 | `core/git/program` (status, update, changelists, run, shelf, remotes, log, file, push, branches, commit, conflicts, ignore: 42), the generated storage contract `storage/gen/.../git_pb` (16), `storage/backend` (15), `storage/text`, `storage/changes`, `storage/merge-text`, `log` |
| `base/collaborate` | 17 | `storage/collaborate/*` |
| 12 tools of `adp-users` and `github`, plus `_service/statement.ts` | 23 + 16 | `storage/collaborate/forms` and `storage/collaborate/patch`, all for types |
| 4 drawing tools | 9 | `disk/identity` (types) |
| `knowledge-designer`, `knowledge-scribbles`, `web-page` | 10 | `disk/settings` (values), `storage/documents` (types), `storage/rules` (values) |
| `data-ontology`, `_service/inside.ts` | 2 | `storage/views` (types) |
| `admin-repository` | 1 | `disk/repository` (types) |
| `_service/store-host.ts` | 1 | `git/port` (types) |

- Raw input and output happen in one tool only: `git-storage` imports `node:fs` (`realpath` in `service/context.ts`, `readFile` and `stat` in `service/ignore.ts`). Its `fetch` calls (`service/steps-push.ts`, `service/steps-update.ts`, `service/update.ts`) are git's fetch, imported from `core/git/program/update`, not the network's. No other tool reaches files, processes or the network itself.

### Type safety

- Tools built in the repository are typechecked strictly against the contract and the kit.
- A packaged version of a tool (`scripts/tool-package.mjs`) reaches what Plicea lends it through `globalThis.__pliceaModules` (`src/tools/loaded.ts`, `HOST_MODULES`). Plicea lends 38 modules to the page side (4 of the core) and 12 to the service side (3 of the core). Each lent module is held as `unknown` and cast where it is loaded; a missing or changed export fails only when it is called.
- The contract has no version. A package's `tool.json` carries `plicea` (the version of Plicea it was made with), which `packageRefused` checks only to be a string and which is never compared with anything.

Nothing today therefore stops a package that was built against another contract from loading.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A tool engineer writes a tool's backend against system tools only (Priority: P1)

A tool engineer writes the service side of a new tool: how it is shared in a collaboration, how its document holds items, what its agent functions do, how its file is checked. Everything the tool needs of Plicea arrives through the faces of the system tools it names; the engineer imports nothing of `src/core/`. When they import a module of the core anyway, the check refuses it and names the system tool whose face offers the same.

**Why this priority**: it is the rule the request states, and every other part of this specification (versioning, packages) depends on there being one boundary to version.

**Independent Test**: With the exemption removed, `npm run check` passes on `develop`, and adding one import of `src/core/disk/identity` to a tool's `service/` folder makes it fail with a message naming the face to use instead.

**Acceptance Scenarios**:

1. **Given** a tool's `service/`, `disk/` or `kind.ts` file, **When** it imports a module under `src/core/`, **Then** the check refuses it, unless the module is one of the contract modules this specification names (FR-013).
2. **Given** a tool that reaches a service face of a system tool, **When** that system tool is not among its dependencies, **Then** the check refuses it, as it refuses an undeclared page face today.
3. **Given** every tool of every set, **When** the exemption is removed, **Then** every example and every new project still opens without an error or a warning.

### User Story 2 - The storage tools reach git, files and the network through system tools (Priority: P1)

`git-storage` is the tool that keeps a project in git. It runs git, reads and writes files and talks to remote repositories. After this change it does all of that through the service faces of `ide-git` and `ide-io` (C2), so that another store tool could do the same without importing the core, and so that a host that offers no processes (the online version) says so in one place.

**Independent Test**: `git-storage` imports nothing of `src/core/` beyond the contract modules, uses no `node:fs` of its own, and the program, the hostable download and the online version keep every git step they offer today.

**Acceptance Scenarios**:

1. **Given** the program on a computer, **When** a person commits, pushes, updates, shelves or resolves a conflict, **Then** each step behaves as before.
2. **Given** the online version, **When** a step needs something the host does not offer, **Then** the refusal names the missing face once, in the Problems panel.

### User Story 3 - The administration portal's own faces are system tools too (Priority: P2)

The tools of the administration portal (users, a user, a workspace, a repository) reach accounts and administration through a face that is a system tool, named in their dependencies like every other face, instead of through `host.capability(name)`. A page that offers no administration (every page but the portal) says so where the face is asked, as a shared view says it offers no Toolbox.

**Independent Test**: `ToolHost` has no `capability` member; the admin tools name `ide-administration` in their dependencies; the admin portal's tests pass unchanged.

### User Story 4 - A packaged tool that does not fit is refused before it runs (Priority: P2)

A person adds a folder or a repository that holds a version of a tool built against an older Plicea. Plicea compares what the package says it needs (the system tools and their versions, through the tool dependency declarations) with what this Plicea offers, and refuses the package, with the reason in the Problems panel and in Settings › Tools, before any of its code runs. A package that fits loads and is typechecked at build time against the same declarations Plicea itself is built with.

**Independent Test**: A package whose dependency on `ide-hierarchy` asks for a version above the one offered is listed as refused, with that reason; the same package with a fitting range loads.

**Acceptance Scenarios**:

1. **Given** a package that names a system tool version outside what Plicea offers, **When** Plicea scans the places tools are found in, **Then** the package is refused with a reason that names the system tool, the range asked and the version offered.
2. **Given** a package built against a lent module that has since lost an export it uses, **When** Plicea loads it, **Then** the package is refused at load with the module and the export named, not when the export is first called.
3. **Given** a package whose `tool.json` has no dependency declaration, **When** it is scanned, **Then** it is refused as made for no known contract.

### User Story 5 - Built-in tools are packages too (Priority: P3)

Settled 2026-12-13: this story stays in this specification, as its lowest priority, built after stories 1 to 4.

Every tool Plicea comes with, except the system tools, is built as a package in the build output (`dist/tools/<tool>@<version>/`) and loaded the same way as a version a person added. The pages and the program carry only the core and the system tools; labels, icons, what can be placed under what, and the settings schemas come from one index written at build time, so that start-up needs no tool's code; a tool's code loads when a document of its kind is first opened. The online version reads the same packages as static files.

**Why this priority**: it removes the second loading path and shrinks the core, but it is only safe once the boundary is closed and versioned (stories 1 to 4).

**Independent Test**: With every non-system tool removed from the bundles, the program and the online version start, list every kind with its label and icon, and open each example; opening a document loads exactly that tool's package.

### Edge Cases

- A tool needs a face only on one host (processes on the program, none in the online version): the dependency is declared, the host that lacks it refuses the step and says so; the tool is not refused as a whole unless the dependency is required.
- A system tool's face changes incompatibly: its version's major number rises, and every package that names the old range is refused with a reason rather than failing at a call.
- A type a tool needs only to describe its document (as `DocumentIdentity` or `SharedForm`) is part of the face that owns it, so that importing the type does not reach the core.
- The shared collaborate view, guest pages and the online version's worker carry the system tools they need; none of them imports a tool's code by a path of its own.
- A test in a tool's `tests/` folder stays outside these rules, as it is today.

## Requirements *(mandatory)*

### C1 - `host.capability`

- **FR-001**: The administration portal's `accounts` and `administration` **MUST** be offered to tools through one system tool, `ide-administration`, a face of `ToolHost` like the others (`host.administration`, offering both), and `host.capability(name)` **MUST** go away. (Settled 2026-12-13: one system tool for both faces.)
- **FR-002**: A tool **MUST** name that system tool in its dependencies to reach it, and the check that holds `host.*` use against declared dependencies **MUST** cover it.
- **FR-003**: A page that is not the administration portal **MUST** say, where the face is asked, that it offers no administration; it **MUST NOT** fail at start-up because of it.
- **FR-004**: The tools of the administration portal **MUST** keep every function they offer today, to a person and to an agent.

### C2 - Input and output

- **FR-005**: A tool **MUST NOT** read or write a file, start a process or reach the network by itself (`node:fs`, `node:child_process`, `fetch`, `WebSocket` and their kind); a check **MUST** refuse such a use under `src/tools/` outside `tests/`.
- **FR-006**: What a tool needs of files, processes and the network **MUST** be offered by one system tool, `ide-io`, on the service side, through three faces (files, processes, network), each declared on its own in the tool's dependencies. (Settled 2026-12-13: `ide-io` with three declared faces.)
- **FR-007**: Each host **MUST** say which of those faces it offers: the program all of them, the hostable download what its service allows, the online version no processes and only the files of its clone in the browser.
- **FR-008**: A file face **MUST** reach only the files of the project and the program's data folder that the calling tool is entitled to, never a path outside them.
- **FR-009**: All git **MUST** still go through `src/core/git/` (constitution principle VII); the faces of C2 **MUST NOT** become a second way of running git.

### C3 - The backend of a tool reaches the core only through system tools

- **FR-010**: The exemption of `BACKEND_TOOL` in `scripts/checks.mjs` **MUST** be removed: a tool's `service/`, `disk/` and `kind.ts` files are held to the same rule as its page files.
- **FR-011**: Every system tool whose work a tool's backend needs **MUST** have a service face, handed to the tool's service side as `ToolHost` is handed to its page side, and named in the same dependency declarations. Each such face belongs to the same `ide-*` system tool as its page face: one tool per concern, with a page face and a service face, one dependency entry and one version. (Settled 2026-12-13: service faces of the same `ide-*` tools.)
- **FR-012**: The service faces **MUST** be typed, as the page faces are, and a tool **MUST** reach them only through what it declares.
- **FR-013**: The only modules of the core a tool's backend **MAY** import are the contract modules: the tool contracts themselves, the generated storage contract that a store tool answers (spec 113), and the logger (`src/core/log.ts`, constitution principle VII). Each is listed beside the check with its reason, and the list only shrinks.
- **FR-014**: `git-storage` **MUST** reach git through a service face of `ide-git`, the storage backend through the store host of spec 113, and texts, changes and merges of texts through the face that owns documents.
- **FR-015**: `collaborate` **MUST** reach the sharing engine through a face of `ide-collaboration`, page and service side alike; the eight modules of `src/core/storage/collaborate/` its page imports today **MUST** become that face or move into the tool.
- **FR-016**: The 12 tools that describe how they are shared (`Sharing`, `SharedForm`, `Shared`, `Change`) **MUST** take those types from `ide-collaboration`'s face, and a tool that offers no collaboration **MUST NOT** need them.
- **FR-017**: Removing the exemption **MUST NOT** change what any tool offers a person or an agent, and **MUST NOT** add an import cycle.

### C4 - What moves into the system tools, and what is missing

- **FR-018**: The following **MUST** be offered through the face named, so that no tool imports them from the core:

| Today in the core | Used by | Face |
| --- | --- | --- |
| `storage/collaborate/forms`, `patch`, `canvas` | 12 tools, `collaborate`, `_service/statement.ts` | `ide-collaboration` |
| `git/program/*`, `git/port` | `git-storage`, `_service/store-host.ts` | `ide-git` (service face) |
| `disk/identity`, `storage/documents`, `storage/text`, `storage/changes`, `storage/merge-text`, `storage/views`, `storage/rules` | 4 drawing tools, `web-page`, `github-spec-kit`, `data-ontology`, `git-storage`, `_service/inside.ts` | `ide-hierarchy` (service face) |
| `disk/settings` | `knowledge-designer`, `knowledge-scribbles`, `web-page` | the face that owns settings (FR-020) |
| `disk/repository` | `admin-repository` | `ide-administration` (FR-001) |
| `node:fs` | `git-storage` | `ide-io` (FR-006) |

- **FR-019**: The tool kit **MUST** be split into what is the contract (faces and types) and what are page primitives (`dom`, `drag`, `keys`, `popups`) and storage helpers; storage helpers a tool needs **MUST** come through the face that owns them, page primitives **MAY** stay a library that tools name in their dependencies.
- **FR-020**: A system tool for settings (`ide-settings`) **MUST** offer a tool its own settings, read through the levels (host, user, workspace, project) and checked against its `settings-schema.json`, on both sides. Today tools read them from `disk/settings` directly.
- **FR-021**: The system tools that this specification finds missing **MUST** be added: `ide-administration` (FR-001), `ide-io` (FR-006) and `ide-settings` (FR-020). `ide-symbols` is added by other work and is taken as given.
- **FR-022**: Every system tool **MUST** stay non-removable, have no kind, and **MUST NOT** depend on a tool that can be taken away (as `ide-collaboration` already does not depend on `collaborate`).
- **FR-023**: Code **MUST** move into a system tool only where it is that tool's work; code that serves several system tools stays in the core behind their faces.
- **FR-024**: `docs/` of `etalii.adp.ide.plicea` **MUST** list every system tool with its page and service faces, and what a tool engineer imports in place of each former core module.

### C5 - Type safety across the boundary

- **FR-025**: The boundary **MUST** have a version: every system tool and every library a package may name **MUST** carry a semantic version, raised by its major number when a face changes incompatibly. The version is per system tool, not one for the whole contract, and a package names the range it needs of each through the tool dependency declarations, so that a change to one face refuses only the packages that use it. (Settled 2026-12-13: a version per system tool.)
- **FR-026**: `tool-package.mjs` **MUST** write into `tool.json` the system tools and libraries the package uses, each with the version range it was built against, as the tool dependency declarations state them.
- **FR-027**: Loading a package **MUST** compare those ranges with what this Plicea offers and refuse a package that does not fit, before any of its code runs, with the reason shown in the Problems panel and in Settings › Tools.
- **FR-028**: The `plicea` field **MUST** either be compared or be dropped in favour of FR-026; it **MUST NOT** stay a field that is read and never compared.
- **FR-029**: The modules Plicea lends (`__pliceaModules`) **MUST** be typed: a package is built against a generated type declaration of every lent module, and a module is no longer held as `unknown` and cast on use.
- **FR-030**: Loading a package **MUST** check that every export it imports of a lent module exists, and refuse it at load otherwise.
- **FR-031**: The 63 type-only imports of the core counted above **MUST** be counted as crossings of the boundary like any other import; a type that a tool needs is part of the face that owns it.
- **FR-032**: The checks of this section **MUST** be part of `npm run check` and the Build workflow, and **MUST** be seen to fail on a deliberately broken package before they are trusted.

### C6 - Built-in tools as packages (User Story 5)

- **FR-033**: The system tools **MUST** stay compiled into the pages and the program, and load before any other tool.
- **FR-034**: Every other tool Plicea comes with **SHOULD** be built as a package in the build output and loaded by the same path as a version a person adds.
- **FR-035**: One index written at build time **MUST** carry what is needed before any tool's code loads: each kind's label, icon, what it can be placed under and its settings schema.
- **FR-036**: A tool's code **SHOULD** load when a document of its kind is first opened, not at start-up.
- **FR-037**: The online version **MUST** read the packages as static files of plicea.net; the shared collaborate view, guest pages and the online version's worker **MUST** load tools the same way.
- **FR-038**: The tests that add and remove a tool **MUST** cover the packaged path.

### C7 - The core imports no tool (added 2026-12-13)

Added on 2026-12-13 after the work on tool dependency declarations found the other direction of the boundary open: since the `ide-symbols` system tool was introduced (plicea PR 201) the core imports it directly in 28 files (among them `src/core/client/common/ide/accepts.tsx`, `canvas.tsx`, `docks.tsx` and `document-area.tsx`), while `ide-symbols` imports the core (`core/storage/text`, the tool kit); and `src/core/client/common/ide/tools/code.ts` imports the code designer's highlighter (`src/tools/base/designers/code/highlight`), while `src/tools/base/designers/` imports the core. Apart from the composition root (the core reaching the generated gatherers, which reach the tools) these are the only cycles between the core and the tools.

- **FR-039**: A module of `src/core/` **MUST NOT** import a module of `src/tools/`, system tools included, except the composition root: the modules that take the generated gatherers and hand what they gather to the page and the program. Each such module **MUST** be listed with its reason, and the list only shrinks.
- **FR-040**: The core **MUST** reach a system tool's code (as `ide-symbols`' icons and picker) by being handed it at start-up, through the composition root, as the page already hands tools their `ToolHost`; it **MUST NOT** import it.
- **FR-041**: What the core needs of a tool that can be taken away (as the code designer's highlighter) **MUST** reach it the same way, handed by the tool through its statement where the tool is present, and the core **MUST** keep working, without that part, where it is not.
- **FR-042**: An import cycle **MUST NOT** exist between `src/core/` and `src/tools/`; a check **MUST** refuse a new one, counting type-only imports, and **MUST** be seen to fail on a deliberate cycle before it is trusted.
- **FR-043**: A system tool **MAY** import the core (that is what makes it the boundary), so the cycles of FR-042 are closed on the core's side: the core stops importing the tool.

## Key Entities

- **System tool**: a tool with no kind that cannot be taken away and offers faces to the other tools: `ide-*` today, `ide-administration`, `ide-io` and `ide-settings` after this change.
- **Face**: what a system tool offers, on the page side (a member of `ToolHost`) or the service side (a member of the host the service hands a tool), typed and versioned.
- **Contract module**: a module of the core that a tool may import: the tool contracts, the generated storage contract, the logger.
- **Package**: a version of a tool as `tool-package.mjs` writes it: `tool.json` with the tool, its version and its dependencies with their ranges, and its code per side.
- **Build-time index**: what every kind needs before its code loads (User Story 5).

## Success Criteria *(mandatory)*

- **SC-001**: Imports of `src/core/` from `src/tools/` outside `tests/`, type-only ones included, fall from 157 (backend) and 14 (the `collaborate` page outside the kit) to only the contract modules of FR-013.
- **SC-002**: No file under `src/tools/` outside `tests/` uses `node:fs`, `node:child_process`, `fetch` or `WebSocket`.
- **SC-003**: `ToolHost` has no `capability` member, and every face a tool uses is named in its dependencies, on both sides.
- **SC-004**: A package that names a system tool range this Plicea does not offer, or imports an export a lent module lacks, is refused at load in 100% of the cases the tests construct.
- **SC-005**: Every example and every new project opens without an error or a warning, and every agent function and collaboration of every tool works as before, in the program, the hostable download and the online version.
- **SC-007**: No module of `src/core/` outside the listed composition root imports `src/tools/`; the 28 imports of `ide-symbols` and the import of the code highlighter are gone, and the check of FR-042 finds no cycle.
- **SC-006** (User Story 5): The pages' bundle carries no code of a tool that can be taken away, and start-up makes no request per tool.

## Assumptions

- The tool dependency declarations (minimum and maximum semantic version, optional or not) exist by the time this specification is planned, and are the place where system tool versions are named.
- `ide-symbols` exists by then and is the face for icons and symbols.
- The store host of spec 113 stays the way a store tool reaches the storage backend.
- Tests in a tool's `tests/` folder stay outside the boundary rules.

## Out of Scope

- The tool dependency declarations and `ide-symbols` themselves (other work).
- Hosts other than Plicea; what a change here brings for them follows principle VIII where they have the same parts.
- A marketplace or any distribution of packages beyond the folders and repositories Plicea already reads.
