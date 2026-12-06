# Feature Specification: Real Files and Real Git Repositories in the Solution IDE Concept

**Feature Branch**: `claude/project-thread-ds7a54` (a cloud session's branch, in place of `features/096-hosted-real-files-git`)

**Created**: 2026-12-01

**Status**: Completed (2026-12-04). Every task in [tasks.md](tasks.md) is ticked, and what was run, on Linux, macOS and Windows, is in [record.md](record.md). Implemented from 2026-12-01 to 2026-12-04 in etalii.adp #942, #943, #945 to #965, #967, #968 and #970. Approved by Peter on 2026-12-01 ("specification is approved."). Amended the same day for his choice "Keep the sign-in page locally" on the decision card "Choose how a person signs in to a local workspace", made just before the approval: user story 10, FR-050 to FR-057 and SC-014 to SC-016; see [plan.md](plan.md) and [tasks.md](tasks.md). Amended on 2026-12-06 for his choice "Allow 2 s where git starts slowly" on the decision card "Decide what to do about the last three Windows failures of the git walk": SC-017, which states a time for git actions where none was stated; see [record.md](record.md), section 3, and section 6 of the record of spec 101

**Input**: Peter, 2026-12-01: "Can you make a plan on what is needed to start working with real files in real git repositories? But still keep a setup that can be showcased online, like we are doing now?", and on the plan that followed: "proceed with the plan". His rulings on that plan are quoted where a requirement rests on one.

## Context

The solution IDE concept (`hosts/_experiments/hosted/`) is a clickable concept of an ADP in which a whole solution is designed and developed as one hierarchy. It is shown online, and everything it shows is example data that lives in the page: the Atlas Platform example. Its pages ask one storage for everything they show and send it every change, and that storage can be answered from different places. The readme of the concept says what it is not: no file is read or written, git is drawn, every sign-in succeeds, and nothing of it is specified.

This feature makes the concept work on real files in real git repositories, and keeps the online showcase as it is. A person points it at a project in a repository on their own computer and browses, edits, commits and pushes that project. The showcase is built from an example that is itself kept as such a project.

This specification calls the concept running on example data in the page **the showcase**, and the concept running on a project in a repository **a real workspace**.

| Id | What is missing | Requirement |
| --- | --- | --- |
| A1 | A marked stable state of the concept before this work | FR-001 |
| A2 | Assurance that the showcase stays what it is | FR-002 to FR-005 |
| A3 | Opening a project that is a folder in a repository | FR-006 to FR-012 |
| A4 | The hierarchy arriving level by level and following changes | FR-013 to FR-016 |
| A5 | Changing a project's files | FR-017 to FR-023 |
| A6 | One way of handling errors in a project's files | FR-024 to FR-026 |
| A7 | Git on the real repository | FR-027 to FR-037 |
| A8 | Linked repositories as files of the project | FR-038 to FR-041 |
| A9 | A place for what cannot be in a repository | FR-042 to FR-044 |
| A10 | Starting a real workspace safely | FR-045 to FR-049 |
| A11 | Signing in to a real workspace | FR-050 to FR-057 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The showcase stays as it is (Priority: P1)

A visitor opens the showcase online. It opens on the Atlas Platform example, with every page, tool and gesture it has today. Nothing asks them to install or sign in to anything real. What they see is built from the example as it is kept in a repository, so the same project can be cloned and opened as a real workspace.

**Why this priority**: the showcase is how the concept is shown, and Peter asked for it to be kept. "Make sure that the original showcase still looks and works the same. Store the right data in the git repository for that. Of course commits and branches may vary."

**Independent Test**: build the showcase from the example in the repository and run every existing check of the pages against it. All pass unchanged, apart from those that name a commit or a branch.

**Acceptance Scenarios**:

1. **Given** the showcase online, **When** a visitor opens it, **Then** it opens on the Atlas Platform example and shows every page and tool it showed before this feature.
2. **Given** the example as it is kept in the repository, **When** the showcase is built, **Then** its hierarchy, documents, layouts and notes are taken from that example and from nowhere else.
3. **Given** the showcase before and after this feature, **When** the two are compared page by page, **Then** they differ only in the commits and the branches the git views show.
4. **Given** the showcase, **When** a visitor uses it, **Then** no file outside the page is read or written and no service is reached.

---

### User Story 2 - Open a project from a repository (Priority: P1)

A person has a clone of a repository on their computer. They start the concept on it and name the project by its repository, its branch or tag, and its root folder. The Explorer shows the hierarchy of that folder. A file that is text opens as text.

**Why this priority**: it is the first thing that is real. Everything else of the feature happens inside an opened project.

**Independent Test**: clone the repository that holds the Atlas example, open the example from its folder, and walk its hierarchy to a file; the file shows the text that is on disk.

**Acceptance Scenarios**:

1. **Given** a clone that holds a project in one of its folders, **When** the person opens it by repository, branch or tag, and root folder, **Then** the Explorer shows that folder's hierarchy with the names, kinds and icons its settings files give.
2. **Given** an opened project, **When** the person opens a file that is text, **Then** the document area shows its text as it is on disk.
3. **Given** an opened project, **When** the person opens a file of a format whose tool is not enabled for real files, **Then** it opens as text if it is text, and otherwise says that it cannot be shown yet.
4. **Given** a repository with a project in a folder and other content beside it, **When** the project is open, **Then** nothing outside its root folder appears in its hierarchy.
5. **Given** a folder with no settings files at all, **When** it is opened as a project, **Then** its folders and files show as they are on disk, and nothing is written until the person changes something.

---

### User Story 3 - The hierarchy follows what happens (Priority: P1)

The person expands an item in the Explorer and its children appear. A colleague's change arrives with an update, or the person renames a file in another program, and the Explorer shows it without being asked.

**Why this priority**: a real repository is large and changes outside the IDE. "Send the hierarchy updates in an event-driven way. for example when a treeview item is collapsed/expanded, and/or when local (i.e. file content/renames/deletions/creations) or remote changes happened."

**Independent Test**: open a project, expand a folder, then create, rename, change and delete a file in it with another program; each shows in the Explorer and the open document without a reload.

**Acceptance Scenarios**:

1. **Given** an opened project, **When** the person expands an item, **Then** its children are fetched and shown then, and not before.
2. **Given** an expanded item, **When** a file in it is created, renamed or deleted outside the IDE, **Then** the Explorer shows the change without a reload.
3. **Given** an open document, **When** its file's content changes outside the IDE, **Then** the document shows the new content, or says that it changed when the person has unsaved work in it.
4. **Given** an opened project, **When** changes come in from the remote, **Then** the Explorer and the open documents show what changed.
5. **Given** a collapsed item, **When** something changes below it, **Then** nothing is sent for it until it is expanded again, and what it then shows is current.

---

### User Story 4 - Change the files of a project (Priority: P1)

The person edits a text file and saves. They add an item, rename one, move one and delete one, change a folder's settings and write a note on its canvas. Each is a change to files of the project, and a terminal's `git diff` shows exactly what they changed.

**Why this priority**: without it a real workspace is a viewer.

**Independent Test**: make one change of each kind in the IDE and read `git status` and `git diff` in a terminal after each; every change is there and nothing else is.

**Acceptance Scenarios**:

1. **Given** an open text file, **When** the person edits and saves it, **Then** the file on disk holds the new text and differs from before only where they edited.
2. **Given** a folder, **When** the person adds, renames, moves or deletes an item in it, **Then** the files and the folder's settings file change to match, and the item keeps its identity over a rename and a move.
3. **Given** a file that changed on disk after the person opened it, **When** they save their own change, **Then** the save is refused, they are told, and their text is not lost.
4. **Given** a change made in the IDE, **When** the person chooses Undo, **Then** the files are as they were before that change, or the undo is refused because a file changed since.
5. **Given** a level's view, layout or notes, **When** the person changes one, **Then** what is shared is written where it is committed with the project and what is their own is written where git ignores it.

---

### User Story 5 - Errors are shown one way (Priority: P1)

A project has a file whose identity another file also carries, or a settings file that cannot be read. The error panel lists it. The files it touches are still in the Explorer and cannot be changed with their tools until the error is gone.

**Why this priority**: real files are edited, copied and merged outside the IDE, and the IDE must never make a broken state worse. "Errors are always shown in the error panel. The impacted files are disabled and cannot be modified using the tools assigned to them."

**Independent Test**: copy a file so that two carry one identity, open the project, and find the error in the error panel and both files disabled; remove the copy and both are enabled again.

**Acceptance Scenarios**:

1. **Given** two files that carry the same identity, **When** the project is open, **Then** the error panel names both and each is disabled for its tool.
2. **Given** a file its tool cannot read, **When** the project is open, **Then** the error panel says what is wrong with it, the file is disabled for its tool, and it is never written.
3. **Given** a disabled file, **When** the error is repaired on disk, **Then** the error leaves the panel and the file is enabled, without a reload.
4. **Given** an error in one file, **When** the person works elsewhere in the project, **Then** every file the error does not touch works as usual.

---

### User Story 6 - Git as a JetBrains IDE has it (Priority: P2)

The person commits the files they ticked, shelves a change they are not ready to commit, updates the project, resolves a conflict, switches branch and pushes. Each is named, placed and behaves as in a JetBrains IDE, and each is done by the repository's own git, so a terminal shows the same state.

**Why this priority**: it makes a day's work possible without a terminal, and it needs stories 2 to 4 first. "Make sure to adhere to the GIT concepts as they are being handled by jetbrains."

**Independent Test**: on a clone with a remote, carry out a commit, a shelve and unshelve, an update with an incoming change, a conflict and its resolution, a new branch, and a push; after each step a terminal's git reports the same state the IDE shows.

**Acceptance Scenarios**:

1. **Given** changed files, **When** the person opens the commit view, **Then** they are grouped in changelists with unversioned files apart, and ticked files are what a commit takes.
2. **Given** a change the person wants out of the way, **When** they shelve it, **Then** the files are as before the change and the change can be unshelved later.
3. **Given** a branch that is behind its remote, **When** the person updates the project, **Then** the incoming commits are merged or rebased as they chose, with their local changes set aside and put back.
4. **Given** an update or a merge that conflicts, **When** the person opens a conflicting file, **Then** they resolve it with their side, the result and the other side next to each other.
5. **Given** commits to push, **When** the person pushes, **Then** they see which commits go out before they go, and a push the remote refuses says why.
6. **Given** the log, **When** the person reads it, **Then** it shows the real commits of the project's folder with their real dates and authors, with the branches under HEAD, Local and Remote.
7. **Given** a project in a folder of a larger repository, **When** the person reads the changes and the log, **Then** both are of that folder, not of the whole repository.

---

### User Story 7 - Link a repository into a project (Priority: P2)

The person adds a link to another repository: its address, a branch or a tag, and a root folder in it. The Explorer shows under the link what the settings file in that folder holds, read-only. The link is a file of the project, so a colleague who pulls gets it too.

**Why this priority**: the concept already shows linked repositories; with real files they need a form on disk. "A new .adp kind is introduced which allows to define the link to the other repository + branch/tag. From there it takes the content of the other .adp in the root there." and "next to repository name/uri and branch/tag there should also be a root folder being specified somewhere."

**Independent Test**: in one repository, link the components example from another folder of the same repository into the project example; it shows under the link, read-only, and a second clone shows the same after a pull.

**Acceptance Scenarios**:

1. **Given** a project, **When** the person adds a link with a repository, a branch or tag and a root folder, **Then** a file of the link's own kind is written in the project and the linked content shows under it.
2. **Given** a link into the project's own repository, **When** it is shown, **Then** the content comes from that folder of the same repository.
3. **Given** linked content, **When** the person tries to change it, **Then** it is read-only and says where it comes from.
4. **Given** a link whose repository, branch, tag or folder cannot be found, **When** the project is open, **Then** the error panel says so and the link is disabled.

---

### User Story 8 - What is the person's own is kept on the computer (Priority: P2)

The person's account, the list of their projects and their own settings are there the next time they start, in whichever browser. None of it is in any repository.

**Why this priority**: it has to live somewhere once the browser is no longer the only store. "There is a bit of information that cannot be stored inside the git repository. These are the user accounts, the projects per user account and the user specific settings (that are not project specific). Store those in the corresponding system specific folders".

**Independent Test**: set a theme and open two projects, then start again in another browser; the theme and the two projects are there, and `git status` in both repositories shows nothing of them.

**Acceptance Scenarios**:

1. **Given** a person who opened projects, **When** they start again, **Then** their projects are listed with the one they opened last.
2. **Given** a setting that belongs to no project, **When** the person changes it, **Then** it holds in another browser on the same computer.
3. **Given** any of this information, **When** a repository is inspected, **Then** none of it is in the repository's files.

---

### User Story 9 - Start a real workspace on a clone (Priority: P2)

Someone who has never used the concept starts it on their own clone with one action, and it opens in their browser. Nothing on their computer but what they started can reach their files through it.

**Why this priority**: it is what lets someone other than its makers try it, and it is where the feature can do harm.

**Independent Test**: on a computer that never ran it, follow the page that says how, on any clone; the project opens. From a page of another site, try to reach the running workspace; it is refused.

**Acceptance Scenarios**:

1. **Given** a clone and the instructions, **When** a new person follows them, **Then** they have made their account, signed in, and have the project open in their browser without an error or a step the instructions leave out.
2. **Given** a running real workspace, **When** a page of any other origin tries to use it, **Then** it is refused.
3. **Given** a running real workspace, **When** anything asks it for a file outside the folders it was given, **Then** it is refused.

---

### User Story 10 - Sign in to a real workspace (Priority: P2)

A person who starts a real workspace meets the sign-in page they know from the showcase. The first time, they make their account there. After that they sign in with its email and password, and until they have, nothing of any project is shown.

**Why this priority**: Peter chose it: "Keep the sign-in page locally". An account then is more than a name: a real workspace keeps its password and checks it, and a person who forgot it needs a way back.

**Independent Test**: start a real workspace on a computer that never ran it and make an account. Sign out, try a wrong password, then the right one. Set a new password as someone who forgot theirs, and sign in with it. Look for the password in every file the real workspace wrote.

**Acceptance Scenarios**:

1. **Given** a computer with no account, **When** a real workspace is started, **Then** the person is asked to make the first account and is signed in with it.
2. **Given** an account, **When** its email and password are given on the sign-in page, **Then** the person is signed in and sees their own projects and settings.
3. **Given** a wrong email or a wrong password, **When** the person submits, **Then** they are refused with one message that does not say which of the two was wrong, and nothing of a project is shown.
4. **Given** a person who is not signed in, **When** any page of a real workspace is opened by its address, **Then** the sign-in page is shown instead.
5. **Given** a person who forgot their password, **When** they follow what the sign-in page says, **Then** they set a new one from that computer and their projects and settings are as they were.
6. **Given** a signed-in person, **When** they sign out, **Then** every open window of that real workspace shows the sign-in page.

---

### Edge Cases

- A file that is not text, such as an image, is listed in the Explorer and is not opened as a document.
- A file added outside the IDE has no identity yet. It shows with the kind its name gives it, and gets its identity when the project is next changed through the IDE, never by merely opening the project.
- A settings file two people changed merges without a conflict when they added different items; when it does conflict, it is a conflict like any other and an error until resolved.
- A project opened at a tag, or with a detached HEAD, can be browsed; what cannot be done there says why.
- A repository with no remote, or a branch with no upstream, can be committed to; update and push say what is missing.
- A remote that refuses the person's credentials says so in git's own words; the IDE asks for no password or token of a remote and keeps none. The password of an account (FR-050) is never used for a remote.
- Two accounts on one computer that open the same clone see the same files and the same git state, and each their own list of projects and their own settings.
- Many wrong passwords in a row are answered ever more slowly; the account is not locked for good.
- The same project open in two browser windows shows each window the other's changes.
- The real workspace stops while a page is open: the page says so, keeps unsaved text, and goes on when it is back.
- A very large folder is not read until it is expanded, and a very long log is read a part at a time.
- A link that leads back to the project itself, directly or through another link, is an error and is not followed.
- A file name that differs from another only in case, or cannot exist on Windows, is refused when the person creates it.

## Requirements *(mandatory)*

### Functional Requirements

**Before any development**

- **FR-001** (A1): Before the first change of this feature's implementation, the state of the concept as it then is **MUST** be marked in etalii.adp with both a branch and a tag, so that it can be found, shown and repaired afterwards.

**The showcase**

- **FR-002** (A2): The showcase **MUST** look and work as it does before this feature: the same pages, hierarchy, documents, tools, layouts, notes and gestures. Only the commits and the branches its git views show may differ.
- **FR-003** (A2): The Atlas Platform example **MUST** be kept as a project in a folder of the repository that holds the concept's code, in the form this feature gives a project on disk, with the data the showcase needs to meet FR-002. The examples for components **MUST** be kept the same way.
- **FR-004** (A2): The showcase **MUST** be built from those examples, so that what a visitor sees online and what a clone opens are one thing. No second copy of the example data may be kept by hand.
- **FR-005** (A2): The showcase **MUST** keep working with no real workspace anywhere: it reads and writes no file outside the page and reaches no service. Every existing check of the pages **MUST** keep passing against it, apart from those that name a commit or a branch.

**Opening a project**

- **FR-006** (A3): A project **MUST** be named by three things: a repository, a branch or a tag, and a root folder in it. A project **MUST** be able to be a folder of a repository that holds other things.
- **FR-007** (A3): The form of a project on disk **MUST** be written down completely: which files a folder has beside its items, what each holds, how an item's identity is tied to its file, how an item kept inside another's file is addressed, and what git ignores. A project **MUST** open the same from every clone of the same commit.
- **FR-008** (A3): A folder's shared settings **MUST** be in the file named `.adp` and a person's own in the file named `.user.adp`, as the concept draws them today. This feature **MUST NOT** change what FBL says of an `.adp` registration, and does not settle how the two relate.
- **FR-009** (A3): An item's identity **MUST** survive a rename and a move, in the IDE and in git.
- **FR-010** (A3): In a real workspace, a file that is text **MUST** open as text. A tool for another format is enabled for real files by a later feature, format by format; until then this feature reads and writes no format other than text and the project's own settings files.
- **FR-011** (A3): A file that is not text **MUST** be listed and **MUST NOT** be opened, changed or damaged.
- **FR-012** (A3): Opening and browsing a project **MUST NOT** write to it.

**The hierarchy by events**

- **FR-013** (A4): The children of an item **MUST** be sent when the item is expanded, and the whole hierarchy **MUST NOT** be sent at once.
- **FR-014** (A4): A change to what a page shows **MUST** reach the page as an event, without the page asking again: a file's content changed, a file or folder created, renamed or deleted on the computer, and a change that came in from the remote.
- **FR-015** (A4): Collapsing an item **MUST** end the events for what is below it, and expanding it again **MUST** show its current state.
- **FR-016** (A4): A change made outside the IDE **MUST** show within two seconds on an ordinary project, and a page that was cut off **MUST** show the current state when it is back.

**Changing files**

- **FR-017** (A5): Every change a person makes in a real workspace **MUST** be a change to files of the project, and nothing of the project may be kept anywhere else.
- **FR-018** (A5): Saving a text file **MUST** change only what the person edited. Line endings, encoding and a final newline **MUST** stay as the file had them.
- **FR-019** (A5): Adding, renaming, moving and deleting an item **MUST** change the files and the folder's settings file together, or not at all.
- **FR-020** (A5): A save over a file that changed since the person opened it **MUST** be refused with a reason, and **MUST NOT** lose either text.
- **FR-021** (A5): A folder's settings file **MUST** be written so that two people who add different items to one folder merge without a conflict, and so that it does not change when nothing was changed.
- **FR-022** (A5): Undo **MUST** take back the file changes of the last change made in the IDE in this session, and **MUST** be refused with a reason when a file changed since.
- **FR-023** (A5): What is shared of a level (its view, layout and notes) **MUST** be committed with the project. What is one person's **MUST** be ignored by git.

**Errors**

- **FR-024** (A6): An error in a project's files **MUST** always be shown in the error panel, with the files it touches and what is wrong.
- **FR-025** (A6): A file an error touches **MUST** be disabled: the tool assigned to it **MUST NOT** change it, and it **MUST NOT** be written, until the error is gone. It stays visible.
- **FR-026** (A6): An identity that two files carry, a file its tool cannot read, a settings file that cannot be read, an unresolved conflict and a link that cannot be followed **MUST** each be such an error. An error **MUST** leave the panel when its cause is repaired, without a reload.

**Git**

- **FR-027** (A7): Every git concept the IDE offers **MUST** have the name, the place and the behaviour it has in a JetBrains IDE. Where this specification and a JetBrains IDE differ, the JetBrains IDE is followed and the difference is reported.
- **FR-028** (A7): Git **MUST** act on the real repository, so that after every action a terminal's git reports the state the IDE shows, and a change made by a terminal's git shows in the IDE.
- **FR-029** (A7): The commit view **MUST** offer changelists, unversioned files, ticking what a commit takes, a message, amend, and commit and push.
- **FR-030** (A7): The person **MUST** be able to shelve changes and unshelve them.
- **FR-031** (A7): Update Project **MUST** fetch and then merge or rebase, as the person chose, with local changes set aside and put back. Fetch alone **MUST** be offered.
- **FR-032** (A7): Push **MUST** show the commits that go out before they go, and **MUST** say why when the remote refuses.
- **FR-033** (A7): The person **MUST** be able to create a branch, check one out, compare with one, merge one into the current branch, rebase onto one, rename one and delete one.
- **FR-034** (A7): The log **MUST** show the real commits with their real authors and dates, the branches under HEAD, Local and Remote, and a commit's files; from a commit it **MUST** offer cherry-pick, revert, and reset of the current branch to it. A long log **MUST** be read a part at a time.
- **FR-035** (A7): The person **MUST** be able to see the difference of a file, roll back local changes of chosen files, see a file's history and who last changed each line, and resolve a conflict with their side, the result and the other side next to each other.
- **FR-036** (A7): The changes and the log of a project **MUST** be those of its root folder. A commit made in the IDE **MUST NOT** take a file outside it.
- **FR-037** (A7): Git **MUST** use the credentials the person's own git has. The IDE **MUST NOT** ask for, see or keep a password or a token of a remote.

**Linked repositories**

- **FR-038** (A8): A link to a repository **MUST** be an item of a kind of its own, kept as a file of the project that names the repository, a branch or a tag, and a root folder.
- **FR-039** (A8): What shows under a link **MUST** be what the `.adp` in that root folder holds, at that branch or tag. A link **MUST** be able to point into the project's own repository.
- **FR-040** (A8): Linked content **MUST** be read-only in the project that links it and **MUST** say where it comes from.
- **FR-041** (A8): In the git views a linked repository **MUST** be a root of its own with its own branch, as a JetBrains IDE shows several repositories of one project.

**Outside any repository**

- **FR-042** (A9): The user accounts, the projects of each account and a person's settings that belong to no project **MUST NOT** be kept in a project's repository.
- **FR-043** (A9): They **MUST** be kept in the folders the operating system has for an application's data and a user's settings, on Windows, macOS and Linux alike, and in no folder of the concept's own invention.
- **FR-044** (A9): A person's projects and settings **MUST** be the same in every browser on that computer.

**Starting and safety**

- **FR-045** (A10): A real workspace **MUST** run on the person's own computer and be started with one action on a clone, with instructions a new person can follow without a hurdle.
- **FR-046** (A10): A real workspace **MUST** be reachable only from its own pages on that computer. A page of any other origin, and any other computer, **MUST** be refused.
- **FR-047** (A10): A real workspace **MUST** read and write only inside the folders it was given and the system folders of FR-043, and **MUST NOT** follow a link in the file system out of them.
- **FR-048** (A10): Nothing a page sends **MUST** be able to make the real workspace run a program or a git action other than those this specification names, and no hook of a repository may be run by merely opening or browsing it.
- **FR-049** (A10): Which of the two a person is in, the showcase or a real workspace, **MUST** follow from how they opened it, and a page **MUST NOT** say of itself that it is a mockup or shows example data.

**Signing in to a real workspace**

- **FR-050** (A11): A real workspace **MUST** show the concept's sign-in page, and **MUST NOT** show or change anything of a project, a file or a person's settings until a person has signed in with an account of that computer.
- **FR-051** (A11): An account **MUST** have a name, an email and a password. On a computer with no account a real workspace **MUST** have the person make the first one at its first start, and a further account **MUST** be makeable from the sign-in page.
- **FR-052** (A11): A wrong email or a wrong password **MUST** be refused with one message on the sign-in page that does not say which of the two was wrong. Repeated wrong tries **MUST** be answered more slowly, and **MUST NOT** lock an account for good.
- **FR-053** (A11): A password **MUST NOT** be kept in a form it can be read back from, and **MUST NOT** be written to a repository, a log, an address or a page's own storage. What a real workspace keeps to check it is kept with the account, in the system folders of FR-043.
- **FR-054** (A11): A person who forgot their password **MUST** be able to set a new one. Doing so **MUST** need access to the computer itself and not only to a page, **MUST** end every sign-in of that account, and **MUST** leave the account's projects and settings as they were.
- **FR-055** (A11): "Keep me signed in on this computer" **MUST** hold as it reads: with it, the person is still signed in at the next start in that browser; without it, the sign-in ends with the browser's session. Signing out **MUST** end it at once, in every window.
- **FR-056** (A11): A way of signing in that a real workspace cannot carry out, as single sign-on and signing in with a git provider are, **MUST NOT** be offered there. The showcase keeps every way it offers today (FR-002).
- **FR-057** (A11): Signing in to a real workspace and git's credentials (FR-037) **MUST** stay apart: an account's password is never sent to a remote, and signing in gives no access to a remote the person's own git does not have.

### Key Entities

- **The showcase**: the concept on example data in the page, as it is online.
- **A real workspace**: the concept on a project in a repository on the person's computer.
- **A project**: a root folder in a repository at a branch or a tag, with its hierarchy of items.
- **An item**: one element of the hierarchy, with an identity that survives a rename and a move, a kind, and its file or files.
- **A folder's settings**: the shared file `.adp` and the personal file `.user.adp` of a folder.
- **A link**: an item that names another repository, a branch or tag and a root folder, and shows that folder's content read-only.
- **An error**: something wrong in a project's files, shown in the error panel, that disables the files it touches.
- **A changelist, the shelf, a branch, a commit**: as a JetBrains IDE has them.
- **An account, its projects, its settings**: what belongs to a person and to no repository, kept in the system's folders. An account has a name, an email and a password, and is what a person signs in to a real workspace with.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every existing check of the pages passes against the showcase built from the example in the repository; the only checks changed are those that name a commit or a branch.
- **SC-002**: A page-by-page comparison of the showcase before and after finds no difference outside the git views.
- **SC-003**: The Atlas example opens from a clone with every item of its hierarchy present under the name, kind and icon the showcase gives it.
- **SC-004**: For every text file of the example, opening it and saving it unchanged leaves it byte for byte, and one edit shows in `git diff` as that edit alone.
- **SC-005**: Each of adding, renaming, moving and deleting an item, in a folder of a thousand files, shows in the Explorer within one second.
- **SC-006**: A file created, renamed, changed or deleted outside the IDE shows in the IDE within two seconds, in ten of ten tries of each.
- **SC-007**: Two clones that each add a different item to the same folder merge with no conflict, in ten of ten tries.
- **SC-008**: After each of twenty git actions of at least eight different kinds, a terminal's git reports the same branch, changes and log the IDE shows.
- **SC-009**: Every error of FR-026, made on purpose, is in the error panel and disables exactly the files it touches; after the repair it is gone and they are enabled.
- **SC-010**: A request from a page of another origin, a request for a file outside the given folders, and a request for a git action this specification does not name are each refused, in every case tried.
- **SC-011**: A person who never used the concept has a project of their own repository open within five minutes of starting the instructions, making their account included, with no error.
- **SC-012**: After a session of opening projects and changing settings, `git status` in every repository shows nothing but what the person changed in its projects.
- **SC-013**: A repository with ten thousand commits and a folder with ten thousand files open and stay usable: the first screen of the log and of the Explorer shows within two seconds.
- **SC-014**: A wrong email, a wrong password and a page opened by its address without a sign-in each show the sign-in page and nothing of a project, in every case tried.
- **SC-015**: After making accounts, signing in and setting a new password, a search of every file a real workspace wrote, its logs and the repositories included, finds none of the passwords used.
- **SC-016**: A person who forgot their password is signed in again with a new one within two minutes of starting what the sign-in page says, with their projects and settings as they were.
- **SC-017**: What a git action of the IDE changed (a commit, a rollback, a shelve and an unshelve, a move between changelists, a file added to `.gitignore`, a checkout) shows in the Commit tool window, the Shelf tab and the Explorer within two seconds of the action, also on a computer where a start of git takes a quarter of a second. SC-005 stays as it is for what the Explorer itself adds, renames, moves and deletes.

## Assumptions

- "Proceed with the plan" is read as: carry out the plan as it stands with Peter's rulings on it, starting with this specification. The technical plan and the tasks follow only after Peter approves the specification.
- The first real workspace runs on the person's own computer: Peter chose "A local program" on the decision card (2026-12-01). A workspace that is hosted online for others, with sign-in at a git provider and walls between people, is left to a later feature.
- On their own computer a person signs in to a real workspace with the concept's sign-in page: Peter chose "Keep the sign-in page locally" on the decision card (2026-12-01), over one account per computer user without a sign-in. It is read as the card said it: accounts with a password that the real workspace keeps and checks, which brings keeping a password safely and setting a new one into this feature (FR-050 to FR-057). The showcase's own sign-in stays as it is.
- A real workspace sends no email, so a new password is set on the computer itself and not through a message to the account's address. The plan says by which action.
- The Workspace field of the sign-in page names the real workspace of that computer. The plan says what it shows there.
- Signing in on one's own computer keeps apart the accounts of people who share it and keeps a page from being used unasked; it does not keep the files of a clone from someone who can read the disk.
- Documents in formats other than text: Peter's ruling is "For now nothing, if it is text it is visualized as text. tools for other formats will become enabled later on." It is read as holding for a real workspace only. The showcase keeps every tool it has (FR-002), working on the example's data as today, so a document of the example can show with its tool in the showcase and as text in a real workspace until its tool is enabled there.
- "Store the right data in the git repository" is read as: the example's files hold each document in the shape its tool reads in the showcase today. A file of the example may therefore not yet be in the format its ending names; that changes format by format with the later features that enable the tools.
- The relation between a folder's `.adp` file and FBL's `.adp` registration is not settled here. Peter's ruling is "Not yet." Both stay as they are.
- "The corresponding system specific folders" is read as the folders each operating system gives an application for its data and a user's settings.
- "The GIT concepts as they are being handled by jetbrains" is read as the git integration every JetBrains IDE shares. The plan takes each concept from such an IDE itself; Peter named an application on his computer to look at.
- Where a linked repository's files are kept on the computer is the plan's to settle. A link into the project's own repository needs no second copy.
- The agent, validation and runs, and what the New Project wizard generates stay as the concept has them: answered from the example, in the showcase and in a real workspace alike, until a feature of their own.
- The concept stays an experiment in etalii.adp for this feature. Whether it becomes a host with a repository and a name of its own is decided apart from it.
- The feature is large. The plan may deliver it in the order of the user stories, each ending in something that can be shown: reading a real folder, then changing files, then git, then starting it on any clone.
