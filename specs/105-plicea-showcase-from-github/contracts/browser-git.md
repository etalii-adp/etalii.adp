# Contract: the program's git actions in the browser

The program starts git only through the one table of actions in `etalii.adp.ide.plicea/src/git/program/run.ts` (Plicea principle IV). Since spec 109 each row of that table is a question of the git port (`src/git/port.ts`) with an answer of its own type ([specs/109, contracts/git-questions.md](../../109-plicea-one-git-one-server/contracts/git-questions.md)), and `useGit` names what answers them. In the showcase's worker that is the **browser's git** (`src/git/browser/`): it answers each question with isomorphic-git on the file system of [research R3](../research.md#r3-the-file-system-in-the-browsers-database), as what the port names for it. It prints nothing as git prints it: until spec 109 it did, as the "browser runner" that `useGitRunner` put in the place of git, and the program read that text again. What is answered and what is refused did not change with that, and the table below still says it; where its third column says "printed", read "answered as the port's type".

A row that the browser cannot do is refused with `GitRefused` and the words "This is not available in the showcase: it keeps its repository in this browser." The program already shows a refused git action as a message, so nothing in the page changes for it (FR-004). A row that would send something to the repository is refused with "The showcase keeps its commits in this browser and sends nothing to the repository." (FR-019).

| Row | git | In the browser |
| --- | --- | --- |
| `version` | `--version` | answers `git version 2.47.0 (isomorphic-git <version>)`, which passes `tooOld` |
| `remotes`, `remoteAddress` | `remote`, `remote get-url` | `origin` and the repository's address on GitHub (never the relay's) |
| `headBranch`, `headTag` | `symbolic-ref`, `describe --exact-match` | `currentBranch`; a tag that points at HEAD from `listTags` and `resolveRef` |
| `lastCommit`, `log`, `logAll`, `containing` | `log`, `for-each-ref --contains` | `log` and `readCommit`; `findMergeBase`/`isDescendent` for `--contains`; past the shallow boundary the worker deepens (R4) |
| `aheadBehind`, `outgoing` | `rev-list --left-right --count`, `log upstream..branch` | counted by walking both histories to their merge base |
| `where` | `rev-parse --show-toplevel ...` | the clone's root, `.git` and common dir, as POSIX paths |
| `status` | `status --porcelain=v2 --branch --untracked-files=all --ignored=matching` | `statusMatrix` with `isIgnored`, printed as porcelain v2 with its branch header |
| `checkIgnore` | `check-ignore -z --stdin` | `isIgnored` per path |
| `refs` | `for-each-ref --format=...` | `listBranches`, `listBranches({remote})`, `listTags`, `resolveRef`, printed in `REF_FORMAT` |
| `show`, `fileAt`, `conflictSide` | `show`, `cat-file -p`, `show :<stage>:` | `readCommit`, `readBlob`, the index's stages |
| `diff`, `patch` | `diff`, `diff --binary HEAD` | from the two blobs, with a line diff of the worker's own printed as unified diff; binary files as `Binary files differ` |
| `checkName` | `check-ref-format --branch` | git's rules for a branch name, checked in the runner |
| `add`, `forget`, `restore`, `clean` | `add`, `rm --cached`, `restore`, `clean -f` | `add`, `remove`, `checkout --force` of the paths, file removal |
| `commit`, `commitAs` | `commit -F --only [--amend]` | `commit` of the named paths only, with the visitor's author (FR-012); `--amend` by `commit` with the parent's parents |
| `branch`, `switch`, `switchDetached`, `branchRename`, `branchDelete` | `branch`, `switch`, `branch -m`, `branch -d/-D` | `branch`, `checkout`, `renameBranch`, `deleteBranch` (with `-d`'s check that it is merged) |
| `merge`, `mergeGoing` | `merge --no-edit`, `merge --abort/--continue` | `merge` (with conflicts), `abortMerge`, and a commit of the resolved index |
| `cherryPick`, `cherryPickGoing` | `cherry-pick`, `--abort/--continue` | `cherryPick` with `abortOnConflict` |
| `reset` | `reset --soft/--mixed/--hard` | `writeRef` of the branch, `resetIndex`, `checkout --force` |
| `resolveWith` | `checkout --ours/--theirs` | the stage's blob written to the file |
| `apply` | `apply --3way` | a patch the runner made itself (a shelved change) applied line by line; where a line does not match, refused as a conflict |
| `fetch` | `fetch --prune` | `fetch` through the relay, read-only (R4) |
| `rebase`, `rebaseGoing`, `revert`, `revertGoing`, `blame`, `mergePreview`, `worktree`, `cloneBare`, `init` | | not available in the showcase |
| `push`, `pushNew` | | refused: sends nothing (FR-019) |
| `clone` | `clone [--branch]` | the clone of the published version (R4); any other address is refused |

## Paths and roots

- The clone is at `/plicea` in the browser's file system; the examples are `/plicea/examples/<name>`, and the program finds them as it finds any project in a folder (FR-013).
- Links of the examples (`repository: .`, a root under `examples/components/`) resolve inside the same clone, as they do in a checkout on disk.

## What the browser's git keeps

Nothing beyond the repository itself: no cache of its own that could disagree with git's objects. Counts of starts (`gitStarts`) and the trace (`ADP_GIT_TRACE`) work as in the program, with "start" meaning one question answered.
