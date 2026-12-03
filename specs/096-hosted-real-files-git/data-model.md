# Data Model: Real Files and Real Git Repositories in the Solution IDE Concept

What the feature keeps, where each thing is kept, and the rules it is held to. The forms themselves are in the contracts: a project's files in [contracts/project-on-disk.md](contracts/project-on-disk.md), the messages in [contracts/storage-contract.md](contracts/storage-contract.md), the system's folders in [contracts/workspace-service.md](contracts/workspace-service.md).

## Where everything is kept

| What | The showcase | A real workspace | Requirement |
| --- | --- | --- | --- |
| A project's hierarchy, settings, layouts, notes | In the page, read from the examples at build time | The `.adp` files of the project | FR-003, FR-017, FR-023 |
| A document | In the page | Its file | FR-017 |
| What one person set on a level | In the page | The level's `.user.adp`, ignored by git | FR-023 |
| Commits, branches, changes | Drawn | The repository | FR-028 |
| Changelists, the shelf | Drawn | The system's data folder, per account and project | FR-029, FR-030 |
| The window's state | In the page, or the browser | The system's data folder, per account and project | FR-042 |
| Accounts, sign-ins | One user, any password the example names | The system's data folder | FR-042, FR-050 |
| An account's projects | The example's list | The system's data folder, per account | FR-042 |
| Settings that belong to no project | The browser | The system's settings folder, per account, with a copy in the browser for the first paint | FR-043, FR-044 |
| Undo | In the page | A journal of file changes, per session | FR-022 |
| Errors | The example's problems | Found in the files, kept nowhere | FR-024 |

## The things

### Project

- **Named by**: a repository (the folder of a clone), a branch or tag, and a root folder (FR-006).
- **Id**: for an account's list, made from the clone's folder and the root folder; it is the same each time the project is entered.
- **Rules**: the root folder holds a solution's `.adp`; a project opened at a tag or a detached commit is browsed and not committed to; opening writes nothing (FR-012).

### Item

- **Fields**: id, name, kind, icon, parent, the order among its siblings, its place on disk, whether it is entered, the link it is read through.
- **Three ways it is kept**: a folder with its own `.adp`; one file, entered in its folder's `.adp`; inside another's file.
- **Identity**: the id in an `.adp`. It never changes after it was given: not by a rename, a move or a change of kind (FR-009). An id that two items carry is an error (FR-026).
- **States**:

  ```text
  not entered ──(the IDE writes its folder's .adp)──▶ entered ──(deleted)──▶ gone
       │                                                 │
       └──────────(its file is deleted)──▶ gone          └──(an error names it)──▶ disabled ──(repaired)──▶ entered
  ```

### Level

- An item that holds items. Beside the item's fields: what it takes, the order of its children, and its canvas (places, arrows, notes), shared in `.adp` and a person's own places in `.user.adp`.
- **For a connection** a level is either open or not. Open: its children were sent and its events arrive. Not open: the item says how many children it has (FR-013 to FR-015).

### Document

- The content of a file element, or of one file of a folder element.
- **Fields**: the text with `\n` line endings, its version (SHA-256 of the file's bytes), whether it is text, whether it is read-only and why.
- **What the program remembers of a file it sent**: its encoding, its byte order mark, and each line's ending, so that a save writes back only what changed (FR-018).
- **Rules**: a write names the version it read and is refused on another (FR-020); a file that is not text is never opened (FR-011); a disabled file is never written (FR-025).

### Link

- An element whose `.adp` is of the kind `adp/structure-link`: a repository (or the project's own), a branch or tag, a root folder (FR-038).
- **How it shows**: as the element the `.adp` in that root folder is, of that element's kind and with what it takes; its id, its name and an icon chosen for it are the link's own.
- **What is under it**: the project in that root folder, read-only, each item marked with the link it comes through (FR-039, FR-040).
- **For git**: a root of its own (FR-041).
- **States**: followed; cannot be followed (an error, with why); leads back to its own project (an error).

### Error

- **Fields**: which error it is, its words, the files it touches, the item it is about, whether it disables, and the action that repairs it where there is one.
- **Life**: found when a level, a file or the repository's state is read; gone when the same read no longer finds it. It is never stored (FR-026: "without a reload").
- The errors there are: [contracts/project-on-disk.md](contracts/project-on-disk.md) section 9.

### Git root

- One repository of a project: the project's own, or a linked one.
- **Fields**: its folder, the project's root folder in it, the branch or the detached commit, the upstream, ahead and behind, the operation it is in the middle of, its changes, its unversioned files.
- **Rule**: what it shows and commits is inside the project's root folder (FR-036).

### Change, changelist, shelved change

- **Change**: a file with its state (modified, added, deleted, renamed, unversioned, conflicted), read from git each time.
- **Changelist**: a name and the paths in it; one is active; a path is in one changelist. A changed file in none is in the active one. Kept per account and project; git does not know it.
- **Shelved change**: a name, when it was made, whether it is listed as deleted, and its files, each with its state and a patch of its own, so that one file can be brought back by itself. Kept per account and project; git does not know it.

### Account

- **Fields**: id, name, email (one account per email, compared without regard to case), what `scrypt` made of the password with its salt and parameters, when it was made.
- **Rules**: made only with the start code; the password itself is kept nowhere (FR-051, FR-053).

### Sign-in

- **Fields**: the SHA-256 of its token, the account, whether it is kept, until when.
- **Life**: made by signing in or by making an account; ended by signing out, by a new password for the account, by its date, or, when it is not kept, by the program stopping (FR-054, FR-055).

### Settings of a person

- Theme, font size, density, animation, and how Update Project works (merge or rebase). Per account, in the system's settings folder (FR-043, FR-044).

### Journal

- The file changes of each command of a session, in order: for each file what was there before and the version the command left.
- **Used for**: Undo (FR-022), taking back a command that failed midway (FR-019), and repair when the program stopped midway.
- **Life**: a session's journal is deleted when the session ends cleanly.

## Rules that span more than one thing

| Rule | Requirement |
| --- | --- |
| Reading never writes: not an `.adp`, not `.gitignore`, not the index | FR-012 |
| A command changes all of its files or none | FR-019 |
| Nothing of a project is kept outside its root folder, and nothing of a person inside a repository | FR-017, FR-042 |
| A path a page names is resolved and held inside the folders the program was given | FR-047 |
| A file an error touches is written by nobody but the person repairing it as text or as a conflict | FR-025 |
| The showcase's examples and a real workspace are read by the same code | FR-004 |
