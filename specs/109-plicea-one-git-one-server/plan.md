# Implementation Plan: One git, One Server and a Window That Follows Its State in Plicea

**Branch**: `claude/project-thread-tp3j8y` (etalii.adp); code in `etalii.adp.ide.plicea`, in pull requests of their own | **Date**: 2026-12-08 | **Spec**: [plicea-one-git-one-server.spec.md](plicea-one-git-one-server.spec.md)

**Input**: Feature specification from `specs/109-plicea-one-git-one-server/plicea-one-git-one-server.spec.md`, approved by Peter on 2026-12-08.

## Summary

Three things that Plicea does twice are left once, in three parts that are delivered apart.

1. **git answers questions (P1).** The seam between the program and git moves up by one step. Today it is a row of the git table that answers with git's text (`GitRunner`, `Ran`); after this part it is a **port**, `Git`, with one member for each row and a typed answer for each. On a person's computer the port is answered by running the row and reading its text with the readers that exist (`parseStatus`, `parseRefs`, `parseCommits` and the others), which become private to that adapter. In the browser the port is answered from the clone directly, and the 1,830 lines that print git's text are replaced by modules that return the facts. One test asks both adapters the same questions of the same repositories.
2. **One server (P2).** The worker that runs the program's stores for the published showcase becomes the worker of every backend that runs in a page. It starts either on a clone of Plicea's repository (as today) or on the **example repositories**, which the build makes from `examples/` as one archive of a file system; `memory` keeps that file system in memory, `browser` in the browser's database, `empty` starts without a project. What only the simulated server had (an agent that answers, an environment that runs things) becomes two **example parts** of the one server, turned on for the backends that start from the examples. The shared view's guest and the showcase's administration portal move onto the same server. The simulated server, its drawn repository, the generated copies of the examples and the tests that held two servers equal are removed.
3. **A window that follows its state (P3).** What the window remembers becomes a store of signals (`@preact/signals-core`). Each part of the page is drawn inside an effect, so it is drawn again when something it read changed and at no other time; changes of one action are batched; the window's state is handed to the storage by an effect of its own. `repaint(parts)` and `keep()` disappear from the code that changes the state.

## Technical Context

**Language/Version**: TypeScript 7.0 (the native compiler), built with esbuild 0.28

**Primary Dependencies**: `isomorphic-git` 1.45.3 and `@isomorphic-git/lightning-fs` 4.10.5 (both MIT, already used), Preact 11.2 (already used); new: `@preact/signals-core` (MIT, no dependency of its own, about 2 KB compressed), for P3 only. Compatible with Apache-2.0 (Plicea principle V).

**Storage**: the files of a git clone. In a page: lightning-fs in IndexedDB (clone, `browser`) or lightning-fs on a backend kept in memory (`memory`, `slow`, `loopback`, `empty`, `administration`, the guest of a shared view).

**Testing**: `node test/unit/run.mjs` (node:test), the walks of the pages in Chromium (`test/e2e/`), the golden walks (`test/e2e/diff.mjs`, `test/golden/`), `npm run check` (types, oxlint, Prettier, `checks.mjs`).

**Target Platform**: current Chromium, Firefox and Safari; Node 22 for the program and the tests.

**Project Type**: web pages with a worker, and a program for a person's computer.

**Performance Goals**: FR-016 and SC-007: the build, the unit tests and the tests in a browser each at most 10% longer than the baseline that task T002 measures, and a page loads at most 10% more before it shows.

**Constraints**: the program on a person's computer starts git exactly as before (FR-002, Plicea principle IV); the storage contract and the tool contract do not change (FR-022, Out of Scope); `test/golden/clone-refused.json` is unchanged (FR-006); each pull request leaves `develop` working (FR-024); long test runs go to Peters-Mac-mini or to the pull request's checks, never to a cloud session.

**Scale/Scope**: 65 rows of the git table (24 that read, 41 that act); about 4,700 lines of simulated server and drawn repository and 2,300 lines of generated example data to remove; 24 unit test files and 14 files of page walks that use a backend from the examples; 62 calls of `repaint` in 25 files and 15 calls of `keep`.

## Constitution Check

*Against etalii.adp's constitution (1.4.0) and Plicea's principles (`.specify/memory/repositories/etalii.adp.ide.plicea.md`, 1.2.0).*

| Principle | Check | Result |
| --- | --- | --- |
| Plicea I, One Set of Pages | No page changes what it asks. Every backend becomes the same stores; the difference between backends is where their files are kept. | Pass, strengthened |
| Plicea I, tool contract | `src/client/common/tool/contract.ts` is unchanged (FR-022); `host.window.redraw` keeps its meaning and is answered by the parts' effects. | Pass |
| Plicea II, Example Data Is Data | The examples stay files under `examples/`. The generated copies in code go. What the example agent and the example environment say stays YAML in `_example/`. The history of the example repositories is data too (`examples/history.yaml`, research R8). | Pass |
| Plicea III, Specified in etalii.adp | This feature. `contracts/browser-git.md` of spec 105 is amended here; differences of behaviour go to `record.md` and to Peter (FR-015). | Pass |
| Plicea IV, Safe on a Person's Computer | git is still started only from the table in `src/git/program/run.ts`, without a shell, with the same checks of every value; the port sits above the table and adds no way around it. The browser sends nothing it did not send before; the remote of the example repositories is a folder of the worker's own file system. | Pass |
| Plicea V, Simplicity | One new dependency, justified by FR-017 to FR-019 (research R12); about 7,000 lines fewer. | Pass, see Complexity Tracking |
| Principles' text | Principle II names `src/backend/backends/_example/` and principle IV `workspace/git/run.ts`; both paths are older than this feature. Task T058 amends them (PATCH) and says that every backend is the one server. | Follow-up |
| etalii.adp I, One Source of Truth | What git answers is read once per git; what a call of the storage does is written once. | Pass |

Re-checked after Phase 1 design: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/109-plicea-one-git-one-server/
├── plicea-one-git-one-server.spec.md
├── plan.md              # this file
├── research.md          # R1 to R14
├── data-model.md        # the questions of git, a backend's start, the example archive, the window's state
├── quickstart.md        # how each part is checked
├── contracts/
│   ├── git-questions.md     # the port: every question, its answer, who answers it
│   ├── backends.md          # every backend name: what it starts on, where its files are kept
│   └── window-state.md      # what a part may do, and what changes the state may do
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code

```text
etalii.adp.ide.plicea/
├── src/git/
│   ├── port.ts                     # NEW: interface Git (one member per row), its answers, useGit(), git()
│   ├── program/
│   │   ├── run.ts                  # the table and runGit; no longer exports GitRunner, Ran or useGitRunner
│   │   ├── answers.ts              # NEW: programGit, each member one row run and read (the parse* functions move here)
│   │   └── status.ts, log.ts, …    # ask git() instead of runGit + parse
│   ├── browser/
│   │   ├── index.ts                # NEW: browserGit(settings): Git
│   │   ├── repository.ts, index-file.ts, reads.ts, changes.ts, branches.ts, merges.ts, remotes.ts, shelf.ts
│   │   ├── local-remote.ts         # NEW (P2): fetch and push between two repositories of one file system
│   │   └── runner.ts               # REMOVED at the end of P1
│   ├── simulated/                  # REMOVED (P2)
│   └── stores/                     # unchanged in what they ask
├── src/service/
│   ├── common/                     # NEW: what the program shared with the simulated server (core.ts, create.ts, flows.ts,
│   │                               #      notes.ts, open-levels.ts, project.ts, seed.ts, starters.ts, wizard-plan.ts)
│   ├── workspace/example/          # NEW: agent.ts, environment.ts, the example parts of the one server
│   ├── backends/
│   │   ├── index.ts                # every name from the examples leads to the worker
│   │   ├── worker/                 # was clone/: the page side (port socket, tabs), with what the worker starts on
│   │   ├── slow/, loopback/        # wrap the worker's backend
│   │   ├── guest/                  # the shared view's guest, on the one server in memory
│   │   ├── _example/               # agent.yaml, status.yaml and what the example parts read; gen/ REMOVED
│   │   └── common/server/, memory/, browser/, empty/seed.ts, administration/   # REMOVED
├── src/client/worker/              # was clone-worker/: main.ts, fs.ts, memory-fs.ts (NEW), examples-start.ts (NEW), published.ts
├── src/client/common/ide/
│   ├── state.ts                    # signals; `state` has a value before it is read or throws
│   ├── parts.ts                    # NEW: part(name, draw): an effect per part; replaces repaint.ts
│   └── repaint.ts                  # REMOVED at the end of P3
├── examples/history.yaml           # NEW: the commits, branches, tags and the remote of the example repositories
├── build.mjs                       # writes dist/examples.bin (not when PLICEA_PUBLISH=1); no generated examples
├── checks.mjs                      # three new rules (FR-026)
└── test/unit/git-answers.test.ts   # NEW: both adapters, the same questions, the same repositories (FR-004)

etalii.adp/
├── specs/105-plicea-showcase-from-github/contracts/browser-git.md   # amended (FR-006)
└── .specify/memory/repositories/etalii.adp.ide.plicea.md            # paths and "every backend is the one server"
```

**Structure Decision**: git keeps its one folder, `src/git/`, with the port at its top. The worker's folders lose "clone" from their names because the clone is one of the things it starts on. What the program and the simulated server shared moves to `src/service/common/` before the simulated server is removed, so that the removal is a deletion and nothing else.

## Delivery

Each phase of `tasks.md` is one or more pull requests into Plicea's `develop`, each merged with a merge commit by auto-merge once the required checks passed. P1 comes first; P2 waits for P1 (the backends in a page need the browser's git); P3 waits for neither and can be worked between the pull requests of the other two (FR-024). A task is ticked in etalii.adp once its pull request merged.

- **P1** in four steps that each leave `develop` working: the port with the program's adapter and the old runner behind an adapter that reads its text (nothing changes yet); the browser's reads answered directly; the browser's actions answered directly; the runner and its printing removed, with the amended contract of spec 105.
- **P2** in five steps: the example archive and the worker starting on it under a new name beside the old backends; `browser`, `memory`, `empty`, `slow` and `loopback` moved, with the list of differences for Peter (FR-015); the guest and `administration` moved; the unit tests moved; the simulated server removed.
- **P3** part by part: the state as signals with `repaint` kept as a thin layer; then each part of the page; then the layer removed.

Three things are measured or decided before code depends on them: the baseline of FR-016 (T002), whether lightning-fs runs on a backend in memory in a worker and in Node (T020), and whether a remote in the same file system can be fetched and pushed with isomorphic-git's own objects (T021). Each has a fallback in research.md that needs no new decision, except the last, whose fallback is a difference for Peter to accept.

## Complexity Tracking

| Choice | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A port with 65 members instead of the 8 or so high-level reads the stores use | The program composes rows into reads (`readRoot` asks the status, the refs, the remotes and one commit). A port at that height would have the composing twice. | Fewer members, more duplicated logic: the opposite of what the feature is for |
| Example parts of the one server (agent, environment) | FR-014 and the Run menu of the examples: the program says "no agent is connected" and starts nothing, and the simulated server alone answered | Dropping them changes what a person sees on every example (FR-023) |
| A remote in the worker's own file system | The walk of the pages updates from and pushes to a remote that the simulated server drew; isomorphic-git speaks only HTTP | A stand-in server over HTTP cannot run in a page; without a remote those steps become differences |
| One new dependency, `@preact/signals-core` | FR-017 to FR-019: who reads what must be found without being told | A tracker of our own is about 100 lines of the same idea, to be tested and kept by us (research R12) |
