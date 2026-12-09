# Feature Specification: An Administration Portal of the Solution IDE Concept, Built From Its Own Tools

**Feature Branch**: `features/101-hosted-admin-portal`

**Created**: 2026-12-05

**Status**: Completed (2026-12-06). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-05 (decision card "Approve the admin portal specification (spec 101), so that I plan and build it?", option "Approve as written"). Planned in [plan.md](plan.md), with [tasks.md](tasks.md) in seven phases.

**Input**: Peter, 2026-12-05: "add an administration page with the page url "admin" to the hosted experiment: By default it should be hosted on the same port as the primary user portal, however it should also be possible to host it using a different port. The default admin username / password are mandatory to be set at first access of the portal (use the same console link code approach). Until the admin portal is configured the user portal remains offline. At startup the admin portal also requires a folder to be selected in which all user data is stored. This should be one .adp file for user settings + then the user workspaces and in that the folders for all git repositories. The admin needs to be able to see and manage the users, including deletion, locking out etc. For each user he can also see the details of the user account + the list of workspaces + below them the repositories. The admin can request size calculations on repo and workspace level. He can also see the git details like origins etc, but of course cannot access any of the authentication/authorization related data (like tokens/passwords). In terms of implementation: Take the tools concept as available on the primary user interface and re-apply it to define and implement the admin pages. I.e. define "admin-*" tools and put them under admin/tools. Use the same layout and panels as also used on the normal user portal. When code is shared move it to a common folder. This means that the information on the admin page is also presented as a file and logical hierarchy, and therefore the content also needs to be committed to GIT when changed. Keep as much patterns and code logic the same."

## Context

The solution IDE concept (`hosts/_experiments/hosted/`) is served on a person's own computer by a program (`npm run workspace`, spec 096). The program has accounts of its own: a person makes an account with a name, an email and a password, and proves to be at the computer with the **start code** the program writes to its console and puts into the address it opens. The accounts, the sign-ins and each account's list of projects are kept in the folders the system has for a program's data, and a project is any folder of a clone the person opened.

This specification calls the pages a person works in today (start, login, projects, wizard and IDE) **the user portal**, and what it adds **the administration portal**, at the address `admin`. The person who runs the program for others is **the administrator**. The concept on the example data in the page, which is what is online, stays **the showcase** (spec 096).

Three things change for the user portal: it is not served before the administration portal is set up, what belongs to a user moves into one folder the administrator chooses, and a user's repositories are grouped into **workspaces**. Until now "workspace" named the program as a whole; from this feature on a workspace is a named folder of one user that holds that user's repositories, which is how Peter uses the word.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | An administration page at the address `admin`, on the port of the user portal or on a port of its own | FR-001 to FR-004 |
| C2 | The administrator's name and password are set at first access, with the code of the console | FR-005 to FR-009 |
| C3 | The user portal is offline until the administration portal is set up | FR-010 to FR-012 |
| C4 | A folder is chosen in which all user data is kept: one `.adp` per user for the settings, the user's workspaces, and in them the repositories | FR-013 to FR-020 |
| C5 | The administrator sees and manages the users: locking out, deleting and the rest | FR-021 to FR-028 |
| C6 | Of each user: the account, its workspaces and under them the repositories, with sizes on request and the details of git, and never what authenticates or authorizes | FR-029 to FR-037 |
| C7 | The pages are made of `admin-*` tools under `admin/tools`, in the layout and panels of the user portal, with what both share in a common folder | FR-038 to FR-043 |
| C8 | What the portal shows is a hierarchy of files and of logic, and a change to it is committed to git | FR-044 to FR-049 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The first start: an administrator and a data folder, and only then a user portal (Priority: P1)

A person starts the program on a computer that never ran it. The console says where the administration portal is and what the start code is, and the browser opens there. The page asks for three things: a name to sign in with, a password, and the folder in which the data of all users is kept, with a folder of the system offered as the one to take. The start code is filled in from the address already. The person fills it in and chooses "Set up". The folder is made ready, the administration portal opens, and the console and the page say that the user portal is open now.

Before that moment a colleague who opens the address of the user portal gets one page that says the portal is not set up yet and is not open, and no way past it.

**Why this priority**: nothing else of the portal can be reached before it, and it is what keeps a user portal from running with nobody in charge.

**Independent Test**: start the program with empty folders, open the user portal and every one of its pages and its storage before the set-up, do the set-up, and open them again.

**Acceptance Scenarios**:

1. **Given** a program that was never set up, **When** it starts, **Then** its console names the address of the administration portal and the start code, and the browser opens the set-up page with the code filled in.
2. **Given** the set-up page, **When** the name, the password, the start code and a folder are given and the folder can be used, **Then** the administrator exists, the folder is the data folder, and the administration portal opens signed in.
3. **Given** the set-up page, **When** the start code is wrong or missing, **Then** nothing is set up, and the page says that the code of the console is needed.
4. **Given** a program that is not set up, **When** any page of the user portal is opened or its storage is called, **Then** the answer is that the portal is not set up yet, and nothing of a user or a project is answered.
5. **Given** a program that was set up, **When** it is started again, **Then** the user portal is open at once, and the administration portal asks for the administrator's name and password.
6. **Given** a folder that cannot be used (it is no folder, cannot be written, or holds files that are not a data folder's), **When** it is chosen, **Then** the page says why in words, and nothing is set up.

---

### User Story 2 - The users, and what the administrator does with them (Priority: P1)

The administrator opens the administration portal. It looks as the IDE of the user portal looks: an Explorer at the left, a document area in the middle, the Properties, the Problems, the Commit and the Git tool windows. The Explorer shows "Users", and under it every user by name. "Users" opens as a table: name, email, state, when the account was made, when it last signed in, how many workspaces and repositories it has.

The administrator selects a user and chooses "Lock Out". The user's state is "Locked out" at once: every window that user had open says it is signed out, and signing in answers that the account is locked out and that the administrator can lift it. "Unlock" lifts it. "Delete…" asks once more, names the user, says how many workspaces and repositories the user has, and offers "Also delete the user's workspaces and repositories", which is not ticked. "New User…" makes an account, and "Set Password…" gives a user a new password.

**Why this priority**: seeing and managing the users is what the portal is for.

**Independent Test**: with three users, lock one out while it is signed in, unlock it, delete one with and one without its data, add one, and set a password, checking each at the user portal.

**Acceptance Scenarios**:

1. **Given** users, **When** the administrator opens "Users", **Then** every user shows with its name, email, state, dates and counts.
2. **Given** a user that is signed in, **When** the administrator locks it out, **Then** its sign-ins end within two seconds, and signing in is refused with words that name the lock-out.
3. **Given** a locked-out user, **When** the administrator unlocks it, **Then** it signs in again with the password it had.
4. **Given** a user, **When** the administrator deletes it and leaves the box unticked, **Then** the account is gone, nobody signs in with it, and its workspaces stay in the data folder, shown under "Without a user".
5. **Given** a user, **When** the administrator deletes it with the box ticked, **Then** the account and its folder in the data folder are gone.
6. **Given** the dialog "New User…", **When** a name, an email and a password are given, **Then** the user exists and signs in at the user portal.
7. **Given** a user, **When** the administrator sets a password, **Then** the user's sign-ins end and the new password signs in.

---

### User Story 3 - One user: the account, the workspaces, the repositories (Priority: P1)

The administrator opens a user in the Explorer. Under the user are its workspaces, and under each workspace its repositories. The user opens as a form with the details of the account: name, email, state, when it was made, when it last signed in, how many sign-ins are open, and the settings that are the user's own. A workspace opens as the table of its repositories. A repository opens with the details of git: its remotes with their addresses, the branch or tag that is checked out, the last commit with its author and date, how many commits it is ahead and behind, how many files are changed, and its branches.

On a repository and on a workspace the administrator chooses "Calculate Size". While it is counted the row says so, and then it shows the size, the number of files and when it was counted. A workspace's size is that of everything in its folder.

Nowhere does the administrator see a password, what is kept of one, a sign-in, a token or a credential: an address of a remote that carries one shows without it.

**Why this priority**: it is the second half of what Peter asks of the portal, and the part where showing too much would do harm.

**Independent Test**: with a user that has two workspaces and three repositories, one of them with a remote whose address carries a token, open each, ask for each size, and search everything the administration portal was sent for the token and for what is kept of the passwords.

**Acceptance Scenarios**:

1. **Given** a user with workspaces and repositories, **When** the administrator opens the user in the Explorer, **Then** the workspaces are under it and the repositories under each workspace.
2. **Given** a user, **When** it is opened, **Then** the details of its account show, and none of them is a password or a sign-in.
3. **Given** a repository, **When** it is opened, **Then** its remotes, what is checked out, its last commit, ahead and behind, the number of changed files and its branches show.
4. **Given** a remote whose address carries a name and a password or a token, **When** it shows, **Then** it shows without them.
5. **Given** a repository or a workspace, **When** "Calculate Size" is chosen, **Then** the size and the number of files show when the count is done, with when it was, and the portal can be used meanwhile.
6. **Given** everything the program sent to the administration portal in a session, **When** it is searched, **Then** it holds no password, nothing kept of one, no sign-in and no credential of git.

---

### User Story 4 - A hierarchy of files and of logic, committed with git (Priority: P2)

The administrator switches the Explorer from Logical Structure to File System. The same content shows as the data folder has it: a folder per user with the user's `.adp` and its workspaces, and in a workspace the folders of its repositories. The user's `.adp` opens as Text, as every `.adp` does.

The administrator locks a user out. The Commit tool window lists the user's `.adp` as modified. The administrator types a message and commits, and the Git tool window shows the commit in the log of the data folder. A second administrator action, as a new user, is a new file there. Undo takes a change back as it does in the user portal.

**Why this priority**: it is how Peter wants the portal to hold together, and it gives the administrator a history of who was locked out, added and removed. The portal is of use without it, so it comes after the first three.

**Independent Test**: make each kind of change, read the Commit tool window, commit, and ask git in the data folder for its log and for what it tracks.

**Acceptance Scenarios**:

1. **Given** the Explorer, **When** the view is switched, **Then** the Logical Structure shows users, workspaces and repositories by name, and the File System shows the folders and files of the data folder.
2. **Given** a change the administrator made, **When** the Commit tool window is read, **Then** it lists the files that changed, with the states and colours of the user portal.
3. **Given** listed changes, **When** the administrator commits, **Then** the data folder's git has the commit, and the Git tool window shows it.
4. **Given** the data folder's git, **When** it is asked what it tracks, **Then** it tracks the `.adp` files of the portal and of the users, and nothing of a user's repositories, and nothing that authenticates.
5. **Given** a lock-out that is not committed yet, **When** the user tries to sign in, **Then** it is refused: a change holds from the moment it is made, and the commit records it.

---

### User Story 5 - The administration portal on a port of its own (Priority: P2)

The person starts the program and names a port for the administration portal. The console names two addresses. The administration portal answers at `admin` on its port, and the address `admin` on the port of the user portal answers that there is no such page. Without that argument the administration portal takes the first free port after the user portal's; both are on one port only where that is asked for.

**Why this priority**: it lets the administration portal be kept away from where the users come in; on one port everything else works already.

**Independent Test**: start the program both ways and ask each port for the pages and the storage of each portal.

**Acceptance Scenarios**:

1. **Given** no port for the administration portal, **When** the program starts, **Then** the user portal and `admin` answer on one port.
2. **Given** a port for the administration portal, **When** the program starts, **Then** `admin` answers on that port alone, the user portal on its own port alone, and the console names both.
3. **Given** a port that is in use, **When** it is named, **Then** the program says so and does not start.
4. **Given** a sign-in of a user, **When** it is used at the administration portal, **Then** it is refused, and a sign-in of the administrator is refused at the user portal.

---

### User Story 6 - The administration portal in the showcase (Priority: P3)

A visitor of the online showcase opens `admin`. It opens on example data, with no service behind it: the users of the example, their workspaces and repositories, with sizes that are examples. Every action works on that data in the page, and nothing is kept.

**Why this priority**: the showcase is where the concept is shown; the administration portal works without it.

**Independent Test**: open `admin` of the built pages with no program, and do each action of user stories 2 to 4.

**Acceptance Scenarios**:

1. **Given** the showcase, **When** `admin` is opened, **Then** the portal shows example users, workspaces and repositories, with no set-up and no sign-in asked.
2. **Given** the showcase, **When** the user portal is used, **Then** it looks and works as before this feature.

---

### Edge Cases

- The start code is shown again on every start, and the administrator's password is set anew with it from the sign-in of the administration portal, as a user's is today.
- The data folder is gone, or cannot be read, when the program starts: the user portal stays offline, the console says why, and the administration portal says so in the Problems and asks for the folder again.
- A data folder that was set up by an earlier run is chosen at a new set-up: it is taken as it is, with its users.
- Accounts that the computer had before this feature: at the set-up they become users of the data folder, with their passwords and their lists of projects. A project of theirs that is in a folder outside the data folder stays where it is, opens as before, and shows to the administrator as a repository "outside the data folder", whose size is not counted.
- A user's folder that was changed by hand: a workspace or a repository that appeared shows, and a `.adp` that cannot be read is an error in the Problems that names the file, and that user cannot be changed with the tools until it is right.
- A size is asked of a workspace with a hundred thousand files: the portal goes on answering, and the count can be stopped.
- A user is deleted while a size of one of its repositories is counted: the count ends and says nothing.
- Two windows of the administration portal: a change in one shows in the other within two seconds.
- The administrator is the only one of its kind: it is not listed among the users, cannot be locked out and cannot be deleted.
- An email that a user has already is refused for a new user, in words.
- A repository folder that is no repository of git any more: it shows as a folder, and its git details say that it holds no repository.

## Requirements *(mandatory)*

### Functional Requirements

**The address and the port**

- **FR-001** (C1): The administration portal **MUST** be served at the address `admin` of the program.
- **FR-002** (C1): Where nothing else is asked, the administration portal **MUST** be served on a port of its own, so that its pages are of another origin than the user portal's; the person who starts the program **MAY** ask for both on the port of the user portal. (Amended by Peter, 2026-12-06, decision card after the second architecture review; it was: on the port of the user portal.)
- **FR-003** (C1): The person who starts the program **MUST** be able to name a port for the administration portal. The administration portal is then served on that port alone and the user portal on its own port alone, and the console **MUST** name both addresses.
- **FR-004** (C1): What protects the user portal's address today (it answers the computer itself, its own host and its own origin alone) **MUST** hold for the administration portal on either port.

**The first access**

- **FR-005** (C2): While no administrator exists, the administration portal **MUST** show the set-up and nothing else.
- **FR-006** (C2): The set-up **MUST** ask for the administrator's name and password, and both are mandatory: there is no administrator that was not set by a person, and no password that was given out with the program.
- **FR-007** (C2): The set-up **MUST** ask for the start code of the console and refuse without it, as making an account does today. The address the program opens **MUST** carry the code, so that it is filled in.
- **FR-008** (C2): After the set-up the administration portal **MUST** ask for the administrator's name and password before it shows anything. A wrong try is answered as a wrong try of a user is today: with one message for a wrong name and a wrong password, and later each time.
- **FR-009** (C2): The administrator's password **MUST** be settable anew with the start code, from the sign-in of the administration portal.

**The user portal waits**

- **FR-010** (C3): Until the set-up is done, every page of the user portal **MUST** answer with one page that says the portal is not set up yet, and its storage **MUST** refuse every call with the same words.
- **FR-011** (C3): The moment the set-up is done, the user portal **MUST** be open, without the program being started again.
- **FR-012** (C3): Where the data folder cannot be used at a start, the user portal **MUST** stay offline until the administrator has named one that can.

**The data folder**

- **FR-013** (C4): The set-up **MUST** ask for the folder in which the data of all users is kept, offer one, and refuse in words a folder that cannot be used.
- **FR-014** (C4): The data folder **MUST** hold, for each user, one folder with one `.adp` file that has the user's account details and settings, and beside it the user's workspaces, each a folder, and in a workspace the folders of its repositories.
- **FR-015** (C4): The `.adp` files of the data folder **MUST** have the form of spec 096: a kind and a version, an id that stays, and everything a file lists as one self-contained line.
- **FR-016** (C4): A user **MUST** have at least one workspace from the moment it exists. A repository a user clones, and a project a user makes with the wizard without naming another folder, **MUST** go into a workspace of that user.
- **FR-017** (C4): A user **MUST** be able to make, rename and delete workspaces of its own at the user portal, and choose the workspace a clone or a new project goes into. The list of projects **MUST** say which workspace a project is in.
- **FR-018** (C4): What a user reaches through the user portal's list of projects **MUST** be its own workspaces; no user is answered anything of another user's folder.
- **FR-019** (C4): Which folder the data folder is, and what the administrator signs in with, **MUST** be kept in the folders the system has for a program's data, as accounts are today, and in no repository.
- **FR-020** (C4): Accounts and lists of projects that the computer had before this feature **MUST** be taken into the data folder at the set-up, so that every person signs in as before and finds its projects.

**The users**

- **FR-021** (C5): The administrator **MUST** see every user, with its name, its email, its state, when it was made, when it last signed in and how many workspaces and repositories it has.
- **FR-022** (C5): The administrator **MUST** be able to lock a user out. The user's sign-ins **MUST** end at once, a sign-in **MUST** be refused with words that say the account is locked out, and nothing of the user's data changes.
- **FR-023** (C5): The administrator **MUST** be able to unlock a user, who then signs in with the password it had.
- **FR-024** (C5): The administrator **MUST** be able to delete a user, after being asked once more with the user's name and what it has. The account is gone and its sign-ins end. The user's workspaces are deleted only where the administrator asks for that in the same question; otherwise they stay and show as workspaces without a user, which the administrator can delete later.
- **FR-025** (C5): The administrator **MUST** be able to add a user with a name, an email and a password, and to set a user's password. Setting a password ends the user's sign-ins.
- **FR-026** (C5): The administrator **MUST** be able to change a user's name and email, and to end a user's sign-ins without locking it out.
- **FR-027** (C5): A person **MUST** still be able to make an account of its own at the user portal with the start code, as today. Such a user shows to the administrator as every other.
- **FR-028** (C5): The administrator is no user: it **MUST NOT** show among the users, and cannot be locked out or deleted.

**One user**

- **FR-029** (C6): A user **MUST** open with the details of its account: its name, email, id, state, when it was made, when it last signed in, how many sign-ins are open, and its settings that belong to no project.
- **FR-030** (C6): Under a user the administrator **MUST** see its workspaces, and under a workspace its repositories.
- **FR-031** (C6): A repository **MUST** show the details of git: its remotes with their addresses, the branch or tag that is checked out, the last commit with its author, date and subject, how many commits it is ahead and behind, how many files are changed, and its branches.
- **FR-032** (C6): The administrator **MUST** be able to ask for the size of a repository and of a workspace. The answer is the size on disk and the number of files, with when it was counted. It is counted when asked and not before, the portal answers meanwhile, and a count can be stopped.
- **FR-033** (C6): A size that was counted **MUST** stay in view until it is counted again or the program stops, and **MUST NOT** be a change to commit.
- **FR-034** (C6): The administration portal **MUST NOT** be sent, show or write to a file that git tracks: a password, what is kept of a password, a sign-in, a token, a key, or a credential of git, whether git keeps it in a repository's configuration, in a helper or in an address.
- **FR-035** (C6): An address of a remote that carries a name, a password or a token **MUST** show without them.
- **FR-036** (C6): The administrator **MUST** be able to delete a workspace and a repository of a user, after being asked once more.
- **FR-037** (C6): The administration portal **MUST NOT** open the documents of a user's repository: it shows what a repository is and how large, and not what is in its files.

**Built from the tools of the concept**

- **FR-038** (C7): Everything the administration portal shows in its document area **MUST** be a tool as the user portal has them: a kind `adp/admin-<what>` with its version, its icon, its views, its Properties and what its Toolbox offers, listed in `kinds.md`.
- **FR-039** (C7): The tools of the administration portal **MUST** be kept together under `admin/tools`, one folder per kind, in the shape a tool's folder has in the user portal.
- **FR-040** (C7): The administration portal **MUST** have the layout and the tool windows of the user portal's IDE: the title bar, the stripes, the Explorer, the document area with its row of views, the Properties, the Toolbox, the Problems, the Commit and the Git, laid out and moved as there. A tool window that has nothing to show in the administration portal (the Agent) is left out.
- **FR-041** (C7): What the two portals share **MUST** be one piece of code in a common folder that both use, and **MUST NOT** be copied. Moving it there **MUST NOT** change what the user portal shows or does.
- **FR-042** (C7): The administrator's actions **MUST** be reached as the user portal's are: in the menu of an item of the Explorer, in the Properties of what is selected, in the Toolbox for what can be added, and with Undo and Redo for a change that can be taken back. An action that cannot be taken back (deleting data) says so when it asks.
- **FR-043** (C7): The administration portal **MUST** ask a storage for everything it shows, through the one boundary the user portal's pages use, so that it runs on the program and, in the showcase, on example data in the page.

**A hierarchy, committed**

- **FR-044** (C8): The administration portal **MUST** show its content as one hierarchy with the two views of the user portal: Logical Structure (users, workspaces and repositories by name) and File System (the folders and files of the data folder).
- **FR-045** (C8): The data folder **MUST** be a repository of git that the set-up makes where there is none. It tracks the `.adp` files of the portal and of the users. It **MUST NOT** track anything of a user's repositories or anything that authenticates.
- **FR-046** (C8): A change the administrator makes that changes a file **MUST** show in the Commit tool window, and be committed from there with a message, as in the user portal. The Git tool window **MUST** show the log of the data folder.
- **FR-047** (C8): A change **MUST** hold from the moment it is made, committed or not: a user that is locked out is locked out.
- **FR-048** (C8): A commit the administration portal makes **MUST** name the administrator as its author.
- **FR-049** (C8): What a user changes of its own account at the user portal (its name, its settings, a new workspace) **MUST** show in the administration portal as a change of that user's files, which the administrator commits with the rest.

**Everything else**

- **FR-050**: The showcase **MUST** serve the administration portal at `admin` on example data, with no set-up and no sign-in, and every action works on that data in the page.
- **FR-051**: The user portal in the showcase **MUST** look and work as before this feature, held by the comparison with the stable state (spec 096), but for differences that are meant and listed.
- **FR-052**: A person who never used the program **MUST** get from its start to an open user portal with what the console and the pages say alone, with no error on the way: the README says the steps, and a test walks them.
- **FR-053**: The README, `architecture.md` and `kinds.md` of the concept **MUST** say what this feature adds, in the change that adds it.

### Key Entities

- **Administrator**: the one person in charge of a program. A name and a password, set at the first access. No user, and kept outside the data folder.
- **Data folder**: the folder the administrator chose. A repository of git that holds the portal's `.adp`, a folder per user, and nothing that authenticates among what it tracks.
- **User**: a person with an account at the user portal. A name, an email, a state (active or locked out), dates, settings, and workspaces. Its details are its `.adp` in its folder.
- **Workspace**: a named folder of one user that holds repositories. Every user has at least one.
- **Repository**: a clone of git in a workspace, with remotes, branches and a size. Its content is the user's.
- **Size**: how much a repository or a workspace takes on disk and how many files it has, with when it was counted. Counted on request, and no part of a file.
- **Administration tool**: a kind `adp/admin-*` that shows one of the above in the document area, as a tool of the user portal shows a document.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On a computer that never ran the program, a person gets from the start to an open user portal in under three minutes, by what the console and the pages say alone, and no page before the set-up answers anything of a user.
- **SC-002**: A lock-out ends every open sign-in of the user within two seconds, and no sign-in of that user succeeds until it is lifted.
- **SC-003**: In a session that opens every user, workspace and repository and asks for every size, nothing that was sent to the administration portal, and no file the data folder's git tracks, holds a password, what is kept of one, a sign-in or a credential of git. A test plants each and searches for it.
- **SC-004**: The size of a repository of ten thousand files shows within ten seconds, and the portal answers a click within half a second while it is counted.
- **SC-005**: Every change of user stories 2 and 3 that changes a file shows in the Commit tool window within two seconds and is in the data folder's log after the commit, with the administrator as its author.
- **SC-006**: With the administration portal on a port of its own, no request to the user portal's port is answered anything of the administration portal, and the other way around.
- **SC-007**: The user portal in the showcase differs from the stable state in nothing that is not listed as meant.
- **SC-008**: No piece of code that both portals use exists twice: a check of the build refuses a file of the administration portal that repeats one of the user portal.

## Out of Scope

- More than one administrator, roles, and rights per user.
- Limits on how much a user may keep, and reports over time.
- Signing in with single sign-on or a git provider, for the administrator or a user.
- Sending anything to an email address: nothing is sent anywhere, as today.
- Backing the data folder up, moving it to another folder after the set-up, and pushing its git anywhere.
- The administration portal reading or changing the documents of a user's repository.
- Serving either portal to another computer: the program listens on the computer itself, as today.

## Assumptions

- "Workspace" in Peter's words is a named group of one user's repositories, a folder under the user's folder. The program as a whole, which the README calls a workspace today, is called the program from here on, and the README is brought in line.
- "One .adp file for user settings" is read as one `.adp` per user, in that user's folder, so that two changes to two users never touch one file and the File System view has a file per user.
- "Committed to git when changed" is read as the user portal has it: a change shows in the Commit tool window and the administrator commits it with a message. A change holds before it is committed. Committing each change by itself, with no step for the administrator, is the other reading, and is not what is specified.
- What authenticates (what is kept of passwords, the sign-ins) stays out of everything git tracks. Whether it is kept in the system's folders or in a part of the data folder that git does not track is for the plan.
- A person can still make an account of its own with the start code, since the start code already proves the person is at the computer. Taking that away, so that only the administrator adds users, is not asked.
- Folders outside the data folder that a user opened as projects before this feature keep working and are shown to the administrator as outside the data folder. "Open" of any folder of the computer stays at the user portal, since the program still runs on a person's own computer.
- The administrator sees what a repository is, not what is in it. Peter names the account, the workspaces, the repositories, their sizes and their git details, and none of the documents.
- The administration portal leaves out the Agent tool window and the Canvas, which have nothing to show there. Everything else of the IDE's layout is the same.
- The sizes in the showcase are examples.
