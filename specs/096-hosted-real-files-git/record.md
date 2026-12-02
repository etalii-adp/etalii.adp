# Record: what was run, and what shows each requirement

What the tasks T080, T081 and T082 of [tasks.md](tasks.md) ask to be noted. Every path is from `hosts/_experiments/hosted/` unless it starts with `specs/`.

## 1. The instructions, followed from a computer that never ran it (T080)

The instructions are `README.md`, "Start a real workspace". `test/start/first-run.mjs` follows them: in a folder of its own it clones the repository, types the command of the instructions into the shell a person of that system types it into (PowerShell on Windows, `sh` on macOS and Linux), with the folders of the system pointed at that folder, so that the program finds no account, no project, no build and nothing npm kept. In a browser it then makes the first account with the start code, and has a project open. Two things differ from a person at the keyboard: the command gets `--no-open` added, so that the browser of the run and not the person's own opens the address the program would open, and the browser is driven by a script, which types faster than a person.

What SC-011 times is the first part: a repository of one's own that holds no project, from `git clone` of the instructions to the new project open in the IDE, the account included. The second part starts the program on `examples/atlas-platform` and signs in.

Each run cloned the branch of the pull request from GitHub (`node test/start/first-run.mjs --branch claude/project-thread-ds7a54`).

| System | When | `git clone` | The command, until the program says where it is | The first account and "New Project", until the project is open | In all | The example: the command, then signing in until Atlas Platform is open | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Linux: a cloud container with 4 cores, Node.js 22.23.5, git 2.43.0 | 2 December 2026 | 2.1 s | 4.6 s, with the install and the build | 5.6 s | 12.3 s | 0.3 s, then 9.1 s | No error, no row in the Problems, and `git status` in the repository shows the new folder alone |
| macOS: Peters-Mac-mini | Not run yet | | | | | | |
| Windows: Fractal | Not run yet | | | | | | |

What a script does not spend is a person's reading and typing: the instructions, a name, an email and a password, and the five steps of the wizard. On Linux that leaves more than four and a half of the five minutes for them.

## 2. The quickstart, run once on Windows (T081)

Not run yet: Fractal was not reachable on the evening of 2 December 2026. On Linux every scenario is what the Build workflow's `hosted-experiment` and `hosted-large` jobs run on each pull request (`npm test`, `npm run test:large`), with the walk compared by hand (`test/e2e/diff.mjs`: 0 differences).

| Scenario | What runs it | On Windows |
| --- | --- | --- |
| 1. The showcase is what it was | `npm test`, `test/e2e/record.mjs`, `test/e2e/diff.mjs` | Not run yet |
| 2. The Atlas example opens from a clone | `test/start/first-run.mjs`, `test/e2e/start.mjs`, `test/e2e/clone.mjs` | Not run yet |
| 3. A change outside the IDE shows | `test/e2e/clone.mjs` | Not run yet |
| 4. A change in the IDE is a clean change on disk | `test/e2e/write.mjs` | Not run yet |
| 5. Two people add to one folder | `test/merge/two-clones.mjs` | Not run yet |
| 6. Errors | `test/errors/make.mjs`, `test/e2e/errors.mjs` | Not run yet |
| 7. Git | `test/git/make.mjs`, `test/e2e/git.mjs`, `test/git/large.mjs`, `test/e2e/many-files.mjs` | Not run yet |
| 8. A link | `test/e2e/links.mjs` | Not run yet |
| 9. Safety | `test/safety/probe.mjs`; that no other computer is answered follows from the address the program listens on, `127.0.0.1` alone | Not run yet |
| 10. Signing in | `test/e2e/sign-in.mjs`, `test/safety/find-passwords.mjs` | Not run yet |
| 11. What is the person's own | `test/e2e/own.mjs` | Not run yet |

## 3. The requirements, each with the files and the tests that show it (T082)

A test in `test/unit/` is named by its file and, where the file holds more, by the name of the test; a test in a browser by its file. `npm test` runs all of them, and the Build workflow's `hosted-experiment` job runs `npm test`.

### Functional requirements

| Requirement | Built in | Shown by |
| --- | --- | --- |
| FR-001 the stable state, a branch and a tag | The tag `hosted-concept-stable-2026-12-01` and the branch `stable/hosted-concept` of etalii.adp | `test/golden/stable.json.br`, which is the walk of a build of that tag (`README.md`, "The stable state") |
| FR-002 the showcase as it was | `src/` as a whole; `test/golden/allowed.json` names what is meant to differ | `test/e2e/record.mjs` and `test/e2e/diff.mjs` against `test/golden/stable.json.br`: 223 steps, 0 differences; `test/unit/allowed.test.ts` |
| FR-003 the examples as projects in the repository | `examples/atlas-platform/`, `examples/components/`, `examples/smart-charging-strategy/` | `test/unit/examples-files.test.ts`, "every example is a project that reads without an error, with the files a root has and none that git ignores" |
| FR-004 the showcase built from the examples | `example.mjs`, `src/storage/backends/_example/` | `test/unit/examples-files.test.ts`, "the project the showcase opens, written as the files of the form, is the files of its example" and "reading the examples for the build writes nothing into them" |
| FR-005 the showcase with no real workspace | `src/storage/backends/` (the storage in the page) | `test/e2e/run.mjs` (52 tests) and the walk, each on pages served as files with no program running |
| FR-006 a project is a repository, a branch or tag, and a root folder | `workspace/project.ts`, `workspace/stores/projects.ts` | `test/unit/project.test.ts`, "a project is named by its clone, the branch or tag that is checked out, and its root folder in it"; `test/unit/real-clone.test.ts`; `test/e2e/clone.mjs`, "a repository is cloned from the project overview…" |
| FR-007 the form on disk, written down | `project-format.md`, `specs/096-hosted-real-files-git/contracts/project-on-disk.md`, `src/storage/disk/` | `test/unit/disk.test.ts` (29 tests), among them "a project that was read is written as the same files, byte for byte" |
| FR-008 `.adp` and `.user.adp` | `src/storage/disk/settings.ts`, `src/storage/disk/root-files.ts` | `test/unit/disk.test.ts`, "a .user.adp holds what a person set, and nothing when nothing was set"; `test/unit/real-stores.test.ts`, "the settings of the levels are read from .adp and a person's own from .user.adp" |
| FR-009 an identity survives a rename and a move | `workspace/hierarchy.ts` | `test/unit/real-hierarchy.test.ts`, "Rename gives an item another name… under the id it had, and git sees one rename" and "Move takes an item to another level under the id it had…" |
| FR-010 text opens as text | `workspace/text.ts`, `workspace/stores/content.ts` | `test/unit/real-files.test.ts`, "the kinds of a real workspace open as text, but for the kinds whose tool reads and writes real files"; `test/e2e/clone.mjs`, "a document opens as text and a level as its canvas…" |
| FR-011 what is not text is listed and not opened | `workspace/text.ts`, `workspace/stores/content.ts` | `test/unit/real-files.test.ts`, "a file is answered with its text and its version, or with why it is not opened and nothing of it"; `test/unit/real-write.test.ts`, "what is no text is not saved as one…" |
| FR-012 opening and browsing write nothing | `workspace/project.ts`, `workspace/git/run.ts` (the rows that read take no lock) | `test/unit/project.test.ts`, "opening and browsing a project leave every file and what git says as they were"; `test/safety/probe.mjs` (the index as it was after browsing); `test/e2e/clone.mjs` |
| FR-013 children when an item is expanded | `src/storage/stores/` (the levels), `workspace/stores/levels.ts`, `workspace/stores/solution.ts` | `test/unit/levels.test.ts`; `test/unit/project.test.ts`, "a level is read from disk when it is asked for…" |
| FR-014 a change arrives as an event | `workspace/watch.ts`, `workspace/stores/opened.ts` | `test/unit/watch.test.ts`, "a change somebody makes in a terminal is told once and within two seconds, where its level is open"; `test/e2e/clone.mjs`, "what is changed in a terminal shows without a reload…" |
| FR-015 collapsing ends the events | `workspace/stores/levels.ts` | `test/unit/levels.test.ts`, "who holds a level open is counted, and the storage is told when nobody holds it or a level below it" and "a level that is gone is no longer held open when it is back" |
| FR-016 within two seconds, and current after being cut off | `workspace/watch.ts`, `src/storage/backends/common/wire/` | `test/e2e/clone.mjs` (ten of ten of each, also after the program was stopped and started); `test/unit/levels.test.ts`, "a page that missed a change reads the levels it holds open again" |
| FR-017 every change is a change of files | `workspace/write.ts`, `workspace/hierarchy.ts`, `workspace/create.ts` | `test/e2e/write.mjs`; `test/unit/real-stores.test.ts`, "the window's state is a person's own, kept per project in the data folder of the system and never in the project" |
| FR-018 a save changes only what was edited | `workspace/text.ts` | `test/unit/text-save.test.ts` (8 tests); `test/unit/real-write.test.ts`, "a save changes the file on disk and only the line that was edited, and git sees that edit alone" |
| FR-019 files and settings together or not at all | `workspace/write.ts` (the journal) | `test/unit/write.test.ts` (10 tests), among them "where a step fails the steps before it are taken back, and nothing is changed" |
| FR-020 a save over a changed file is refused | `workspace/stores/content.ts`, `src/ide/` (the editor's message) | `test/unit/real-write.test.ts`, "a save over a file that changed since it was read is refused, and neither text is lost"; `test/e2e/write.mjs`, "a file that changed on disk while it was typed in is not written over…" |
| FR-021 two people merge without a conflict | `src/storage/disk/settings.ts` (one line per thing), `src/storage/disk/root-files.ts` (`.gitattributes`) | `test/merge/two-clones.mjs` (ten of ten); `test/unit/real-hierarchy.test.ts`, "two people who each add an item to the same level merge without a conflict, and the level holds both" |
| FR-022 Undo takes the file changes back | `workspace/write.ts`, `workspace/stores/history.ts` | `test/unit/real-hierarchy.test.ts`, "Undo of a command on the hierarchy is refused where one of its files changed since, says which, and changes nothing"; `test/unit/real-write.test.ts`, "Undo takes a saved file back…" |
| FR-023 shared in the project, one person's ignored | `src/storage/disk/root-files.ts`, `workspace/stores/levels.ts` | `test/unit/real-levels.test.ts`, "how a person has a level show is kept in its .user.adp, which git does not see, and is no command"; `test/unit/disk.test.ts`, "a new project ignores what one person set for themselves…" |
| FR-024 errors in the error panel | `src/storage/disk/errors.ts`, `workspace/stores/status.ts` | `test/unit/real-stores.test.ts`, "every error of a project's files is a problem with the files it touches, disables exactly those, and is gone when it is repaired"; `test/e2e/errors.mjs` |
| FR-025 a file an error touches is disabled | `workspace/stores/content.ts`, `workspace/hierarchy.ts`, `workspace/stores/levels.ts` | `test/unit/real-write.test.ts`, "a file an error disables is not saved, unless the error is repaired in its own text"; `test/unit/real-hierarchy.test.ts`, "what an error touches is not changed…"; `test/e2e/errors.mjs` |
| FR-026 each kind of error, and gone when repaired | `src/storage/disk/errors.ts`, `workspace/links.ts`, `workspace/stores/git.ts` (a file in conflict) | `test/errors/make.mjs` with `test/e2e/errors.mjs`; `test/unit/real-links.test.ts`, "a link that cannot be followed is an error with nothing under it, and leaves when it is repaired"; `test/e2e/git.mjs`, "a merge that conflicts opens \"Conflicts\"… it is an error until it is resolved" |
| FR-027 git as a JetBrains IDE has it | `src/ide/git.ts`, `src/ide/git.tsx`, `src/ide/branches.ts`; `specs/096-hosted-real-files-git/contracts/git-concepts.md`, with the two comparisons with a JetBrains IDE (T058, T068) and what differs under each view | `test/e2e/git.mjs` (14 tests); the differences are reported in the contract and in section 4 below |
| FR-028 a terminal says what the IDE shows | `workspace/git/status.ts` (git's own folder is watched), `workspace/git/run.ts` | `test/e2e/git.mjs`, "after each of twenty-one actions of the IDE, of seventeen kinds, git in a terminal says what the IDE shows…"; `test/unit/real-git.test.ts`, "what git did in a terminal shows by itself: git's own folder is watched" |
| FR-029 the commit view | `workspace/git/commit.ts`, `workspace/git/changelists.ts` | `test/unit/real-git.test.ts`, "a commit takes the files that are named and no other…" and "a commit that is asked to push as well commits and then pushes…"; `test/e2e/git.mjs`, the first two tests |
| FR-030 shelve and unshelve | `workspace/git/shelf.ts` | `test/unit/real-git.test.ts`, "the shelf sets changes aside and brings them back…"; `test/e2e/git.mjs`, "the shelf sets changes aside…" |
| FR-031 Update Project, and Fetch | `workspace/git/update.ts` | `test/unit/real-git.test.ts`, "an update fetches and then merges or rebases, with local changes set aside on the shelf and put back, and says what came in"; `test/e2e/git.mjs`, "\"Update Project\" asks how…" |
| FR-032 Push shows what goes out | `workspace/git/push.ts` | `test/unit/real-git.test.ts`, "a push says what goes out before it goes…"; `test/e2e/git.mjs`, "\"Push Commits\" shows what goes out before it goes, a push that is rejected updates and goes again…" |
| FR-033 branches | `workspace/git/branches.ts`, `src/ide/branches.ts` | `test/unit/real-git.test.ts`, "a branch is made, checked out, renamed, deleted and restored…" and "a branch is merged and rebased with the changes set aside, stops at a conflict, and is compared with what is checked out"; `test/e2e/git.mjs`, the two tests of the Branches popup |
| FR-034 the log | `workspace/git/log.ts` | `test/unit/real-log.test.ts` (6 tests); `test/e2e/git.mjs`, "the log shows the commits of the repository a part at a time with their graph…" and "a long log that is kept to a text is read on…" |
| FR-035 difference, rollback, history, annotations, conflicts | `workspace/git/file.ts`, `workspace/git/commit.ts`, `workspace/git/conflicts.ts`, `src/ide/tools/` (the three panes) | `test/unit/real-log.test.ts`, "a file is compared between commits and with what is on disk…"; `test/unit/real-git.test.ts`, "a rollback leaves the named files as the last commit has them…"; `test/unit/real-conflicts.test.ts`; `test/unit/three-way.test.ts`; `test/e2e/git.mjs` |
| FR-036 the changes and the log are those of the root folder | `workspace/git/status.ts`, `workspace/git/commit.ts`, `workspace/git/log.ts` | `test/unit/real-git.test.ts`, "a project in a folder of a repository has the changes of that folder, and none of what is beside it"; `test/safety/probe.mjs` (a commit and a rollback of a file outside the root folder, by thirteen paths) |
| FR-037 the credentials of the person's own git | `workspace/git/run.ts` (`GIT_TERMINAL_PROMPT=0`, no prompt of its own) | `test/unit/git-run.test.ts`, "no call of the git contract takes an account, a password or a token of a remote" and "what git says is shown without the name and the password of an address"; `test/unit/real-clone.test.ts` (an address with a password is refused) |
| FR-038 a link is an item of a kind of its own | `src/tools/adp/structure-link/`, `workspace/stores/solution.ts` | `test/unit/real-links.test.ts`, "Link makes a link that is followed, a link follows another branch or tag, and Update reads where its branch is now"; `test/e2e/links.mjs`, "…a link is made and taken away" |
| FR-039 what shows under a link | `workspace/links.ts`, `workspace/project.ts` | `test/unit/links.test.ts` (5 tests); `test/unit/real-links.test.ts`, "a link shows as the element it leads to, with what that holds under it, and nothing is written"; `test/e2e/links.mjs`, "the four links of the example show what they lead to…" |
| FR-040 linked content is read-only and says where it is from | `workspace/stores/solution.ts`, `workspace/paths.ts`, `src/ide/properties.ts` | `test/unit/real-links.test.ts`, "every write under a link is refused as read-only, and the link itself is the project's own"; `test/e2e/links.mjs`, "what a link brings is read-only and says where it comes from…" |
| FR-041 a linked repository is a root of its own | `workspace/stores/git.ts`, `src/ide/branches.ts`, `src/ide/git.ts` | `test/unit/real-links.test.ts`, "a linked repository is a root of its own in what git says: its branch, its log, its commits, and Update"; `test/e2e/links.mjs`, "each linked repository is a root of its own in the git views…" |
| FR-042 accounts, lists and settings in no repository | `workspace/accounts.ts`, `workspace/stores/projects.ts`, `workspace/stores/identity.ts` | `test/e2e/own.mjs`, "no repository holds a list or a setting: they are in the folders of the system, one of each per account" |
| FR-043 the folders of the system | `workspace/system.ts` | `test/unit/accounts.test.ts`, "the folders are the ones each system has for an application, and a variable is followed only when it names a whole path" |
| FR-044 the same in every browser | `workspace/stores/identity.ts`, `workspace/stores/projects.ts` | `test/e2e/own.mjs`, "a theme and two projects of an account are there in another browser after signing in" |
| FR-045 one action on a clone, and instructions | `workspace/run.mjs`, `workspace/main.ts`, `workspace/stores/projects.ts` (`startedOn`); `README.md`, "Start a real workspace" | `test/e2e/start.mjs` (3 tests); `test/unit/program.test.ts`; `test/start/first-run.mjs` and section 1 above |
| FR-046 reachable from its own pages on that computer only | `workspace/http.ts` | `test/safety/probe.mjs` (another `Host`, a WebSocket of another origin, an address that is not the computer itself, a call before signing in) |
| FR-047 only inside the folders it was given | `workspace/paths.ts`, `workspace/git/file.ts` (`placed`), `workspace/write.ts` | `test/unit/paths.test.ts`, "a link in the file system that leads out is listed as a file and never followed"; `test/unit/real-log.test.ts` and `test/unit/real-conflicts.test.ts` (a file behind a link that leads out); `test/unit/write.test.ts`, "a file is written whole, with the rights it had, and a link in the file system is itself what is renamed and removed"; `test/safety/probe.mjs`, its part on the files |
| FR-048 no program and no git action but the named ones, and no hook by browsing | `workspace/git/run.ts` (the table) | `test/unit/git-run.test.ts`, "an action that is not a row of the table is refused, whatever it is called", "what a page sends is a file or a name to git, and never an option" and "the program starts another program in two places, git and the browser it opens, and never through a shell"; `test/safety/probe.mjs` (twenty-two hostile calls, and a clone with a file watcher and three hooks) |
| FR-049 which of the two follows from how it was opened | `src/storage/backends/workspace/`, the build of the program's pages | `test/e2e/clone.mjs`, "no page on the program says of itself that it is a mockup"; `test/unit/real-stores.test.ts`, "what a real workspace does not have is refused in the words an IDE has for something that is not set up" |
| FR-050 nothing before signing in | `workspace/service.ts`, `workspace/stores/identity.ts` | `test/unit/workspace.test.ts`, "before somebody signed in a connection is answered who is signed in and the calls of signing in, and nothing else"; `test/e2e/sign-in.mjs`, "a page opened by its address shows the sign-in page…" |
| FR-051 an account, the first one, further ones | `workspace/accounts.ts`, `src/login/` | `test/unit/accounts.test.ts`, "an account has a name, an email and a password, one per email"; `test/e2e/sign-in.mjs`, "the first start: the browser opens on making the first account, with the start code from the address" |
| FR-052 one message, more slowly, never locked | `workspace/accounts.ts` | `test/unit/accounts.test.ts`, "a wrong email and a wrong password are refused alike, more slowly each time, and nothing is locked"; `test/e2e/sign-in.mjs`, "a wrong email and a wrong password are answered with one message, and more slowly each time" |
| FR-053 a password is kept nowhere it can be read back | `workspace/accounts.ts` (`scrypt`), `src/storage/local.ts` | `test/unit/accounts.test.ts`, "the password is nowhere in what is kept, and is checked against what scrypt made of it"; `test/safety/find-passwords.mjs` |
| FR-054 a forgotten password | `workspace/accounts.ts` (the start code), `src/login/` | `test/unit/workspace.test.ts`, "a new password needs the start code, ends every sign-in of the account, and leaves its projects and settings"; `test/e2e/sign-in.mjs`, "a forgotten password is set anew with the start code…" |
| FR-055 "Keep me signed in", and signing out | `workspace/accounts.ts`, `src/storage/local.ts` | `test/e2e/sign-in.mjs`, "a sign-in lasts for the tab, and with \"Keep me signed in on this computer\" for the browser", "signing out ends the sign-in in every window at once…" and "a sign-in that is kept is there after the program was stopped and started…" |
| FR-056 no way of signing in it cannot carry out | `workspace/stores/identity.ts`, `src/login/login.ts` | `test/e2e/sign-in.mjs`, the first test (single sign-on and a git provider are not offered); the walk of the showcase, which signs in each way it offers |
| FR-057 signing in and git's credentials stay apart | `workspace/git/run.ts`, `workspace/accounts.ts` | `test/unit/git-run.test.ts`, "no call of the git contract takes an account, a password or a token of a remote"; `test/safety/find-passwords.mjs` (no password in the program's output or in a repository) |

### Success criteria

| Criterion | Shown by |
| --- | --- |
| SC-001 every check of the pages passes | `npm test`: the unit tests, `test/e2e/run.mjs` (52 tests) and the walk on every backend, in the Build workflow's `hosted-experiment` job on every pull request |
| SC-002 no difference outside the git views | `test/e2e/diff.mjs` against `test/golden/stable.json.br`: 0 differences, with what is meant named one by one in `test/golden/allowed.json` |
| SC-003 the Atlas example from a clone | `test/e2e/clone.mjs`, "every item of the showcase is in a clone under its name, kind and icon"; `test/e2e/links.mjs`, "the four links of the example show what they lead to, as the showcase has it, and nothing is written" |
| SC-004 unchanged byte for byte, one edit alone | `test/unit/text-save.test.ts`, "every text file of the examples is the same byte for byte when it is saved as it was shown (SC-004)" and "one edit in a file with Windows endings is that edit alone to git (SC-004)" |
| SC-005 a thousand files, within a second | `test/e2e/write.mjs`, "in a folder of a thousand files an add, a rename, a move and a delete each show in the Explorer within a second" |
| SC-006 a change outside, within two seconds, ten of ten | `test/e2e/clone.mjs`, "what is changed in a terminal shows without a reload, also after the program was stopped and started again" |
| SC-007 two clones merge, ten of ten | `test/merge/two-clones.mjs` |
| SC-008 twenty git actions of eight kinds | `test/e2e/git.mjs`, "after each of twenty-one actions of the IDE, of seventeen kinds, git in a terminal says what the IDE shows…" |
| SC-009 every error made on purpose | `test/errors/make.mjs` with `test/e2e/errors.mjs`; a link that cannot be followed in `test/e2e/links.mjs`; a conflict in `test/e2e/git.mjs` |
| SC-010 another origin, a file outside, a git action that is not named | `test/safety/probe.mjs`, in the Build workflow with `npm run test:workspace` |
| SC-011 a project of one's own repository within five minutes | `test/start/first-run.mjs`, and the runs of section 1 |
| SC-012 `git status` shows only what the person changed | `test/e2e/own.mjs`, "no repository holds a list or a setting…"; `test/e2e/write.mjs`, "an add, a rename, a move and a delete are each that change in the files and nothing else…", which ends with how a person has a level show in no file git offers and nothing of the person in a file of the project; `test/e2e/clone.mjs` (nothing in the clone is touched) |
| SC-013 ten thousand commits and ten thousand files | `test/e2e/many-files.mjs` on what `test/git/large.mjs` makes, the Build workflow's `hosted-large` job |
| SC-014 the sign-in page and nothing of a project | `test/e2e/sign-in.mjs`, "a wrong email and a wrong password…" and "a page opened by its address shows the sign-in page, and nothing of a project, until somebody signs in" |
| SC-015 none of the passwords anywhere | `test/safety/find-passwords.mjs` |
| SC-016 a new password within two minutes | `test/e2e/sign-in.mjs`, "a forgotten password is set anew with the start code, which ends every sign-in of the account" |

### Two traces read back

A count that comes out even says that every requirement has a row, and not that a row's evidence is of its requirement. Two rows were read back to the files they name, on 2 December 2026:

- **FR-047.** `test/unit/paths.test.ts`, "a link in the file system that leads out is listed as a file and never followed", makes a folder link to a folder outside the project, one deeper down, a link to nowhere and a file link to a file outside, and asserts that each is listed as a file that leads out and that every path through one is refused with `outside`, a file that would be made behind one included; a link that stays inside is followed. That is the reading half of the requirement, and the half that says no link is followed. The row named nothing for writing, so it was given `test/unit/write.test.ts`, "a file is written whole, with the rights it had, and a link in the file system is itself what is renamed and removed", which was read too: a rename and a removal act on the link and never on what it leads to.
- **FR-044.** `test/e2e/own.mjs`, "a theme and two projects of an account are there in another browser after signing in", opens two folders as projects and sets a theme in one browser, then signs the same account in from a second browser that knew nothing, and asserts the two projects in their order and the theme there, and that a project taken off the list in one is off the list in the other. That is this requirement and no other: FR-042, which the same file also shows, is its third test.

## 4. Where it differs from what was specified

Each of these is said where a person meets it (`README.md`, "What it is not"), and the first two are with Peter to rule on.

- **The log of linked repositories** (FR-041, `contracts/git-concepts.md`, "Several repositories"). The contract has the commits of all roots in one list, each marked with its root. As built, the log shows one repository at a time, chosen with the "Repository" filter: the four links of the Atlas example all read the repository the project itself is in, so one list would show each commit up to five times.
- **"Add to .gitignore"** of the Explorer is answered on a real folder that it is not offered yet. No task of this feature covers it.
- **Git, view by view** (FR-027). What differs from a JetBrains IDE is listed under each view in `contracts/git-concepts.md`, after the two comparisons of T058 and T068.
- **The probe** (`quickstart.md`, scenario 9). The scenario named the address of a running program; `test/safety/probe.mjs` starts a program of its own, with accounts and folders of its own, so that what it tries touches nothing of the person who runs it. The scenario's command was changed to that.
- **`--root`** (`contracts/workspace-service.md`, "Starting it"). As the contract says, it is read from the root of the repository the folder is in, and a `--root` that holds no project is said before the program lists the projects; the contract did not say what happens then.
