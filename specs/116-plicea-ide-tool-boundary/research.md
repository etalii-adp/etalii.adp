# Research: Every Tool of Plicea Reaches Plicea Only Through Its System Tools

Made against etalii.adp.ide.plicea `develop` at `2726b86`. Each item is a decision, why, and what else was weighed.

## R1 - Where a face's type and its implementation live

- **Decision**: A face's types are exported by its system tool (`src/tools/ide/<tool>/public.ts`, and `client/` for page-only members); the implementation stays in the core, where the page (`src/core/client/common/ide/tool-host.ts`) and the program (`src/core/service/workspace/`) already answer the faces. A system tool's folder may import the core; no other tool may.
- **Rationale**: The page's faces are already built this way (spec 113, the IDE system tools of plicea PRs 157, 161, 164). The engines behind the faces (sharing, git, the storage) are used by the core itself, so moving them into a tool would make the core import a tool.
- **Alternatives**: Moving each engine into its system tool (rejected: every collaborate module of `src/core/storage/collaborate/` is imported by the core's guest backend, shared page or contract, see R3); a separate `src/contract/` package (rejected: a second place for the same faces).

## R2 - How a tool's service side is handed its faces

- **Decision**: `src/tools/_service/host.ts` declares `ServiceHost`, one member per service face, keyed by the face's name as `ToolHost` is (`git`, `io`, `hierarchy`, `collaboration`, `settings`, `problems`, `agent`, `administration`). A tool's `service/service.ts` may export its statement as a function of the host, `service: (host: ServiceHost) => ToolService`, as a sharing already may be a function of its kit. Store tools keep `serve(host: StoreHost)`; `StoreHost` extends `ServiceHost`. `SERVICE_FACES` in `src/tools/system.ts` names the system tool of each member, and `test/unit/tool-interface.test.ts` holds a tool's `host.<face>` use on its service side against its dependencies as it does on the page side.
- **Rationale**: One handing point, typed, and the same check on both sides; no global registry a tool could reach without declaring it.
- **Alternatives**: Faces as importable singletons (rejected: unchecked by dependencies, and the online version's in-page service would share them across scopes); a separate service-side contract with its own names (rejected by the settled question of FR-011).

## R3 - The `collaborate` page's eight core modules

- **Decision**: `protocol`, `host`, `guest`, `wire`, `link`, `canvas`, `forms` and `patch` of `src/core/storage/collaborate/` stay in the core and are offered as `ide-collaboration`'s engine face (`src/tools/ide/ide-collaboration/client/engine.ts` on the page, `public.ts` for the types both sides use). `collaborate` and the 12 sharing tools import only that face.
- **Rationale**: Each of the eight is imported by the core too (the guest backend `core/service/backends/guest/`, the shared page, `contract.ts`, the titlebar or the document area), so none is the tool's alone. All 39 imports from the 12 tools are type-only.
- **Alternatives**: Moving them into `collaborate` (rejected: the core would import a removable tool, which principle VIII forbids).

## R4 - Settings

- **Decision**: `ide-settings` is a system tool with a page face (`setting`, `settingsOf`, today `host.shell.setting` and the contract's `settingsOf`) and a service face (a tool's own settings at the levels host, user, workspace, project, checked against its `settings-schema.json` with the runtime check of plicea PR 197). `knowledge-designer`, `knowledge-scribbles` and `web-page` read their settings through it instead of `core/disk/settings`.
- **Rationale**: Settings are a concern of their own with layered levels and schemas; putting them in `ide-shell` would make the shell the owner of a disk format.
- **Alternatives**: Under `ide-hierarchy` (rejected: settings are no item of the hierarchy); leaving `disk/settings` as a contract module (rejected: it holds values and paths, not a contract).

## R5 - `ide-io` and Plicea principle IV

- **Decision**: `ide-io` has three faces, each declared on its own: **files** (read, stat, resolve a real path, list, write) held inside the project's root folder and the calling account's part of the program's data folder; **processes** (run a command the tool names in its statement, from a fixed table, with arguments as a list, never through a shell, its working folder inside the project's root); **network** (requests to the hosts the tool declares). Git is not a process of `ide-io`: it stays in `src/core/git/` and is reached through `ide-git` (constitution VII, FR-009).
- **Rationale**: Principle IV already holds git to a table without a shell and paths inside the root; the same rules for any other process keep the program as safe as it is. Declared hosts make an unexpected request visible in review.
- **Alternatives**: A free `exec` (rejected: principle IV); no processes face at all (rejected: the settled question chose three faces, and agents of tools such as a test runner will need one).

## R6 - What each host offers of `ide-io`

- **Decision**: The program offers all three faces. The hostable download offers files and network, and processes only where its service is configured to allow them. The online version offers files on its clone in the browser (`core/git/browser/file-system.ts`), network only through the relay as principle IV allows, and no processes. A face a host lacks answers a refusal that names the face once, shown in the Problems panel; a tool whose dependency on that face is optional keeps working without it.
- **Rationale**: One place says what a host can do, instead of each tool guessing.

## R7 - Versions of the boundary

- **Decision**: Each system tool and each library a package may name (`page-base`, the tool kit, the generated storage contract) carries a semantic version in its `tool.ts` (`version: '1.0.0'` at the start). `tools.mjs` writes them into a generated index of system versions. A packaged tool's dependencies (the declarations other work is adding, with a minimum, a maximum and whether optional) name the ranges it was built against. The major number rises when a face changes incompatibly, the minor when it grows.
- **Rationale**: Settled on 2026-12-13 (a version per system tool); a change to one face refuses only the packages that use it.
- **Open dependency**: The shape of a dependency entry is the other work's. If it lands as `dependencies: { tool, min, max, optional }[]` this plan uses it as is; any other shape is mapped in part H and recorded in `record.md`.

## R8 - Typing what Plicea lends

- **Decision**: The build writes one declaration file of every lent module (`tsc --emitDeclarationOnly` over the modules `tool-modules.mjs` lists), versioned with the system tools, and `tool-package.mjs` typechecks a tool's folder against it before it packages. At run time `lendModules` takes a typed record generated by `tools.mjs` instead of `Record<string, unknown>`.
- **Rationale**: The package is built against exactly what is lent; nothing is cast on use.
- **Alternatives**: Publishing the contract as an npm package (rejected for now: no package is published from Plicea, and the folder and repository locations of spec "tool versions" are how tools arrive).

## R9 - Checking a package before it runs

- **Decision**: `tool-package.mjs` already rewrites every outside import as `plicea.module(path)`; it now also writes into `tool.json` the names each package imports of each lent module (`imports`). Loading compares `dependencies` with the system versions and `imports` with the lent modules' exports, and refuses before `client.js` or `service.js` is evaluated. A `tool.json` without `dependencies` is refused as made for no known contract. `plicea` is no longer written or read.
- **Rationale**: Both checks are cheap and complete; nothing fails at the first call.

## R10 - Built-in tools as packages (part I)

- **Decision**: After plicea PR 200 (`dist/pages`, `dist/workspace`), `build.mjs` packages every tool of the loadable sets into `dist/tools/<tool>@<version>/` and writes `dist/tools/index.json`: per kind its label, icon, set, place in the catalogue, accepted parents, settings schema, version and package path. Pages read the index at start and load `client.js` when a document of the kind is first opened; the program loads `service.js` when a project that holds the kind opens. The online version serves `dist/tools/` as static files from plicea.net. System tools, `base` (`git-storage`, `collaborate`) and the administration portal's tools stay bundled.
- **Rationale**: One loading path for every version; the index keeps start-up free of per-tool requests.
- **Alternatives**: Keeping bundled tools and only indexing (rejected: two loading paths stay).

## R11 - The exception list

- **Decision**: `scripts/checks.boundary.json` lists, per importing file, the core modules it still imports, with one reason per tool (for example "git-storage: until part E"). `checks.mjs` refuses an import not on the list and an entry no longer used, as it does for `checks.layers.json`. Type-only imports count (FR-031).
- **Rationale**: The established pattern of the repository; it can only shrink.
