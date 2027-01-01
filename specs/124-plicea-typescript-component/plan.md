# Implementation Plan: The TypeScript Component Compiles in Plicea

**Branch**: `claude/project-thread-6azqlf` (a cloud session's branch; the feature's name is `124-plicea-typescript-component`) | **Date**: 2026-12-24 | **Spec**: [plicea-typescript-component.spec.md](plicea-typescript-component.spec.md)

**Input**: The feature specification, approved by Peter on 2026-12-24 ("Approve, write the plan"). Made against etalii.adp.ide.plicea `develop` at `38e608e`. This plan was approved by Peter on a card (2026-12-24, 12:06 UTC, "Approve, tasks and build").

## Summary

A new library tool, `library-typescript`, holds the TypeScript 6 compiler and checks a folder of files it is handed. It runs in a worker beside the service: a worker thread in the program, and a worker that a page lends the service in the online version. The TypeScript component declares a check of its folder, a new general form of check whose findings are in any file of an item, and shows the result on its canvas. Building is that of `library-nodejs`, which learns to tell its output as it comes and to stop. Guests of a collaboration get the Problems window.

The work is seven parts, each a pull request of its own:

| Part | What it does | Spec |
| --- | --- | --- |
| A | Work beside the service: the `worker` side of a package, its worker in the program and in the online version ([tool-worker.md](contracts/tool-worker.md)) | FR-007, FR-012 |
| B | Checks of a folder: `folderChecks`, findings in any file, the state of a check for the pages ([folder-checks.md](contracts/folder-checks.md)) | FR-004, FR-006 |
| C | `library-typescript`: the compiler, the declarations, missing packages, the test set ([library-typescript.md](contracts/library-typescript.md)) | FR-005, FR-007 to FR-011 |
| D | The TypeScript component checks: its folder check, its state on the canvas, its setting, what a new one starts with, the agent's `check`; the example is made to compile | FR-001 to FR-004, FR-013, FR-019, FR-022, FR-023 |
| E | The TypeScript component builds: Install, Build and Stop, output as it comes, errors listed once, the agent's `build`; `library-nodejs` changes for the Node.js tools too | FR-014 to FR-018, FR-020 |
| F | Guests see the problems of what is shared with them, for every tool | FR-021 |
| G | The documentation, the screenshots, plicea.net and `record.md` with SC-001 to SC-007 | FR-024 |

A, E and F can be made at once. B needs A, C needs A, D needs B and C, and G comes last. E's changes of `library-nodejs` need nothing; its buttons on the component's canvas need D. After D the online version does all it will do, apart from collaboration.

## Technical Context

**Language/Version**: TypeScript 7 for Plicea's own code (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: As today. New: `typescript` 6.0.3 under an alias of its own (Apache-2.0), `@types/react` and `csstype` (MIT), all bundled into the worker of `library-typescript` alone. Research R1.

**Storage**: No new file or stored form. A setting, `toolSettings.tscomponent.check`.

**Testing**: `npm run check`; unit tests for the worker, the folder check and the compiler with a test set compared with `tsc`; `npm run test:tools`; page walks for checking online, building in the program and a guest. Each bug found leaves a test. Full runs on the Mac mini or in a pull request's checks, never in the cloud container.

**Target Platform**: The pages in the browser, the program on Node, the hostable download and the desktop app, on Windows, macOS and Linux.

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: SC-002: 2 s after an edit, 5 s from opening. Measured before building: 0.1 to 0.3 s and 1.1 to 2.3 s (research R5), without the download. SC-007: 200 files, 0.8 s, on no thread a person waits for.

**Constraints**: No code of a project runs without a person's act. The content security policy stays as it is. The page that opens a project without a component loads nothing more.

**Scale/Scope**: One new library tool; `component-tscript`, now a kind with no code, gets client, service, disk and tests; two general additions to the core (A, B), one to the collaboration (F), one to `library-nodejs` (E).

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution V, simplicity | Two general additions, each needed by a requirement; one compiler, one way of handing it files | Pass |
| Constitution VII, TypeScript | Strict types and the checks of `checks.mjs`; no local exception | Pass |
| Constitution VIII, tools taken away | `library-typescript` and `component-tscript` are each one folder and name what they need; the library is a tool of its own (Peter, 2026-12-14); the core names neither | Pass |
| Constitution VIII, parity, Problems, checks | The agent checks and builds as a person does, with meta and typed parameters; findings only in the Problems; the service checks on every change; guests see them | Pass |
| Plicea I, one set of pages | The same compiler and the same check in both places; only where the worker runs differs, behind one contract | Pass |
| Plicea II, example data is data | The example's change is in `examples/components/outage-map` | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a computer | The check runs Plicea's compiler on text, with no disk, process or network, and ignores compiler plugins; installing and building are a person's act or the agent's under the rules of the Node.js Project; reading stays inside the project's folders | Pass |
| Plicea V, simplicity | One runtime dependency, with a licence that fits; alternatives in research R1 | Pass |
| Spec Kit process | Tasks after Peter's approval of this plan; ticked only once their pull request merged | Pass |

Re-checked after Phase 1: the contracts add no import of the core from a tool and no stored form. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/124-plicea-typescript-component/
├── plicea-typescript-component.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── tool-worker.md
│   ├── folder-checks.md
│   ├── library-typescript.md
│   └── agent.md
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/
├── platform/service/statement.ts        # folderChecks, ToolWork (A, B)
├── platform/service/tool-service.ts     # worker for calls (A)
├── loader/loaded.ts                     # worker in tool.json (A)
├── service/workspace/tool-workers.ts    # new: the worker threads of the program (A)
├── service/workspace/project.ts         # runs folder checks, findings by file (B)
├── service/backends/worker/             # a page lends a worker (A)
├── client/worker/main.ts                # asks a page for one (A)
├── client/collaborate/main.ts           # the Problems window of a guest (F)
└── storage/contract/…/status.proto      # tool_code, the state of a check (B)
scripts/tool-package.mjs                 # builds worker.js (A)
src/tools/ide/ide-problems/              # problems.checked (B), read-only for guests (F)
src/tools/libraries/
├── library-typescript/0.0.1/            # new (C): tool.ts, public.ts, check.ts, findings.ts, worker/, docs/, tests/
└── library-nodejs/0.0.1/                # calls.ts, client/runner.ts: build told as it comes, stopped, a folder item (E)
src/tools/adp-users/component-tscript/0.0.1/
├── tool.ts                              # needs, io, discovery, runs (D, E)
├── disk/starter.ts                      # what a new one starts with (D)
├── client/                              # the state and the buttons on its canvas, its setting, runs (D, E)
├── service/                             # folder check, agent, calls (D, E)
└── tests/
examples/components/outage-map/src/      # parts.tsx, env.d.ts, OutageMap.tsx (D)
docs/tools.md, docs/architecture.md, docs/ide-page.md (each part), etalii.adp.ide.plicea.site/docs (G)
```

**Structure Decision**: what is about TypeScript is in the library tool, what is about a component in its own tool, and what any tool can use, a worker and a check of a folder, in the core behind a contract.

## Risks

- **A worker lent by a page** is new in Plicea and the part most likely to hold surprises, with several tabs and a page that closes in the middle. Part A is built first, with a page walk for both cases.
- **Findings that follow from missing packages** (research R6) were tried on two sets of files. The test set of part C has to widen that before D is merged.
- **Part F touches every tool's collaboration.** It is separate, so that it can wait without holding up the rest.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A fourth side of a tool's package, run in a worker | FR-012 and SC-007: the compiler is 1.8 MB to download and takes up to seconds | Importing it on the service would load it for every visitor of the online version and hold up every answer while it checks |
| A second TypeScript beside the one Plicea is built with | The check has to run in a browser (FR-004) | Version 7 has no build for a browser yet |
