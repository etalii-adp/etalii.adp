# Contract: what changes in the storage contract

The storage contract is the Protocol Buffers under `hosts/_experiments/hosted/src/storage/contract/adp/storage/v1/`, one file per store. This page lists what this feature changes in it, store by store. The `.proto` files are the authority once they are written; this page is what they are written from, and a difference found while writing them is corrected here in the same change.

Every change is answered by the storage in the page and by the workspace program alike (research R4). The envelope's `protocol` goes from 1 to 2.

## Envelope

| Change | Why |
| --- | --- |
| `Hello.session`: the token of a sign-in, empty before one | FR-050: nothing of a project without a sign-in |
| A connection without a good session is answered only by `Identity/Read`, `SignIn`, `CreateAccount` and `ResetPassword`, and by `SingleSignOn` and `ProviderSignIn`, which a backend that does not offer them refuses with code `not-offered`; every other call is refused with code `signed-out` | FR-050 |
| An answer is remembered under a call's id for the account it was given to, and the calls of signing in are answered afresh each time they are sent | FR-052, FR-055: an answer that carries a session is never given twice |
| An event can be for some connections only: what is an account's own is told to the connections that account is signed in over | FR-044 |
| An event of the solution store goes to every connection, with the items of the levels that connection holds open and no others | FR-013 to FR-015 |
| An event `Identity` carries `IdentityChanges`: `signed_out`, which ends a session on every connection that has it but the one that asked for it, or `settings`, the account's settings as they are now | FR-044, FR-055 |

## Identity

| Call or message | Change |
| --- | --- |
| `IdentitySnapshot` | Adds `ways`: which of password, single sign-on and git provider the backend offers; `accounts`: whether the computer has an account yet; `fixed_workspace`: whether the Workspace field can be changed; `settings`: the signed-in person's settings that belong to no project |
| `SignIn` | Answers `SignedIn` with `session` and the account's `settings` beside the user. A wrong email or password is refused with code `wrong`, one message for both |
| `CreateAccount(name, email, password, start_code, keep)` | New. Makes an account and signs it in, kept on the computer or not as `SignIn`'s `keep` says. Refused with code `start-code` without the right code, `incomplete` without a name, an email or a password, and `taken` where the email has an account |
| `ResetPassword(email, start_code, password)` | New. Sets a new password and ends the account's sign-ins; it signs nobody in |
| `SetSettings(settings)` | New. Theme, font size, density, animation, and `update`: how "Update Project" updates without asking, `merge` or `rebase`, and empty where it asks every time, and `push_rejected`, which is the same for a push the remote rejected; told to every connection of the account as an event |
| `SingleSignOn`, `ProviderSignIn` | Unchanged; a backend that does not offer them refuses them |
| The storage in the page | Offers the three ways it offered, says `accounts` and leaves `fixed_workspace` and `settings` out: a person's settings stay in the browser there. It refuses `CreateAccount` and `ResetPassword` with code `not-here` and answers `SetSettings` with nothing kept |

## Projects

| Call or message | Change |
| --- | --- |
| `Project` | Adds `repository` (the folder of the clone, or its address), `ref` (the branch or tag that is checked out) and `root` (the root folder in it); `path` stays as what the list shows |
| `ProjectsSnapshot` | Adds `folders`: whether the backend opens folders of the computer it runs on, which is what "Open" on the project overview asks |
| `Add(folder, root)` | New. Enters a project that is a folder on the computer in the account's list, first in the list, and answers it. Refused with code `incomplete` without a folder, `not-a-folder` when it is not a whole path to a folder that is there, `outside` when the root climbs out of it, and `no-project` when the root folder has no `.adp` of a solution. The storage in the page refuses it with `not-here` |
| `Clone(address, folder, ref, root)` | New. Clones a repository into a folder and enters the project |
| `Forget(project_id)` | New. Takes a project off the list and answers the list; touches no file. The storage in the page refuses it with `not-here` |
| The event `Projects` | In a real workspace it carries the account's list and goes to that account's connections only |
| `Create` | In a real workspace: writes the hierarchy into the folder `path` names, which must be empty or not there yet, with the root's `.gitignore` and `.gitattributes`, runs `git init` with the branch that is named when the folder is in no repository, commits nothing, and enters the project in the account's list. Refused with `not-a-folder` where the path is not a whole path or names a file, `not-empty` where the folder holds something, `taken` where the account has a project of the name, `invalid` for a branch git does not take and for a copy of an example, which is of the showcase alone, and `failed` where it cannot be written, with nothing left behind |

## Solution

| Call or message | Change |
| --- | --- |
| `Item` | Adds `child_count` (how many children it has, sent or not), `path` (where it is from the project's root), `entered` (false for a file nobody entered), `from_link` (the link it is read through). `children` holds ids only for a level that was sent |
| `Read` | Answers the root and its children, never more |
| `Expand(item_id)` | New. Answers the children of the item as `Children` (the item's id and its children, each as a whole) and starts its events for this connection |
| `Collapse(item_id)` | New. Ends the events for the item's level and every level below it |
| `Reveal(item_ids)` or `Reveal(path)` | New. Answers the levels from the root down to each item that is named, each as `Children` and a level that leads to several of them once, and holds none of them open. With a path it also answers the id of the item that is there |
| `Find(kinds, links)` | New. Answers the ids of the items of those kinds, or of every kind where none is named, in the order they were made, and the levels from the root down to each as `Children`. With `links` it answers only the items that are links. It holds no level open |
| `Move(item_id, parent_id, before_id)` | New. Moves an item to another level or to another place in its own, before the child that is named or last. Refused for the root, for a level that does not hold items or does not take the item's kind, for a level inside the item, for an item that is kept inside the item above it, and where the level has an item of that name |
| `Link` | Takes `root` beside the repository and the ref, and makes an item of the kind `adp/structure-link` |
| `Link` message | Adds `root`; `repository` is `.` for the project's own repository |
| The events of a project | In a real workspace the events of a project (`Solution`, `Content`, `Levels`, `Status`) go to the connections that hold its root level open, which `Read` of the hierarchy does; a connection that was cut off reads again and holds what it shows open again |
| `SolutionChanges` | Unchanged in shape: items new or changed as a whole, and the ids that are gone, of which only the top of what went is named. It goes to every connection with the items of the levels that connection holds open and no others, so a change that is in none of them arrives without items and the revisions a connection counts have no gap |

## Content

| Call or message | Change |
| --- | --- |
| `Document`, `FileText` | Add `version`: a text that changes whenever the content does, `not_text` with the reason it is not opened (not text, too large), whose text is empty then, and `read_only`: an error of the project's files touches it. A document has them as a file does, since a document of a real workspace is a file |
| `Write` | Takes `base_version`; a write on another version is refused with code `conflict` and answers the version there is |
| `WriteFile(owner_id, path, base_version, text)` | New. Writes one file of a folder, for a kind kept as several files and for the files beside the items |
| `Read`, `ReadFile` on a disabled file | Answer the text and `read_only`; a write is refused with code `disabled` and the error's words. A file whose name [project-on-disk.md](project-on-disk.md) section 4 refuses is not read at all: it is refused with code `outside`, as every path of that name is |
| `ContentChanges` | In a real workspace: `stale` names the items whose own file changed outside the IDE. A change of a file beside the elements, or of a settings file, is told with no item, and whoever has such a file open reads it again |

## Levels

Unchanged in its calls. In a real workspace the shared view, layout, flows and notes are in the level's `.adp` and the person's own in its `.user.adp` (FR-023). `SetView`, `SetShowAll`, `SetLayout` and `ResetLayout` write the person's `.user.adp` and are no commands: Undo does not take them back. `AddNote`, `ChangeNote` and `RemoveNote` write the level's `.adp` and are commands. A call on a level whose settings file an error touches is refused with `disabled`. `Read` waits until every level of the project was read.

## Status

| Call or message | Change |
| --- | --- |
| `Problem` | Adds `paths` (the files it touches), `disables` (true for an error of the project's files, FR-025), `code` (which error of [project-on-disk.md](project-on-disk.md) section 9) and `action`: a label with either a `path`, the file the error is repaired in, which the page opens as text, or a `method`, a call that repairs it |
| `Read` | In a real workspace: the errors of the project's files and what its root folder lacks for git, which is a warning and disables nothing. It waits until the files were looked at, except in a project of more than 2,000 elements, where it answers what the levels say and the event `Status` tells the rest when the files were looked at (SC-013) |
| `Validate` | In a real workspace: reads the project's files again |
| `Run` | In a real workspace: refused, with the words that nothing is connected to start it on |

## History

Unchanged in its calls. In a real workspace a step is the file changes of one command, and taking it back is refused with code `changed` and the file that changed since (FR-022). The commands are a person's own and of this run of the program; an entry's id is the id of the call that carried the command out.

## Git

The snapshot becomes one per root, and what was sent whole is read in parts. Dates are timestamps, which the page words.

| Call or message | Change |
| --- | --- |
| `GitSnapshot` | Holds `roots`: one `GitRoot` per repository of the project (the project's own, and one per linked repository), each with its branch or the tag or commit that is checked out where none is, upstream, ahead and behind, the operation it is in the middle of (merge, rebase, cherry-pick, revert), its changes, and its unversioned and ignored files, the message of the commit that is checked out (`last_message`, which an amended commit starts from), when it was last fetched, why git cannot be asked where it cannot (`unavailable`), and the branches the person checked out lately, the last first and without the one that is checked out (`recent`, at most five). A branch among its `refs` says which branch it follows (`upstream`) and how many commits it has that that one has not, and the other way round (`ahead`, `behind`). Beside the roots: the changelists and the messages the person committed with (`recent_messages`). The log is no longer in it |
| `Read` of git | In a real workspace git is asked at the moment of the call, which is what "Refresh" in the Commit tool window does; where that finds another state than was last told, every window that has the project open is told |
| `ChangedFile` | Adds `changelist`, `previous_path` for a rename, and the states deleted, renamed, unversioned and conflicted |
| `GitCommit` | `when` and `days` become `at`, a timestamp; adds `author_email` and `full_hash`, `committer`, the name of who committed it where that is somebody else than its author, and `parent_lanes`: for each parent the lane of the graph the line to it runs in, beside the `lane` the commit is in |
| `Log(root, branch, file, author, text, since, after, limit)` | New. A part of the log, newest first and no parent before a commit it is the parent of, with what to ask the next part with (`next`), which is handed back as `after` as it was given. `branch` is a branch, a tag or a commit whose history it is, and nothing for every branch and tag. `author` is held by the name or the address of who made a commit, `text` by its message in any case, or is the start of its hash, and `since` is a moment the commit was made at or after. A part has a hundred commits where no `limit` is given, and five hundred at most. Kept to an author, a text or a moment, the commits have no lanes, and a part can hold fewer than were asked for, or none, and still say where to go on: the workspace program reads through at most five thousand commits a call. Code `invalid` for an `after` no part gave |
| `ReadCommit(hash)` | New. A commit with its whole message (`full_message`), the `files` of the project's root folder it changed beside its first parent, each with the item it is of, and the `branches` that have it behind them, local ones and those of the remotes. The hash can be the start of one. A commit that is not there is refused with code `git` and git's own words, and by the storage in the page with code `unknown`. It is not called `Commit`, which is the call that commits |
| `Diff(root, file, from, to, previous_path)` | New. Both texts of a file: `before` as the commit `from` has it, which is the commit that is checked out where none is named, and `after` as the commit `to` has it, or as the file is on disk where none is named. A commit is named by its hash, the start of it, a branch or a tag. `previous_path` is the path the file had before, from the project's root folder, where it was renamed: the text before is read there. A side that has no such file says so (`before_missing`, `after_missing`), as for a file that was added or deleted, and a repository with no commit yet has nothing before. Where either side is no text, or larger than one megabyte, neither text is sent and `not_text` says why. A commit that is not there is refused with code `git` and git's words, and by the storage in the page with code `unknown` |
| `Changelists` | New calls `AddChangelist`, `RenameChangelist`, `RemoveChangelist`, `SetActiveChangelist`, `MoveToChangelist(paths, changelist)` |
| `Commit` | Takes the files, the message, `amend`, `push`, and the root; answers git's own words when a hook refuses. With `push` it commits and then pushes as `Push` does; where the push is refused the commit stays, and the refusal says that it was made before it says why. The page does not ask for it: "Commit and Push…" commits, and then shows what goes out |
| `Shelf` | New calls `Shelve(paths, name)`, `ReadShelf`, `Unshelve(id, paths, changelist, remove)`, `DropShelved(id)`, `RestoreShelved(id)`. A shelved change lists its files by their paths from the project's root folder, and says whether it is `deleted`: one that was unshelved with `remove`, or dropped once, is listed so until it is restored or dropped again, which deletes it for good. `Unshelve` brings back the files of the paths that are named, or all of them, into the changelist that is named, or into the active one; what could not be brought back stays, and the words it answers say so |
| `Update(root, how)` | New, in the place of `Pull`. Fetches, then takes in what the branch that is followed has: merged, rebased, or, as `UPDATE_HOW_RESET`, with the branch as the remote has it. Local changes are set aside on the shelf and put back. It answers `UpdateInfo`: the words for what came of it, the `commits` that came in, the newest first, and the `files` of the project that are another now, each with the item it is of. An update that stopped at a conflict answers as well, with words that say so; one that git refuses is refused with code `git` and git's words, and leaves everything as it was. Code `no-upstream` where the branch follows none, `no-remote` where the repository has no remote |
| `Fetch(root)` | Stays. Asks the remotes and takes nothing in; its words say how many commits there are to take in. Code `no-remote` where the repository has none |
| `Outgoing(root)` | New. What a push of the branch that is checked out would send: the `branch`, the `remote` and the `remote_branch` it goes to, whether that is a `new_branch` there and whether it is a `protected_branch`, and the `commits`, the newest first, each with the `files` of the project's root folder it changed and the item each is of. Code `invalid` where no branch is checked out. A repository with no remote is not told apart from one whose remote has no branch yet: its push answers git's words |
| `Push(root, force_with_lease)` | Sends the branch that is checked out to the one it follows, or to a new branch of its name, which it follows from then on. It answers what it did in words: how many commits, the new branch, or "Everything is up to date". Code `rejected` where the remote has commits the branch has not, with how many, and with `Update` as the action that helps; code `invalid` for a force push of a protected branch; and otherwise code `git` with the remote's own words |
| `Branch` | New calls. `CreateBranch(name, at, checkout)` makes a branch at a branch, a tag or a commit, or at what is checked out, and checks it out where that is asked; one that starts at a branch of a remote follows it. `Checkout(ref, smart, force)` checks out a branch, a branch of a remote as the branch of its name here, or a tag or a commit with no branch; where changes that are not committed are in its way it is refused with code `in-the-way`, the message a sentence and under it a file to a line, until it is asked for as `smart`, which sets the changes aside on the shelf and puts them back, or as `force`, which gives up every change to a file git tracks, and the files it does not track that are in the way. `RenameBranch(name, to)`. `DeleteBranch(name, unmerged)` deletes a branch, with `unmerged` also one with commits that neither what is checked out has nor the branch it follows, and answers how many those were in words and the commit the branch was at, where `CreateBranch` makes it again; the branch that is checked out is refused with code `invalid`. `Merge(ref)` merges a branch or a tag into the branch that is checked out, and `Rebase(ref)` rebases that one on it, with the local changes set aside as an update does; where either stops at a conflict the answer says so, and the root is in the middle of it. `Compare(ref)` answers the commits only the other has, the commits only what is checked out has, and the files that are another there. What git refuses, such as a name that is taken, is code `git` with git's own words |
| `CherryPick(hash)`, `Revert(hash)`, `Reset(hash, mode)` | New. `CherryPick` makes the change of a commit a commit on top of what is checked out, by who made the first, and `Revert` a commit that takes it back; the local changes are set aside on the shelf and put back as an update does, and both answer what they did in words. Where git stops at a conflict the answer says so and the root is in the middle of it; what git refuses, such as a merge commit, is code `git` with git's own words and leaves everything as it was. `Reset` has the branch that is checked out be at a commit: `RESET_MODE_SOFT` leaves the files and what is to be committed, `RESET_MODE_MIXED` leaves the files, and `RESET_MODE_HARD` leaves neither, and is refused with code `invalid` where it would lose a changed file of the repository outside the project's root folder. Code `invalid` as well for no mode, where no branch is checked out, and for all three in the middle of an operation that has to be concluded or aborted first |
| `Rollback(files, delete_added)` | Takes files, not one item; `delete_added` says that a file that was added and never committed is deleted, where it otherwise stays as a file git does not track |
| `FileHistory(file, after, limit)` | New. The commits behind what is checked out that changed a file, or anything in a folder, the newest first, in parts as `Log` has them. Each has the commit before it in this history as its parent, as git says the parents of a history that is kept to a path, and the oldest has none; the history does not follow a file to the name it had before. A repository with no commit yet has none |
| `Annotate(file)` | New. Each line of a file as the commit that is checked out has it, with the commit that last changed it: the start of its `hash`, its `author`, when it was made (`at`) and the first line of its `message`. A file that commit does not have is refused with code `git` and git's words |
| `Conflict(path)` | New. Yours, the base, theirs, and the result so far |
| `Resolve(path, text)`, `AcceptYours(paths)`, `AcceptTheirs(paths)` | New |
| `Continue(root)`, `Abort(root)` | New. For the operation a root is in the middle of |
| `SetIgnored` | Unchanged: writes `.gitignore` |
| The `Git` event | Told when a root's state changes, by the IDE or outside it. It carries the snapshot as a whole, as it is for the account of the connection it is told to: the changelists are a person's own |

Every call that changes a repository names its root. A call on the root of a linked repository that would change it is refused with code `read-only`.

A call names a file as the page knows it: by the item it is of and its path in that item's folder (`FileRef`). The workspace program makes the path of the project's root folder of it, and takes a file for a commit or a rollback only where git says at that moment that it is changed: a file outside the project's root folder, and a path made to read as something else, is no such file (FR-036).

A call whose view is not built yet is refused with code `not-yet`, and the page says that it is not offered yet. In the workspace program these are, until their task lands, the conflicts with `Continue` and `Abort` (T072). The storage in the page answers the calls the showcase has from what it draws, and the others with `not-yet` as well. Its log has no files behind it: `Diff`, `FileHistory` and `Annotate` are answered from the commits that touched the item of a file, each of which wrote a share of the lines the file has, the oldest the first ones and a change that is not committed the last, so that a question has the same answer each time; a cherry-pick of a commit that is behind what is checked out already, and a revert of one that is not, are refused there with code `invalid`, nothing is ever in conflict, and a soft and a mixed reset are the same, as nothing is staged.

## Workbench, Agent, Catalogue

- **Workbench**: unchanged. In a real workspace the window's state is kept per account and project in the system's data folder.
- **Agent**: unchanged. In a real workspace a prompt is refused with code `not-connected`.
- **Catalogue**: `Kind` adds `files`: whether its tool is enabled for real files. A real workspace serves every kind that keeps a document and is not enabled with the code editor as its tool, the plain file among them, a kind kept as the files of a folder with no tool, which the page shows as the contents of the folder, and no kind that is kept inside another's file (research R8). The kind `adp/structure-link` is in the catalogue of both.

## Codes a call is refused with

Added by this feature: `signed-out`, `wrong`, `start-code`, `conflict` (already there), `disabled`, `read-only`, `changed`, `outside` (a path outside the folders the program was given), `not-connected`, `git` (git refused; the message is git's own words), `in-the-way` (a checkout would write over changes that are not committed; the message names the files), `unavailable` (git is missing or too old, or the folder is in no repository; the message says which), `not-yet` (a call whose view is not built yet), `busy` (a root is in the middle of an operation that has to be continued or aborted first).
