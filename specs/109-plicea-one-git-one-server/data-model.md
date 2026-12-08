# Data Model: One git, One Server and a Window That Follows Its State in Plicea

Feature: [plicea-one-git-one-server.spec.md](plicea-one-git-one-server.spec.md). Nothing here is kept in a project or sent over the storage contract, which does not change; these are the shapes inside etalii.adp.ide.plicea that the three parts introduce or move.

## Question of git

| Field | Meaning |
| --- | --- |
| name | the name of its row in the table of `src/git/program/run.ts` |
| values | what the row takes, checked by the table before git is started (a ref, a hash, a count, a path inside the repository) |
| answer | a typed value ([contracts/git-questions.md](contracts/git-questions.md)), nothing for an action, or a refusal |

The answers already exist as types of `src/git/program/`: `StatusRead`, `Changed`, `RefRead`, `RemoteRead`, `GitFolders`, `CommitRead`, `FileRead`, `LineRead`, `LastCommit`. They move to `src/git/port.ts`, which both adapters import; the program's modules keep exporting them under their names. New: `Patch` (bytes of a patch) and `AheadBehind`.

**Git**: the port, an object with one function per question. **`useGit(git)`** gives the one that answers; **`git()`** returns it and throws when none was given. There is one per process (the program) or per worker.

## What the worker starts on

| Field | Values | Meaning |
| --- | --- | --- |
| `start` | `published`, `examples`, `nothing` | a clone of Plicea's repository through the relay; the example archive; no project |
| `keep` | `database:<name>`, `memory` | lightning-fs in IndexedDB under that name; lightning-fs on a backend in memory |
| `mode` | `user`, `admin` | the user portal's service; the administration portal's, on the example data folder |
| `parts` | `agent`, `environment` | the example parts that are connected; both when `start` is `examples` in mode `user` |

State of a worker: *starting* (the file system is made; for `examples` the archive is fetched and written unless the database already holds it; for `published` as spec 105 has it) then *serving* (every port that connects is served the program's service). A start that fails is told to the page as a refusal of its first call, with the reason.

## Example archive

Made by the build, read by the worker and the unit tests ([contracts/backends.md](contracts/backends.md)).

| Part | Holds |
| --- | --- |
| `/plicea/` | one repository with `examples/` in its root, as Plicea's own repository has it, with the files of every example checked out and its `.git` |
| `/remotes/atlas-platform.git/` | the repository that is its `origin`, with the commits that are only there |
| `/data/` | the example data folder of the administration portal |

The examples are one repository and not one each: their links name `repository: "."` with a root under `examples/components/`, which resolves only inside one repository.

## History of the example repository

`examples/history.yaml` in etalii.adp.ide.plicea, validated by the build.

| Field | Meaning |
| --- | --- |
| `date` | the fixed day every time of the archive is counted back from |
| `people` | names and addresses the commits are made in |
| `branch`, `upstream`, `remote` | what is checked out, the branch of the remote it follows, and the remote's name and the name of its folder |
| `commits[]` | in order: `id` (the name the others know it by), `parents`, `message`, `author`, `daysAgo`, `time`, `brings` (the folders or files of `examples/` this commit brings: a file is brought by the commit that names the longest path it is under), `appends` (text a commit of the remote alone writes at the end of a file), `only` (`local` or `remote` when the other side does not have it), `branch`, `remoteBranch`, `tag` |
| `changed[]` | what differs from the last commit when the archive is opened, so the Commit tool window has something to show: a file with a `line` that the commit has as `was` or does not have, or a file or folder no commit has (`added`) |

Rules: the commits, applied in order, **MUST** end with every file of the example as it is under `examples/` apart from `changed`; a path in `brings` **MUST** exist; two runs of the build **MUST** give the same commit ids.

## Example parts

| Part | Answers | From |
| --- | --- | --- |
| Example agent | the calls of the Agent store: its conversations, an answer to what is asked, in words made from the open project | `_example/agent.yaml` and the stores' project |
| Example environment | the runs of the Status store: starting a run, its states, the environments | `_example/status.yaml` |

A service without a part answers its calls as the program does today.

## Window state

`State` of `src/client/common/ide/state.ts` keeps its members (the selection, the open tabs and the active one, what is expanded in the Explorer, the docks and their sizes, the filters of the log, the root the Git tool window shows, and the others it has today). Each is backed by a signal.

| Thing | Meaning |
| --- | --- |
| **Part** | a name and a function that draws; run in an effect, so it has a set of things it read at its last run |
| **Batch** | the changes of one action; parts run after it, each at most once |
| **Kept state** | `windowState()`, the part of the state the storage keeps for the window; written by one effect, not sooner than the batch ends and not more often than today's `settle` allows |
| **Redraw counter** | two numbers, for the view and the sheet of the open tool, raised by `host.window.redraw` |

Transitions of the state as a whole: *unbound* (every read throws) → *bound* (by `bindState()`, when the project is open) → *unbound* again when the page leaves the project.
