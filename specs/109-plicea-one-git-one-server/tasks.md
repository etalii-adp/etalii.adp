# Tasks: One git, One Server and a Window That Follows Its State in Plicea

**Input**: Design documents from `specs/109-plicea-one-git-one-server/` ([plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)), against Plicea's `develop` of 2026-12-08.

**Repositories**:
- Paths start with the repository: `etalii.adp.ide.plicea/...` and `etalii.adp/...`.
- The clones sit side by side.
- A task whose code lands in etalii.adp.ide.plicea is ticked here only once its pull request there is merged.

**Tests**: The specification asks for them by name (FR-004, FR-026, SC-006 and each story's independent test), so each story has its test tasks. A test written for something that is taken away is seen to fail before the change that makes it pass.

**Runs**: A full run of the tests goes to Peters-Mac-mini or to the pull request's checks, never to a cloud session; while fixing, only what failed is run again.

**Delivery**: Pull requests into Plicea's `develop`, marked **[PR n]**. Every pull request leaves `develop` working (FR-024), gets auto-merge (merge commit) when it is opened, and names this folder and the etalii.adp commit its tasks were taken from.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task).
- **[Story]**: US1 to US3 of the specification.

---

## Phase 1: Setup

- [X] T001 Create `etalii.adp/specs/109-plicea-one-git-one-server/record.md` with the sections "1. The pull requests", "2. Measures" and "3. Differences found (FR-015)", as `specs/105-plicea-showcase-from-github/record.md` has them.
- [x] T002 Add `etalii.adp.ide.plicea/test/tools/measure.mjs`, which times `npm run check`, `node test/unit/run.mjs` and the tests in a browser and counts the bytes the IDE page loads before it shows (`?backend=browser`), and writes them as JSON; run it on Peters-Mac-mini on `develop` and commit the result as `etalii.adp.ide.plicea/test/golden/baseline-109.json`, with the machine's name, and copy the numbers into section 2 of `record.md` (FR-016, SC-007).

---

## Phase 2: Foundational (blocks US1 and US2)

- [X] T003 Create `etalii.adp.ide.plicea/src/git/port.ts`: the interface `Git` with one member per row of the table in `src/git/program/run.ts` and the answer [contracts/git-questions.md](contracts/git-questions.md) names for it; the answer types moved there from `src/git/program/` (`StatusRead`, `Changed`, `RefRead`, `RemoteRead`, `GitFolders`, `CommitRead`, `FileRead`, `LineRead`, `LastCommit`) and re-exported where they were; the new `Patch` and `AheadBehind`; `useGit(git)` and `git()`, which throws when none was given; `GitRefused` re-exported. **[PR 1]**

---

## Phase 3: User Story 1 - git in the browser is asked a question and answers it (Priority: P1)

**Goal**: whatever asks git asks a typed question; the git of a computer answers by running its row, the git of the browser answers from the clone, and nothing prints git's text to be read again.

**Independent Test**: `node test/unit/run.mjs git-answers` and `node test/e2e/showcase-clone.mjs` pass, `test/golden/clone-refused.json` is unchanged, and `src/git/browser/` holds no format of git's output.

### The port in place, nothing behaves differently [PR 1]

- [X] T004 [US1] Create `etalii.adp.ide.plicea/src/git/program/answers.ts` with `programGit: Git`: each member runs its row with `runGit` and reads what git wrote; move `parseStatus`, `parseRefs`, `parseRemotes`, `parseCommits`, `parseFiles`, `parseBlame`, `parseIgnored` and the one-line reads of `repository.ts` and `details.ts` into it (research R2).
- [X] T005 [US1] Make every module of `etalii.adp.ide.plicea/src/git/program/` (`status.ts`, `log.ts`, `branches.ts`, `commit.ts`, `conflicts.ts`, `file.ts`, `push.ts`, `update.ts`, `shelf.ts`, `remotes.ts`, `repository.ts`, `details.ts`) ask `git()` instead of `runGit`; in `run.ts` stop exporting `GitRunner`, `Ran` and `useGitRunner` to anything but `answers.ts`; the program's entry (`src/service/workspace/main.ts`) calls `useGit(programGit)`.
- [X] T006 [US1] Add a temporary `browserGit(settings): Git` in `etalii.adp.ide.plicea/src/git/browser/index.ts` that asks the old runner (`runner.ts`) for each row and reads its text with the readers of `answers.ts`; make `src/client/clone-worker/main.ts`, `published.ts` and `administration.ts` use `useGit` (research R5).
- [X] T007 [US1] Write `etalii.adp.ide.plicea/test/unit/git-answers.test.ts` (tag "real git"): the repositories of research R4 made by the git of the computer at fixed times; every reading member asked of `programGit` and `browserGit` and compared as values; every acting member run on a copy by both, with every reading member asked after; a list of the members the browser refuses; a failure when a member is in neither list (FR-004).

### The browser answers its reads directly [PR 2]

- [X] T008 [P] [US1] Create `etalii.adp.ide.plicea/src/git/browser/repository.ts` (the tree of a commit, a commit as a `CommitRead`, the refs) and `index-file.ts` (the index with its conflict stages), taken from `runner.ts` without its formatting.
- [X] T009 [US1] Create `etalii.adp.ide.plicea/src/git/browser/reads.ts`: `remotes`, `remoteAddress`, `remotesWithAddresses`, `headBranch`, `headTag`, `lastCommit`, `aheadBehind`, `refs`, `log`, `logAll`, `containing`, `show`, `fileAt`, `diff`, `outgoing`, `checkName`, `conflictSide`, `version`, `where`, each returning the port's answer; wire them into `browserGit` in place of the temporary ones.
- [X] T010 [US1] Create `etalii.adp.ide.plicea/src/git/browser/changes.ts` with `status` (a `StatusRead` from the status matrix, the index's stages and what the repository is in the middle of) and `checkIgnore`; wire them in.

### The browser answers its actions directly [PR 3]

- [X] T011 [P] [US1] Add `add`, `commit`, `commitAs`, `restore`, `clean` and `forget` to `etalii.adp.ide.plicea/src/git/browser/changes.ts`.
- [X] T012 [P] [US1] Create `etalii.adp.ide.plicea/src/git/browser/branches.ts`: `branch`, `switch`, `switchDetached`, `branchRename`, `branchDelete`, `reset`.
- [X] T013 [P] [US1] Create `etalii.adp.ide.plicea/src/git/browser/merges.ts`: `merge`, `mergeGoing`, `cherryPick`, `cherryPickGoing`, `resolveWith`, and the refusals of `rebase`, `rebaseGoing`, `revert`, `revertGoing`, `blame`, `mergePreview` with `NOT_HERE`.
- [X] T014 [P] [US1] Create `etalii.adp.ide.plicea/src/git/browser/remotes.ts`: `remoteAdd`, `remoteRename`, `remoteSetUrl`, `remoteRemove`, `fetch`, `push`, `pushNew`, `init`, `clone`, `cloneBare`, `worktree`, answering and refusing exactly what the runner does today, `SENDS_NOTHING` included (FR-005).
- [X] T015 [P] [US1] Create `etalii.adp.ide.plicea/src/git/browser/shelf.ts`: `patch` and `apply`, a `Patch` in git's unified form (research R3).

### The printing removed [PR 4]

- [X] T016 [US1] Delete `etalii.adp.ide.plicea/src/git/browser/runner.ts`, the temporary adapter and `test/unit/browser-git.test.ts`; move what that test alone showed (nothing is sent; the refusals' words) into `test/unit/git-answers.test.ts`; confirm that `test/golden/clone-refused.json` is unchanged and that no file of the browser's git is longer than 400 lines (SC-002 as amended on 8 December 2026), and write both in `record.md`.
- [X] T017 [US1] Add to `etalii.adp.ide.plicea/checks.mjs` the three rules of [contracts/git-questions.md](contracts/git-questions.md) ("What the checks refuse"), each with a test in `test/unit/checks.test.ts` that is seen to fail on a planted import (FR-026).
- [X] T018 [P] [US1] Amend `etalii.adp/specs/105-plicea-showcase-from-github/contracts/browser-git.md`: the browser answers the questions of this feature's `contracts/git-questions.md` rather than the rows' text; keep its list of what is answered and refused (FR-006).
- [X] T019 [P] [US1] Update `etalii.adp.ide.plicea/architecture.md`, `docs/where-things-are.md` and `docs/program.md` for the port and the two adapters (FR-025).

**Checkpoint**: the showcase on a clone and the program behave as before; US1 is done.

---

## Phase 4: User Story 2 - one server answers every page and every test (Priority: P2)

**Goal**: every backend name and every test is served by the program's stores; the simulated server is gone.

**Independent Test**: every backend name opens the pages, the walk passes on each, `src/service/backends/common/server/`, `src/git/simulated/` and `src/service/backends/_example/gen/` do not exist, and `node checks.mjs` refuses a second answer to a storage call.

### Checked before code depends on it

- [X] T020 [P] [US2] Show in `etalii.adp.ide.plicea/test/unit/memory-fs.test.ts` that lightning-fs runs on a backend kept in memory (`src/client/clone-worker/memory-fs.ts`, new) in Node and, in a page test, in a worker, with every call `fs.ts` makes; if it cannot, use lightning-fs's own database under a name of the page's own that is wiped at its start, and note the choice in `record.md` (research R6).
- [X] T021 [P] [US2] Show in `etalii.adp.ide.plicea/test/unit/local-remote.test.ts` that a fetch from and a push to a repository in the same file system can be done with isomorphic-git's own reading and writing of objects and refs, compared with what the git of the computer leaves after the same fetch and push; if it cannot, record the fallback of research R8 (no remote; Update and Push are differences for T032) in `record.md`.

### The examples as repositories [PR 5]

- [X] T022 [US2] Write `etalii.adp.ide.plicea/examples/history.yaml` and its JSON Schema beside it, as [data-model.md](data-model.md) has it ("the commits of a repository, applied in order, MUST end with every file of the example as it is under `examples/` apart from `changed`; a path in `brings` MUST exist"), taking the people, messages, branches, the tag and ahead and behind from `src/service/backends/_example/git.yaml`.
- [X] T023 [US2] Create `etalii.adp.ide.plicea/src/service/examples-archive.ts` (make the file system of [contracts/backends.md](contracts/backends.md) from `examples/` and `history.yaml` with the browser's git on a file system in memory; write and read the archive) and have `build.mjs` write `dist/examples.bin` unless `PLICEA_PUBLISH=1`; `test/unit/examples-archive.test.ts` shows that two runs give the same bytes and the same commit ids and that each rule of the history holds.
- [X] T024 [US2] Create `etalii.adp.ide.plicea/src/git/browser/local-remote.ts` (per T021) and use it in `remotes.ts` for an address that is a folder of the worker's file system, and for no other.

### The worker starts on the examples [PR 6]

- [X] T025 [US2] Rename `etalii.adp.ide.plicea/src/client/clone-worker/` to `src/client/worker/` and `src/service/backends/clone/` to `src/service/backends/worker/` (build.mjs, checks.mjs, tsconfig and the tests with them), and give the worker the start of [data-model.md](data-model.md): `start` (`published`, `examples`, `nothing`), `keep` (`database:<name>`, `memory`), `mode` (`user`, `admin`), `parts`; `examples-start.ts` fetches and writes the archive unless the database holds it.
- [X] T026 [P] [US2] Move what the program shares with the simulated server (`core.ts`, `create.ts`, `flows.ts`, `notes.ts`, `open-levels.ts`, `project.ts`, `seed.ts`, `starters.ts`, `wizard-plan.ts` of `etalii.adp.ide.plicea/src/service/backends/common/server/`) to `src/service/common/`, taking with each only what the program uses of it.
- [X] T027 [P] [US2] Create `etalii.adp.ide.plicea/src/service/workspace/example/agent.ts`: the example agent as a part the service is given, answering the Agent store's calls from `_example/agent.yaml` and the stores' own project; without the part the service answers "No agent is connected to this workspace." as today (research R9, FR-014).
- [X] T028 [P] [US2] Create `etalii.adp.ide.plicea/src/service/workspace/example/environment.ts`: the example environment, answering the Status store's runs from `_example/status.yaml`; without it nothing is started, as today.
- [X] T029 [US2] Make `etalii.adp.ide.plicea/src/service/workspace/examples.ts` and `src/client/worker/examples.ts` read the wizard's examples from the working trees (the archive's in the worker, `examples/` beside a program) and no longer from `_example/gen/examples/` (FR-012).

### The backends moved [PR 7]

- [X] T030 [US2] In `etalii.adp.ide.plicea/src/service/backends/index.ts` make `memory`, `browser` and `empty` the worker as [contracts/backends.md](contracts/backends.md) names them (what they start on, where their files are kept, the example parts), and make `slow` wrap the `memory` one with its delay, offline and read-only modes unchanged (FR-009, FR-010).
- [X] T031 [US2] Make `etalii.adp.ide.plicea/src/service/backends/loopback/` put its pair of sockets with faults around the port to the worker, and move `test/unit/wire.test.ts` onto it.
- [X] T032 [US2] Run the walks (`test/e2e/run.mjs`, `diff.mjs`, `page-look.mjs` and the others that open `?backend=browser`, `empty` or `slow`) on the moved backends on Peters-Mac-mini; fix what is a mistake of the move; list every step that now behaves as the program does and not as the simulated server did in section 3 of `etalii.adp/specs/109-plicea-one-git-one-server/record.md`, and ask Peter on one decision card to accept the list before the goldens are changed (FR-015, SC-004).

### The guest and the administration portal [PR 8]

- [X] T033 [US2] Make `etalii.adp.ide.plicea/src/service/backends/guest/index.ts` the worker started on nothing in memory, into which the guest writes what the host of a shared view sends as the files of a project, with `scope.ts` in front of it; the collaboration walks (`test/e2e/*-collaborate.mjs`) keep their timings, or the fallback of research R10 is taken and noted in `record.md`.
- [X] T034 [P] [US2] Make `administration` in `etalii.adp.ide.plicea/src/service/backends/index.ts` the worker in mode `admin` on the archive's `/data/`, and remove `src/service/backends/administration/`.

### The tests moved and the simulated server removed [PR 9, PR 10]

- [X] T035 [US2] Add `exampleServer()` to `etalii.adp.ide.plicea/test/unit/support.ts`: the program's service in the test's process on the archive in a file system in memory, with the browser's git (research R11).
- [X] T036 [US2] Move every unit test that makes a simulated world (the files under `etalii.adp.ide.plicea/test/unit/` and `src/tools/*/*/tests/` that import `backends/common/server` or `git/simulated`) onto `exampleServer()`; remove a test only when its subject is the simulated server itself or a `real-*.test.ts` already asks the same of the program, and list each removed test with the test that covers it in `record.md` (FR-013).
- [X] T037 [US2] Delete `etalii.adp.ide.plicea/src/service/backends/common/server/`, `src/git/simulated/`, `src/service/backends/_example/gen/`, `src/service/backends/memory/`, `src/service/backends/browser/`, `src/service/backends/empty/seed.ts`, `src/service/backends/common/in-page.ts` and `carried.ts`, and what of `_example/` and `example.mjs` only they read; confirm at least 4,000 lines fewer (SC-003) in `record.md`.
- [X] T038 [US2] Add to `etalii.adp.ide.plicea/checks.mjs` the two rules of [contracts/backends.md](contracts/backends.md) ("What the checks refuse"), each with a test in `test/unit/checks.test.ts` seen to fail on a planted file (FR-026).
- [X] T039 [P] [US2] Update `etalii.adp.ide.plicea/architecture.md`, `docs/where-things-are.md`, `docs/program.md` and `README.md` for the one server, the backends and the example archive (FR-025).
- [x] T040 [US2] Run `etalii.adp.ide.plicea/test/tools/measure.mjs` on Peters-Mac-mini and compare with `test/golden/baseline-109.json`; each measure within 10% (FR-016), written in section 2 of `record.md`; what is over is brought back before the story is called done.

**Checkpoint**: one implementation of every call of the storage contract; US2 is done.

---

## Phase 5: User Story 3 - a part of the window shows what the window remembers (Priority: P3)

**Goal**: a part is drawn again when something it read changed and at no other time; code that changes the state names no part.

**Independent Test**: `node test/unit/run.mjs window-state`, the typing walk and `test/e2e/page-look.mjs` pass, and no call of `repaint` or `keep` is left outside `state.ts` and `parts.ts`.

### The state as signals, with the old calls kept [PR 11]

- [x] T041 [US3] Add `@preact/signals-core` to `etalii.adp.ide.plicea/package.json` and make `src/client/common/ide/state.ts` back every member of `State` with a signal; before `bindState()` every read throws "The window's state is read before the project is open." (FR-021); `changes(() => …)` batches; one effect hands `windowState()` to the storage (FR-019) ([contracts/window-state.md](contracts/window-state.md)).
- [x] T042 [US3] Create `etalii.adp.ide.plicea/src/client/common/ide/parts.ts` with `part(name, draw)` (an effect per part) and make a store's change notice count as a change of what a part read from it; keep `repaint(parts)` in `repaint.ts` as a layer that only runs pending effects, so that nothing else has to change yet.
- [x] T043 [US3] Write `etalii.adp.ide.plicea/test/unit/window-state.test.ts`: a change of one remembered thing runs the parts that read it and no other; two parts that read the same thing each run once; several changes in one batch run a part once; a part that asked the storage for something not there runs when it arrives and no other does; a read before the project is open throws (FR-017, FR-021).

### The parts, one by one [PR 12 to PR 14]

- [x] T044 [P] [US3] Register the Explorer with `part` in `etalii.adp.ide.plicea/src/client/common/ide/explorer.ts` (or the module that draws it) and remove `'explorer'` from every call of `repaint`.
- [x] T045 [P] [US3] Register the document area and `marks` with `part` in the modules of `etalii.adp.ide.plicea/src/client/common/ide/` that draw them, with the redraw counter that `host.window.redraw` raises (FR-022), and remove `'editor'` and `'marks'` from every call of `repaint`.
- [x] T046 [US3] Register the Properties with `part`; make the field helpers under `etalii.adp.ide.plicea/src/client/common/` leave a field that has the focus and was changed by the person since it got it, and draw the Properties through Preact's `render` where it still replaces its content (FR-020, research R13).
- [x] T047 [P] [US3] Register the status bar and the title bar with `part` in `etalii.adp.ide.plicea/src/client/common/ide/` and remove `'status'` and `'title'` from every call of `repaint`.
- [x] T048 [P] [US3] Register the Problems and the Commit tool windows with `part` and remove `'problems'` and `'commit'` from every call of `repaint` in `etalii.adp.ide.plicea/src/client/common/ide/`.
- [x] T049 [P] [US3] Register the Git and the Agent tool windows with `part` and remove `'git'` and `'agent'` from every call of `repaint` in `etalii.adp.ide.plicea/src/client/common/ide/`.
- [x] T050 [US3] Add the walk "typing" to `etalii.adp.ide.plicea/test/e2e/run.mjs`: a field of the Properties is typed in while a second page changes the same project, 100 times; no character and no caret position is lost (SC-006).

### The old calls removed [PR 15]

- [x] T051 [US3] Remove every call of `repaint`, `repaintAll` and `keep` from `etalii.adp.ide.plicea/src/client/` and `src/tools/`, delete `src/client/common/ide/repaint.ts` (what `onRepainted` told a collaboration of is told by an effect), and count the places that named a part before and after in `record.md` (SC-005).
- [x] T052 [US3] Add to `etalii.adp.ide.plicea/checks.mjs` the three rules of [contracts/window-state.md](contracts/window-state.md) ("What the checks refuse"), each with a test in `test/unit/checks.test.ts` seen to fail on a planted call (FR-026).
- [x] T053 [P] [US3] Update `etalii.adp.ide.plicea/architecture.md` and `docs/where-things-are.md` for the window's state and its parts (FR-025).

**Checkpoint**: US3 is done.

---

## Phase 6: Polish and what holds for everything

- [x] T054 Run [quickstart.md](quickstart.md) from its first line on Peters-Mac-mini after the last pull request of each story and write what it showed in `etalii.adp/specs/109-plicea-one-git-one-server/record.md`.
- [x] T055 [P] Go through SC-001 to SC-007 in `etalii.adp/specs/109-plicea-one-git-one-server/record.md`, each with the number or the search that shows it.
- [x] T056 [P] Check that nothing a person sees, keeps in a project or keeps in a browser changed apart from section 3 of `record.md` (FR-023): the keys of the browser's storage, the names of its databases that hold a visitor's work (`plicea-showcase`), and the golden walks.
- [x] T057 Fill section 1 of `etalii.adp/specs/109-plicea-one-git-one-server/record.md` with every pull request and what it brought, and set the specification's status to built.
- [x] T058 Amend `etalii.adp/.specify/memory/repositories/etalii.adp.ide.plicea.md` with `/speckit-constitution` (PATCH): the paths of principles II and IV as they are now (`src/service/backends/_example/`, `src/git/program/run.ts`), and that every backend is the one server on files kept somewhere; update Plicea's `CLAUDE.md` where it names a moved folder.

---

## Dependencies

- T001 and T002 come first; T002 before any pull request that could change a measure.
- T003 blocks US1; US1's four pull requests are in order (T004 to T007, T008 to T010, T011 to T015, T016 to T019).
- US2 waits for US1 (the backends in a page need the browser's git, FR-024). T020 and T021 can be done while US1 is under way. Then T022 to T024, T025 to T029, T030 to T032, T033 and T034, T035 to T040 in that order; T032 waits for Peter before goldens change; T037 waits for T033, T034 and T036.
- US3 waits for neither story and can be worked between their pull requests: T041 to T043, then T044 to T050, then T051 to T053.
- T058 after US2; T054 to T057 last.

## Parallel work

- In US1: T008 beside T007; T011 to T015 beside each other (different files); T018 and T019 beside T016 and T017.
- In US2: T020 and T021; T026, T027 and T028; T034 beside T033; T039 beside T038.
- In US3: T044, T045, T047, T048 and T049 beside each other once T042 is merged; T046 alone, because it changes the field helpers the others use.
- US3 as a whole beside US1 and US2.

## Implementation Strategy

- **First delivery (MVP)**: US1 alone. It is the largest duplication, it changes nothing a person sees, and its last pull request can stand without the rest.
- **Then** US2, whose T032 is the one point where Peter is asked something (the list of differences), and whose removal (T037) is a deletion once everything else has moved.
- **US3** in the gaps, part by part; each of its pull requests is small and leaves the page as it was.
- Stop after any checkpoint: `develop` works and what is left is a story of its own.
