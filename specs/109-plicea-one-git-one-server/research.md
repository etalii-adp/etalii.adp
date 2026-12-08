# Research: One git, One Server and a Window That Follows Its State in Plicea

Feature: [plicea-one-git-one-server.spec.md](plicea-one-git-one-server.spec.md). Read against Plicea's `develop` on 2026-12-08, after the pull request that put every run of git into `src/git/`.

## git answers questions (P1)

### R1. Where the port sits

- **Decision**: one member of the port for each row of the git table, with a typed answer. `status(root)` answers a `StatusRead`, `refs()` a list of `RefRead`, `log(...)` a list of `CommitRead`, `fileAt(...)` bytes, and a row that acts answers nothing or is refused. The port is `Git` in `src/git/port.ts`; [contracts/git-questions.md](contracts/git-questions.md) lists every member.
- **Rationale**: the program's own modules (`status.ts`, `log.ts`, `branches.ts`, `update.ts` and the others in `src/git/program/`) compose rows: `readRoot` asks the status, the refs, the remotes and one commit and makes a `RootRead` of them. That composing is what must exist once. Below it, each row already has exactly one reader of its text (seven `parse*` functions and a handful of one-line reads), so the typed answers exist; they only have to become what the row answers. The browser then answers the same small facts, which isomorphic-git has (`statusMatrix`, `listBranches`, `log`, `readBlob`), instead of printing them.
- **Alternatives considered**: a port at the height of the stores' questions (about 30 functions such as `readRoot`, `logPart`, `compare`): fewer members, but every composition would be written for both gits, and a difference between them would hide in the composing. Keeping rows and text and sharing a printer: it keeps "worked out, written, read back", which is what FR-003 takes away.

### R2. The program's adapter

- **Decision**: `src/git/program/answers.ts` exports `programGit: Git`. Each member runs its row with `runGit` and reads the text with the reader that exists. `runGit`, `Ran`, the formats (`COMMIT_FORMAT`, `REF_FORMAT`) and the `parse*` functions are imported by `answers.ts` and by nothing else; `GitRunner` and `useGitRunner` go, and `useGit(git)` in `port.ts` takes their place. The table, the checks of every value and `execFile` are untouched (FR-002).
- **Rationale**: the smallest change on the side that is the reference (FR-007). What `checks.mjs` holds today ("git is run in the folders of git alone") narrows to "a row is run and its text read in `run.ts` and `answers.ts` alone".
- **What else reads `Ran`**: `gitTrace`, `gitStarts` and `gitWrites` count rows, not text, and stay. `src/client/clone-worker/published.ts` and `main.ts` use `useGitRunner` and move to `useGit`.

### R3. The browser's adapter

- **Decision**: `src/git/browser/index.ts` exports `browserGit(settings): Git`, built from modules by subject (`reads.ts`, `changes.ts`, `branches.ts`, `merges.ts`, `remotes.ts`, `shelf.ts`) on two shared ones (`repository.ts`: the tree of a commit, the commit as a `CommitRead`; `index-file.ts`: the index with its conflict stages, which isomorphic-git does not write). Each member returns the answer of the port. The refusals keep their words (`NOT_HERE`, `SENDS_NOTHING`) and their rows (rebase, revert, blame, a preview of a merge; version, where, clone, init and the name check are answered outside the repository as today).
- **Rationale**: about half of `runner.ts` is formatting (`COMMIT`, `iso`, the porcelain of the status, the name-status lines, the NUL-separated fields); the other half is the work, which stays and is split by subject, which also ends the longest function of the code base (finding 6 of the analysis). SC-002's 30% is the formatting.
- **A patch is not an answer printed to be read again**: shelving keeps a patch of the changes in the settings folder and applies it later. It is a document that is kept, so it stays a patch in git's unified form in both gits; the port names it `Patch` (bytes) and only the git that made it reads it.

### R4. Holding the two equal

- **Decision**: `test/unit/git-answers.test.ts` (tag "real git") makes a set of repositories with the git of the computer at fixed times (a plain one, one with branches and tags and a remote, one in the middle of a merge, one in the middle of a cherry-pick, one with ignored and untracked files, one with a file that is not text), and asks `programGit` and `browserGit` every reading question of each; the answers are compared as values. For each action both are run on a copy of the same repository, and every reading question is asked again after. A list in the test names the rows the browser refuses, and the test fails when a row is in neither the compared nor the refused list.
- **Rationale**: `test/unit/browser-git.test.ts` does this today by comparing text. Comparing values is the same test with less to go wrong (no time zone spelling, no trailing separators), and FR-004 asks for it.
- **Alternatives considered**: keeping the text comparison beside it: it would keep the printing alive.

### R5. Leaving `develop` working between the steps

- **Decision**: the first pull request adds the port, the program's adapter, and a temporary `browserGit` that wraps the old runner and reads its text with the program's readers. Nothing behaves differently. The next pull requests replace members of the temporary adapter by direct ones, subject by subject, each with its part of the equality test. The last removes `runner.ts`, the temporary adapter and `browser-git.test.ts`, turns on the check of FR-026 for git, and comes with the amendment of spec 105's contract.
- **Rationale**: FR-024. The walk of the showcase on a clone passes after each step, with `clone-refused.json` unchanged (FR-006).

## One server (P2)

### R6. What a backend from the examples becomes

- **Decision**: the worker of the showcase (`src/client/clone-worker/`, renamed `src/client/worker/`) is the server of every backend that runs in a page. It is told in its address what to start on: `published` (a clone of Plicea's repository through the relay, as today), `examples` (the example repositories of R7) or `nothing` (`empty`); and where to keep its files: the browser's database or memory. [contracts/backends.md](contracts/backends.md) has every name.
- **`slow`** stays the wrapper it is (`Slow` wraps any backend); it wraps the worker's backend on memory. **`loopback`** exists to put faults on the wire; it wraps the port to the worker in the pair of sockets it has (`pair.ts`). **`hosted`**, `workspace` and `admin` talk to a program and are not touched.
- **Rationale**: spec 105 made the seams for this: `serveOn(socket)` serves the program's service on a message port, and the build already replaces Node's modules for the worker.
- **Alternatives considered**: running the stores in the page's own thread for `memory` (no worker): a second way of starting the same server, and the page would carry the program's code before it shows (FR-016).

### R7. The examples as repositories, and how they reach the worker

- **Decision**: the build makes one file, `dist/examples.bin`: an archive of a file system that holds each example as a git repository with its files checked out, and a second repository beside it that is its remote (R8). The build makes it in Node with the browser's git on a file system in memory, from `examples/` and `examples/history.yaml`, with fixed names and times, so that the same sources give the same bytes and the same commit ids. The worker fetches the file once and writes it into its file system; `browser` does so only when its database is empty. The published build (`PLICEA_PUBLISH=1`) does not write the file, as it carries no example data today. The unit tests read the same archive from `dist/` or make it with the same function.
- **The archive**: a list of paths with their lengths as JSON, its own length before it, and the bytes after it. No dependency.
- **Rationale**: making a repository from 332 files (1.8 MB) in the page at every start of `memory` would hash every file before anything shows; reading one prepared file does not. Fixed commit ids keep the golden walks stable. FR-012: the generated modules under `_example/gen/` go; the program's `examples.ts` (the New Project wizard's copies) reads the examples from the archive's working trees in the worker and from `examples/` beside the program on a computer, as `src/client/clone-worker/examples.ts` already does for the clone.
- **Alternatives considered**: fetching `examples/` file by file (332 requests); a clone through the relay for every backend (tests would reach GitHub, which spec 105 FR-029 forbids, or need the stand-in everywhere).

### R8. What the simulated server made up, and where it comes from now

| What | Simulated server | After this feature |
| --- | --- | --- |
| The log, the branches, the tags, ahead and behind | drawn from `_example/git.yaml` (commits that hold no files) | real commits of the example repositories, made by the build from `examples/history.yaml`: who, when, the message, which folders a commit brings, the branches, the tag, and which commits are only on the remote |
| Incoming changes of an update; a push | drawn | a fetch from and a push to the remote repository beside the example in the same file system (`src/git/browser/local-remote.ts`): objects are copied between the two, refs are moved as git moves them. Used only for an address that is a folder of the worker's file system |
| Changes not committed yet | listed in `git.yaml` | the archive holds a few files changed after the last commit, as `history.yaml` names them |
| The agent that answers | `common/server/agent.ts`, from `agent.yaml` | an example part of the one server, `src/service/workspace/example/agent.ts`, on the stores' own project (R9) |
| Runs, environments | `common/server/status.ts`, from `status.yaml` | an example part, `src/service/workspace/example/environment.ts` (R9) |
| Problems | listed in `status.yaml` | what the program finds in the files. An example that should show a problem holds a file with one |
| Undo history | kept per project in memory | the program's journal, as on a computer |
| "Today 10:42", "Fetched 4 min ago" | words in YAML | times relative to a fixed date of the archive, shown as the program shows any time |

- **Rationale**: the spec's assumption names the two sources: a repository made from the examples, or example data of the store that owns it.
- **To verify first** (T021): that a fetch and a push between two repositories of one file system can be done with isomorphic-git's reading and writing of objects (`readObject`, `writeObject`, `walk`, `writeRef`). **Fallback**: the example repositories have no remote on the backends in a page; Update and Push are then refused there as they are on the clone, and those steps of the walk are differences for Peter (FR-015).

### R9. The example parts

- **Decision**: the program's service takes two optional parts when it is made: an agent and an environment. Without them it answers as today ("No agent is connected to this workspace."; nothing is started). The worker gives it the example agent and the example environment when it starts on the examples. Their words stay in `_example/agent.yaml` and `_example/status.yaml` (Plicea principle II); their code reads the project through the stores' own model instead of the simulated world.
- **Rationale**: FR-014 and FR-023. They are not second implementations of a call: the program's answer to those calls is "nothing is connected", and a part that is connected answers instead.
- **The New Project wizard's recipes** (`common/catalogue/wizard.ts`, `wizard-plan.ts`) are already shared with the program and only move with `src/service/common/`.

### R10. The guest of a shared view and the administration portal

- **Decision**: the guest backend (`src/service/backends/guest/`, made by a page, spec 102) today makes a simulated world from what the host sends. It becomes the one server in memory, started on nothing, into which the guest writes what the host sends as the files of a project; what the host sends later is written as files, and the stores tell the page as they tell of any file that changed. Its scope (what a guest may ask, `scope.ts`) stays in front of it. `administration` becomes the worker started on the examples in the mode the published showcase's administration portal already uses (`clone:admin`, `src/client/clone-worker/administration.ts`).
- **Rationale**: FR-008 and FR-013 leave no world to make. The host already sends documents in the forms they are kept in.
- **Risk**: the guest receives patches many times a second while somebody draws; a write of a file and a read back for each may be too slow. **To verify** in the task that moves it (T033): the collaboration walks (`*-collaborate.mjs`) keep their timings. **Fallback**: the guest's document is kept by the page as the tool's own open document and only the calls around it (the item, the catalogue) are served; that needs no server at all and no second implementation of a call.

### R11. The unit tests

- **Decision**: `test/unit/support.ts` gets `exampleServer()`: the program's service in the test's own process, on the example archive in a file system in memory, with the browser's git. The 24 test files that make a simulated world ask it instead. A test whose subject is the simulated server itself (`world.test.ts`, `in-page-remotes.test.ts`, `admin-in-page.test.ts`, the parts of `stores.test.ts` and `levels.test.ts` that the `real-*.test.ts` files already ask of the program) is removed, and the task lists which, so that nothing that says something of the storage is lost (FR-013).
- **Rationale**: no process is started per test, so the time stays within FR-016; the tests tagged "real git" keep asking the git of the computer.

## A window that follows its state (P3)

### R12. The mechanism

- **Decision**: `@preact/signals-core` (MIT). Each thing the window remembers is a signal (or a computed value of signals); each part of the page is drawn inside an `effect`; an action's changes are made inside a `batch`. What a store of the storage holds is seen by the parts through a signal that the store's change notice sets, so that a part that asked for something that is not here yet is drawn when it arrives (`awaited()` goes).
- **Rationale**: the parts are plain functions that draw, not components, and an effect is exactly "run this again when what it read changed". Reads are tracked without being declared (FR-018), each part runs once after a batch (the edge cases of the spec), and an effect on the whole state hands it to the storage (FR-019). It is the library Preact's own signals are built on, has no dependency and adds about 2 KB.
- **Alternatives considered**: a tracker of our own with a `Proxy` (about 100 lines, to be tested and kept by us for the same idea); `@preact/signals` with components for every part (a rewrite of every part's drawing, far beyond the spec); keeping `repaint` and generating the lists (still a list).

### R13. A field somebody is typing in

- **Decision**: a part draws through Preact's `render` into its own element, as the templates (`*.template.tsx`) already do, so a field that is still there after a change is the same element. The field helpers of `src/client/common/` do not set the value of a field that has the focus and was changed by the person since it got it; they set it when the focus leaves. Parts that still replace their content with `innerHTML` are moved to their templates as they are converted.
- **Rationale**: FR-020 and SC-006. A part is drawn again less often after R12, but "less often" is not "never while typing": a change by another window can arrive at any time.
- **Test**: a walk that types in a field of the Properties while a second page changes the same project, 100 times (SC-006).

### R14. Before the project is open, and the tools

- **Decision**: `state` is made by `bindState()` as today, but before that it is an object whose every read throws "The window's state is read before the project is open." (FR-021), in place of `{} as State`. `host.window.redraw({ view, sheet })` of the tool contract keeps its signature; it sets a counter signal that the document area and the Properties read (FR-022).
- **Order**: the state first, with `repaint(parts)` kept as a function that does nothing but run pending effects, so that every pull request leaves `develop` working; then the parts one by one; then the calls of `repaint` and `keep` are removed and `checks.mjs` refuses new ones (FR-026).
