# Implementation Plan: Every Tool of Plicea Reaches Plicea Only Through Its System Tools

**Branch**: `claude/project-thread-gr3zoc` (a cloud session's branch; the feature's name is `116-plicea-ide-tool-boundary`) | **Date**: 2026-12-13 | **Spec**: [plicea-ide-tool-boundary.spec.md](plicea-ide-tool-boundary.spec.md)

**Input**: Feature specification from `specs/116-plicea-ide-tool-boundary/plicea-ide-tool-boundary.spec.md`, approved on 2026-12-13 ("Approve, plan now"), its five questions settled the same day. Made against etalii.adp.ide.plicea `develop` at `2726b86`. Nothing is built before this plan and its tasks are approved.

## Summary

Every tool that can be taken away reaches Plicea only through the faces of the system tools, on the page side as today and now on the service side too. The system tools are the only tools that import the core; each gets a service face beside its page face, a semantic version, and a place in the dependency declarations that other work is adding. Three system tools are added (`ide-administration`, `ide-io`, `ide-settings`); `host.capability` goes. A packaged version of a tool says which system tool versions and which lent exports it was built against, and Plicea refuses it before its code runs when they do not fit. Last, the tools Plicea comes with become packages themselves. The work is done in ten parts, each delivered as its own pull request:

| Part | What it does | Spec |
| --- | --- | --- |
| A | The boundary check: every import of `src/core/` from a tool that is not a system tool is refused unless `scripts/checks.boundary.json` lists it with its reason; the list starts with today's 171 crossings and only shrinks; raw input and output under `src/tools/` refused the same way. `BACKEND_TOOL` no longer exempts | C3 FR-010, FR-013, FR-031; C2 FR-005 |
| B | `ServiceHost`: the service faces of the system tools, typed in `src/tools/_service/host.ts`, put together in `src/core/service/workspace/service-host.ts`, handed to a tool's service statement; the dependency check covers service faces | C3 FR-011, FR-012 |
| C | `ide-collaboration` faces: the sharing types the 12 tools and `_service/statement.ts` use, and the sharing engine the `collaborate` page uses, re-exported by the system tool | C3 FR-015, FR-016 |
| D | `ide-hierarchy` service face (identity, documents, texts, changes, merges of texts, views, rules) and the new `ide-settings` (both sides) | C4 FR-018, FR-020 |
| E | `ide-git` service face and the new `ide-io` (files, processes, network); `git-storage` moves onto them and the store host; each host says what it offers | C2 FR-006 to FR-009; C3 FR-014 |
| F | `ide-administration` replaces `host.capability`; `admin-repository`'s repository type through it | C1 FR-001 to FR-004 |
| G | The kit split: the contract's names stay in the kit, page primitives become the `page-base` library, storage helpers come through the faces that own them | C4 FR-019 |
| H | Versions and package checks: a version per system tool and library, `tool.json` names its dependencies and its imports of lent modules, loading compares both before running a package, lent modules typed by a generated declaration | C5 FR-025 to FR-030, FR-032 |
| I | Built-in tools as packages (P3): `dist/tools/<tool>@<version>/`, a build-time index, lazy loading, the online version, the shared view, guests and the worker | C6 FR-033 to FR-038 |
| K | The core imports no tool (C7): a check refuses an import of `src/tools/` from `src/core/` outside the listed composition root and any core⇄tools cycle; `ide-symbols` and the code highlighter are handed to the core at start-up instead of imported | C7 FR-039 to FR-043 |
| J | Documentation, principles and record: `docs/`, `architecture.md`, constitution VIII and Plicea principle I, `record.md` with SC-001 to SC-006 measured | FR-021, FR-024 |

Part K (added 2026-12-13) can follow part A at once, independently of the others. Parts A and B come first; C to G each shrink the exception list of part A and can follow in any order; H needs the dependency declarations of the other work; I needs H and the `dist/` layout of plicea PR 200.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: Preact, `@preact/signals-core`, esbuild, `@bufbuild/protobuf`, `yaml`, Ajv (settings schemas, plicea PR 197), oxlint, Prettier. No new dependency.

**Storage**: No stored format changes of projects. `tool.json` of a package gains `dependencies` and `imports` and loses `plicea` (contract in [contracts/package.md](contracts/package.md)).

**Testing**: `npm run check` (types, lint, `checks.mjs` with its layers and the new boundary list), `node test/unit/run.mjs <file>`, `npm run test:tools` (`addable.mjs`, `removable.mjs`), page walks with `node test/e2e/run.mjs '<names>'`. Full runs on the Mac mini or in the pull request's checks, not in the cloud container.

**Target Platform**: The pages in the browser (online version, shared view, guests), the program on Node, the hostable download and the desktop app (Electron).

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: Parts A to H change no bundle by more than 1%. Part I: the IDE page's bundle carries no code of a tool that can be taken away, start-up makes one request for the index and none per tool (SC-006).

**Constraints**: Nothing a person or an agent can do changes (SC-005); no test removed or loosened; constitution VII (all git through `src/core/git/`, one logger, checks not review) and Plicea principle IV (git only from `run.ts`, no shell, paths inside the root, one account never another's) hold.

**Scale/Scope**: 171 crossings to remove (157 backend, 14 `collaborate` page); 12 tools change their sharing imports; `git-storage` (about 2,240 lines) changes its 91 imports; 5 admin tools change one face; every loadable tool (`adp-users`, `github`) gets a packaged form in part I.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types over every project; the boundary is a check in `checks.mjs` with an exception list that only shrinks (part A); the logger stays the one way of logging and is a contract module; all git stays in `src/core/git/` (the `ide-git` face hands its port out, never a second runner) | Pass |
| Constitution VIII, tools taken away | System tools stay non-removable and kindless; every removable tool reaches Plicea through faces named in its dependencies; parity, agent meta, Problems and file checks unchanged; the list of system tools in VIII is amended in part J | Pass (amendment in J) |
| Plicea I, one set of pages | The faces are the same in the program and the online version; what differs is which faces a host offers, said in one place (part E) | Pass |
| Plicea II, example data | No example data moves | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a computer | `ide-io`'s processes face runs only the commands a tool declares, without a shell, inside the project's root; its files face holds paths inside the project and the program's data folder of the calling account; its network face reaches only the hosts the tool declares, and the online version only through the relay as today (research R5, R6) | Pass |
| Spec Kit process | Plan and tasks after approval; tasks ticked only once their plicea pull request merged | Pass |

Re-checked after Phase 1: the contracts add no exception to any principle.

## Project Structure

### Documentation (this feature)

```text
specs/116-plicea-ide-tool-boundary/
├── plicea-ide-tool-boundary.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── service-host.md  # the service faces of the system tools
│   ├── boundary-check.md
│   └── package.md       # tool.json, versions, load-time checks, build-time index
└── tasks.md             # /speckit-tasks
```

### Source Code (etalii.adp.ide.plicea)

```text
scripts/
├── checks.mjs                 # A: boundary rule, raw io rule; BACKEND_TOOL no longer exempts
├── checks.boundary.json       # A: the crossings still allowed, each with its reason (only shrinks)
├── tool-package.mjs           # H: dependencies and imports in tool.json; typecheck against the contract declaration
├── tool-modules.mjs           # G, H: lent modules after the kit split; declaration of lent modules
└── build.mjs                  # I: dist/tools packages and the index
src/tools/
├── _service/host.ts           # B: ServiceHost, SERVICE_FACES
├── _service/statement.ts      # B: service statement may take the host
├── system.ts                  # B, E, F: IDE_ADMINISTRATION, IDE_IO, IDE_SETTINGS; faces by side; versions (H)
├── loaded.ts                  # H: packageRefused compares dependencies, imports
└── ide/
    ├── ide-collaboration/public.ts, client/engine.ts   # C
    ├── ide-hierarchy/public.ts                         # D
    ├── ide-settings/{tool.ts,public.ts}                # D (new)
    ├── ide-git/public.ts                               # E
    ├── ide-io/{tool.ts,public.ts}                      # E (new)
    └── ide-administration/{tool.ts,public.ts}          # F (new)
src/core/
├── client/common/tool/contract.ts, kit.ts             # F, G: no capability; kit split
├── client/common/page-base/                           # G: the page-base library (dom, drag, keys, popups)
├── client/common/ide/tool-host.ts                     # F: host.administration
└── service/workspace/
    ├── service-host.ts                                # B: puts the service faces together
    ├── io.ts                                          # E: ide-io for the program
    └── tool-loading.ts                                # H, I: load-time checks; packages from dist/tools
src/tools/base/git-storage/service/*                   # E: onto host.git, host.io, store host
src/tools/base/collaborate/client/*                    # C: onto ide-collaboration's engine
src/tools/adp-users/*/service, disk, kind.ts           # C, D: faces instead of core
src/tools/adp-admin/*                                  # F
test/unit/tool-interface.test.ts                       # B, F: faces on both sides against dependencies
test/unit/boundary.test.ts                             # A: the check is seen to fail
test/unit/packages.test.ts                             # H: refused packages
test/tools/packaged.mjs                                # I: add and remove through packages
docs/system-tools.md                                   # J
```

**Structure Decision**: The faces' types live with their system tool (`src/tools/ide/<tool>/public.ts` and `client/`), their implementations stay in the core, where the page's and the program's parts are; a system tool's folder may import the core, which is what makes it the boundary (research R1).

## Complexity Tracking

| Exception | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A temporary exception list of 171 entries (part A) | Closing the boundary in one change would touch about 60 files and every tool at once | A big-bang change cannot be reviewed or reverted per concern; the list shrinks part by part and is empty of non-contract entries at the end of part G |
| Contract modules stay importable (logger, generated storage contract, tool contracts) | Constitution VII makes the logger the one way to log; a store tool answers the storage contract (spec 113) | Wrapping them in faces would add a second logger and a copy of a generated contract |
