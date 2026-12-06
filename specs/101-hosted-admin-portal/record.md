# Record: what was built, shown and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `hosts/_experiments/hosted/` unless it starts with `specs/`. Runs named here were made on 5 and 6 December 2026 in a cloud container with 4 cores, Node.js 22 and git 2.43, and by the Build workflow on every pull request.

## 1. The pull requests

| Phase | Pull requests | What they brought |
| --- | --- | --- |
| 1 | 1007 | The set-up, the user portal closed until then, `--admin-port` |
| 2 | 1008 | The data folder as a git repository, the five `admin-*` kinds, a user's settings in its `.adp` |
| 3 | 1009 | Workspaces at the user portal |
| 4 | 1016, 1017 | What the IDE page is made of moved to `src/common/ide/`; the administration portal on that shell |
| 5 | 1010, 1011, 1019 | The data folder as the portal's one project, the calls of `Admin`, the users as a table and a form, the administrator's actions |
| 6 | 1010, 1011, 1020 | Sizes and the details of git, a workspace as a table and a repository as a form, "Delete…" |
| 7 | 1021 and the one this record is in | The example data folder and the administration portal of the showcase; the documents, the first-run walk and this record |

Every pull request from 1009 on was merged with all its checks green. 1008 merged before its check had finished and broke two tests of `test/e2e/git.mjs`, which the next pull request repaired; since then a pull request is merged only once every check has passed.

## 2. Every requirement and success criterion, traced

The specification has fifty-three requirements and eight success criteria. The table names for each a file and a string of that file that holds it: a test by its title, or a line of one. It is written by a script that takes the ids from the specification, refuses a row too many or too few, and looks every string up in its file, so a row cannot name what does not exist.

Three rows were read back to what they name, to see that the string is this requirement's.

- **FR-029** asks that a user opens with its account's details, the open sign-ins among them. The test of `test/e2e/admin.mjs` that is named opens the user's form with a user signed in in a second browser and waits for `#au-open` to say `1`; `test/unit/admin-user-calls.test.ts` holds the same of the call (`openSignIns`).
- **FR-046** names two tool windows. The test of `test/e2e/admin.mjs` that is named reads the Commit tool window and the commit as git has it, and not the Git tool window. The log in the Git tool window is read by the walk of the showcase (`test/e2e/admin-showcase-walk.mjs`: the panel `git` holds the message of the commit just made). On the program the log of the data folder is answered by the same store as every project's (`test/unit/admin-project.test.ts`, "the stores of a project answer for it").
- **FR-044** names two views. The line that is named chooses the logical one; the line before it in the same test chooses `files`, and each is read for its rows.

| Requirement | Held by |
| --- | --- |
| FR-001 | `test/unit/program.test.ts`: `one listener serves both portals, or each has its own, and neither answers what is the other` |
| FR-002 | `test/unit/program.test.ts`: `one listener serves both portals, or each has its own, and neither answers what is the other`, and `started, it says where it is…` (the administration portal is of another origin by default; amended 2026-12-06, PR 1048) |
| FR-003 | `test/e2e/set-up.mjs`: `on two ports each portal answers its own alone, and a sign-in of one is refused at the other` |
| FR-004 | `test/unit/program.test.ts`: `a host and an origin are its own only when they name its address and its port` |
| FR-005 | `test/unit/admin-service.test.ts`: `before the set-up the administration portal answers the set-up alone, and it needs the start code` |
| FR-006 | `test/e2e/set-up.mjs`: `the set-up: the code from the address, what is refused in words, and then the portal is set up` |
| FR-007 | `test/e2e/set-up.mjs`: `equal(await page.inputValue('#su-code'), program.startCode, 'the start code in its field');` |
| FR-008 | `test/e2e/set-up.mjs`: `a second start asks the administrator to sign in, and a new password takes the start code` |
| FR-009 | `test/unit/admin-service.test.ts`: `the administrator signs in with the name and the password, signs out, and sets a new password with the code` |
| FR-010 | `test/e2e/set-up.mjs`: `a program that was never set up says where it is set up, and its user portal answers nothing else` |
| FR-011 | `test/unit/admin-service.test.ts`: `until the set-up is done the user portal refuses every call, and then answers without a restart` |
| FR-012 | `test/unit/admin-setup.test.ts`: `a data folder that is gone closes the user portal until another is named` |
| FR-013 | `test/unit/admin-setup.test.ts`: `a folder can hold the data of all users when it is not there, empty, or a data folder already` |
| FR-014 | `test/unit/admin-data-folder.test.ts`: `a user that is added is a folder with the account in its .adp and a workspace Default, each one new line of its parent` |
| FR-015 | `test/unit/admin-tools.test.ts`: `the schemas take the folder contract` |
| FR-016 | `test/unit/real-workspaces.test.ts`: `who signs in has the workspace Default, and a new project and a clone with no folder named are made in it, each with its repository file` |
| FR-017 | `test/e2e/clone.mjs`: `a workspace is made from the project overview and a repository is cloned into it, with its repository file; it is renamed, and deleted with what it holds` |
| FR-018 | `test/unit/real-workspaces.test.ts`: `no call answers or changes a workspace of another user`, `nobody opens, makes a project in, clones into or clones from a folder of another user by its path (FR-018)`, `a link of a project reads no folder of another user of the data folder` |
| FR-019 | `test/unit/admin-setup.test.ts`: `the set-up makes the administrator and the data folder together, and a later start finds both` |
| FR-020 | `test/unit/admin-users.test.ts`: `at the set-up what the computer had is taken in: every account a folder, its settings, and its projects as repositories outside` |
| FR-021 | `test/e2e/admin.mjs`: `"Users" is a table of every user with what is known of it, searched beside the breadcrumbs` |
| FR-022 | `test/unit/admin-users.test.ts`: `a locked account is refused in words that name the lock-out, its sign-ins end, and it is let in again` |
| FR-023 | `test/unit/admin-users.test.ts`: `a locked account is refused in words that name the lock-out, its sign-ins end, and it is let in again` |
| FR-024 | `test/unit/admin-user-calls.test.ts`: `a user is deleted with its data kept, which Undo takes back, or with its data, which nothing takes back` |
| FR-025 | `test/unit/admin-user-calls.test.ts`: `a new user has its folder and its first workspace, signs in at the user portal, and is taken back with Undo` |
| FR-026 | `test/unit/admin-user-calls.test.ts`: `a name and an email are the account at once, and a lock-out ends the sign-ins before anything is committed` |
| FR-027 | `test/unit/admin-users.test.ts`: `an account that is made gets its folder, and what the folder says of its name and email is the account at once` |
| FR-028 | `test/unit/admin-user-calls.test.ts`: `a password is set, sign-ins are ended, and the administrator is no user` |
| FR-029 | `test/e2e/admin.mjs`: `the administrator adds, locks out, unlocks and deletes a user, and sets a password, from the menus` |
| FR-030 | `test/unit/admin-project.test.ts`: `the administration portal lists the data folder as its one project, with its own kinds, and the stores of a project answer for it` |
| FR-031 | `test/unit/admin-repository.test.ts`: `a repository says its remotes, what is checked out, its last commit, ahead and behind, its changed files and its branches` |
| FR-032 | `test/unit/admin-data-calls.test.ts`: `a size is counted when it is asked for, told as it goes, kept in no file, and stopped on request` |
| FR-033 | `test/unit/admin-data-calls.test.ts`: `a size is counted when it is asked for, told as it goes, kept in no file, and stopped on request` |
| FR-034 | `test/safety/admin-secrets.mjs`: `every byte the program sent over the administrator's connection` |
| FR-035 | `test/unit/admin-repository.test.ts`: `an address shows without the name, the password and the token it carries` |
| FR-036 | `test/unit/admin-data-calls.test.ts`: `a repository, a workspace and a user that was deleted are deleted for good, and the last workspace of a user stays` |
| FR-037 | `test/unit/admin-project.test.ts`: `a repository shows as its file, and nothing below a folder in a workspace is read, listed or answered` |
| FR-038 | `test/unit/kinds.test.ts`: `kinds.md lists every kind of the catalogue as the catalogue has it` |
| FR-039 | `test/unit/admin-tools.test.ts`: `the administration portal has five kinds, each a folder with what its tool says of it, and no folder is of another` |
| FR-040 | `test/e2e/admin.mjs`: `the data folder shows in the layout of the IDE page, without the Agent and without a canvas` |
| FR-041 | `test/unit/checks.test.ts`: `no file of the administration portal is a copy of a file of the user portal` |
| FR-042 | `test/e2e/admin.mjs`: `the administrator adds, locks out, unlocks and deletes a user, and sets a password, from the menus` |
| FR-043 | `test/unit/admin-in-page.test.ts`: `the showcase opens on the example data folder, set up and signed in, with what is known of its five users` |
| FR-044 | `test/e2e/admin.mjs`: `await page.selectOption('#p-mode', 'logical');` |
| FR-045 | `test/unit/admin-data-folder.test.ts`: `a data folder that is made holds its root, the two files of git and the users, in a repository of its own with one commit` |
| FR-046 | `test/e2e/admin.mjs`: `a name changed in the Properties is a change until the administrator commits it, and Undo takes it back` |
| FR-047 | `test/unit/admin-user-calls.test.ts`: `a name and an email are the account at once, and a lock-out ends the sign-ins before anything is committed` |
| FR-048 | `test/unit/admin-project.test.ts`: `a change of the data folder is committed in the administrator’s name, whoever git says the person at the computer is` |
| FR-049 | `test/e2e/admin.mjs`: `what a user changes of its own at the user portal is a change here` |
| FR-050 | `test/e2e/run.mjs`: `admin: the administration portal opens on the example data folder with no set-up and no sign-in, and its two views, a lock-out, a new user, a size and a commit work on the storage in the page` |
| FR-051 | `test/e2e/diff.mjs`: `allowed` |
| FR-052 | `test/e2e/set-up.mjs`: `from an empty computer to an open project, by what the console and the pages say alone, in under three minutes` |
| FR-053 | `architecture.md`: `### The administration portal` |
| SC-001 | `test/e2e/set-up.mjs`: `assert(took < 180_000` |
| SC-002 | `test/e2e/admin.mjs`: `await theirs.waitForURL(/\/login\//, { timeout: SOON });` |
| SC-003 | `test/safety/admin-secrets.mjs`: `const secrets = { ...planted, ...held, "the administrator's password": ADMIN.password };` |
| SC-004 | `test/unit/admin-sizes.test.ts`: `ten thousand files are counted within ten seconds, the program answers within half a second meanwhile, and it is told how far it is` |
| SC-005 | `test/e2e/admin.mjs`: `'the commit as git reads it'` |
| SC-006 | `test/e2e/set-up.mjs`: `on two ports each portal answers its own alone, and a sign-in of one is refused at the other` |
| SC-007 | `test/e2e/diff.mjs`: `allowed` |
| SC-008 | `test/unit/checks.test.ts`: `no file of the administration portal is a copy of a file of the user portal` |

What a row does not say:

- **FR-018 was repaired after the feature** (the architecture review's recommendation 1, which the owner asked for on 6 December 2026). The review of 5 December 2026 found that an account could open and change a project of another account by typing the path of its folder, and that "Clone Repository" took another account's repository as a local path. Now "Open", the New Project wizard and "Clone Repository" take a folder of the data folder only where it is in one of the caller's own workspaces, however it is named (a path, a `file://` address, a way round through `..`), a link reads no folder of another person's in the data folder (`workspace/stores/projects.ts`, `confinedLink` in `workspace/service.ts`), and nothing is said of what such a folder holds. A folder outside the data folder is taken as before, as the Assumptions say.
- **FR-042 holds but for the Toolbox.** The administrator's actions are in the menu of an item of the Explorer, in the menu "Users" of the title bar, in the Properties (the name, the email, the state, "Calculate Size") and under Undo and Redo. The Toolbox tool window is there and offers nothing: "New User…" is in the two menus.
- **FR-051 and SC-007** are held by a run and not by a test's title: `node test/e2e/record.mjs dist test/out/after.json` and `node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json`, which the Build workflow runs for every pull request. On the head of pull request 1021 it says "0 differences". The header per workspace on the project overview (phase 3) is the one difference this feature meant, and is a line of `test/golden/allowed.json`.

## 3. How a person who is new starts

Walked by `test/e2e/set-up.mjs`, "from an empty computer to an open project, by what the console and the pages say alone, in under three minutes", which takes 2.3 seconds on a program with empty folders and fails on any error of a page and on a line of the console that names an error.

1. `npm run workspace` writes `Set up` with one address and the start code, and opens the browser there. Nothing else is asked for in the console.
2. The set-up has four fields. The start code is filled in from the address and the data folder is offered, so a person types a name and a password twice. What is refused is said under the fields in words: two passwords that differ, a wrong code, a name with a space, a folder that holds other files, a file.
3. "Set Up" shows the administration portal, which is the data folder in the layout of the IDE. Its File menu has "Open User Portal", which leads to the sign-in with the start code carried along.
4. "Create Account" asks for a name, an email and a password. The project overview that follows offers "Clone Repository", in which only the address is typed: the folder is one of the person's workspace and is named by the dialog.
5. The clone's project opens in the IDE.

One hurdle was found on the way and taken out. The first version of the administration portal showed a step "This portal is set up" with a link after the set-up, which said nothing a person needed: the shell opens at once since pull request 1017. The start code is typed nowhere on the way: the address of the console carries it to the set-up, and "Open User Portal" to the first account.

One thing a new person can still trip over: with `--admin-port` the user portal's address answers nothing under `admin/`, as asked (SC-006). The console names both addresses.

## 4. Where the phases differ from their tasks

- **T011, T022 and T056** name `test/e2e/first-run.mjs`. The walk is `test/e2e/set-up.mjs`: `test/start/first-run.mjs` existed already (spec 096, a run by hand with a person's own git), and two files of one name would have been taken for each other.
- **T024**: no call deletes a project, so "Delete" of a project in a workspace is not there. A workspace is deleted with what it holds, where the person says so.
- **T026**: Identity has no call that renames a person, so "what a user changes of its own" (FR-049) is tested with a setting.
- **T046, T047**: the data folder names a repository by its folder (`web-shop`) and not by the name of the project in it, because nothing in a repository is read (FR-037).
- **T047**: the first version changed `views.ts` and `document-area.ts` of the shell so that a document with no tool shows a form, which broke a pipeline's table of files in the user portal (`test/e2e/clone.mjs`, found by the Build workflow). It was taken back: the repository kind names a tool of its own instead, and nothing of the shell differs.
- **T051**: "Stop" of a count is not walked in a browser on the program, where a count of a test's repository ends before a click reaches it. It is held by `test/unit/admin-sizes.test.ts` and `admin-data-calls.test.ts`, and walked in the showcase, whose counts take as long as the example says.
- **T040, T049**: in the showcase a password that is set is kept nowhere, as nothing of the showcase is; the call answers as the program's does. An account is kept as the document of the user's item, so that Undo brings back a state, an email and a name alike.
- **T052**: the example data folder was written by the program once and its dates were then fixed by hand, so that the showcase is the same on every day. `test/unit/admin-examples.test.ts` holds it to the contract of the data folder.

## 5. What the tests found

- The table of a workspace scrolled sideways in a window 1280 wide: the last commit and the name of a branch are cut with an ellipsis and say the whole in their title, and "Calculate Size" is a button in the cell of the size.
- The window keeps the way an item was last shown in for the account, across tests: a walk chooses the view it reads.
- A unit test name that matches no file makes `test/unit/run.mjs` run every file under `test/`, scratch scripts included. One rewrote the example data folder that way. No script is kept under `test/out/`.

## 6. The run on Windows (T058)

Two runs were made on the owner's computer (Windows 11) on 6 December 2026.

The owner's own, at develop after pull request 1023: `npm run check` passed, and `npm test` stopped at the unit tests with some of them red. Which ones was not written down.

A full run of every command, made for spec 102 at develop `ab3a55d2` and written out in [its record](../102-hosted-scribbles-collaborate/record.md), section 3. Of what it found, this is the administration portal's or was taken up with it:

| Found | Cause | What was done |
| --- | --- | --- |
| `test/unit/real-workspaces.test.ts`, "a link of a project reads no folder of another user of the data folder", fails every time | The test wrote its folders as `/data/users/…`. The program compares a folder with the data folder as the system writes paths, with a drive and backslashes on Windows, which is what it is handed there; the test's paths were of no system the test ran on | The test writes its paths with `resolve` and `join`. The program is unchanged |
| 37 unit tests: "Unreachable: The storage does not answer." | With eight test files at once the calls of a test that start git took longer than the five seconds the tests' own connection waited (`test/unit/program.ts`). Alone, the same files pass. No timeout of the program is involved: the connection is the test's | The tests' connection waits thirty seconds. A call that never answers still fails, later |
| `test/unit/program.test.ts`, "one listener serves both portals…": "socket hang up", once | The test asked its pages over connections Node keeps open. A listener that closes ends them, and the next listener can get the same port, so a request could go out on a connection that was just ended. This is the likely cause; it was not made to happen on purpose | Every request of the test opens a connection of its own |
| `test/e2e/admin.mjs`: "1 where 2 was expected … within 2000 ms" | The walk gave the commit itself two seconds. SC-005 asks that a change shows in the Commit tool window within two seconds, and that the commit is in the log afterwards; it sets no time for git's commit, which is a few starts of git and slower on Windows | The commit is waited for up to fifteen seconds. Every wait that SC-005 or SC-002 names stays at two seconds |
| `test/e2e/git.mjs`: 10 of 16 fail on waits of one second for what `git status` says | Not the administration portal's: the waits are spec 096's (a change in a terminal shows within a second), on a computer where git starts three times slower than on Linux | Nothing here. Whether the second holds on Windows is a question of spec 096 for the owner |

None of the three repairs could be seen failing first in the cloud, where the tests passed before and pass after: they are held by the next run on Windows. T058 stays open until that run.

A confirming run at develop `a4eb0a5` (after pull request 1040): 904 unit tests pass and 3 fail, `test/e2e/set-up.mjs` passes, and `test/e2e/admin.mjs` fails five times of five at "the change of the other window in Commit, within 2000 ms", measured at 2.1 to 2.3 seconds each time. Two of the three unit tests were connections of three more test files with a wait of five seconds of their own (pull request 1041); the third, of the watcher of git's own folder, passes alone.

The 2.1 seconds are SC-005 not met on Windows, and the cause is the program's, not the test's: for one change in another window git was started about thirty times, one after the other, and a start of git takes about 70 ms there (22 ms on Linux). Every read of the state of a repository started git five times (where the repository is, the changes, what is ignored, the branches and tags, the last commit's message), and one change was followed by four such reads (the command, the paths git named, each window's own calls, the watcher of git's own folder) and by each window reading the commit it shows again. The same is behind the ten failures of `test/e2e/git.mjs`. The owner chose to have the program start git less, as an IDE does (6 December 2026), over longer waits in the tests. What was changed, in `workspace/git/status.ts`, `run.ts` and `log.ts` and held by `test/unit/real-git-starts.test.ts`, which counts the starts:

- A read of a repository in which git did nothing starts git once: one `status` says the changes and what is ignored, where the repository is is asked once, the branches and tags are asked again only when the files git keeps them in say something else, and the message of the commit that is checked out only when another commit is.
- The watcher of git's own folder, and the calls that only read (a commit, a difference, a file's history, the lines' commits, a comparison, what a push would send), ask git only where git's own files (HEAD, the index, the branches and tags, what an operation leaves) say that git did something since the last read began. The paths git named are not a reason to ask git again.
- A commit that is read by its whole hash is read once; the branches that have it are asked every time.

What the program shows is the same; `test/e2e/git.mjs`, `admin.mjs`, `clone.mjs` and `set-up.mjs` pass on Linux before and after.

Two runs on the owner's computer followed, of pull request 1044. That afternoon a start of git took 200 to 460 ms there, as the trace says (`ADP_GIT_TRACE` names a file every start of git and what the watcher heard is written to), not the 70 ms measured earlier.

| Run | Unit tests | `test/e2e/admin.mjs` | `test/e2e/git.mjs` |
| --- | --- | --- | --- |
| At `80fa4af` | With real git 116 of 117: the new test of the starts counted one `status` too many, because a read takes longer there than the watcher settles and the second hint asked for another. The others 794 pass, none fails | Five runs: "a name changed in the Properties…", which failed five times of five before, passes five times of five. "a workspace is the table of its repositories…" fails five of five at "the last commit, with who made it and when, within 2000 ms": ten starts of git one after the other for each repository | 12 of 16 pass, where 6 did |
| At `82e0742` | The tests of the starts pass, 4 of 4 | Three runs, all five tests pass each time | The four that failed, each alone: "what git did in a terminal shows…" passes; three fail |

What the first run found was repaired before the second: who asks for the state while it is read waits for that read and then looks at git's files, and the administration portal asks git for a repository's details at the same time where one answer does not wait for another (`workspace/admin/repository.ts`). From the traces of the second run, a command of the program now reads the state once after what it did, where the files it touched and the command each asked for a read one after the other (`WatchedRoot.settled`).

SC-005 and SC-002 hold on Windows in these runs: every wait of two seconds of `test/e2e/admin.mjs` is met, three times of three. That is the run T058 asks for, and T058 is ticked with it: pull request 1044 merged as `2e951da`. `npm test` as a whole is not green on Windows while the three waits of spec 096 below are not met.

A third run was made with the computer otherwise idle, at develop `8f229ee`, to see whether the slow starts were load. They are not: a bare `git --version` takes 140 ms there and a `status` of the test's project 280 ms (median of 363). `test/e2e/admin.mjs` passes twice, all five tests. `test/e2e/git.mjs` fails 5 of 16: the waits of one second after a rollback, an unshelve and an added line of `.gitignore`, and the messages "Pushed … commits" and "Checked out features/one" within eight seconds. The traces say why, and two causes were the program's: a read that was asked for while one went on held back what the first one had read until the second was there (the files a command wrote ask while the command's own read goes on), and a link to a branch its repository does not have asked the remote again on every read, four links at half a second each after an update. Both are repaired (`WatchedRoot.refresh`, `Links.treeOf`); what a rollback of an added file still costs is four starts of git one after the other, about a second there.

A fourth run, of those repairs (pull request 1051, at `7b7bc5d`): the tests of the starts and of the links pass, `test/e2e/admin.mjs` passes, and `test/e2e/git.mjs` fails 3 of 16, each again when run alone: "the Commit part after the added file was rolled back, within 1000 ms", "the Shelf tab after a shelved change came back whole, within 1000 ms" and "Pushed 2 commits to origin/main" within eight seconds. The first two are commands that start git four or more times one after the other (the state before, what the command does in two starts, the state after), at 210 to 330 ms each there: they cannot show within a second on that computer whatever the program keeps. The third is a push that is rejected, an update with a fetch and a rebase, and a second push, with the reads between them; where its eight seconds go was not followed to the end. The walk went from ten failures to three over the four runs.

Three waits of `test/e2e/git.mjs` are still not met there, and they are spec 096's, not this specification's: "the Commit part after the added file was rolled back, within 1000 ms" and "A file that was added to .gitignore shows as ignored, within 1000 ms", where a command is a read before it, one or two starts of git of its own and a read after it, at a quarter of a second each; and "Pushed 2 commits to origin/main" within eight seconds, after an update whose fetches took half a second to a second each. The read before a command stays: a command acts on the files as they are at that moment, also where nobody said yet that one changed, and three unit tests hold that.

**What was decided about the three, 2026-12-06.** Peter chose "Allow 2 s where git starts slowly". Spec 096 stated no time for a git action: its SC-005, one second, is about what the Explorer adds, renames, moves and deletes, and the one second of `test/e2e/git.mjs` was the walk's own. SC-017 of spec 096 now states two seconds for what a git action changed, and the walk waits that long. A fifth run, of the walk with these waits at `b513dc2` (a start of git 145 ms, the median of twenty): `test/e2e/git.mjs` passes 16 of 16 twice, and the third time 15 of 16. Every wait of two seconds is met in all three, and so is the message of the push. The one failure is of another kind and was not seen before: "Conflicts" after a merge that stopped showed `release-notes.md` with neither side named for the four seconds the walk waits, where the other two files had theirs. Its cause is not looked for yet.

The push was followed to its end in the trace of the fourth run (`ADP_GIT_TRACE`). From the click on "Push" to the message "Pushed 2 commits to origin/main" the program starts git about forty-five times, because that one click is a push the remote refuses, a fetch that says why, "Update Project" with a fetch and a rebase, the links of the project asked what their remote has, and the push again, with the state read after each and the commit shown in the log read anew. No start is wasted twice over: the three fetches are 0.75, 0.9 and 1.2 s, the rebase 0.5 s, and every other start 0.22 to 0.48 s, which adds to between nine and ten seconds where the walk waited eight. The walk now gives this one message, and the one before it that is made the same way, twenty seconds (`AFTER_AN_UPDATE`); no criterion states a time for it. Two starts could still go: the fetch of "Update Project" straight after the fetch of the refused push, and the links of one clone asked for their branches once and not once each. Neither is done: the first would let an update skip asking the remote, which is what it is for.

The record of spec 096 has the same computer starting a process in 22 ms after a restart and in 87 ms with the virus scanner busy (its section 2); on 6 December it was 73 ms in the morning and 140 to 460 ms in the afternoon, idle. `test/e2e/git.mjs` passed there 16 of 16 on 4 December. The state of the computer, not the program, is what changed between those days.

**The row of "Conflicts" without its sides, 2026-12-06.** Peter chose "Look for the cause". The dialog asked what each side did to the files that were in conflict at the moment it opened, and was drawn again only by itself; drawn again, it listed the files in conflict as they were by then. A file the page heard of after the dialog opened was so a row nobody asked the sides of, and a read that was refused was dropped the same way. The open dialog now shows the files in conflict whenever the page is drawn again, asks for the sides of each it has not read, and closes where none is left (etalii.adp.ide.plicea pull request 4, `src/common/ide/tools/merge.ts`; the walk brings a file back into conflict from a terminal while the dialog is open, and failed before the change). That this is what happened on Windows is read from what the dialog showed, not measured: it did not happen in 26 runs on Linux, and why the page there knew of two files before the third is not followed.

## 7. Changes after the record

- **FR-002, 2026-12-06** (PR 1048, the second architecture review's recommendation 2, chosen by Peter on a decision card): the administration portal listens on a port of its own by default, the first free one after the user portal's, so that a script of a page of the user portal can neither read the administrator's sign-in nor call the administration portal as the administrator. `--admin-on-user-port` puts both on one port, as before.
