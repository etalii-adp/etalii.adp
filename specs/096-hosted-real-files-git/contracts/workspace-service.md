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

The `Project` line is written once the program opens the project it was started on; a program that only lists projects writes the other lines. The browser is opened on `login/#code=<the start code>`: the sign-in page, which takes the code out of the address at once.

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
    changelists.yaml                       the changelists and their files
    shelf/<id>.patch, shelf/<id>.yaml      a shelved change and what it is called
    journal/                               the file changes of this session, for Undo and for repair
links/<hash of the address>/               the clone of a linked repository, one work tree per ref
```

In the settings folder: `accounts/<account id>/settings.yaml`, the settings that belong to no project.

Every file is written to a temporary file and renamed, and made readable by the user alone where the system has that right. A project's ref is not kept: it is read from the clone whenever the list is read, so a branch that was checked out in a terminal is the one the list shows.

`Projects/Add` is the one call in which a page names a folder of the computer, as the person typed it: it has to be a whole path to a folder that is there, and the root folder below it may not climb out of it. What it enters in the list is the folder as the file system resolves it.

## Git: the table

The program runs `git` with these subcommands and no others (FR-048). Every row runs with `-c core.quotepath=false`, `GIT_TERMINAL_PROMPT=0`, in the repository's root, with the page's values only after `--` or as a checked ref, hash or count. A row marked *reads* also runs with `-c core.fsmonitor=false` and `GIT_OPTIONAL_LOCKS=0`, so that opening and browsing run nothing of the repository and take no lock.

| For | Runs | |
| --- | --- | --- |
| Finding the repository | `rev-parse --show-toplevel --git-dir --abbrev-ref HEAD` | reads |
| Changes | `status --porcelain=v2 -z --branch --untracked-files=all -- <root>` | reads |
| Ignored files | `status --porcelain=v2 -z --ignored=matching -- <folder>`, `check-ignore -z --stdin` | reads |
| Branches and tags | `for-each-ref --format=<fixed> refs/heads refs/remotes refs/tags` | reads |
| Log | `log -z --format=<fixed> --parents -n <limit> --skip <n> [<ref>] -- <root or path>` | reads |
| A commit | `show -z --format=<fixed> --name-status --no-ext-diff <hash> -- <root>` | reads |
| A file at a commit | `cat-file -p <hash>:<path>` | reads |
| Difference | `diff --no-ext-diff --no-textconv -z --name-status <from> <to> -- <path>` | reads |
| Annotate | `blame --porcelain <ref> -- <path>` | reads |
| What a push would send | `log -z --format=<fixed> <upstream>..<branch>` | reads |
| A merge before it is made | `merge-tree --write-tree --name-only <ours> <theirs>` | reads |
| Checking a name | `check-ref-format --branch <name>` | reads |
| Commit | `add -- <paths>`, `commit -F <file> [--amend] --only -- <paths>` | |
| Rollback | `restore --source=HEAD --staged --worktree -- <paths>`, `clean -f -- <unversioned paths>` | |
| Fetch | `fetch --prune [<remote>]` | |
| Update | `fetch`, then `merge --no-edit <upstream>` or `rebase <upstream>` | |
| Push | `push [--force-with-lease] <remote> <branch>[:<branch>]`, `push --set-upstream` for a branch with none | |
| Branches | `branch <name> [<at>]`, `switch <name>`, `switch --detach <tag or hash>`, `branch -m`, `branch -d`, `branch -D` after the person confirmed | |
| Merge, rebase | `merge --no-edit <ref>`, `rebase <ref>`, `merge --abort`, `merge --continue`, `rebase --abort`, `rebase --continue` | |
| From a commit | `cherry-pick <hash>`, `revert --no-edit <hash>`, `reset --soft\|--mixed\|--hard <hash>`, with `--abort` and `--continue` for the first two | |
| Shelving | `diff --binary HEAD -- <paths>` to a patch, then the row of Rollback; `apply --3way <patch>` to bring it back | |
| Conflicts | `show :1:<path>`, `:2:<path>`, `:3:<path>` (reads); `add -- <path>` when resolved; `checkout --ours\|--theirs -- <path>` | |
| A linked repository | `clone --no-checkout <address> <folder>`, `worktree add <folder> <ref>`, `fetch`, in the system's data folder only | |
| A new project | `init` | |
| A project from an address | `clone <address> <folder>`, into a folder the person named that is empty or not there | |

The commit message goes to git in a file, never as an argument. `reset --hard`, `branch -D`, `push --force-with-lease` and `clean` are carried out only after the page asked the person, as a JetBrains IDE asks.

Git's own words are what the page shows when git refuses, with any address that holds a name and a password cut to the host.

## Signing in

As research R17 has it. In short:

- `scrypt` with N 32768, r 8, p 1, a 16-byte salt per account, a 32-byte result; the parameters are kept beside the result.
- A token is 32 random bytes; the program keeps its SHA-256.
- A wrong try for an account delays that account's next answer: 0.5 s, 1 s, 2 s and on to 30 s at most.
- The start code is 8 characters of `2-9A-HJ-NP-Z`, made at every start, and good until the program stops.
