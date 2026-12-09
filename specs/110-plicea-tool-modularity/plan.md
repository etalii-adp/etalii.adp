# Implementation Plan: Tools That Are Added and Removed by Their Folder Alone in Plicea

**Branch**: `claude/project-thread-dyedtf` (a cloud session's branch; the feature's name is `110-plicea-tool-modularity`) | **Date**: 2026-12-09 | **Spec**: [plicea-tool-modularity.spec.md](plicea-tool-modularity.spec.md)

**Input**: Feature specification from `specs/110-plicea-tool-modularity/plicea-tool-modularity.spec.md`, approved on 2026-12-08. On 2026-12-09 the owner allowed the plan to be made before spec 109 is finished ("yes, but do not build until spec 109 part 3 is finished"), so this plan is made against etalii.adp.ide.plicea `develop` at `b0b2ef3` (spec 109 parts 1 and 2 merged, part 3 under way), and nothing of it is built before spec 109's part 3 (T041 to T053) has merged.

## Summary

Plicea's tools are already found by their folders and reach the page only through a contract. What still ties the shared code to particular tools runs through names, data and generated files. This plan removes those ties in eight parts, each delivered on its own:

| Part | What it does | Spec |
| --- | --- | --- |
| A | `system: true` on the five structure tools; one module that names them; the existing kind-name test becomes a rule of `checks.mjs` with no blanket exemptions; the removability test also runs the unit tests, the wizard's recipes and the example without the tool | C1, C3 |
| B | What the shared code knows of a kind (the wizard's recipes and areas, the code editor's special case, the ontology lookup) is said by the tool in its folder; `src/service/backends/_example/` is split into `examples/source/` and `src/service/workspace/example/` | C2, C10 |
| C | Relations by name go; a container's defaults are its kind's `takes`; a context-menu popup changes a container's accepted tools through one new storage call | C4 |
| D | A typed statement per tool replaces the regular-expression discovery; every set (ADP, GitHub, admin) is gathered by `tools.mjs`; the sets are handed to the shared code at its entry points | C5 |
| E | A neutral test tool; one-tool tests move into the tools' folders; a test-support module for tools | C8 |
| F | A tool's public face (`public.ts`); libraries of a set (`src/tools/<set>/_lib/`) for the knowledge-graph querying and the geographic drawing | C7 |
| G | The form, flow, check and code designers become designer building blocks under `src/tools/designers/`, with their documents' shapes; `HostTools` and `modelNamed` leave the contract | C6 |
| H | A tool is given its host as a parameter and keeps its state per view; the form on disk moves from `src/service/disk/` to `src/disk/` | C9 |

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`), ES modules, Node 22 for the program and the build scripts.

**Primary Dependencies**: Preact 11 for the pages, esbuild for the bundles, `@bufbuild/protobuf` and `buf` for the storage contract, `yaml`, `ajv` for the settings schemas, oxlint for lint. No new dependency.

**Storage**: Projects on disk as `project-format.md` has them (spec 096); a level's `accepts` is already a field of its settings (`src/service/disk/settings.ts`) and of `Item` in `solution.proto`.

**Testing**: `npm run test:unit` (node:test, `test/unit/run.mjs` also collects `src/tools/<set>/<tool>/tests/`), `npm run test:tools` (`test/tools/removable.mjs`), the Playwright walks under `test/e2e/`, and `node checks.mjs`. Full runs go on Peters-Mac-mini (project rule for long runs).

**Target Platform**: The pages in a browser (showcase on a clone, user and administration portals), the program on a person's computer, the worker of the showcase.

**Project Type**: Web application with a local program; one repository, `etalii.adp.ide.plicea`.

**Performance Goals**: SC-008: build, unit tests and browser tests each at most 10% slower than before.

**Constraints**: Nothing a person sees changes except the new popup (FR-038); spec 109 part 3 merged first (FR-039); the thread "Restructure Plicea repository folders" moves `src/` to `src/core/` only after every pull request of this feature has merged, and is told when.

**Scale/Scope**: 65 tools in three sets (61 ADP, 1 GitHub, 5 admin; `src/tools/github/` is gathered with the ADP set), 13 files of shared code that import a set's gatherers, about 30 kind names in `wizard.ts`, 10 tools in `test/tools/removable.json`.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

**etalii.adp constitution**

| Principle | Check | Result |
| --- | --- | --- |
| I. One Source of Truth | The feature changes no ADP format; the form of a project on disk (spec 096) keeps `accepts` as it is | Pass |
| II. Implementable from the Document Alone | No specification document of a language changes | Not affected |
| III. Precise Normative Language | The spec uses RFC 2119 key words; contracts here are informative for the code | Pass |
| V. Simplicity | No new dependency; every new construct answers a requirement (FR numbers in [research.md](research.md)) | Pass |
| VI. No Rider warnings | No C# | Not affected |
| Development workflow | Code lands in etalii.adp.ide.plicea, checked against its principles below | Pass |

**etalii.adp.ide.plicea principles**

| Principle | Check | Result |
| --- | --- | --- |
| I. One Set of Pages | The popup is part of the one set of pages; it asks the storage, never a backend; the tool contract stays enforced by `checks.mjs`, and part G makes it smaller | Pass |
| II. Example Data Is Data | The example data stays YAML and example files; it moves from `src/service/backends/_example/` to `examples/source/`. The principle names the old folder, so it is amended (task in part B) | Pass, with a PATCH amendment |
| III. Specified in etalii.adp | Every difference met on the way goes to `record.md` of this feature | Pass |
| IV. Safe on a Person's Computer | The new storage call `SetAccepts` writes only the level's settings file inside the project, as `SetIcon` does; nothing reaches git or the network | Pass |
| V. Simplicity | Plain functions and data; the tool statement is a typed object, not a framework | Pass |

**Re-check after Phase 1**: the design adds one storage call (`SolutionService.SetAccepts`). The spec's Out of Scope says "A change of the storage contract", while FR-016 asks that the popup's change be kept, undone and shared as other level changes are, which the contract offers today only per call (`SetIcon`, `SetColour`). This is recorded under Complexity Tracking and put to the owner with the plan.

## Project Structure

### Documentation (this feature)

```text
specs/110-plicea-tool-modularity/
├── plicea-tool-modularity.spec.md
├── plan.md                       # this file
├── research.md                   # decisions R1 to R12
├── data-model.md                 # the tool statement, the tool set, system tools, accepts, designers
├── quickstart.md                 # how each part is verified
├── contracts/
│   ├── tool-statement.md         # what a tool's folder declares, typed
│   ├── tool-set.md               # what the shared code is given
│   ├── accepts-popup.md          # the context-menu entry, the popup and SetAccepts
│   └── checks.md                 # the rules checks.mjs and the tests add
├── checklists/requirements.md
└── tasks.md                      # by /speckit-tasks, after the plan is approved
```

### Source code (etalii.adp.ide.plicea)

```text
src/
├── tools/
│   ├── kind.ts                   # ToolKind gains system, readsAsText; ToolStatement types (part D)
│   ├── system.ts                 # NEW: the names and types of the system tools (part A)
│   ├── set.ts                    # NEW: ToolSet, what a set gives the shared code (part D)
│   ├── relations.ts              # placedIn reads accepts and the system rules; no relations by name (part C)
│   ├── designers/                # NEW: form, flow, check, code building blocks and their documents (part G)
│   ├── adp/
│   │   ├── _lib/graph-query/     # NEW: from data-knowledge-graph (part F)
│   │   ├── _lib/geo/             # NEW: from data-geojson (part F)
│   │   └── <tool>/
│   │       ├── tool.ts           # NEW: the tool's statement, both sides' shared part (part D)
│   │       ├── public.ts         # NEW where other tools use it (part F)
│   │       ├── disk/tools-kind.ts        # + system, takes as the container default, wizard part
│   │       ├── disk/tools-wizard.ts      # NEW where a tool contributes to the New Project wizard (part B)
│   │       ├── disk/tools-relations.yml  # REMOVED (part C)
│   │       ├── client/tool.ts    # NEW: the page side of the statement (part D)
│   │       ├── service/tool.ts   # NEW: the service side of the statement (part D)
│   │       └── tests/            # + tests moved from test/unit (part E)
│   └── admin/                    # gathered by tools.mjs like the others (part D)
├── disk/                         # MOVED from src/service/disk (part H)
├── service/
│   ├── backends/_example/        # REMOVED (part B)
│   ├── backends/common/catalogue/wizard.ts   # keeps sizes, steps and the order of areas only (part B)
│   └── workspace/example/        # + kept.ts, others.ts, shape.ts, the reader of examples/source (part B)
├── storage/contract/adp/storage/v1/solution.proto  # + SetAccepts (part C)
└── client/common/
    ├── tool/contract.ts          # − HostTools, − modelNamed; Tool takes its host (parts G, H)
    ├── tool/host.ts              # REMOVED once every tool takes its host (part H)
    └── ide/                      # the popup; the entry points hand the sets in (parts C, D)
examples/
└── source/                       # NEW: agent.yaml, status.yaml, hosting.yaml, workbench.yaml, workspace.yaml (part B)
test/
├── support/tools/                # NEW: the neutral test tool and the helpers for tools' tests (part E)
└── tools/removable.mjs           # + unit tests, wizard and example run per tool; removable.json goes (parts A, E)
checks.mjs                        # + the rules of contracts/checks.md
tools.mjs                         # gathers by statement files, every set, writes nothing into a tool's folder (parts C, D)
```

**Structure Decision**: one repository, the folders it has; this feature adds `src/tools/system.ts`, `src/tools/set.ts`, `src/tools/designers/`, the `_lib/` folders of a set, `src/disk/`, `examples/source/` and `test/support/tools/`, and removes `src/service/backends/_example/`, `src/service/disk/`, `src/client/common/tool/host.ts` and every `disk/tools-relations.yml`.

## Delivery

- Nothing is built before spec 109's part 3 has merged into `develop` of etalii.adp.ide.plicea; the tasks are then taken from this plan against the code as it is at that moment, and differences are written to `record.md`.
- One branch and pull request per part, in the order A, B, C, D, E, F, G, H; each leaves `develop` working and passes `npm run check` and `npm test` (full runs on Peters-Mac-mini).
- Each pull request names `specs/110-plicea-tool-modularity` and the etalii.adp commit its tasks were taken from; its tasks are ticked here only once it is merged.
- When the last pull request has merged, the thread "Restructure Plicea repository folders" is told, as it asked.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| One new storage call, `SolutionService.SetAccepts`, although the spec lists "a change of the storage contract" as out of scope | FR-015 and FR-016 ask for a person to change a container's accepted tools, kept in its settings, undone as one step and shared with collaborators; the contract has a call per level property (`SetIcon`, `SetColour`) and none for `accepts` | Writing the level's `.adp` through the text editor would not be one step of undo in the hierarchy, would not reach collaborators as a level change, and would bypass `placedIn`; a generic "set settings" call would widen the contract more than one call does. The owner is asked to accept this as a small amendment of the spec's Out of Scope |
| The page side keeps one holder of the tool sets, set only by its entry points | The page's modules (Explorer, document area, Properties) read the views and properties of every kind; threading a parameter through every Preact component would touch most of the page for no observable gain | `checks.mjs` holds that only the entry points set it, which is what FR-020 asks (imports), and part H removes the comparable holder for the host |
