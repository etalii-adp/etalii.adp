# Implementation Plan: Git Storage and Collaboration as Tools Other Tools Depend On in Plicea

**Branch**: `claude/project-thread-d8ee3g` (a cloud session's branch; the feature's name is `113-plicea-store-tools`) | **Date**: 2026-12-09 | **Spec**: [plicea-store-tools.spec.md](plicea-store-tools.spec.md)

**Input**: Feature specification from `specs/113-plicea-store-tools/plicea-store-tools.spec.md`, approved by Peter on 2026-12-09 ("Approve, plan after F1/F2 merge"). Made against etalii.adp.ide.plicea `develop` at `a967ac5`, after F1 (PR 119) and F2, F4, F5, F7 (PR 120) merged. Nothing is built before Peter approves this plan.

## Summary

Git storage and collaboration become the two tools of a new set, `src/tools/base/`, that every portal is given. Neither has a kind, so neither can be placed in the hierarchy. The program hands git storage what it needs of the service through a declared `StoreHost`, and git's adapters get the program's files and watching through the port. The page's Git window and collaboration's page side reach the shell only through a `PagePart` declared in the tool contract. The work is done in eight parts, each delivered on its own:

| Part | What it does | Spec |
| --- | --- | --- |
| A | Tools without a kind (cannot be placed); the `base` set gathered by `tools.mjs` and given to every entry that gets a set; `needs` across sets; duplicate folder names refused | C2, FR-006, FR-007 to FR-009 |
| B | `GitHost` on the port: the Node adapter is handed the program's kept files and watching, the browser adapter its hosting address; `port.ts` imports nothing of `program/` | C3, FR-012 |
| C | `StoreHost` and the service statement's `serve`; the workspace and administration services call `serve` of their set; the core's fallback where no tool serves git | C3, FR-010, FR-011, FR-024 |
| D | `src/core/git/stores/` moves to `src/tools/base/git-storage/service/` and is served through `serve`; the `git-store` group leaves `checks.layers.json` | C1, FR-001, FR-004, FR-005, FR-013 |
| E | `PagePart` and `PageReach` in the tool contract; the Git window and its dialogs move to `src/tools/base/git-storage/client/`; `shell.ts`, `titlebar.ts` and `explorer.ts` read the parts | C1, FR-001, FR-002 |
| F | The collaboration helpers move to `src/tools/base/collaborate/` (registry of forms, JSON form, canvas forms, order); the channel stays in the storage; the text merge moves to `storage/merge-text.ts`; the thirteen sharing tools name `collaborate` in `needs` and import only its public face | C4, FR-014 to FR-018 |
| G | Collaboration's page side moves into the tool as a `PagePart` with `PageSharing` and the `collaborate` capability; the seven shell modules read the facet; the guest's shared view is put together from its set | C5, FR-019 to FR-021 |
| H | Guards and record: the removability test takes both away; the F1 build guard covers the `base` set; `docs/tools.md`, `architecture.md`, `docs/where-things-are.md`; `record.md` here with SC-001 to SC-007 measured | C6, FR-022 to FR-026 |

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`), ES modules, Node 24 for the program and the build scripts (as CI).

**Primary Dependencies**: Preact and `@preact/signals-core` for the pages, esbuild, `@bufbuild/protobuf`, `yaml`, oxlint. No new dependency.

**Storage**: No stored format changes. The Git service of the storage contract (`git_pb`) and the collaboration protocol of spec 102 stay as they are.

**Testing**: `npm run check` (types, lint, `checks.mjs` with its layers, builds), `node test/unit/run.mjs [name]`, `npm run test:tools` (`test/tools/addable.mjs`, `removable.mjs`), page walks with `node test/e2e/run.mjs '<names>'`. Locally first, as Peter asked; full suites in the pull request's checks.

**Target Platform**: The pages in the browser (showcase, guest view), the program on Node, the desktop app (Electron) which runs the program.

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: The login, projects and wizard pages load no more than on `develop` (SC-006); the IDE page's bundle no larger than 1% above `develop`.

**Constraints**: No visible change (User Story 6); no test removed or loosened (FR-025); principle IV unchanged (git started only from `src/core/git/program/run.ts`; one account never reaches another's, which `StoreHost.accounts` keeps).

**Scale/Scope**: About 2,240 lines of Git store, 4,000 lines of Git user interface, 1,200 lines of collaboration page side and 870 lines of collaboration helpers move; 13 tools change their statements; 55 layer exceptions go.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

Repository principles (`.specify/memory/repositories/etalii.adp.ide.plicea.md`):

| Principle | Check | Result |
| --- | --- | --- |
| I. One Set of Pages | The showcase and the program keep one set of pages; git storage serves both, through the browser adapter or the Node adapter. Tools reach the page only through the tool contract, which gains `PagePart`; `checks.mjs` keeps refusing other imports. | Pass |
| II. Example Data Is Data | No example data moves into code; none is touched. | Pass |
| III. Specified in etalii.adp | This plan and its tasks are in etalii.adp; differences found while building go to `record.md`. | Pass |
| IV. Safe on a Person's Computer | git is still started only from `run.ts`; `StoreHost` hands an account's own project only (`accountOf(call)` as today). | Pass |
| V. Simplicity | Two interfaces (`StoreHost`, `PagePart`) replace 55 + 11 imports; no dependency is added; `PagePart` serves both tools. | Pass |

Constitution of etalii.adp (`.specify/memory/constitution.md`): the spec, plan and tasks live in etalii.adp (I); the plan states how, the spec what (II). Pass.

Post-design re-check (after research, data model and contracts): no principle is affected by R1 to R11. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/113-plicea-store-tools/
├── plicea-store-tools.spec.md
├── plan.md              # this file
├── research.md          # R1 to R11
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── store-host.md    # StoreHost, GitHost, the fallback
│   └── page-part.md     # PagePart, PageReach, PageSharing
├── checklists/requirements.md
└── tasks.md             # made by /speckit-tasks after Peter approves this plan
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/git/
├── port.ts              # + GitHost
├── browser/             # handed GitHost
├── program/             # handed GitHost; run.ts unchanged
└── diff/
                         # stores/ is gone (part D)
src/core/service/workspace/
├── store-host.ts        # the program's StoreHost (part C)
├── no-git.ts            # fallback where no tool serves git (part C)
├── service.ts           # calls serve of its set, no serveGit
└── admin/service.ts     # same
src/core/storage/
├── merge-text.ts        # was collaborate/text.ts (part F)
└── collaborate/         # the channel: wire, link, protocol, host, guest, channel, avatars, patch, canvas types, SharedForm
src/core/client/common/
├── tool/contract.ts     # + PagePart, PageReach, PageSharing (parts E, G)
├── ide/                 # git*.ts, commit*, branches*, remotes*, shelf*, file-history, git-graph gone (part E)
└── collaborate/         # gone (part G)
src/tools/
├── base/                # new set (part A)
│   ├── git-storage/
│   │   ├── tool.ts      # no kind
│   │   ├── public.ts
│   │   ├── service/     # tool.ts (serve), the Git service's handlers
│   │   ├── client/      # tool.ts (page), the Git window and dialogs
│   │   └── tests/
│   └── collaborate/
│       ├── tool.ts      # no kind
│       ├── public.ts    # what sharing tools may use
│       ├── client/      # tool.ts (page), host, join, panel, presence
│       ├── service/     # tool.ts, registry of forms
│       └── tests/
├── kind.ts              # kind optional
├── service/statement.ts # + serve
├── service/store-host.ts
└── client/statement.ts  # + page
checks.mjs, checks.layers.json, build.mjs, tools.mjs, test/tools/removable.mjs
```

**Structure Decision**: one new set `src/tools/base/` with two tools; the core keeps the git port and adapters, the collaboration channel and the contract. R1 gives the reasons for a new set.

## Delivery

- Each part is one pull request into etalii.adp.ide.plicea `develop`, from `claude/project-thread-d8ee3g`, with auto-merge on (merge commit), naming this folder and the etalii.adp commit its tasks were taken from. Parts follow in order A to H; B and C may share a pull request if both are small.
- Each part is checked locally before its push (`npm run check`, the unit tests it touches, `npm run test:tools`, the walks named in [quickstart.md](quickstart.md)); the full suites run once per pull request in its checks. Fixes are batched, so a pull request's checks are not cancelled by a run of pushes.
- Tasks are ticked in etalii.adp only once their pull request has merged, in one ticking pull request per merged part or batch.

## Complexity Tracking

No principle is violated; nothing to justify.
