# Contract: the git concepts, as a JetBrains IDE has them

Every git concept the solution IDE offers, with the name, the place and the behaviour it has in a JetBrains IDE (FR-027 to FR-037, FR-041). Peter: "Make sure to adhere to the GIT concepts as they are being handled by jetbrains."

**Where this comes from.** The table is written from knowledge of the git integration that IntelliJ IDEA, Rider, WebStorm and the other JetBrains IDEs share. Peter named an application on his computer to look at; the session that wrote this could not open it. Before a view is built, its rows are compared with that IDE, and a row that differs is corrected here first; the tasks name that comparison per view. Where this page and a JetBrains IDE differ, the IDE is right (FR-027).

The calls are those of [storage-contract.md](storage-contract.md), and the git commands those of [workspace-service.md](workspace-service.md).

## The Commit tool window

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A tool window "Commit" in the left dock | The Commit part the concept has, in its place | `Git/Read` |
| Changelists: named groups of changes. One is active, shown in bold, and new changes go to it. It starts as "Changes" | The same; a changelist is the IDE's own and is kept per person and project | `AddChangelist`, `RenameChangelist`, `RemoveChangelist`, `SetActiveChangelist`, `MoveToChangelist` |
| "Unversioned Files": files git does not track, below the changelists | The same; ticking one adds it with the commit | `Git/Read` |
| A tick box per file, per folder and per changelist: what the commit takes | The same | |
| A file's colour says its state: blue changed, green added, grey deleted, red unversioned or in conflict | The same colours, from the concept's tokens | |
| The commit message, with the recent messages to choose from | The same | |
| "Amend": the commit replaces the last one, and its message is filled in | The same; the buttons read "Amend Commit" and "Amend Commit and Push…" then, an amended commit may take no file, and what was typed before comes back when Amend is taken off again | `Commit(amend)` |
| "Commit" and "Commit and Push…" | The same two buttons. Until the Push dialog is built (T067) the workspace program answers "Commit and Push…" that it does not push yet, and commits nothing | `Commit`, then the Push dialog |
| "Rollback…" (Ctrl+Alt+Z): a dialog that lists the files and takes their changes back | The same, from the Commit part, from a file, an item or a changelist in it, and from an item in the Explorer. A file that was added and never committed stays as a file git does not track, which is what the dialog of a JetBrains IDE does where "Delete local copies of added files" is not ticked; that tick is not offered | `Rollback(paths)` |
| A changelist's menu: "New Changelist…", "Rename…", "Set Active Changelist", "Delete Changelist", and on its files "Move to Another Changelist" | The same. The active changelist cannot be deleted; the files of one that is deleted are in the active one | the changelist calls |
| The files of the active changelist are ticked when the commit is asked for; a file of another changelist and an unversioned file are ticked by hand | The same; what was ticked or taken out stays so until the file is no longer changed | |
| "Show Diff" (Ctrl+D) on a file | The same | `Diff` |
| Double click on a file opens its difference | The same | `Diff` |

**Compared with a JetBrains IDE (T058):** not yet. The rows above are built as this page has them; the comparison with the IDE on Peter's computer waits for his choice of how it is made (he opens it for a session, or sends screenshots), and what differs is corrected here first and then in the code.

**Here and not in a JetBrains IDE:** the changes are grouped by the item they are of, as the concept's Commit part grouped them, where a JetBrains IDE groups by folder or module. A tick on an item is the tick a JetBrains IDE has on a folder.

## The Shelf

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Shelve Changes…": the chosen changes are set aside under a name and taken out of the files | The same | `Shelve` |
| A tab "Shelf" beside the changes, with each shelved change and its files | The same | `ReadShelf` |
| "Unshelve…": back into a changelist, whole or file by file; a file that changed meanwhile is merged, with a conflict where it must | The same | `Unshelve` |
| "Delete…" a shelved change | The same | `DropShelved` |

The shelf is the IDE's own: git does not know it, and a terminal's `git stash` list does not show it.

## Update Project

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Update Project…" (Ctrl+T) asks once how: "Merge incoming changes into the current branch" or "Rebase the current branch on top of incoming changes", and remembers it | The same, remembered in the person's settings | `Update(how)` |
| Local changes are set aside before and put back after | The same, with the shelf's own patch | |
| What came in is shown in a tab "Update Info": the files updated, created and deleted | The same | |
| "Fetch" by itself, in the Git menu and in the Branches popup | The same | `Fetch` |
| A branch with no upstream: Update says so and offers to set one | The same | |

## Push

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Push…" (Ctrl+Shift+K) opens "Push Commits": per repository the line `branch → origin : branch`, the commits that go out, and the files of the chosen commit | The same | `Outgoing` |
| "Push", and under its arrow "Force Push", which is with lease | The same | `Push` |
| A push the remote rejects opens "Push Rejected" with "Merge", "Rebase" and "Cancel" | The same; any other refusal shows the remote's own words | `Update`, `Push` |
| A new branch is pushed with its upstream set | The same | `Push` |

## Branches

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| The branch's name in the window's frame opens the Branches popup (Ctrl+Shift+`) | The branch in the concept's title bar opens it | |
| The popup: a search field, "New Branch…", "Checkout Tag or Revision…", then Recent, Local and Remote, per repository when there are several | The same | `Git/Read` |
| On a branch: "Checkout", "New Branch from '…'…", "Compare with '…'", "Show Diff with Working Tree", "Rebase '…' onto '…'", "Merge '…' into '…'", "Update", "Push…", "Rename…", "Delete" | The same entries, with the same words | `Checkout`, `CreateBranch`, `Compare`, `Diff`, `Rebase`, `Merge`, `Update`, `Push`, `RenameBranch`, `DeleteBranch` |
| A checkout with local changes that are in the way asks: "Smart Checkout", which sets them aside and puts them back, or "Force Checkout" | The same | |
| Deleting a branch that is not merged asks first, and afterwards offers "Restore" | The same | |
| A checked-out tag or commit shows as a detached HEAD, with its hash | The same; what cannot be done there says why | |

## The Log

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A tool window "Git" in the bottom dock, with the tab "Log" | The Git part the concept has, in its place | |
| On the left the branches: "HEAD (Current Branch)", "Local", "Remote", and "Tags" | The same | `Git/Read` |
| In the middle the commits, newest first, with the graph, the labels of the branches and tags at a commit, the author and the date | The same, with real authors and dates, read a part at a time as the list is scrolled | `Log` |
| Filters above the list: text or hash, branch, user, date, paths | Text or hash, branch, user and paths | `Log` |
| On the right the files of the chosen commit, and below them its full message, hash, author and the branches that contain it | The same | `Commit(hash)` |
| On a commit: "Copy Revision Number", "Cherry-Pick", "Checkout Revision '…'", "Compare with Local", "Reset Current Branch to Here…" (Soft, Mixed, Hard), "Revert Commit", "New Branch…" | The same entries | `CherryPick`, `Checkout`, `Diff`, `Reset`, `Revert`, `CreateBranch` |
| On a file of a commit: "Show Diff", "Compare with Local", "Show History" | The same | `Diff`, `FileHistory` |

## A file

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| The difference viewer: side by side or unified, the changed lines marked, the next and the previous difference | The same two views | `Diff` |
| "Show History" for a file: a tab with the commits that changed it, each with the difference it made | The same | `FileHistory`, `Diff` |
| "Annotate with Git Blame": beside each line the date and the author of the commit that last changed it; a click shows that commit | The same, in the code editor | `Annotate` |
| The name of a changed file is coloured in the project view as in the Commit tool window | The same in the Explorer | `Git/Read` |

## Conflicts

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A merge, rebase, cherry-pick or unshelve that conflicts opens "Conflicts": the files, with "Accept Yours", "Accept Theirs" and "Merge…" | The same | `AcceptYours`, `AcceptTheirs`, `Conflict` |
| "Merge…" opens three panes: yours on the left, the result in the middle, theirs on the right; each difference is taken from a side or left out, and the result can be typed in | The same | `Conflict`, `Resolve` |
| "Apply" writes the result and marks the file resolved | The same | `Resolve` |
| While a merge or rebase is not finished the window says so, and offers to continue or to abort it | The same | `Continue`, `Abort` |
| A file in conflict is red in the Commit tool window under "Merge Conflicts" | The same, and it is an error in the error panel until resolved (FR-026) | |

## Several repositories

| In a JetBrains IDE | Here |
| --- | --- |
| A project with several git roots shows each root's branch, and the Branches popup lists them per root | A linked repository is a root of its own, with its own branch or tag (FR-041) |
| The Log shows the commits of all roots, each marked with its root, and can be filtered by root | The same |
| Commit, Push and Update act per root and say which | The same; a linked repository is read-only here, so only reading and "Update" apply to it |

## What a JetBrains IDE has and this feature does not offer

Interactive rebase, squashing, fixing up and dropping commits, editing a commit's message, patches as files, creating and pushing tags, the stash as a view, work trees, the pull requests of a git provider, and Local History. None of them is offered in a form of the concept's own; each is absent until a later feature adds it as a JetBrains IDE has it.
