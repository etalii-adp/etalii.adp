# Contract: the git concepts, as a JetBrains IDE has them

Every git concept the solution IDE offers, with the name, the place and the behaviour it has in a JetBrains IDE (FR-027 to FR-037, FR-041). Peter: "Make sure to adhere to the GIT concepts as they are being handled by jetbrains."

**Where this comes from.** The tables were first written from knowledge of the git integration that IntelliJ IDEA, Rider, WebStorm and the other JetBrains IDEs share. Before a view is built, its rows are compared with the JetBrains IDE on Peter's computer, and a row that differs is corrected here first; the tasks name that comparison per view, and each section says below its table whether it was compared, with what, and what was corrected. Where this page and a JetBrains IDE differ, the IDE is right (FR-027).

The calls are those of [storage-contract.md](storage-contract.md), and the git commands those of [workspace-service.md](workspace-service.md).

## The Commit tool window

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A tool window "Commit" in the left dock, with the tabs "Commit", "Shelf" and "Stash" | The Commit part the concept has, in its place, with the tabs "Commit" and "Shelf" over it once something is shelved, and for as long as something is; the stash is not offered | `Git/Read`, `ReadShelf` |
| A toolbar over the changes: Refresh, Rollback, Show Diff, Shelve Silently (Ctrl+Shift+H), the view options, Expand All and Collapse All | Refresh, Rollback, Shelve Silently, Expand All and Collapse All. "Show Diff" comes with the difference viewer (T071); the view options are not offered, as the changes are grouped in one way | `Git/Read`, `Rollback`, `Shelve` |
| The changes are a tree: a changelist, the folders in it and their files. A changelist and a folder open and close, and each says how many files it holds ("79 files") | The same, with the item a file is of where a JetBrains IDE has its folder | |
| Changelists: named groups of changes. One is active, shown in bold, and new changes go to it. It starts as "Changes" | The same; a changelist is the IDE's own and is kept per person and project | `AddChangelist`, `RenameChangelist`, `RemoveChangelist`, `SetActiveChangelist`, `MoveToChangelist` |
| "Unversioned Files": files git does not track, below the changelists | The same; ticking one adds it with the commit | `Git/Read` |
| A click on a row selects it, and what a key or the toolbar does is done with the selected rows. A tick box per file, per folder and per changelist says what the commit takes, and only the box ticks | The same, with one row selected at a time where a JetBrains IDE selects several. The arrow keys go from row to row and open and close one, and the space bar ticks the selected row | |
| Nothing is ticked until the person ticks it. "Commit…" (Ctrl+K), in the Git menu and on a file or a folder of the project, shows the tool window with the files of the active changelist ticked, or the files it was asked for, and the message ready to be typed. "Commit File…" on a row ticks that file | The same; what was ticked stays so until it is ticked again or the file is no longer changed | |
| A file's colour says its state: blue changed, green added, grey deleted, red unversioned or in conflict | The same colours, from the concept's tokens | |
| The commit message, in a field that says "Commit Message" while it is empty, with the messages committed with before under a clock | The same | |
| "Amend": the commit replaces the last one, and its message is filled in | The same; the buttons read "Amend Commit" and "Amend Commit and Push…" then, an amended commit may take no file, and what was typed before comes back when Amend is taken off again | `Commit(amend)` |
| "Commit" and "Commit and Push…" | The same two buttons. "Commit and Push…" commits, and then opens "Push Commits" with what goes out | `Commit`, then the Push dialog |
| "Rollback…" (Ctrl+Alt+Z) opens "Rollback Changes": the whole tree of the changes, each row with a tick, of which the rows it was asked for are ticked; a line that counts what is ticked ("1 modified"); "Delete local copies of added files", which can be ticked where an added file is; and the buttons "Rollback" and "Close" | The same, from the toolbar of the Commit part, from a row in it, and from an item in the Explorer. A file that was added and never committed stays as a file git does not track, and is deleted where "Delete local copies of added files" is ticked | `Rollback(files, delete_added)` |
| The menu of a row: "Commit File…", "Rollback…" (Ctrl+Alt+Z), "Move to Another Changelist…" (Alt+Shift+M), "Show Diff" (Ctrl+D), "Jump to Source" (F4), "New Changelist…", "Edit Changelist…" (F2), "Shelve Changes…" and "Refresh"; on a changelist "Set Active Changelist" and "Delete Changelist" as well | The same entries with the same keys, but for "Show Diff", which comes with the difference viewer (T071), and "Shelve Changes…", which comes with the shelf (T065). A file git does not track has "Commit File…", "Jump to Source" and "Refresh" | the changelist calls |
| "New Changelist…" asks a name, a comment and "Set active" | A name and "Set active" | `AddChangelist` |
| "Edit Changelist…" changes the name and the comment of the changelist a row is in | The name | `RenameChangelist` |
| "Move to Another Changelist…" opens a dialog in which a changelist that is there is chosen or the name of a new one is typed, with "Set active" | The same | `MoveToChangelist`, `AddChangelist`, `SetActiveChangelist` |
| The files of a changelist that is deleted are in the active one | The same; the active changelist cannot be deleted | `RemoveChangelist` |
| "Show Diff" (Ctrl+D) on a file, and a double click on it, open its difference | The same, with the difference viewer (T071); until then a double click jumps to the source | `Diff` |

**Compared with a JetBrains IDE (T058):** on 2 December 2026, with seven screenshots Peter made of the JetBrains IDE on his computer (the Commit tool window with the Git tool window under it, the menu of a changed file and of a file git does not track, the Shelf tab, "Rollback Changes", "Push Commits" and "Update Project"), and with JetBrains' help for Rider and IntelliJ IDEA ("Commit and push changes to Git repository", "Group changes into changelists", "Use Git to work on several features simultaneously", "Sync with a remote Git repository"), as a search engine quotes it. What differed, and is corrected in the rows above:

- Nothing is ticked until the person ticks it, where this page had the files of the active changelist ticked from the start; they are ticked when "Commit…" is asked for.
- The changes are a tree that opens and closes, with a toolbar of icons over it and no sentence; "New Changelist…" is in the menu and not a button.
- A click on a row selects it and does not tick it.
- The menu has "Commit File…", "Move to Another Changelist…" as a dialog and not a list, "Jump to Source", "Edit Changelist…" where this page had "Rename…", and "Refresh", each with its key.
- "Rollback Changes" shows every change with the asked ones ticked, counts them, offers "Delete local copies of added files", and is left with "Close".
- The field of the message says "Commit Message".

**Here and not in a JetBrains IDE:** the changes are grouped by the item they are of, as the concept's Commit part grouped them, where a JetBrains IDE groups by folder or module. A tick on an item is the tick a JetBrains IDE has on a folder.

## The Shelf

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Shelve Changes…", in the menu of a row of the changes, opens a dialog with the changes, the asked ones ticked, and a name for the shelf, which it asks for as "Commit Message"; the ticked changes are set aside under that name and taken out of the files. A file git does not track can be shelved too, and comes back as an added one | The same; the name starts as the name of the changelist | `Shelve` |
| "Shelve Silently" (Ctrl+Shift+H, and in the toolbar) sets the selected changes aside without asking, under the name of their changelist | The same; with no row selected, the changes of the active changelist | `Shelve` |
| A tab "Shelf" beside "Commit", with a toolbar (Unshelve Silently, Expand All, Collapse All) and each shelf as its name followed in grey by how many files it holds and when it was made ("79 files, 12 minutes ago"). An opened shelf lists its files, each as its coloured name followed in grey by its folder | The same | `ReadShelf` |
| "Unshelve…" (Ctrl+Shift+U) asks which changelist the changes go to, one that is there or a new one, and whether to "Remove successfully applied files from the shelf"; a file that changed meanwhile is merged, with a conflict where it must. "Unshelve Silently" (Ctrl+Alt+U) puts them into the active changelist without asking | The same | `Unshelve` |
| "Unshelve…" and "Unshelve Silently" on one file of a shelf bring that file back and leave the others on it | The same | `Unshelve(paths)` |
| A shelf that was unshelved or deleted ("Delete…", Del) is under "Recently Deleted", from where it is restored ("Restore") or deleted for good, which is asked first | The same | `DropShelved`, `RestoreShelved`, `Unshelve` |
| The IDE shelves by itself before an update, as "Uncommitted changes before Update at <date and time> [<changelist>]" | The same (Update Project, below) | `Shelve` |

The shelf is the IDE's own: git does not know it, and a terminal's `git stash` list does not show it.

What comes back is brought back by git with what the file is now taken into account (`git apply --3way`), which leaves it in git's index: a terminal's `git status` lists it under the changes to be committed. A file whose shelved change cannot be brought back at all, such as one that is deleted already, stays on the shelf, and git's own words say why.

**Compared with a JetBrains IDE (T058):** on 2 December 2026, with Peter's screenshot of the Shelf tab and JetBrains' help ("Shelve or stash changes"). Corrected: the tab's toolbar and how a shelf and its files are written, the dialog of "Unshelve…" with "Unshelve Silently" beside it, "Recently Deleted", and the name of a shelf the IDE makes before an update. With T065, from the same help page: "Shelve Silently" with its key in the toolbar of the changes, the button of the Shelf tab's toolbar as "Unshelve Silently", and the name of a shelf asked for as "Commit Message".

## Update Project

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Update Project…" (Ctrl+T, and the arrow in the window's frame) opens "Update Project" with the choice "Merge incoming changes into the current branch" or "Rebase the current branch on top of incoming changes", "Don't show again", and the buttons "Reset to the Remote Branch", "OK" and "Cancel". It asks every time until "Don't show again" is ticked, and updates as the settings say from then on | The same, kept in the person's settings (`update`: `merge` or `rebase`). The dialog opens with what was chosen the last time | `Update(how)`, `SetSettings` |
| The update method is changed, and the dialog asked for again, in Settings, Version Control | In the Git menu, under "Update Method": "Ask Every Time", "Merge", "Rebase", and "Update Project With…", which asks whatever the settings say | `SetSettings` |
| "Reset to the Remote Branch" leaves the branch as the remote has it, and the commits that were not pushed are gone | The same, after it asked once more, with how many commits that are. What is changed and not committed stays. It is refused where it would lose something without a word: a changed file outside the project's root folder, or a file git does not track where the remote has one | `Update(how)` |
| Local changes are set aside before and put back after, on the shelf as "Uncommitted changes before Update at <date and time> [<changelist>]" or in a stash, as the settings say | The same, on the shelf: a shelved change for each changelist, put back into that changelist and listed under "Recently Deleted" from then on. Where the update stops at a conflict they stay on the shelf, and the words of the update say under which name; where git refuses the update they are put back and everything is as it was. A file git does not track is not set aside | `Update(how)` |
| What came in is shown in a tab "Update Info" of the Git tool window: the commits that came in, each with its files | The tab "Update Info: <date and time>" beside "Log", with the commits that came in, the newest first, and beside them the files of the project that are another now, each with the colour of what happened to it and its folder. It is there until it is closed. The files of one commit come with the commit's details (T070) | `Update(how)`, which answers them |
| "Fetch" by itself, in the Git menu and in the Branches popup | The same, and the arrow of the update says how many commits there are to take in | `Fetch` |
| Nothing came in: "All files are up to date" | The same | `Update(how)` |
| A branch with no upstream: Update says so and offers to set one | Update says so, and that a push makes the branch on the remote and follows it; a branch of the remote is not chosen here, as setting one is no action of [the table](workspace-service.md). A repository with no remote says that | `Update(how)` |
| In the middle of a merge, a rebase, a cherry-pick or a revert nothing is updated | The same, in words that say what it is in the middle of | `Update(how)` |

**Compared with a JetBrains IDE (T058):** on 2 December 2026, with Peter's screenshot of "Update Project", the shelf an update left on his computer, and JetBrains' help ("Sync with a remote Git repository"). Corrected: the dialog asks every time until "Don't show again" is ticked, where this page had it ask once; "Reset to the Remote Branch"; the name of the shelf; and "Update Info", which lists commits and not files.

**Where this differs from a JetBrains IDE (T066, FR-027):** the update method is in the Git menu and not in a settings dialog, which the IDE does not have yet; a branch with no upstream is not offered a branch of the remote to follow; "Update Info" lists the files of the update as a whole beside the commits, until a commit's own files can be read (T070); local changes are always set aside on the shelf, never in a stash; and a merge or a rebase that stopped at a conflict is concluded in a terminal until the conflicts are built (T072).

## Push

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| "Push…" (Ctrl+Shift+K, and the arrow in the window's frame) opens "Push Commits to <project>": on the left, per repository, the line `branch → origin : branch` with the commits that go out under it, and on the right the files of the chosen commit as a tree, each folder with how many files it holds | The same, for the repository the project is in: the line of the branch that is checked out is chosen at first and shows the files of every commit, and a commit shows its own; the files are those of the project's root folder, each under its folder with the colour of what happened to it. A branch the remote does not have yet says "New" beside where it goes. "Push" cannot be pressed where nothing goes out | `Outgoing` |
| "Push", and under its arrow "Force Push", which is with lease and is not offered for a protected branch | The same; `main` and `master` are the protected ones, for which "Force Push" is greyed with the reason beside it, and which the storage refuses as well. "Force Push" asks once more before it goes, and git refuses it where the remote is not as the last fetch left it | `Push` |
| "Push tags", with "All" or "Current Branch" | Not offered: tags are not made here | |
| A push the remote rejects opens "Push Rejected" with "Merge", "Rebase" and "Cancel", and "Remember the update method choice and silently update in future" | The same: it updates as chosen and pushes again, unless the update stopped at a conflict. The choice that is remembered is in the person's settings (`pushRejected`: `merge` or `rebase`) and is changed in the Git menu, under "On a Rejected Push". Any other refusal shows the remote's own words | `Update`, `Push`, `SetSettings` |
| A new branch is pushed with its upstream set | The same, to a branch of its name on `origin`, or on the remote the repository has where it has no `origin` | `Push` |
| Nothing to push: the dialog says so | The dialog opens with no commit under the line, and "Push" cannot be pressed; a push that is asked for all the same answers "Everything is up to date" | `Outgoing`, `Push` |

**Compared with a JetBrains IDE (T058):** on 2 December 2026, with Peter's screenshot of "Push Commits" and JetBrains' help ("Commit and push changes to Git repository"). Corrected: the title of the dialog, the files of a commit as a tree, "Push tags" named as not offered, the protected branches, and what "Push Rejected" remembers.

**Where this differs from a JetBrains IDE (T067, FR-027):** the buttons are in the order every dialog has here, "Cancel" before "Push"; where a push goes is shown and cannot be changed in the dialog; a commit in the dialog says its hash, its author and its moment where the pointer rests on it, and has no menu; "Push tags" is not offered; what "Push Rejected" remembers is a setting of its own, beside the update method, and both are in the Git menu and not in a settings dialog, which the IDE does not have yet; the commits of a branch the remote does not have yet are those no branch of the remote has, compared with at most eight of its branches, `main`, `master` and `develop` first; only the branch that is checked out is pushed; and a repository with no remote is told so in git's own words when it pushes, where a JetBrains IDE offers "Define remote", as adding a remote is no action of [the table](workspace-service.md).

## Branches

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| The branch's name in the window's frame opens the Branches popup (Ctrl+Shift+`) | The branch in the concept's title bar opens it | |
| The popup: a search field, "New Branch…", "Checkout Tag or Revision…", then "Recent", with up to five branches that were checked out lately, "Local", "Remote" and "Tags", per repository when there are several. Branches whose names share a prefix (`features/…`) are under a folder of that name, and a branch says how many commits it has to take in and to push | The same. A tag can be checked out and nothing else, as tags are not made or pushed here | `Git/Read` |
| On a branch: "Checkout", "New Branch from '…'…", "Checkout and Rebase onto '…'", "Compare with '…'", "Show Diff with Working Tree", "Rebase '…' onto '…'", "Merge '…' into '…'", "Update", "Push…", "Rename…", "Delete" | The same entries, with the same words, each where it applies: the branch that is checked out is not checked out, merged or deleted, and a branch that is not checked out says under "Update" and "Push…" that it is checked out first. "Compare with '…'" opens a tab of the Git tool window with the commits only each has and the files that differ. "Checkout and Rebase onto '…'" is not offered, and "Show Diff with Working Tree" comes with the difference of a file (T071) | `Checkout`, `CreateBranch`, `Compare`, `Diff`, `Rebase`, `Merge`, `Update`, `Push`, `RenameBranch`, `DeleteBranch` |
| A checkout with local changes that are in the way lists the files and asks: "Smart Checkout", which shelves the changes, checks out and unshelves them, or "Force Checkout", which gives them up | The same | `Checkout(smart)`, `Checkout(force)` |
| "Delete" deletes a branch at once, also one with commits no other branch has; a message then offers "Restore", the commits that were not merged, and to delete the branch of the remote it followed | The same: deleted at once, with a message that says how many commits were not merged and offers "Restore", which makes the branch again where it was. The branch of the remote is not deleted from here, which is no action of [the table](workspace-service.md) | `DeleteBranch`, `CreateBranch` |
| A checked-out tag or commit shows as a detached HEAD, with its hash | The same; what cannot be done there says why | |

**Compared with a JetBrains IDE (T068):** on 2 December 2026, with JetBrains' help for IntelliJ IDEA and Rider ("Manage Git branches"), as a search engine quotes it, and with Peter's screenshot of the Git tool window, which shows the branches of one prefix under a folder and how many commits a branch has to take in; a session could not open the IDE. Corrected: "Recent" holds five; "Tags" is a group of the popup; the folders; "Checkout and Rebase onto '…'", named as not offered; what "Smart Checkout" and "Force Checkout" do; and "Delete", which deletes at once and offers "Restore", where this page had it ask first. Not confirmed from the help, and left as this page had them: the words "Checkout Tag or Revision…", and the order of the entries on a branch.

**Where this differs from a JetBrains IDE (T069, FR-027):** only the branch that is checked out is updated and pushed, where a JetBrains IDE also updates and pushes a branch that is not; a branch that is restored after a delete follows no branch until it is pushed again, where a JetBrains IDE has it follow what it followed; a merge or a rebase from the popup sets the local changes aside and puts them back without asking; what "Checkout Tag or Revision…" asks offers the tags and the branches of the remotes to choose from; the folders of the popup are open when it opens; and a message with "Restore" goes after a few seconds, where a JetBrains IDE keeps it in its list of notifications. The showcase has no files behind its branches, so nothing is ever in the way of a checkout there, and a merge or a rebase never stops at a conflict.

## The Log

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A tool window "Git" in the bottom dock, with the tabs "Log", "Console" and "Worktrees" | The Git part the concept has, in its place, with "Log" and, after an update, "Update Info"; the console of git and work trees are not offered | |
| On the left a field "Branch or tag" and the branches as a tree: "HEAD (Current Branch)", "Local", "Remote" and "Tags", the branches of one prefix under a folder of that name; a branch says how many commits it has to take in, and choosing one shows its commits | The same | `Git/Read` |
| In the middle the commits, newest first, with the graph, the subject, the labels of the branches and tags at a commit, the author, with a star where somebody else committed it, and the date: "17 minutes ago", "Today 05:18", and the day before that | The same, with real authors and dates, read a part at a time as the list is scrolled. The labels are before the subject, as the concept draws them | `Log` |
| Filters above the list: "Text or hash", with a switch for a regular expression and one for the case, "Branch", "User", "Date", "Paths" | The same five; the text is found whatever its case, and is no regular expression | `Log` |
| On the right the files of the chosen commit as a tree, and below them "Commit details": its full message, hash, author and moment, and the branches that contain it. With no commit chosen: "Select commit to view changes" | The same | `ReadCommit(hash)` |
| On a commit: "Copy Revision Number", "Create Patch…", "Cherry-Pick", "Checkout Revision '…'", "Show Repository at Revision", "Compare with Local", "Reset Current Branch to Here…", "Revert Commit", "Undo Commit…", "Edit Commit Message…", "Fixup…", "Squash Into…", "Drop Commits", "Interactively Rebase from Here…", "New Branch…", "New Tag…" | "Copy Revision Number", "Cherry-Pick", "Checkout Revision '…'", "Compare with Local", "Reset Current Branch to Here…", "Revert Commit" and "New Branch…"; the others are among what this feature does not offer | `CherryPick`, `Checkout`, `Diff`, `Reset`, `Revert`, `CreateBranch` |
| "Reset Current Branch to Here…" opens "Git Reset", which asks how: "Soft", "Mixed", "Hard" or "Keep", each with what it does to the changes | The same with the first three; "Hard" says that the changes that are not committed are gone | `Reset(hash, mode)` |
| On a file of a commit: "Show Diff", "Compare with Local", "Show History" | The same | `Diff`, `FileHistory` |

**Compared with a JetBrains IDE (T068):** on 2 December 2026, with Peter's screenshot of the Git tool window (the tabs, the field and the tree of the branches, the filters and their switches, the columns of a commit, and "Commit details") and JetBrains' help ("Log tab", "Investigate changes in Git repository", "Undo changes in Git repository"). Corrected: the tabs; the folders and the count of the tree; the star of an author and the words of a date; the two switches of the text, named as not offered; the whole menu of a commit, of which seven entries are offered; and the four ways of "Git Reset".

## A file

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| The difference viewer is a tab of the editor, named for what it shows: both versions side by side or unified, each under its hash or "Current version", the line numbers between them, a changed line in blue, an added one in green and a deleted one in grey, how many differences there are, and arrows to the previous and the next difference and file | The same, to read: a change is not taken over from one side to the other, and a part of a file is not ticked for a commit | `Diff` |
| On a file, in the Commit tool window, the editor and the project view: "Show Diff", "Show History", "Annotate with Git Blame", "Compare with Revision…", "Compare with Branch or Tag…", "Show Current Revision" | The first three; the others are not offered | `Diff`, `FileHistory`, `Annotate` |
| "Show History" for a file: a tab "History" of the Git tool window with the commits that changed it; "Show Diff" compares one with the commit before it | The same | `FileHistory`, `Diff` |
| "Annotate with Git Blame", in the menu of the editor's gutter: beside each line the date and the author of the commit that last changed it, with its message where the pointer rests; a click shows that commit; "Close Annotations" takes them away. The menu has "Annotate Previous Revision" and what is shown under "View" as well | The same, in the code editor, with "Close Annotations"; the previous revision and the choice of what is shown are not offered | `Annotate` |
| The name of a changed file is coloured in the project view as in the Commit tool window | The same in the Explorer | `Git/Read` |

**Compared with a JetBrains IDE (T068):** on 2 December 2026, with Peter's screenshots of a difference in the editor and of the menu of a changed file, and JetBrains' help ("Investigate changes in Git repository"). Corrected: what the difference viewer shows around the two texts, and that it is to read here; the entries of a file's menu; where the history of a file opens; and the gutter's menu of the annotations.

## Conflicts

| In a JetBrains IDE | Here | Calls |
| --- | --- | --- |
| A merge, rebase, cherry-pick or unshelve that conflicts opens "Conflicts": the files, with "Accept Yours", "Accept Theirs" and "Merge…" | The same | `AcceptYours`, `AcceptTheirs`, `Conflict` |
| "Merge…" opens three panes: yours on the left, the result in the middle, theirs on the right; each difference is taken from a side or left out, and the result is an editor that can be typed in | The same | `Conflict`, `Resolve` |
| "Apply" writes the result and marks the file resolved | The same | `Resolve` |
| While a merge, a rebase or a cherry-pick is not finished a message offers to continue or to abort it, and the Git menu and the Branches popup have "Continue Rebase", "Abort Rebase", "Abort Merge" and "Abort Cherry-Pick", and "Resolve Conflicts…", which opens "Conflicts" again | The same entries, in the Git menu, for the one it is in the middle of, and the title bar says which that is | `Continue`, `Abort` |
| A file in conflict is red in the Commit tool window under "Merge Conflicts" | The same, and it is an error in the error panel until resolved (FR-026) | |

**Compared with a JetBrains IDE (T068):** on 2 December 2026, with JetBrains' help ("Resolve Git conflicts", "Merge, rebase, or cherry-pick to apply changes") and its tutorial on the merge dialog. Corrected: the entries that continue and abort, by their names, and "Resolve Conflicts…". No screenshot of "Conflicts" was at hand, so the columns of its list are as this page had them.

## Several repositories

| In a JetBrains IDE | Here |
| --- | --- |
| A project with several git roots shows each root's branch, and the Branches popup lists them per root | A linked repository is a root of its own, with its own branch or tag (FR-041) |
| The Log shows the commits of all roots, each marked with its root, and can be filtered by root | The same |
| Commit, Push and Update act per root and say which | The same; a linked repository is read-only here, so only reading and "Update" apply to it |

## What a JetBrains IDE has and this feature does not offer

Interactive rebase, squashing, fixing up and dropping commits, editing and undoing a commit, the repository as it was at a commit, comparing two commits, a reset that keeps the local changes, "Checkout and Rebase onto", deleting a branch of the remote, patches as files and on the clipboard, creating and pushing tags, the stash as a view, the console of git, work trees, the pull requests of a git provider, and Local History. Of a file: comparing it with a revision, a branch or a tag, its current revision, annotating a previous revision, and taking a change over in the difference viewer. Of the Commit tool window: the commit options and checks under its gear, committing some of the changes of a file and not others, choosing another commit than the last to amend, a changelist's comment, the view options, several rows selected at once, and "Add to VCS", "Add to .gitignore" and "Delete…" in the menu of a row. Of the shelf: renaming a shelf, the difference a shelved file holds, deleting one file of a shelf, emptying "Recently Deleted" at once, and importing and creating patches. None of them is offered in a form of the concept's own; each is absent until a later feature adds it as a JetBrains IDE has it.
