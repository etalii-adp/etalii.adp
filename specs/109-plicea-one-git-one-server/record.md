# Record: what was built, measured and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `etalii.adp.ide.plicea/` unless it starts with `specs/`. Runs named here were made in December 2026 in a cloud container with Node.js 22 and git 2.43, and by the Build workflow on every pull request.

## 1. The pull requests

| Part | Pull request | What it brought |
| --- | --- | --- |
| 1 | Plicea 82 | The git port (`src/git/port.ts`): one question for each row of the program's table, each with a typed answer. `src/git/program/answers.ts` runs a row and reads what git wrote, the one place where that is read; every module of `src/git/program/` asks the port. `test/unit/git-answers.test.ts` asks both gits the same of one repository (T003 to T007) |
| 1 | Plicea 84 | The browser's git answers every question as what the port names for it. `src/git/browser/runner.ts` is removed, and the questions are answered in `reads.ts`, `changes.ts`, `branches.ts`, `merges.ts`, `remotes.ts` and `shelf.ts`, over `repository.ts`, `work.ts`, `index-file.ts` and `file-system.ts`. The three rules of `checks.mjs`, and the pages of the documentation (T008 to T017, T019). For part 2: the worker's file system in memory (`src/client/clone-worker/memory-fs.ts`, T020) and a fetch from and a push to a repository in the same file system (`src/git/browser/local-remote.ts`, T021 and T024) |
| 2 | Plicea 86 | The examples as a git repository in one file: `examples/history.yaml` with its schema, `src/git/browser/made.ts` (a repository made from given commits), `src/service/examples-history.ts` (the history held to its rules), `src/service/examples-archive.ts` (a file system as one file and back), and `dist/examples.bin` written by the build (T022, T023) |

## 2. Measures

The baseline of T002 is not taken yet.

| Measure | Before | After | Asked |
| --- | --- | --- | --- |
| Lines that answer git in the browser | 1,830 in one file (`src/git/browser/runner.ts`) | 1,997 in ten files of `src/git/browser/`, the longest 386 | no file longer than 400 (SC-002 as amended) |
| Text formatted for a reader of git's output, in the browser (SC-002) | every reading row | none | none |

SC-002 first asked for 30% fewer lines. What printed git's text in the runner was under a hundred lines; the rest reads and writes a repository with isomorphic-git, which this feature leaves as it is (FR-005). The owner accepted that on 8 December 2026 (decision card in the project thread, "Accept, amend SC-002"), and SC-002 was amended to what was reached.

`test/golden/clone-refused.json` is unchanged by both pull requests.

## 3. Differences found (FR-015)

None yet: the backends have not moved to the worker.

## 4. Where part 1 differs from the tasks

- **The four pull requests of part 1 became two.** T008 to T015 name a pull request for the reads and one for the actions. The runner was converted in place, every row at once, and split by subject afterwards, so the temporary state in which some questions are answered directly and others through the runner's text never existed.
- **What a question takes is checked beside the program's git, not in the browser's (T017).** The third rule lets `src/git/browser/` import only types and `GitRefused` of the program's git, so the browser's git cannot check a question's values against the table itself. `checked` in `src/git/program/answers.ts` does that around it, and counts each question as a start of git is counted; the showcase's worker registers `useGit(checked(browserGit(...)))`.
- **isomorphic-git is imported in the whole folder of the clone's worker**, not in its start alone: `src/client/clone-worker/published.ts` clones and fetches by a commit's id with it, as before. [contracts/git-questions.md](contracts/git-questions.md) says so now.
- **`useGitRunner` stays in `run.ts`** for the tests that stand in for a computer without git (`test/unit/no-git.ts`); the rule of `checks.mjs` refuses `runGit`, `Ran` and `parse*` outside `run.ts` and `answers.ts` in `src/`.
- **`conflictSide` of a file that is not in conflict** is the one reading question the two gits answer differently: git answers nothing, the browser refuses. It is asked apart in `git-answers.test.ts`, and nothing asks it of such a file.
- **The program's real-git tests with the browser's git** (`node test/unit/run.mjs --browser-git`): 25 of 33 pass, the same 8 failing as before this feature, for the reasons of spec 105's record.

## 5. What the two checks of part 2 showed

- **A file system in memory (T020, research R6)**: lightning-fs on its own backend in memory answers every call the worker's file system makes, two of them hold nothing of each other, and the browser's git makes a repository and commits on one. The same commit was made in Node and in a worker of Chromium and got the same id, so the fallback of R6 is not needed.
- **A remote in the same file system (T021, research R8)**: `local-remote.ts` fetches from and pushes to a repository without files beside one's own by copying objects and moving refs. `test/unit/local-remote.test.ts` does the same steps with git in one copy and with the browser's git in the other and has git read both sides of both: the same refs, the same upstreams, tags fetched, and a push that git rejects (`non-fast-forward`, `fetch first`, `stale info`) rejected with nothing changed. The fallback of R8 is not needed: Update and Push work on the examples.

## 6. Where part 2 differs from the plan

- **The archive holds one repository, not one for each example.** The links of the examples name `repository: "."` with a root under `examples/components/`, which resolves only where the examples are folders of one repository, as they are in Plicea's own. So the archive holds `/plicea/`, a repository with `examples/` in its root, as the showcase's clone has it, and `/remotes/atlas-platform.git/`, its remote. `examples/history.yaml` describes that one repository, and [data-model.md](data-model.md) and [contracts/backends.md](contracts/backends.md) say so now.
- **The history names what each commit follows.** The data model had the commits in one line with a branch each; the log of `_example/git.yaml` has two merges, so a commit names its `parents`. A commit only the remote has brings no file of `examples/` (the files there are as the checked-out branch has them): it appends text of its own to a file (`appends`).
- **"Add ontology conformance procedure" is a commit and no longer an uncommitted file.** `_example/git.yaml` had the procedure both as a commit of yesterday and as a file that was not committed yet; a real repository has it once. What is not committed when the examples are opened is five changed files, one new file (Tariff classes) and one new folder (the Outage map page).
- **The times of the commits are fixed days** (counted back from 27 November 2026), where the simulated log said "Today" and "Yesterday" whenever it was opened: the same files must give the same commit ids.
- **A file of the archive that has the bytes of one before it carries none**: its entry in the index names that one as a third value. The remote holds the objects the repository holds, and the archive has them once: 526 KB, 232 KB compressed.
- **No `/data/` in the archive.** The administration portal of the examples copies `examples/administration` of the one repository into a data folder of its own, as the published showcase's does, so the archive needs no second copy of it (T034).
- **A page of the examples is the examples' person without signing in.** The worker makes the account of the person `_example/workspace.yaml` names and tells every connection of the user portal a sign-in of it, so `memory`, `browser`, `slow`, `loopback` and `empty` open as they did. Once somebody signs out in a tab, that tab signs in as on a computer.
- **A worker that keeps its files in memory is one page's own**: a dedicated worker with no lock, gone with the page, as the storage in the page was.
- **The program has the example archive inside it, not `examples/` beside it (T029).** The program is one file that needs nothing beside it, so the build puts the archive where it puts the pages, and the New Project wizard reads the examples' working tree from it; a worker reads the same folder of its file system, and a program that runs unbuilt reads `examples/` of its clone. Which folders are offered, and what the wizard shows of each, is `examples/examples.yaml`, since the modules the build wrote of `_example/workspace.yaml` are no longer read for it.
- **The example environment says the example's problems too (T028).** `_example/status.yaml` lists what validation finds in Atlas Platform (two errors, three warnings, three notes). The program finds what is wrong in files, and these are not that, so the example environment says them of the items that are there, after the program's own, and the Problems, the status bar and the agent of the examples say what they said.
- **The loopback backend's faults are around the connection to the worker (T031)**; the tests of the wire itself (`wire.test.ts`) keep a wire to a simulated world of their own (`test/unit/world-loopback.ts`) until T036 moves them.
- **`exampleServer()` writes the archive into a folder of the computer, not into a file system in memory (T035, research R11).** The program's service reads and writes through Node's file system; only a worker's build replaces that. A service on the examples takes about a second to make, after the archive is made once for a file of tests (about two seconds).
- **On the examples every kind opens in its own tool (T025).** The program shows a kind whose tool was not made for a person's own files as text (about 25 kinds, among them the forms, the dashboards, the checks and most knowledge tools), and ten kinds from their text, read-only. The simulated server opened and changed each in its tool, and the examples exist to show the tools. So a service that is told its files are examples (`parts.ownTools`, which the worker sets beside the example environment and agent) leaves each kind its tool and keeps what the tool writes; the program on a person's own files does what it did.
- **On the examples a web page's tool writes its files (T025).** The program shows an element kept as the files of its folder and changes none of them. Where the files are examples (`parts.ownTools`), its tool's document is written to each file its folder form writes and to what its `.adp` keeps of it, as one command that one Undo takes back; the lines it writes are the lines the simulated server wrote.

## 7. The unit tests that moved, and those that went (T036, FR-013)

| File | What happened |
| --- | --- |
| `agent.test.ts` | Moved onto the example agent of the program's service. Went: "an empty project is answered as well" (a workspace without the example parts has no agent; `others.ts` refuses, and the empty question is still refused in "an empty question is refused"), and "conversations are kept with the project, and a question that was kept without its answer is answered" (the example agent keeps its conversations as long as the service runs, research R9; nothing keeps a project of the simulated server any more). |
| `collaborate-in-page.test.ts` | Moved, as `collaborate-write.test.ts`: a write for a collaboration is written and is no step. That it seals the steps before it was the history of the storage in the page alone, which took a whole project back to a picture; the program takes files back. |
| `clone-port.test.ts` | Moved: the port's other end is the program's service on the examples. |
| `kept.test.ts` | Moved: "every document of the example is kept and read back" reads the documents from the program's service. |
| `in-page-remotes.test.ts` | Went (three tests of the remotes of the storage in the page): `real-git-remotes.test.ts`, `browser-git-remotes.test.ts` and `local-remote.test.ts` ask the same of git and of the browser's git. |
| `page-workspaces.test.ts` | Went (three tests of the workspaces of the storage in the page): `real-workspaces.test.ts` asks the same of the program. |
| `contract.test.ts` | The contract's expectations stay on the program on a clone, and `contract-examples.test.ts` holds the same against the program's service on the examples with the browser's git. Went: the comparison of the hierarchy of the storage in the page with the program's ("the Atlas example read from a clone is the hierarchy the showcase has"), since both now read the same files with the same code. |
| `messages.test.ts` | Moved: every call is asked of the program's service on the examples. Went with it: the trip of a kept project of the simulated server, and the same round on its empty project. |
| `example.test.ts` | Moved: the names the example parts and the first window use, and every document of the project that opens, are read from the program's service on the examples. |
| `examples.test.ts` | Moved: the wizard's knowledge management options, the examples it offers, the copy of the knowledge management example and the refusals are asked of the program's service on the examples. Went: "a copy of the project that opens is that project under a name of its own" (a copy is a repository of its own there, which `real-create.test.ts` holds to its example's files) and "what is kept of a copy brings it back" (the worker's file system keeps it, `worker-examples.test.ts`). The program says nothing about a project (`about`), and a copy has no history of its example. |
| `real-clone.test.ts` | Stays on the program. Went: the half of its last test that asked the storage in the page to clone (it refused; the worker's service clones). |
| `levels.test.ts` | Moved: each test has a service on the examples of its own, and the pages of one test share it. Went: an entity type revealed under its model and refused a move out of it (the program reads no item from inside a model's file); the test reveals a pipeline under its levels instead. |
| `world.test.ts` | Went (the simulated server itself: its projects, its seed, what it kept). |
| `admin-in-page.test.ts` | Went (the administration of the storage in the page); `admin-*.test.ts` ask the same of the program, and `admin-examples.test.ts` of the example data folder. |
| `stores.test.ts` | Moved: the client's stores on the program's service on the examples, with the examples' real history (hashes, branches, a push that is rejected, updated and sent to the examples' remote). A test waits for what the program tells by itself (git, problems) where the simulated server had answered at once. Went: "a project that is not on this computer is refused" (every project of the examples opens), the edit of an entity type written into its model, "a section that is a component of the project is called what that component is called" after a rename of its link, the two tests of a new web page of the simulated server (a header and an empty section; nothing written yet), revert (the browser's git has none) and the counts of what a page is told (the program tells git's state besides). The reading of a log a part at a time by a page moved to `real-log.test.ts`, on a real repository of 106 commits. |
