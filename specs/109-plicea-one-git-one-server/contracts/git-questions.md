# Contract: the questions of git

Feature: [plicea-one-git-one-server.spec.md](../plicea-one-git-one-server.spec.md) (FR-001 to FR-007), research R1 to R5. This contract is what `src/git/port.ts` of etalii.adp.ide.plicea states as the interface `Git`; it sits above the table of spec 096 ("Git: the table"), which it does not change, and it replaces the answers of spec 105's `contracts/browser-git.md`.

## Rules

1. Whatever asks something of git **MUST** ask it through `git()`, which answers the `Git` that was given to `useGit`. Nothing outside the two adapters starts git, reads git's text or imports a git library.
2. A member **MUST** have the name and the values of its row of the table, and **MUST** answer the type this contract names for it. A member that acts answers nothing.
3. A refusal **MUST** be thrown as `GitRefused` with git's own words on a computer, and with the words of this contract in the browser.
4. The program's adapter (`programGit`) **MUST** answer every member by running its row through `runGit` and reading what git wrote. It is the reference: where the adapters differ, the browser's is wrong (FR-007).
5. The browser's adapter (`browserGit`) **MUST** answer from the clone, and **MUST NOT** build a text in a form of git's output for any member but `patch`, whose answer is a document that is kept (research R3).
6. A member that changes the repository is run inside `changing(repository, …)` by its caller, as today; a question asked meanwhile waits.
7. Every member is either compared or listed as refused in `test/unit/git-answers.test.ts` (research R4).

## The questions that read

| Member | Answer | In the browser |
| --- | --- | --- |
| `version()` | the version, as text | a fixed version of the browser's git |
| `where()` | `GitFolders`: the repository's folder, git's folder of this clone, git's folder of every clone | from the folder itself |
| `remotes()` | names | answered |
| `remoteAddress(name, push)` | an address | answered |
| `remotesWithAddresses()` | `RemoteRead[]` | answered |
| `headBranch()` | a name, or none when no branch is checked out | answered |
| `headTag()` | a name, or none | answered |
| `lastCommit()` | `LastCommit`, or none in a repository without a commit | answered |
| `aheadBehind(upstream)` | `{ ahead, behind }` | answered |
| `status(root)` | `StatusRead`: the branch and its upstream, the changed files with their states, the ignored ones, what the repository is in the middle of | answered |
| `checkIgnore(paths)` | the paths among them that are ignored | answered |
| `refs()` | `RefRead[]` | answered |
| `log(limit, skip, from, within)` | `CommitRead[]`, a commit before its parents | answered |
| `logAll(limit, skip, within)` | `CommitRead[]` | answered |
| `containing(commit)` | names of the branches that have the commit behind them | answered |
| `show(commit, root)` | a `CommitRead` with its `FileRead[]` | answered |
| `fileAt(at, file)` | bytes, or none when the file is not there | answered |
| `diff(from, to, within)` | `FileRead[]` | answered |
| `blame(at, file)` | `LineRead[]` | refused, `NOT_HERE` |
| `outgoing(upstream, branch)` | `CommitRead[]` | answered |
| `mergePreview(ours, theirs)` | the files that would conflict | refused, `NOT_HERE` |
| `checkName(name)` | whether git takes the name for a branch | answered |
| `patch(paths)` | `Patch`: bytes of a patch in git's unified form | answered |
| `conflictSide(side, file)` | bytes, or none when that side has no such file | answered |

## The questions that act

Each answers nothing, or is refused.

| Members | In the browser |
| --- | --- |
| `remoteAdd`, `remoteRename`, `remoteSetUrl`, `remoteRemove` | answered (spec 106) |
| `add`, `commit`, `commitAs`, `restore`, `clean`, `forget` | answered |
| `fetch` | answered for a visitor's own repository through the relay (spec 106) and for a remote that is a folder of the worker's file system (research R8); Plicea's own repository is fetched by the showcase itself |
| `merge`, `mergeGoing` | answered, conflicts included |
| `rebase`, `rebaseGoing`, `revert`, `revertGoing` | refused, `NOT_HERE` |
| `push`, `pushNew` | answered for a visitor's own repository with the credential they give (spec 106) and for a remote that is a folder of the worker's file system; refused with `SENDS_NOTHING` for Plicea's own repository |
| `branch`, `switch`, `switchDetached`, `branchRename`, `branchDelete` | answered |
| `cherryPick`, `cherryPickGoing`, `reset` | answered |
| `apply(patch)` | answered, of a `Patch` the browser made |
| `resolveWith` | answered |
| `init`, `clone`, `cloneBare`, `worktree` | answered where the browser answers them today: a new repository, a clone of a folder of its own file system or of the repository the showcase was started with through the relay, and a linked tree where the file system has links; otherwise refused, `NOT_HERE` |

The words: `NOT_HERE` is "This is not available in the showcase: it keeps its repository in this browser." and `SENDS_NOTHING` is "The showcase keeps its commits in this browser and sends nothing to the repository.", both unchanged (FR-005).

Where this table and what the browser's git does today differ, today's behaviour holds and this table is corrected in the pull request that finds it: this feature changes the form of an answer and nothing that is answered (FR-005, FR-006).

## What the checks refuse (FR-026)

- An import of `runGit`, `Ran`, a `parse*` function or a format of `src/git/program/run.ts` outside `src/git/program/run.ts` and `src/git/program/answers.ts`.
- An import of `isomorphic-git` outside `src/git/browser/` and the clone's worker (`src/client/clone-worker/`), which clones and fetches by a commit's id with it.
- In `src/git/browser/`, an import from `src/git/program/` of anything but types and `GitRefused`.
