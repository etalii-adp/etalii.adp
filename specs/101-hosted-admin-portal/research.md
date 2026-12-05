# Research: An Administration Portal of the Solution IDE Concept, Built From Its Own Tools

What had to be found out before the plan could be written, each with what was decided, why, and what was weighed against it. The paths are in `hosts/_experiments/hosted/` unless they say otherwise. The form of the data folder is in [contracts/data-folder.md](contracts/data-folder.md), what the program answers in [contracts/admin-service.md](contracts/admin-service.md), and what the things are in [data-model.md](data-model.md).

## R1. The data folder is a project in the concept's own form

- **Found**: the program opens a project through `DiskProject` (`workspace/project.ts`), reads its hierarchy a level at a time (`workspace/hierarchy.ts`), writes with a journal and Undo (`workspace/write.ts`), watches the folder (`workspace/watch.ts`) and answers the Solution, Levels, Content, Status, History and Git services from it (`workspace/stores/`). All of it hangs on one object, `Workspace` (`workspace/stores/shared.ts`): a `Server`, the accounts, a catalogue, and `listed`, which says which projects an account has. The one place that asks for a solution at the root is `workspace/project.ts`, where the root's `.adp` is held against `adp/structure-solution`.
- **Decision**: the data folder is a project as `project-format.md` has it, whose root is of the kind `adp/admin-portal`. The program makes a second `Workspace` for the administration portal: a `Server` of its own, accounts that hold the administrator alone, the catalogue of the administration kinds, and a list of projects that is the data folder and nothing else. Every store of the program then serves the administration portal as it serves the user portal, from the same code: the Explorer's two views, a document as Text, the Problems, Undo and Redo, the Commit and the Git tool windows.
- **Why**: FR-038 to FR-049 and Peter's "Keep as much patterns and code logic the same". The hierarchy, the two views, the commit and the history of the administration portal are then not built: they are what a project has.
- **Held**: which kinds a root may have becomes a list of two (`adp/structure-solution`, `adp/admin-portal`), and a project of the user portal is still refused unless its root is a solution.
- **Weighed**: a service of its own that answers users and workspaces as lists, with pages drawn for them. It would repeat the Explorer, the commit and the history for one more kind of content, which is what FR-041 forbids.

## R2. What the data folder holds, and what git tracks of it

- **Decision**: [contracts/data-folder.md](contracts/data-folder.md). `users/` is a level of kind `adp/admin-users`; a user is a folder there with the user's `.adp` (kind `adp/admin-user`), which has the account's details on one line (`account`) and the user's settings on one line (`settings`); a workspace is a folder of the user's with an `.adp` of kind `adp/admin-workspace`; a repository is the folder of its clone in the workspace, and beside it one file `<name>.adp` of kind `adp/admin-repository` that says which folder it is and when it was added. A user that was deleted with its data kept moves, folder and all, to `former/`, a level that shows as "Without a user".
- **Why a workspace and a repository have an `.adp` too**: Peter asks for one `.adp` with the user's settings, and that is the user's `.adp`. A workspace and a repository are elements of the hierarchy with an id that stays and a name, and the form of a project gives every element of a level its `.adp` or its line. Nothing of ours is written into a user's repository: the repository's `.adp` is beside its folder, as a knowledge table is a file beside the others (`stored: '.adp'`).
- **What git tracks**: the `.adp` files. `.gitignore` of the data folder has the lines of every project and one more, `/users/*/*/*/` and `/former/*/*/*/`: the folders in a workspace, which are the clones. A user's repository is never added to the data folder's git, as a file or as a submodule.
- **Weighed**: workspaces and repositories as lines of the user's `.adp` alone. A folder without an `.adp` is no element in the form of a project, so the hierarchy would need a second way of reading for these two, and a user who clones would change the user's `.adp` where now a new file appears.

## R3. Where what authenticates is kept

- **Found**: `accounts.yaml` in the system's data folder has, per account, an id, a name, an email and what scrypt made of the password; `sessions.yaml` has the SHA-256 of each kept sign-in (`workspace/accounts.ts`). Peter's ruling of 2026-12-01: accounts and settings that belong to no project are in the system's folders, never in a repository.
- **Decision**: what authenticates stays where it is, in the system's data folder, and never enters the data folder the administrator chose: `accounts.yaml` (what is kept of each user's password, by the user's id), `sessions.yaml`, and for the administrator `admin/accounts.yaml` and `admin/sessions.yaml` in the same form, read by the same class. `admin.yaml` beside them says which folder the data folder is. What the data folder has of a user is what can be read by anybody who may read the folder: name, email, state, when it was made, and the settings.
- **The two are held together**: the user's `.adp` is where a name, an email and a state are changed; the program brings `accounts.yaml` in line at once, whether the administrator's command, the user's own change or a hand on the file changed it. A user folder whose id no account has cannot sign in until the administrator sets a password; an account whose user folder is gone is shown in the Problems.
- **Why**: FR-019, FR-034, FR-045. A file that is in no repository cannot be committed by mistake, and a data folder that is copied or pushed carries no way in.
- **Weighed**: a part of the data folder that git ignores. One `git add -f`, or a copy of the folder, would take the passwords along.

## R4. The administrator signs in as a user does

- **Decision**: the administrator is one account of a second `Accounts`, kept under `admin/` of the system's data folder. `Accounts` learns one thing: what a sign-in name must look like is given to it (an email for users, any name without a space at its ends for the administrator). The wait after a wrong try, the one message for a wrong name and a wrong password, the kept sign-in and the start code are the class's, unchanged. A sign-in of one `Accounts` is nothing to the other, which is FR-008 and the fourth scenario of user story 5.
- **Weighed**: a flag "administrator" on a user account. Then the administrator would be a user, would show among the users and could be locked out (FR-028), and one stolen sign-in of the user portal would be one of the administration portal.

## R5. One port or two

- **Found**: `workspace/http.ts` listens on `127.0.0.1`, answers a request only for its own host and lets a WebSocket in only from its own origin, at the path `/storage`.
- **Decision**: `listen` takes what it serves as a list of portals, each with the pages it answers, the path of its storage and what attaches a connection. The user portal answers every page but those under `admin/`, and its storage is `/storage`; the administration portal answers the pages under `admin/` and what they load (`common/`, the chunks, the tools' style sheet), and its storage is `/admin/storage`. Without `--admin-port` both are given to one listener; with it each gets a listener of its own, with the same checks of host and origin. On its own port the user portal answers `admin/` as a page that is not there.
- **Why**: FR-001 to FR-004, SC-006.

## R6. The user portal waits

- **Decision**: while `admin.yaml` names no data folder that can be used, the user portal's listener answers every page with one page, `offline/index.html` ("This portal is not set up yet"), with the status 503, and its storage refuses every call with the reason `not-set-up` before a handler runs (`allow` of `serveOn`, which already refuses a call nobody signed in for). The set-up ends with one assignment in the program, so the user portal is open without a restart (FR-011). The address the program opens while it is not set up is `admin/#code=…`, and the banner says "Set up" in place of "Open".
- **The tests of the user portal**: every test that starts the program starts it set up, through one helper (`test/support/set-up.mjs`) that writes what a set-up writes. The set-up itself has tests of its own.

## R7. The set-up

- **Decision**: the page `admin/` shows one of three things by what `Admin.Read` answers: the set-up (no administrator, or no usable data folder), the sign-in, or the portal. The set-up asks for the name, the password twice, the start code (filled from the address) and the folder, which is offered as `<the system's data folder>/data` and typed as a path, as "Open" of the projects page types a folder. `Admin.SetUp` checks the start code first, then the folder: a folder that is not there is made; an empty folder is taken; a folder that holds a data folder (its root `.adp` is of `adp/admin-portal`) is taken as it is; anything else is refused in words. Then it makes the administrator, writes the data folder's files, makes its git repository with a first commit ("Set up the data folder", by the administrator), takes the accounts of the computer in (R8), and opens the user portal.
- **The forms** are the login page's (`src/login/`): what both use (the card, the fields, the start-code field, the words of a refusal) moves to `src/common/sign-in/`.

## R8. Accounts the computer had before

- **Decision**: at the set-up every account of `accounts.yaml` gets a user folder with a workspace "Default", and its settings move from the system's settings folder into its `.adp`. Its list of projects stays as it is: a project in a folder outside the data folder is listed as before, and the administrator sees it under the user as a repository whose `.adp` in the workspace "Default" says `outside: <path>`, with no size. Nothing of a person's existing clone is moved.
- **Why**: FR-020. Moving a clone a person works in would break every terminal and editor that has it open.

## R9. Workspaces at the user portal

- **Found**: the list of projects is per account (`workspace/stores/projects.ts`, `projects.yaml` under the system's data folder), and "Clone Repository" and the wizard ask for a folder, offering one under the person's home folder.
- **Decision**: the Projects service gets the workspaces of who is signed in (`workspaces` of the snapshot, `CreateWorkspace`, `RenameWorkspace`, `DeleteWorkspace`), a `workspace` on a project, and a `workspace` on `Clone` and `Create`. The folder that is offered for a clone and a new project is the one in the chosen workspace; another folder can still be typed. The projects page groups its projects by workspace, with the workspace's name as a header that has the three commands. A workspace that holds a repository is deleted only after the page asked once more.
- **In the showcase** the example has one workspace per example user, so the projects page shows one header more. That is a meant difference, listed in `test/golden/allowed.json` (FR-051).

## R10. The shell both portals use

- **Found**: the IDE page's modules (`src/ide/`) are written once per page: `storage.ts`, `state.ts` and `repaint.ts` each hold one state. `main.ts` mounts the parts. The document area finds the view of a kind through the gathering modules of `src/tools/adp/`.
- **Decision**: everything of `src/ide/` but its `index.html` and `main.ts` moves to `src/common/ide/`, with no change but the paths of its imports, in a pull request that holds nothing else and is agreed in time with the thread that works on the tools. `src/ide/main.ts` and `src/admin/main.ts` are the two pages that use it. What differs is said once by the page, in `src/common/ide/portal.ts`: the storage's path, which tool windows there are (no Agent in the administration portal), whether a level has a canvas (none there), the tools' views it draws with, and the menus of the title bar that are of projects.
- **The tools**: `src/admin/tools/<kind>/` holds each administration kind in the shape of a tool's folder, and `src/admin/tools/tools-*.ts` gather them as `src/tools/adp/tools-*.ts` gather the others. A page hands its gathered views to the shell; the catalogue of a portal is built from its gathered kinds. The administration portal draws with its own tools and with the shared ones a level and a text need (`contents`, `code`, `diff`).
- **Why**: FR-039 to FR-041, SC-008.
- **Weighed**: leaving `src/ide/` where it is and importing it from `src/admin/`. Peter asks that shared code moves to a common folder.

## R11. What the administrator does, and how it is undone

- **Decision**: what changes a file of the data folder and can be taken back is a command of the project's history, as every change of the user portal is: locking out and unlocking, a name, an email, adding a user (its folder and `.adp`), and deleting a user with its data kept (a move to `former/`). They show in the Commit tool window and are undone with Undo. What cannot be taken back asks once more, says so, and is no command of the history: deleting a user with its data, deleting a workspace, a repository or a former user, and setting a password. Ending sign-ins changes no file.
- **Where they are reached**: the menu of an item in the Explorer, the Properties of what is selected (the state as a choice, the name and the email as fields), the Toolbox of "Users" ("User"), and the title bar's menu "Users". A dialog (`src/common/popups.ts`) asks for what "New User…", "Set Password…" and "Delete…" need.
- **A lock-out holds at once** (FR-047): the command writes the `.adp` and tells the accounts in the same step; the user's sign-ins end and its connections are told that they are signed out, which the pages already answer by going to the sign-in.

## R12. Sizes

- **Decision**: a size is counted by walking the folder with `opendir` and `lstat`, adding what each file takes on disk (`blocks × 512`, or its length where a system gives no blocks) and counting files, without following a link and counting a hard-linked file once. It runs in turns of a few hundred entries so that the program goes on answering, tells the pages how far it is twice a second, can be stopped, and is kept in memory by the item's id until the program stops (FR-032, FR-033). A workspace's size is one walk of its folder, not the sum of its repositories. `.git` counts: it is what the repository takes.
- **Weighed**: `du`. It is not on Windows.

## R13. The details of git, without what authenticates

- **Decision**: the program asks git for exactly what is shown and nothing else: `remote` (names), `remote get-url` for fetch and push, `symbolic-ref` or `describe` for what is checked out, `log -1` for the last commit, `rev-list --left-right --count` for ahead and behind, `status --porcelain` counted, and `for-each-ref` for the branches. It never reads `.git/config` as text, never runs `git config --list` or `credential`, and passes every address through one function that takes the user name, the password and a token out of it (`https://user:token@host/path` shows as `https://host/path`; an address of ssh keeps its `git@`, which is no secret). `workspace/git/run.ts` runs git, as for everything else.
- **The test of SC-003** plants a token in the address of a remote, a `credential.helper` and an `http.extraheader` in the repository's configuration, and a password in `accounts.yaml`, opens everything, asks for every size, and searches every byte the administration portal's connection carried and every file `git ls-files` names in the data folder.

## R14. The showcase

- **Decision**: the administration portal in the showcase runs on the storage in the page, as every page does, started from an example data folder kept as real files in `examples/administration/` (five users, their workspaces and repository files) and from `src/storage/backends/_example/admin.yaml` for what no file has: the last sign-ins, the sizes, the details of git. The in-page `Server` answers the Admin service from that seed. It asks for no set-up and no sign-in. The example names no real person and no address that exists.

## R15. What a new person meets

- **Decision**: the README's "Start a real workspace" gets the set-up as its steps 3 and 4, and `test/e2e/first-run.mjs` walks them from an empty computer to an open project by what the console and the pages say alone, failing on any error of a page or the console (FR-052, SC-001). The record of each step says how a new person starts, as the record of spec 100 does.
