# Contract: the workspace program

What the program that serves a real workspace takes, answers and refuses (FR-042 to FR-057). It is in `hosts/_experiments/hosted/workspace/` and is built to one file, `dist-workspace/adp-workspace.mjs`, which needs Node.js 22 or newer, git 2.38 or newer, and nothing else installed.

## Starting it

```text
node adp-workspace.mjs [folder] [--root <folder in the repository>] [--port <number>] [--no-open]
```

| Argument | Means | Without it |
| --- | --- | --- |
| `folder` | A folder in a clone: the project to open | The folder it was started in |
| `--root` | The project's root folder, from the repository's root | The folder itself when it holds a solution's `.adp`; else the one folder below it that does; else the list of projects opens |
| `--port` | The port to listen on | 4850, or the next free one |
| `--no-open` | Do not open the browser | It opens the default browser |

`npm run workspace -- <folder>` in `hosts/_experiments/hosted/` builds the pages and the program when they are not built, and starts it. That is the one action of FR-045.

What it writes to its own output, and nothing more unless something fails:

```text
ADP workspace
  Open        http://127.0.0.1:4850/
  Project     C:\git\adp\etalii.adp · hosts/_experiments/hosted/examples/atlas-platform · develop
  Start code  7K4M-2QXD   (asked for when an account is made or a password is set)
  Stop with Ctrl+C
```

The `Project` line is written once the program opens the project it was started on; a program that only lists projects writes the other lines. A `--root` that holds no project is said in a line before these, and the projects are listed. The browser is opened on `login/#code=<the start code>`: the sign-in page, which takes the code out of the address at once. Whoever signs in there, or makes an account, has the project the program was started on first in their list and open in the IDE; where it was started on none, or they took that project off their list, the list of projects opens.

A password, a session and a file's content are never written to its output or to a log (FR-053).

## What it serves

| Address | Answers |
| --- | --- |
| `GET /` and every file of the built pages | The pages, as the showcase has them, with a header that keeps other sites from framing them |
| `GET /storage` upgraded to a WebSocket | The storage contract, in the envelope of [storage-contract.md](storage-contract.md) |
| Anything else | 404 |

A page it serves uses the storage at its own address and needs no `?backend=`: the build of the program's pages names the workspace as the storage a visit starts with. `?backend=` still picks another, as on the site.

## What it refuses before it reads anything

| Request | Refused when |
| --- | --- |
| Any | It did not arrive on `127.0.0.1` (it listens nowhere else, research R15) |
| Any | Its `Host` is not `127.0.0.1:<port>` or `localhost:<port>` |
| Any | It is not a `GET` or a `HEAD` (405), or it asks for what is not a file of the built pages (404) |
| The WebSocket upgrade | Its `Origin` is not the address its `Host` names, or it has none |
| The WebSocket upgrade | It is not for `/storage` (404) |
| A call of the storage | The connection has no good session, and the call is not one of signing in (FR-050) |

## Paths

A page never sends an absolute path. It names an item by its id, or a file by its owner's id and a path in the owner's folder. For each the program:

1. refuses a path that is absolute, holds `..`, a NUL character, or a name [project-on-disk.md](project-on-disk.md) section 4 refuses, with code `outside`;
2. joins it to the owner's folder and resolves every link in the file system;
3. refuses the result with code `outside` unless it is inside the project's root folder, the folder of a link the project holds, or the program's own system folders.

A link in the file system that leads out of these is listed as a file and never followed (FR-047).

## The system's folders

As research R16 has them per system. In the data folder:

```text
accounts.yaml                              the accounts: id, name, email, what scrypt made of the password
sessions.yaml                              the kept sign-ins: SHA-256 of the token, account, until when
accounts/<account id>/projects.yaml        the account's projects: the clone's folder, root, name, last opened
accounts/<account id>/projects/<project id>/
    window.yaml                            the window's state
    changelists.yaml                       the changelists, the changed files that were put in one, the messages committed with, and the branches checked out lately
    shelf.yaml                             the shelved changes: id, name, when, whether deleted, and each file with its state and patch
    shelf/<id>/<n>.patch                   the patch of one file of a shelved change
    journal/                               the file changes of this session, for Undo and for repair
links/<hash of the address>/               the clone of a linked repository, one work tree per ref
scratch/                                   the message of a commit, for as long as git reads it
```

In the settings folder: `accounts/<account id>/settings.yaml`, the settings that belong to no project: theme, font size, density, animation, how "Update Project" updates where the person said not to be asked again, and what is done on a push the remote rejected where the person said to remember it.

Every file is written to a temporary file and renamed, and made readable by the user alone where the system has that right. A project's ref is not kept: it is read from the clone whenever the list is read, so a branch that was checked out in a terminal is the one the list shows.

`Projects/Add` is the one call in which a page names a folder of the computer, as the person typed it: it has to be a whole path to a folder that is there, and the root folder below it may not climb out of it. What it enters in the list is the folder as the file system resolves it.

## Git: the table

The program runs `git` with these subcommands and no others (FR-048), in one place (`workspace/git/run.ts`), without a shell. Every row runs with `-c core.quotepath=false`, `GIT_TERMINAL_PROMPT=0` and `GIT_LITERAL_PATHSPECS=1`, in the repository's root, with the page's values only after `--` or as a checked ref, hash or count. A path after `--` is a file of that name and no pattern of git's. A row marked *reads* also runs with `-c core.fsmonitor=false` and `GIT_OPTIONAL_LOCKS=0`, so that opening and browsing run nothing of the repository and take no lock. A row that would open an editor runs with `-c core.editor=true`, so that git writes the message it proposes itself. What the program itself was started with of `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`, `GIT_NAMESPACE` and `GIT_PREFIX` is taken out: the repository is the one of the folder git is run in. Git's input is always ended, so that it can never wait for a person, and a git that ended before it read it is no error.

| For | Runs | |
| --- | --- | --- |
| Which git this is | `--version`; the program needs git 2.38 or newer, and says so in the git views where it is older or missing | reads |
| Finding the repository | `rev-parse --show-toplevel --absolute-git-dir --git-common-dir`; the branch is read with the changes, as a repository with no commit yet has one too | reads |
| Changes | `status --porcelain=v2 -z --branch --untracked-files=all --ignored=matching -- <root>`: one run says what changed and what is ignored. The other rows of the state are not run on every read: where the repository is, is asked once; the branches and tags again when the files git keeps them in changed (its `refs` folder, `packed-refs` and the configuration; every time in a repository that keeps them as a reftable); and the message of the commit that is checked out when another commit is | reads |
| Ignored files | The `!` entries of the run of the changes, and `check-ignore -z --stdin`. "Add to .gitignore" runs nothing of git: it writes a line of the project's `.gitignore`, as any file of the project is written | reads |
| Branches and tags | `for-each-ref --format=<fixed> refs/heads refs/remotes refs/tags`; and, for the branches that have a commit behind them, `for-each-ref --format=<fixed> --contains <hash> refs/heads refs/remotes` | reads |
| Log | `log -z --format=<fixed> --parents --date-order -n <limit> --skip <n> <ref> [-- <root or path>]`, and with `--all` in the place of the ref for the log of every branch and tag. `--date-order` has no parent before a commit it is the parent of, which the graph is drawn by. The path is left out for the repository's own folder: with a path git leaves out a merge that changed nothing under it, and the lines of the graph would end nowhere. The log is kept to an author, a text or a moment by the program, from at most five thousand commits a call: what a page typed is never a pattern git reads | reads |
| A commit | `show -z --format=<fixed> --name-status --no-ext-diff <hash> [-- <root>]`, which has the files of a commit with no parent; the files of any other commit are read with the row of Difference between its first parent and it, which for a merge is what the merge brought in | reads |
| A file at a commit | `cat-file -p <hash>:<path>` | reads |
| Difference | `diff --no-ext-diff --no-textconv -z --name-status <from> <to> -- <path>` | reads |
| Annotate | `blame --porcelain <ref> -- <path>` | reads |
| What a push would send, and what an update takes in | `log -z --format=<fixed> <upstream>..<branch>`, and with the two the other way round | reads |
| A merge before it is made | `merge-tree --write-tree --name-only <ours> <theirs>` | reads |
| Checking a name | `check-ref-format --branch <name>`; git says no with code 128 and its own words | reads |
| Commit | `add -- <paths>`, `commit -F <file> [--amend] --only -- <paths>` | |
| Rollback | `restore --source=HEAD --staged --worktree -- <paths>`; `rm --cached --quiet -- <paths>` for a file that was added and never committed, which stays as a file git does not track, as in a JetBrains IDE; then `clean -f -- <those paths>` where the person ticked "Delete local copies of added files", which deletes it. A file git does not track has nothing to roll back | |
| Fetch | `fetch --prune [<remote>]` | |
| Update | `fetch --prune`, then `merge --no-edit <upstream>`, `rebase <upstream>`, or, for "Reset to the Remote Branch", `reset --hard <hash>` with the commit the upstream is at. Before it the rows of Shelving set the changes of the project aside, and after it bring them back. What came in is read with the row of what a push would send, the other way round, before the update, and the files that are another with the row of Difference between the commit before and the commit after. Before a reset the row of the changes is read for the whole repository, and the reset is refused where a changed file was not set aside, or a file git does not track is where the remote has one | |
| Push | `push [--force-with-lease] <remote> <branch>[:<branch>]`, `push --set-upstream` for a branch with none. What goes out is read before with the row of what a push would send, and for a branch the remote does not have with that row against at most eight branches of the remote, or with the row of the log where the remote has no branch; the files of a commit with the row of Difference between it and its parent. A push that is not forced and that git refuses is followed by the row of Fetch and the row of what an update takes in: where the remote has commits the branch has not, the push was rejected, and otherwise git's words are answered. Nothing is told from git's words, which are in the person's language. A forced push that git refuses is not followed by a fetch, which would make its lease good | |
| Branches | `branch <name> [<at>]`, `switch <name>`, `switch --detach <tag or hash>`, `branch -m`, `branch -d`, and `branch -D` where the branch has commits no other has, after which the page offers "Restore", as a JetBrains IDE does: `branch <name> <hash>` with the commit it was at | |
| Merge, rebase | `merge --no-edit <ref>`, `rebase <ref>`, `merge --abort`, `merge --continue`, `rebase --abort`, `rebase --continue` | |
| From a commit | `cherry-pick <hash>`, `revert --no-edit <hash>`, `reset --soft\|--mixed\|--hard <hash>`, with `--abort` and `--continue` for the first two. Before a cherry-pick or a revert the rows of Shelving set the changes of the project aside, and after it bring them back, as around an update; where git refuses, everything is as it was. Before a hard reset the row of the changes is read for the whole repository, and the reset is refused where it would lose a changed file outside the project's root folder | |
| Shelving | `add -- <paths>` for the files git does not track, `diff --binary HEAD -- <paths>` to a patch per file, then the row of Rollback, with an added file deleted; `apply --3way <patch>` to bring a file back, where the patch is a file of the program's own in the data folder | |
| Conflicts | `show :1:<path>`, `:2:<path>`, `:3:<path>` (reads); `add -- <path>` when resolved; `checkout --ours\|--theirs -- <path>`. A side that has no such file is told by git's words for a stage the index does not have; a file the accepted side deleted is deleted by the program and then added. What the repository is in the middle of goes on or is given up with the rows of "Merge, rebase" and "From a commit", with no editor | |
| A linked repository | `clone --no-checkout -- <address> <folder>`, `worktree add <folder> <ref>`, `fetch`, and `switch --detach <hash>` in a work tree to bring it to where its branch stands after a fetch, in the system's data folder only. Its branches and tags and the commit that is checked out are read with the rows above | |
| A new project | `init --quiet --initial-branch=<name>` | |
| A project from an address | `clone [--branch <branch or tag>] -- <address> <folder>`, into a folder the person named, or one of the repository's name in `~/git/`, that is empty or not there | |

The commit message goes to git in a file, never as an argument. `reset --hard`, `push --force-with-lease` and `clean` are carried out only after the page asked the person, as a JetBrains IDE asks. `branch -D` is not asked for, as a JetBrains IDE does not ask: the page offers to restore the branch at the commit it was at.

Git's own words are what the page shows when git refuses, with any address that holds a name or a password cut to the host. An address a repository is cloned from is one git takes in a terminal, or a folder of the computer; a transport that runs a command (`ext::`, `fd::`) is none, and neither is an address with a name and a password in it, or on the web with a name alone, which is often a token: git would keep it in the clone's own settings, and what is the person's own is with git's credential helper and the SSH agent (FR-037).

A call that has git talk to another computer (`Clone`, `Fetch`, `Update`, `Push`) is waited for by a page for as long as git takes, up to thirty minutes, where any other call counts as not answered after eight seconds. A command that is sent again under its id while it is still carried out, as after a connection that was lost, is carried out once, and both are answered with the one answer.

The state of a repository is read with the rows that read, when a project is opened and again a moment after anything says it may be another: a file of the project that changed, a command of the program, and git's own folder, which is watched (`HEAD`, the index, what an operation leaves, and the folders of the branches and tags), so that what git did in a terminal shows (research R11). What the repository is in the middle of is read from the files git leaves for it (`MERGE_HEAD`, `rebase-merge`, `rebase-apply`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`), and when it was last fetched from the moment `FETCH_HEAD` was written.

## Signing in

As research R17 has it. In short:

- `scrypt` with N 32768, r 8, p 1, a 16-byte salt per account, a 32-byte result; the parameters are kept beside the result.
- A token is 32 random bytes; the program keeps its SHA-256.
- A wrong try for an account delays that account's next answer: 0.5 s, 1 s, 2 s and on to 30 s at most.
- The start code is 8 characters of `2-9A-HJ-NP-Z`, made at every start, and good until the program stops.
