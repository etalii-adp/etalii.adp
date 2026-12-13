# Tasks: Every Tool of Plicea Reaches Plicea Only Through Its System Tools

**Input**: [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md), against etalii.adp.ide.plicea `develop` at `2726b86`.

**Tests**: Requested by the specification (FR-032: every check is seen to fail before it is trusted), so each check gets a test that fails against a deliberate break.

**Delivery**: Each phase below is one plicea pull request (the parts of the plan), opened ready with auto-merge (merge commit). A task is ticked here only once its pull request has merged. Full test runs on the Mac mini or in the pull request's checks.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Record the baseline: run `npm run check` and `npm run test:tools` on plicea `develop` and write the commit, the 171 crossings (157 backend, 14 `collaborate` page) and the CI run into `specs/116-plicea-ide-tool-boundary/record.md`
- [x] T002 Confirm the shape of the tool dependency declarations from the other work (field names of a dependency entry, where `needs` goes) and write the mapping this plan uses into `specs/116-plicea-ide-tool-boundary/record.md` (research R7)

## Phase 2: Foundational (part A: the boundary check; part B: ServiceHost)

**Blocks every user story.**

- [x] T003 Write `etalii.adp.ide.plicea/scripts/checks.boundary.json` listing every import of `src/core/` from `src/tools/` outside `src/tools/ide/` and `tests/`, type-only ones included, per file, with one reason per tool ("until part C/D/E/F/G")
- [x] T004 In `etalii.adp.ide.plicea/scripts/checks.mjs` refuse an import of `src/core/` from a tool file that is not a system tool unless it is a contract module (`src/core/log.ts`, `src/core/storage/gen/**`) or listed in `checks.boundary.json`; refuse a listed entry that no longer crosses; drop the exemption `BACKEND_TOOL` gives from this rule (contracts/boundary-check.md rules 1 and 3)
- [x] T005 In `etalii.adp.ide.plicea/scripts/checks.mjs` refuse `node:fs`, `node:child_process`, `node:net`, `node:http`, `node:https`, global `fetch(`, `WebSocket` and `XMLHttpRequest` under `src/tools/` outside `tests/` unless the list names the file (rule 2); list `git-storage/service/context.ts` and `ignore.ts`
- [x] T006 In `etalii.adp.ide.plicea/scripts/checks.mjs` name, in each refusal, the face that offers the imported module, from a table core module → face (rule 4)
- [x] T007 [P] Add `etalii.adp.ide.plicea/test/unit/boundary.test.ts`: a temporary tool importing `src/core/disk/identity` and one importing `node:fs` are refused, a stale list entry is refused; see each fail with the check disabled
- [ ] T008 Declare `ServiceHost` with members `hierarchy`, `collaboration`, `git`, `io`, `settings`, `problems`, `agent`, `administration` in `etalii.adp.ide.plicea/src/tools/_service/host.ts` (contracts/service-host.md); make `StoreHost` in `etalii.adp.ide.plicea/src/tools/_service/store-host.ts` extend it
- [ ] T009 Add `SERVICE_FACES` and the names `IDE_ADMINISTRATION`, `IDE_IO`, `IDE_SETTINGS` to `etalii.adp.ide.plicea/src/tools/system.ts`
- [ ] T010 Let `service/service.ts` export `service: ToolService | ((host: ServiceHost) => ToolService)` in `etalii.adp.ide.plicea/src/tools/_service/statement.ts`, and have `tools.mjs` gatherers call it with the host
- [ ] T011 Put the service host together in `etalii.adp.ide.plicea/src/core/service/workspace/service-host.ts` for the program and for the online version's in-page service; a member a host does not offer answers `{ unavailable: '<system tool>/<face>' }` (rule 2)
- [ ] T012 Extend `etalii.adp.ide.plicea/test/unit/tool-interface.test.ts` to read `host.<member>` use in a tool's `service/`, `disk/` and `kind.ts` and hold it against its dependencies; see it fail on a tool that drops one

**Checkpoint**: `npm run check` passes with the full exception list; the list can now only shrink.

## Phase 3: User Story 1 - A tool's backend is written against system tools only (P1) 🎯 MVP

**Goal**: Every tool but `git-storage` and the admin tools crosses into the core only through faces (parts C, D, G).

**Independent test**: `checks.boundary.json` holds only `git-storage` and `admin-repository` entries; adding `import type { DocumentIdentity } from '…/core/disk/identity'` to a tool's `service/` is refused naming `ide-hierarchy`.

### Part C: ide-collaboration

- [ ] T013 [US1] Export `Sharing`, `SharedForm`, `SharingKit`, `JsonKind`, `Shared`, `SharedObject`, `Change`, `Lines` from `etalii.adp.ide.plicea/src/tools/ide/ide-collaboration/public.ts` (research R3)
- [ ] T014 [P] [US1] Point the sharing imports of the 12 tools (`ai-prompt-queue`, `analysis-map`, `data-geojson`, `document-html`, `document-markdown`, `knowledge-causal-loop`, `knowledge-dependency-graph`, `knowledge-designer`, `knowledge-mind-map`, `knowledge-scribbles`, `knowledge-timeline`, `github-spec-kit`) and `etalii.adp.ide.plicea/src/tools/_service/statement.ts` at `ide-collaboration/public.ts`; name `ide-collaboration` (optional) in each tool's dependencies
- [ ] T015 [US1] Offer the sharing engine (`protocol`, `host`, `guest`, `wire`, `link`, `canvas`, `forms`, `patch` of `src/core/storage/collaborate/`) as `etalii.adp.ide.plicea/src/tools/ide/ide-collaboration/client/engine.ts`, and import it from `etalii.adp.ide.plicea/src/tools/base/collaborate/client/*.ts` and `service/*.ts` instead of the core
- [ ] T016 [US1] Remove the `collaborate` and sharing entries from `etalii.adp.ide.plicea/scripts/checks.boundary.json`; run the collaborate page walks and `test/unit/run.mjs collaborate`

### Part D: ide-hierarchy service face and ide-settings

- [ ] T017 [US1] Export `DocumentIdentity`, the document, text, change, merge-of-text, view and rule members the tools use from `etalii.adp.ide.plicea/src/tools/ide/ide-hierarchy/public.ts` and as `ServiceHost.hierarchy`
- [ ] T018 [P] [US1] Point `knowledge-causal-loop`, `knowledge-designer`, `knowledge-mind-map`, `knowledge-scribbles`, `web-page`, `data-ontology`, `github-spec-kit` and `etalii.adp.ide.plicea/src/tools/_service/inside.ts` at `ide-hierarchy` instead of `core/disk/identity`, `core/storage/{documents,text,changes,merge-text,views,rules}`
- [ ] T019 [US1] Create `etalii.adp.ide.plicea/src/tools/ide/ide-settings/` (`tool.ts` with `system: true`, `public.ts`): page face `settings` taking over `host.shell.setting` and `settingsOf` in `etalii.adp.ide.plicea/src/core/client/common/tool/contract.ts`, service face reading a tool's settings by level and checking them against its `settings-schema.json` (research R4)
- [ ] T020 [US1] Move `knowledge-designer`, `knowledge-scribbles` and `web-page` off `core/disk/settings` onto `host.settings`; every page tool that called `host.shell.setting` calls `host.settings.setting` and names `ide-settings`
- [ ] T021 [US1] Remove the part D entries from `etalii.adp.ide.plicea/scripts/checks.boundary.json`

### Part G: the kit split

- [ ] T022 [US1] Move `dom`, `drag`, `keys` and `popups` behind the `page-base` library `etalii.adp.ide.plicea/src/core/client/common/page-base/index.ts`, named in dependencies by the tools that use it
- [ ] T023 [US1] Take `storage/text`, `storage/rules`, `storage/remotes`, `storage/changes` and `storage/backend` out of `etalii.adp.ide.plicea/src/core/client/common/tool/kit.ts`; tools get them from `ide-hierarchy` or `ide-git`'s page faces
- [ ] T024 [US1] Update the lent modules in `etalii.adp.ide.plicea/scripts/tool-modules.mjs` and the names `test/unit/tool-interface.test.ts` reads; `npm run test:tools` passes

**Checkpoint**: SC-001 holds for every tool but `git-storage` and `admin-repository`.

## Phase 4: User Story 2 - The storage tools reach git, files and the network through system tools (P1)

**Goal**: `git-storage` on `ide-git`, `ide-io` and the store host (part E).

**Independent test**: `git-storage` has no list entry; git steps unchanged in the program; in the online version a step needing processes is refused with one Problems row.

- [ ] T025 [US2] Create `etalii.adp.ide.plicea/src/tools/ide/ide-io/` (`tool.ts` `system: true`, `public.ts`) with faces `files`, `processes`, `network`, each a dependency of its own (`ide-io/files` …); implement them for the program in `etalii.adp.ide.plicea/src/core/service/workspace/io.ts`: files held inside the project's root and the calling account's data folder, processes only from the commands the tool declares, arguments as a list, no shell, working folder inside the root, network only to declared hosts (research R5)
- [ ] T026 [US2] Offer `ide-io` per host in `etalii.adp.ide.plicea/src/core/service/workspace/service-host.ts`: program all faces; hostable download files and network, processes where configured; online version files on its clone (`core/git/browser/file-system.ts`), network through the relay, no processes (research R6)
- [ ] T027 [US2] Export the git port, changelists, shelves and status readers as `ServiceHost.git` from `etalii.adp.ide.plicea/src/tools/ide/ide-git/public.ts` (no second way of running git, FR-009)
- [ ] T028 [US2] Move the 91 imports of `etalii.adp.ide.plicea/src/tools/base/git-storage/service/*.ts` onto `host.git`, `host.io.files`, `host.hierarchy` and the store host; `context.ts` and `ignore.ts` use `host.io.files` instead of `node:fs`; only `src/core/log.ts` and `src/core/storage/gen/**` stay
- [ ] T029 [P] [US2] Add `etalii.adp.ide.plicea/test/unit/io.test.ts`: a path outside the root, a command not declared and a host not declared are each refused; see each fail against a face that does not check
- [ ] T030 [US2] Remove the `git-storage` entries from `etalii.adp.ide.plicea/scripts/checks.boundary.json`; run the git page walks and `src/tools/base/git-storage/tests`

## Phase 5: User Story 3 - The administration portal's own faces are system tools too (P2)

**Goal**: `ide-administration` replaces `host.capability` (part F).

**Independent test**: `ToolHost` has no `capability`; admin tools name `ide-administration`; admin tests pass unchanged.

- [ ] T031 [US3] Create `etalii.adp.ide.plicea/src/tools/ide/ide-administration/` (`tool.ts` `system: true`, `public.ts`) offering `accounts` (`HostAccounts`) and `administration` (`HostAdministration`) as `host.administration`, and the repository facts (`core/disk/repository` types) as `ServiceHost.administration`
- [ ] T032 [US3] Remove `capability`, `ToolCapabilities` and `CapabilityName` from `etalii.adp.ide.plicea/src/core/client/common/tool/contract.ts` and `kit.ts`; answer `host.administration` in `etalii.adp.ide.plicea/src/core/client/common/ide/tool-host.ts`; every page but the administration portal says it offers no administration where it is asked (FR-003)
- [ ] T033 [P] [US3] Move `admin-portal`, `admin-users`, `admin-user`, `admin-workspace` and `admin-repository` (`client/facts.ts` included) onto `host.administration` and name `ide-administration`; remove their list entries
- [ ] T034 [US3] Update `etalii.adp.ide.plicea/test/unit/tool-interface.test.ts` (no `ToolCapabilities` groups); run the admin page walks

**Checkpoint**: `checks.boundary.json` is empty (SC-001, SC-002, SC-003).

## Phase 6: User Story 4 - A packaged tool that does not fit is refused before it runs (P2)

**Goal**: Versions and load-time checks (part H). Needs the dependency declarations (T002).

**Independent test**: quickstart step 5.

- [ ] T035 [US4] Give every system tool and library (`page-base`, the kit, the storage contract) `version: '1.0.0'` in its `tool.ts`; have `etalii.adp.ide.plicea/scripts/tools.mjs` write the generated index of system versions
- [ ] T036 [US4] In `etalii.adp.ide.plicea/scripts/tool-package.mjs` write `dependencies` (from the tool's declarations) and `imports` (lent module → names) into `tool.json`, stop writing `plicea` (contracts/package.md)
- [ ] T037 [US4] Write the declaration of every lent module in the build and typecheck a tool's folder against it in `etalii.adp.ide.plicea/scripts/tool-package.mjs` before packaging; type `lendModules` in `etalii.adp.ide.plicea/src/tools/loaded.ts` by a generated record instead of `Record<string, unknown>` (research R8)
- [ ] T038 [US4] In `etalii.adp.ide.plicea/src/tools/loaded.ts` (`packageRefused`) and `etalii.adp.ide.plicea/src/core/service/workspace/tool-loading.ts` refuse, before any code is evaluated, a package without `dependencies`, with a required range this Plicea does not offer, or importing an export a lent module lacks; an optional dependency that does not fit loads the package without it; drop the `plicea` field
- [ ] T039 [US4] Show each refusal in Settings › Tools and as a Problems row (`etalii.adp.ide.plicea/src/core/client/common/ide/` settings tools page)
- [ ] T040 [P] [US4] Add `etalii.adp.ide.plicea/test/unit/packages.test.ts`: the three refusals of contracts/package.md and a fitting package that loads; see each refusal fail with its check removed

## Phase 7: User Story 5 - Built-in tools are packages too (P3)

**Goal**: Part I. Needs Phase 6 and plicea PR 200 (`dist/` layout).

**Independent test**: quickstart step 6.

- [ ] T041 [US5] In `etalii.adp.ide.plicea/scripts/build.mjs` package every tool of `src/tools/adp-users` and `src/tools/github` into `dist/tools/<tool>@<version>/` and write `dist/tools/index.json` (tool, type, version, set, at, label, icon, accepts, settingsSchema, package); system tools, `base` and `adp-admin` stay bundled
- [ ] T042 [US5] Read the index at start for labels, icons, the catalogue, accepted parents and settings schemas, instead of the bundled gatherers, in the pages and the program
- [ ] T043 [US5] Load a kind's `client.js` when its first document opens, and its `service.js` when a project holding the kind opens, through the same path as an added version, in `etalii.adp.ide.plicea/src/core/service/workspace/tool-loading.ts` and the page loader
- [ ] T044 [US5] Serve `dist/tools/` as static files in the online version and load tools the same way in the shared collaborate view, the guest pages and the online version's worker
- [ ] T045 [US5] Add `etalii.adp.ide.plicea/test/tools/packaged.mjs` (add and remove a tool through its package) and run `npm run test:tools` on the packaged path; measure SC-006

## Phase 7b: The core imports no tool (part K, C7, added 2026-12-13)

**Goal**: The core reaches the system tools and the code highlighter by being handed them; no core⇄tools cycle remains.

**Independent test**: `node scripts/checks.mjs` refuses an import of `src/tools/ide/ide-symbols/client/icons` added to `src/core/client/common/ide/canvas.tsx`; the composition-root list names only the modules that take the gatherers.

- [ ] T049 In `etalii.adp.ide.plicea/scripts/checks.mjs` refuse an import of `src/tools/` from `src/core/` unless `etalii.adp.ide.plicea/scripts/checks.boundary.json` lists it under a `composition-root` group with its reason, and refuse any import cycle between `src/core/` and `src/tools/` (type-only imports count); add the cases to `etalii.adp.ide.plicea/test/unit/boundary.test.ts` and see them fail with the check disabled (FR-039, FR-042)
- [ ] T050 List today's core → tools imports in `etalii.adp.ide.plicea/scripts/checks.boundary.json`: the composition root with its reason, and the 28 `ide-symbols` imports and the code highlighter import as crossings to remove
- [ ] T051 Hand `ide-symbols`' client (icons, `ico`, the picker, the menu icons) to the core at start-up through the composition root (`etalii.adp.ide.plicea/src/core/client/common/tools-given.ts` or the page's start), and replace the 28 direct imports under `etalii.adp.ide.plicea/src/core/client/` with what is handed (FR-040)
- [ ] T052 Let the code designer hand its highlighter through its statement, and have `etalii.adp.ide.plicea/src/core/client/common/ide/tools/code.ts` use what is handed, showing plain text where the designer is not there (FR-041)
- [ ] T053 Take the removed entries off `etalii.adp.ide.plicea/scripts/checks.boundary.json`; run `npm run check`, `npm run test:tools` and the page walks of the IDE page; measure SC-007

## Phase 8: Polish & Cross-Cutting (part J)

- [ ] T046 [P] Write `etalii.adp.ide.plicea/docs/system-tools.md`: every system tool with its page and service faces, its version, and what a tool engineer imports instead of each former core module (FR-024); update `etalii.adp.ide.plicea/architecture.md` and `etalii.adp.ide.plicea/docs/where-things-are.md`
- [ ] T047 [P] Amend constitution principle VIII's list of system tools in `.specify/memory/constitution.md` (`ide-symbols`, `ide-administration`, `ide-io`, `ide-settings`, service faces) and Plicea principle I in `.specify/memory/repositories/etalii.adp.ide.plicea.md` (tools reach Plicea through system tool faces on both sides), with their sync reports
- [ ] T048 Measure SC-001 to SC-007 and record each, with the plicea commits, in `specs/116-plicea-ide-tool-boundary/record.md`

## Dependencies & Execution Order

- Part K (Phase 7b) needs only Phase 2's part A and can run beside Phases 3 to 5.
- Phase 1 → Phase 2 (A, then B) → Phases 3, 4, 5 in any order (each shrinks the list) → Phase 6 (needs T002) → Phase 7 (needs Phase 6 and plicea PR 200) → Phase 8.
- Within Phase 3, parts C, D and G are independent pull requests.

## Parallel Opportunities

- T007 beside T008 to T011; T014 across the 12 tools; T018 across its tools; T029 beside T025 to T028; T033 across the five admin tools; T040 beside T036 to T039; T046 beside T047.

## Implementation Strategy

- **MVP**: Phases 1, 2 and 3: the boundary is a check, and every tool but `git-storage` and the admin tools is on faces.
- Then Phase 4 and Phase 5 empty the list; Phase 6 makes packages safe; Phase 7 last, as settled.
