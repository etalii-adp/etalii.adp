# Tasks: Real Files and Real Git Repositories in the Solution IDE Concept

**Input**: [hosted-real-files-git.spec.md](hosted-real-files-git.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/project-on-disk.md](contracts/project-on-disk.md), [contracts/storage-contract.md](contracts/storage-contract.md), [contracts/workspace-service.md](contracts/workspace-service.md), [contracts/git-concepts.md](contracts/git-concepts.md)

**Tests**: written first and seen failing, against the code before the change or against the change taken out. Every path is in etalii.adp; `hosted` is `hosts/_experiments/hosted`.

**Format**: `[ID] [P?] [Story] Description [requirements]`. A task is ticked only once the pull request it landed in has merged. `[P]` marks a task that touches no file of the tasks beside it in its phase.

**Delivery**: one phase is one pull request into `develop`, unless the phase says otherwise. Each leaves the showcase as it was and every check green, and the next is started only when it has merged.

## Phase 0: Before any development

- [x] T001 The stable state marked in etalii.adp: the branch `stable/hosted-concept` and the tag `hosted-concept-stable-2026-12-01`, both at `a66738b8`, pushed on 2026-12-01 [FR-001]
- [x] T002 The recording of the stable state: `node test/e2e/record.mjs dist` run on a checkout of the tag, kept as `hosted/test/golden/stable.json.br` with a line in `hosted/README.md` on how it was made; `test/e2e/diff.mjs` reads it, counts the differences `hosted/test/golden/allowed.json` names and fails on any other. It lands with phase 1 [SC-002]

## Phase 1: The form of a project on disk (pull request A)

**Goal**: a folder written by a test is read back the same, and every error of the form is found. Nothing a page loads changes.

- [x] T003 [US2] Test first, then an `.adp` and a `.user.adp` read and written in `hosted/src/storage/disk/settings.ts`: the keys in their order, a key written only when the form's table says so, everything a level lists on one line, the lines of comment before the first key kept, LF and one final newline, and a file read and written unchanged the same byte for byte (R6); the text the storage in the page shows for an `.adp` and a `.user.adp` comes from this writer (`hosted/src/storage/backends/common/server/files.ts`), which is the one difference the walk shows from the stable recording in this phase [FR-007, FR-008, FR-021]
- [x] T004 [US2] Test first, then names on disk in `hosted/src/storage/disk/names.ts`: the name a new element gets, and the names the form refuses ("**MUST NOT** hold `\ / : * ? " < > |` or a control character, end in a space or a dot, be a name Windows reserves, or differ from another name in the folder only in case") [FR-007]
- [x] T005 [US2] Test first, then a folder's listing read as the items of a level in `hosted/src/storage/disk/level.ts`: a folder entry and a file entry, a subfolder with an `.adp` that no entry names, a file nobody entered (its kind from its ending when exactly one kind the level takes has it, its id made from its path), the files beside the items, and an item inside another's file addressed as `<file>#<name>`; a function of the settings and the listing that writes nothing [FR-007, FR-009, FR-012]
- [x] T006 [P] [US3] Test first, then what differs between two listings of a level as the solution store's changes, in `hosted/src/storage/disk/differ.ts`: created, renamed, deleted, entered, changed [FR-014]
- [x] T007 [US5] Test first, then the errors of the form's section 9 in `hosted/src/storage/disk/errors.ts`: each found in a made-up folder with its code, its words and the files it disables, and gone when the folder is repaired [FR-024, FR-026]
- [x] T008 [P] [US7] The kind `adp/structure-link@0.0.1` in `hosted/src/tools/adp/structure-link/` (`tools-kind.ts`, `tools-settings-schema.json`, `tools-relations.yml`); a child's two forms of entry, the canvas as a list of whole entries and a link's `root` in `hosted/src/tools/adp/tools-settings-common-schema.json`; `tools-settings-all-schemas.json` and `hosted/kinds.md` written again; the unit tests of the tools pass, and the walk shows that no menu offers the new kind [FR-038]
- [x] T009 [US4] Test first, then what a union merge leaves read as the form's section 7 says, in `hosted/src/storage/disk/settings.ts`: a list twice is one list, an entry is read by what it holds under whichever list it stands, the same entry twice is one, a place given twice is the last, a note given twice with another text is two notes, anything else is an error [FR-021]
- [x] T010 [US4] The files a project's root holds beside its `.adp` (`.gitignore`, `.gitattributes`) in `hosted/src/storage/disk/root-files.ts`, and the merge measured with git itself: `hosted/test/merge/two-clones.mjs` makes two clones, has each change the `.adp` of one folder through the writer (an element, a folder, a place, an arrow, a note, another name), and merges, ten times, with a run without `merge=union` as its control. The result goes into research R6; if it is not ten of ten, Peter is asked before anything else is built on the form [FR-021, FR-023, SC-007]
- [x] T011 `hosted/project-format.md` written from [contracts/project-on-disk.md](contracts/project-on-disk.md); `hosted/checks.mjs` refuses a module under `src/storage/disk/` that imports from Node or from a page; `hosted/README.md` says where the form is; nothing under `specifications/` is changed, by this pull request or any later one of the feature; run `npm run check` and `npm test`; open pull request A [FR-008]

## Phase 2: The examples as projects, and the showcase built from them (pull request B)

**Goal**: the showcase is what it was, from files anyone can clone (user story 1).

- [x] T012 [US1] Test first, then a whole project read from the text of its files and written as those files again, in `hosted/src/storage/disk/project.ts`, built on `level.ts`: every folder, file, file beside them and `.user.adp`, with what a level takes, a file entered as a plain file, and a kind that is kept as the files of a folder, in `hosted/test/unit/disk.test.ts`; a world of the storage in the page as those files (every item, document, file, layout and note) in `hosted/test/unit/project-of.ts`, and a document as its file in `hosted/src/storage/backends/_example/kept.ts` (R18) [FR-003]
- [x] T013 [US1] `hosted/examples/atlas-platform/`, `hosted/examples/smart-charging-strategy/` and `hosted/examples/components/<name>/` written by T012 from the storage in the page as it is, with the ids the showcase has today; the four links of the Atlas example as `.adp` files of the link's kind that point into `examples/components/`, each showing as the element it leads to; every `.adp` checked against its schema by `hosted/test/unit/examples-files.test.ts` (R12, R18) [FR-003]
- [x] T014 [US1] `hosted/example.mjs` reads the text of every file of `hosted/examples/` into the module the storage in the page starts from, which reads it with `src/storage/disk/` (`hosted/src/storage/backends/_example/project.ts`, `reading.ts`); `index.ts`, `start.ts`, `knowledge.ts` and `shape.ts` take it; what a level says it takes written to its `.adp`, for the examples and for a project the wizard made alike; the YAML of what is of a project deleted (`solution.yaml`, `ontology.yaml`, `graphs.yaml`, `geo.yaml`, the items of the files per tool, the documents of `knowledge/`); what an item nobody wrote yet starts with, what git ignores and what the showcase draws around a project stay; `checks.mjs` holds the names of the example data to `examples/` and those YAML files [FR-004]
- [x] T015 [US1] Test first, in `hosted/test/unit/examples-files.test.ts`: every example reads without an error and is written again as the same bytes; the world the showcase starts from, written as files, is the files of its example (hierarchy, levels, documents, files); a link shows as the element it leads to; and reading the examples for the build writes nothing into `examples/`. The start was held beside the start from the YAML once, before the YAML was deleted [FR-002, FR-004]
- [x] T016 [US1] The recording of the walk compared with `hosted/test/golden/stable.json.br` by `test/e2e/diff.mjs`; the differences that are allowed, and no other, named in `hosted/test/golden/allowed.json` as the plan lists them, each an entry that names the texts that stand in each other's place (`hosted/test/e2e/allowed.mjs`, held by `hosted/test/unit/allowed.test.ts`); `npm test` passes on every backend with no check of the pages changed but those that name a branch or a tag, and the one that read the `.adp` of a link [FR-002, FR-005, SC-001, SC-002]
- [x] T017 `hosted/README.md`, "The example data", says where the examples are and what stays as YAML; the version of `workspace.yaml` raised; run the checks; open pull request B

## Phase 3: The hierarchy by events (pull request C)

**Goal**: every backend sends the hierarchy a level at a time, and the showcase does not differ (user stories 1 and 3).

- [x] T018 [US3] `hosted/src/storage/contract/adp/storage/v1/solution.proto`: `Expand`, `Collapse`, `Reveal`, `Find`, `Move`, and `child_count`, `path`, `entered`, `from_link` on an item; `envelope.proto` at protocol 2; the tests of every message and call as bytes and as JSON extended [FR-013]
- [x] T019 [US3] Test first, then the storage in the page answering them in `hosted/src/storage/backends/common/server/solution.ts`, with `Read` answering the root and its children only; which levels a connection holds open, and which events it therefore gets, in `hosted/src/storage/backends/common/server/open-levels.ts`, used by `wire/service.ts` and `in-page.ts` alike [FR-013, FR-014, FR-015]
- [x] T020 [US3] Test first, then `hosted/src/storage/stores/solution.ts` reading levels: who holds a level open is counted and the backend is told when nobody does, an item another store names is revealed, what a search finds is kept and asked again when the hierarchy changes, a connection that was cut off reads its open levels again, and a project opens with what does not depend on each other asked at once (`hosted/src/storage/index.ts`) [FR-013, FR-015, FR-016]
- [x] T021 [US3] The places that read the whole hierarchy changed to what they need: `stores/git.ts` and `stores/levels.ts` mark the items the store holds and a level that arrives; `stores/content.ts`, `ide/model.ts`, `ide/tools/map.ts`, `ide/tools/shared.ts`, `tools/adp/knowledge-designer/tools-view.ts` and `tools/adp/data-schema/tools-view.ts` ask `Find`; a part of the page that drew without what it asked for is drawn again when that is here, and no other part is (`ide/repaint.ts`); any further place a search finds is added to research R5 [FR-013]
- [x] T022 [US3] The Explorer and the document area hold a level open through the store, in `hosted/src/ide/levels.ts`, which `explorer.ts` and `document-area.ts` call after they drew; collapsing a row lets go of it and of what is below it [FR-013, FR-015]
- [x] T023 [US4] Test first, then moving an item on the storage in the page and in the Explorer ("Move…", F6, and a drag onto a level), in `hosted/src/storage/backends/common/server/solution.ts` and `hosted/src/ide/explorer.ts`, with steps for it in `hosted/test/e2e/walk.mjs` [FR-019]
- [x] T024 [US1] The walk passes on every backend, and the recording compared with the stable one shows no difference beyond `allowed.json` [FR-002, FR-005, SC-001, SC-002]
- [x] T025 `hosted/README.md` says how the hierarchy is read; run the checks; open pull request C

## Phase 4: The program and its accounts (pull request D)

**Goal**: the program starts, lets in only its own pages, and shows nothing before signing in (user stories 8, 9 and 10). It cannot read a project yet.

- [x] T026 [US9] Test first, then `hosted/workspace/main.ts` (the arguments, what it writes to its output, the browser) and `hosted/workspace/http.ts` (the pages, `127.0.0.1` only, `Host`, `Origin`); `hosted/build.mjs` builds `dist-workspace/adp-workspace.mjs`; `npm run workspace` in `hosted/package.json`; `checks.mjs` refuses a page that imports from `workspace/` (R15) [FR-045, FR-046]
- [x] T027 [P] [US9] Test first: `hosted/test/safety/probe.mjs`, its first part: a WebSocket from another origin, a request with another `Host`, and an address that is not the computer itself, each refused [FR-046, SC-010]
- [x] T028 [P] [US8] Test first, then the system's folders on Windows, macOS and Linux in `hosted/workspace/system.ts`, as research R16 names them, with every file written to a temporary file, renamed, and readable by the user alone [FR-043]
- [x] T029 [US10] `identity.proto` and `envelope.proto` as [contracts/storage-contract.md](contracts/storage-contract.md): `ways`, `accounts`, `fixed_workspace`, `settings`, `CreateAccount`, `ResetPassword`, `SetSettings`, the session in `SignedIn` and in the hello; the storage in the page answers them and offers the three ways it offers today [FR-050, FR-056]
- [x] T030 [US10] Test first, then accounts in `hosted/workspace/accounts.ts`: an account "MUST have a name, an email and a password", one per email; `scrypt` with a salt per account and a check in constant time; the start code for making an account and for a new password; a wrong try answered more slowly, from half a second to thirty seconds, and nothing locked; a sign-in as the SHA-256 of its token, kept thirty days when it is kept (R17) [FR-051, FR-052, FR-053, FR-054, FR-055]
- [x] T031 [US10] Test first, then `hosted/workspace/stores/identity.ts` behind the wire: a connection without a good session answered only by the calls of signing in, and every other call refused with `signed-out`; signing out and a new password end the account's sign-ins on every connection at once [FR-050, FR-054, FR-055]
- [x] T032 [US10] The page's side: `hosted/src/storage/backends/workspace/` (the WebSocket at the page's own address, the token in the hello), the token kept by `hosted/src/storage/local.ts` for the session or for the computer; `hosted/src/login/`: only the ways the backend offers, "Create your account", "Forgot your password?", the start code taken from the address; `hosted/src/common/page.ts` shows the sign-in page for `signed-out`; a page the program serves starts with the workspace as its storage and a page of the site with the storage in the page, so which of the two a person is in follows from how they opened it [FR-049, FR-050, FR-051, FR-054, FR-055, FR-056]
- [x] T033 [US8] Test first, then a person's settings and list of projects in `hosted/workspace/stores/identity.ts` and `hosted/workspace/stores/projects.ts`: `projects.proto` with a project's repository, ref and root, `Add` and `Forget`; the settings read from the storage after signing in, with the browser's copy only for the first paint (`hosted/src/common/prefs.ts`, `storage/local.ts`); "Open folder" on `hosted/src/projects/`; two accounts that open the same clone have each their own list and settings [FR-006, FR-042, FR-043, FR-044]
- [x] T034 [US10] Test first, in a browser on the program: `hosted/test/e2e/sign-in.mjs` (the first account, a wrong email and a wrong password with one message, a page opened by its address, a forgotten password, signing out in two windows, "Keep me signed in") and `hosted/test/safety/find-passwords.mjs` (no password in the system's folders, the output or a repository) [SC-014, SC-015, SC-016]
- [x] T035 [US8] Test first, in a browser on the program: a theme and two projects are there in another browser after signing in, and no repository holds them, in `hosted/test/e2e/own.mjs`; the theme is set over a connection of the same sign-in until the IDE opens on the program, and from T046 on in the title bar's menu [FR-044, SC-012]
- [x] T036 `hosted/README.md` says what the program is and that it opens no project yet; `.github/workflows/build.yml` runs the new tests in the `hosted-experiment` job; run the checks; open pull request D

## Phase 5: A real folder, read (pull request E)

**Goal**: the Atlas example is browsed from a clone, a change in a terminal shows, and what is wrong in the files is in the error panel (user stories 2, 3 and 5).

- [ ] T037 [US2] Test first, then `hosted/workspace/paths.ts`: a path that is absolute, holds `..` or a NUL character, or leaves its folders through a link in the file system is refused with `outside`; a link that leads out is listed and not followed (R15) [FR-047]
- [ ] T038 [US2] Test first, then a project found and read in `hosted/workspace/project.ts`: the repository, the branch or tag and the root folder of a folder; a level read from disk with `src/storage/disk/`; the ids of the whole project gathered in the background for the errors and never sent; a project at a tag or a detached commit browsed; opening and browsing leave every file's date and `git status` as they were [FR-006, FR-007, FR-012]
- [ ] T039 [US2] `hosted/workspace/stores/solution.ts`: `Read`, `Expand`, `Collapse`, `Reveal` and `Find` answered from disk, held to the same contract tests as the storage in the page in `hosted/test/unit/contract/` [FR-013]
- [ ] T040 [US2] Test first, then text in `hosted/workspace/text.ts` and `hosted/workspace/stores/content.ts`: a file that is text (UTF-8 with or without a byte order mark, UTF-16 with one, no NUL character, at most 2 MB) answered with its version; any other file listed, answered with why it is not opened, and never opened, changed or damaged (R8, R9) [FR-010, FR-011]
- [ ] T041 [US2] `files` on a kind in `hosted/src/tools/kind.ts` and `catalogue.proto`, set for the code editor's kinds; `hosted/workspace/stores/catalogue.ts` serves every other kind that keeps a document with the code editor as its tool and a kind kept as the files of a folder with the contents of the folder (R8) [FR-010]
- [ ] T042 [US3] Test first, then `hosted/workspace/watch.ts`: Node's recursive watching of the root folder, 100 ms after the last hint the named folders read again and what differs sent to the connections that hold that level open; a document that is open told of its file's change; reading every two seconds where watching fails; the program stopped and started again while a page is open, where the page says so, keeps unsaved text and goes on; measured on Linux in the Build workflow and by hand on Windows and macOS, with the numbers in research R11 [FR-014, FR-015, FR-016, SC-006]
- [ ] T043 [US5] Test first, then errors in `hosted/workspace/stores/status.ts` and `status.proto` (`paths`, `disables`, `code`, `action`): every error of the form, a file with conflict markers and a file its tool cannot read; a write to a disabled file refused with `disabled`; an error gone without a reload when its cause is repaired; `hosted/src/ide/problems.ts` shows the files and the action, and the Explorer and the document area show a disabled item and do not change it [FR-024, FR-025, FR-026]
- [ ] T044 [P] [US5] Test first, in a browser on the program: `hosted/test/errors/make.mjs` writes a project with one of each error; each is a row with its files, disables exactly those, and leaves when repaired [SC-009]
- [ ] T045 [US2] The other stores of a real workspace in `hosted/workspace/stores/`: the levels read from `.adp` and `.user.adp`; the window's state per account and project in the data folder; a prompt to the agent and a run refused with what is not connected; and a test that no page on the program holds the words mockup or example data (R19) [FR-049]
- [ ] T046 [US2] Test first, in a browser on the program on a clone of `hosted/examples/atlas-platform/`: every item of the showcase's hierarchy is there under its name, kind and icon; a document opens as text and a level as its canvas; `git status` shows nothing afterwards, in `hosted/test/e2e/clone.mjs` [FR-003, FR-012, SC-003]
- [ ] T047 [P] [US3] `hosted/test/git/large.mjs` makes a folder of ten thousand files; its first screen shows in the Explorer within two seconds, with rows drawn as they scroll into view if that is what it takes; a job of its own in `.github/workflows/build.yml` that runs when the program changes [SC-013]
- [ ] T048 `hosted/README.md` says how a clone is opened and what a real workspace shows as text; run the checks; open pull request E

## Phase 6: Changing files (pull request F)

**Goal**: an edit in the IDE is a clean change on disk, and can be taken back (user story 4).

- [ ] T049 [US4] Test first, then a save in `hosted/workspace/text.ts`: unchanged lines keep the ending they had, new lines get the ending most lines have, the encoding, the byte order mark and the final newline stay; every text file of `hosted/examples/` saved unchanged is the same byte for byte, and one edit is that edit alone in `git diff` (R9) [FR-018, SC-004]
- [ ] T050 [US4] `content.proto` with `version`, `base_version` and `WriteFile`; the storage in the page and `hosted/src/storage/stores/content.ts` take them; a save on another version refused with `conflict`, the page keeping its text and offering the difference, in `hosted/src/ide/tools/code.ts` [FR-020]
- [ ] T051 [US4] Test first, then prepared changes and the journal in `hosted/workspace/write.ts`: every write and rename of a command worked out and checked first, carried out in a fixed order, taken back from the journal when a step fails, and taken back at the next opening when the program stopped midway (R10) [FR-019]
- [ ] T052 [US4] Test first, then `Add`, `Rename`, `Move`, `Delete` and `SetIcon` in `hosted/workspace/stores/solution.ts`: the files and the folder's `.adp` together; a new entry as the last line and no other line rewritten; a file nobody entered entered when its folder's `.adp` is written; a refused name refused; the id kept through a rename and a move, which git sees as one rename (R7) [FR-009, FR-017, FR-019, FR-021]
- [ ] T053 [US4] The shared view, layout, flows and notes of a level written to its `.adp` and a person's own to its `.user.adp`, in `hosted/workspace/stores/levels.ts`; `git status` never shows `.user.adp` [FR-017, FR-023]
- [ ] T054 [US4] Test first, then Undo from the journal in `hosted/workspace/stores/history.ts`: the file changes of the last command of this session taken back, and refused with `changed` and the file when one changed since [FR-022]
- [ ] T055 [US4] The New Project wizard writing its hierarchy into an empty folder, in `hosted/workspace/stores/projects.ts` (`Create`), with the root's `.gitignore` and `.gitattributes` [FR-017, FR-023]
- [ ] T056 [US4] Test first, in a browser on the program and with git in a terminal: an edit, an add, a rename, a move and a delete each show in `git status` and `git diff` as that change and nothing else; each shows in the Explorer within a second in a folder of a thousand files; a change made in one window shows in a second; nothing of a person is in the repository, in `hosted/test/e2e/write.mjs` [SC-004, SC-005, SC-012]
- [ ] T057 `hosted/README.md`; run the checks; open pull request F

## Phase 7: Git (pull requests G, H and I)

**Goal**: git as a JetBrains IDE has it, on the real repository (user story 6). Three pull requests: the contract with the changes and the commit (T058 to T064), update, push and the shelf (T065 to T067), branches, the log, a file and conflicts (T068 to T074).

- [ ] T058 [US6] The rows of [contracts/git-concepts.md](contracts/git-concepts.md) for the Commit tool window, the Shelf, Update Project and Push compared with a JetBrains IDE on Peter's computer, from screenshots he sends or a session that can open it; what differs corrected in the contract first, and each comparison noted there [FR-027]
- [ ] T059 [US6] `git.proto` as [contracts/storage-contract.md](contracts/storage-contract.md): the roots, the states of a change, timestamps, and every new call; the storage in the page answers them from what it draws, so that the showcase's Commit and Git parts keep working, with the page wording a date as it reads today; the walk passes [FR-002, FR-027]
- [ ] T060 [US6] Test first, then `hosted/workspace/git/run.ts`: the table of [contracts/workspace-service.md](contracts/workspace-service.md) and nothing else; `execFile` and no shell; a page's value only after `--` or as a checked ref, hash or count; `GIT_TERMINAL_PROMPT=0` and no prompt of the program's own; a row that reads with `core.fsmonitor=false`; an address cut to its host in git's words; no call that takes an account or its password; `hosted/test/safety/probe.mjs`, its second part: a ref and a path made to read as options, and an action not in the table, refused (R13) [FR-037, FR-048, FR-057, SC-010]
- [ ] T061 [US6] Test first, then the state of a root in `hosted/workspace/git/status.ts`: the branch or the detached commit, the upstream, ahead and behind, the operation it is in the middle of, the changes and the unversioned files of the project's root folder and of nothing outside it; the `.git` folder watched, so that what a terminal's git did shows (R11) [FR-028, FR-036]
- [ ] T062 [US6] Test first, then changelists in `hosted/workspace/git/changelists.ts`, kept per account and project in the data folder: add, rename, remove, the active one, moving files; a changed file in none is in the active one [FR-029, FR-042]
- [ ] T063 [US6] The Commit part in `hosted/src/ide/commit.ts` and `commit.tsx` as the contract has it: changelists, "Unversioned Files", a tick per file, folder and changelist, the message with the recent ones, "Amend", "Commit" and "Commit and Push…", "Rollback…" with its dialog, and the colours of a file's state in it and in the Explorer [FR-029, FR-035]
- [ ] T064 [US6] Test first, then `Commit` and `Rollback` in `hosted/workspace/git/commit.ts`: the ticked files and no file outside the project's root folder, the message through a file, amend, git's own words when a hook refuses [FR-029, FR-035, FR-036]
- [ ] T065 [US6] Test first, then the shelf in `hosted/workspace/git/shelf.ts` and its tab in `hosted/src/ide/commit.ts`: "Shelve Changes…", the shelved changes with their files, "Unshelve…" whole or file by file with a conflict where it must, "Delete…" [FR-030]
- [ ] T066 [US6] Test first, then `Fetch` and `Update` in `hosted/workspace/git/update.ts` and "Update Project…" in `hosted/src/ide/git.ts`: asked once whether to merge or to rebase and remembered in the person's settings, local changes set aside and put back, "Update Info", a branch with no upstream and a repository with no remote saying what is missing [FR-031]
- [ ] T067 [US6] Test first, then `Outgoing` and `Push` in `hosted/workspace/git/push.ts` and the "Push Commits" dialog in `hosted/src/ide/git.ts`: the commits per root before they go, "Force Push" with lease, "Push Rejected" with "Merge", "Rebase" and "Cancel", and the remote's own words for any other refusal [FR-032, FR-037]
- [ ] T068 [US6] The rows of [contracts/git-concepts.md](contracts/git-concepts.md) for Branches, the Log, a file and Conflicts compared with a JetBrains IDE as in T058, and corrected first [FR-027]
- [ ] T069 [US6] Test first, then branches in `hosted/workspace/git/branches.ts` and the Branches popup in `hosted/src/ide/titlebar.ts`: "New Branch…", "Checkout Tag or Revision…", and on a branch checkout, new branch from, compare, rebase, merge, update, push, rename and delete; "Smart Checkout" and "Force Checkout"; a detached HEAD with its hash [FR-033]
- [ ] T070 [US6] Test first, then the log in `hosted/workspace/git/log.ts` and `hosted/src/ide/git.ts`: read a part at a time as the list is scrolled, with the real authors and dates, the branches under "HEAD (Current Branch)", "Local", "Remote" and "Tags", the filters, a commit's files and message, and from a commit cherry-pick, revert and "Reset Current Branch to Here…" [FR-034]
- [ ] T071 [US6] Test first, then a file in `hosted/workspace/git/file.ts` and `hosted/src/ide/tools/`: the difference side by side and unified (`diff.ts`, `diff.tsx`), "Show History", and "Annotate with Git Blame" in the code editor [FR-035]
- [ ] T072 [US6] Test first, then conflicts in `hosted/workspace/git/conflicts.ts` and `hosted/src/ide/tools/merge.ts`, `merge.tsx`: "Conflicts" with "Accept Yours", "Accept Theirs" and "Merge…", the three panes, "Apply", continue and abort; a file in conflict an error in the error panel until it is resolved [FR-026, FR-035]
- [ ] T073 [US6] `Clone` in `hosted/workspace/stores/projects.ts` and on `hosted/src/projects/`: a repository cloned into a folder the person names and its project entered [FR-006]
- [ ] T074 [US6] Test first, with real repositories made by `hosted/test/git/make.mjs` (one with a bare remote, one made to conflict): after each of twenty actions of at least eight kinds `git status`, `git branch -vv` and `git log` in a terminal say what the IDE shows, and a commit made in a terminal shows in the IDE; `hosted/test/git/large.mjs` with ten thousand commits shows the first screen of the log within two seconds [FR-028, SC-008, SC-013]
- [ ] T075 `hosted/README.md`; run the checks; open pull requests G, H and I, each when the one before it has merged

## Phase 8: Links, and starting it on any clone (pull request J)

**Goal**: a linked repository shows as part of the project, and someone else can start the program on their own clone (user stories 7 and 9).

- [ ] T076 [US7] Test first, then a link followed in `hosted/workspace/links.ts`: the project's own repository as it is checked out; a ref of it, or another repository, from a clone the program keeps in the data folder with one work tree per ref; a link that cannot be followed and a link that leads back to its own project as errors with nothing under them (R12) [FR-026, FR-039]
- [ ] T077 [US7] Test first, then the items under a link in `hosted/workspace/stores/solution.ts`: read-only, each saying the repository, ref and folder it comes from in the Properties (`hosted/src/ide/properties.ts`, and `hosted/src/tools/adp/structure-link/tools-properties.ts` for what a link says of itself), every write refused with `read-only`; `Link` writes an item of the link's kind with its root; a new ref and "Update" for a link [FR-038, FR-039, FR-040]
- [ ] T078 [US7] A linked repository as a root of its own in the Branches popup, the log and "Update Project…", in `hosted/workspace/git/status.ts` and `hosted/src/ide/git.ts` [FR-041]
- [ ] T079 [US7] Test first, in a browser on the program on the Atlas example: the four linked components show their content read-only, each a root in the git views; a `root` changed by hand to a folder that is not there becomes an error, in `hosted/test/e2e/links.mjs` [SC-003]
- [ ] T080 [US9] The instructions in `hosted/README.md`, "Start a real workspace": what is needed, the one command, the start code, the first account; followed word for word on Windows, macOS and Linux by a run that starts from a computer that never ran it, each timed [FR-045, SC-011]
- [ ] T081 [US9] `hosted/test/safety/probe.mjs` whole, in the Build workflow, and every scenario of [quickstart.md](quickstart.md) run once on Windows with the results noted in `specs/096-hosted-real-files-git/record.md` [FR-046, FR-047, FR-048, SC-010]
- [ ] T082 The requirements traced once more, each to the files and tests that show it, in `specs/096-hosted-real-files-git/record.md`, with two traces read back to their files; `hosted/README.md`, "What it is not", says what a real workspace is and is not; the status of the specification; run the checks; open pull request J and ask Peter to try it

## Dependencies

```text
Phase 0 ─▶ 1 the form ─▶ 2 the examples ─▶ 3 the hierarchy by events ─▶ 4 the program and its accounts ─▶ 5 a real folder, read ─▶ 6 changing files ─▶ 7 git ─▶ 8 links and the start
```

- Phase 2 needs the form of phase 1, and phase 3 the examples of phase 2, so that the recording it compares is the showcase built from files.
- Phase 4 touches no file of phases 1 to 3 but the identity and the envelope of the contract, and can be worked while phase 3 waits for its checks.
- In phase 7 the three pull requests follow each other; T058 and T068, the comparisons with a JetBrains IDE, wait on Peter and can be asked for as soon as phase 6 is open.
- Within a phase, tasks marked `[P]` touch no file of the others.

## The user stories and their tasks

| Story | Tasks | Shown by |
| --- | --- | --- |
| 1. The showcase stays as it is (P1) | T012 to T016, T024 | T016, T024 |
| 2. Open a project from a repository (P1) | T003 to T005, T037 to T041, T045, T046 | T046 |
| 3. The hierarchy follows what happens (P1) | T006, T018 to T022, T042, T047 | T042 |
| 4. Change the files (P1) | T009, T010, T023, T049 to T056 | T056 |
| 5. Errors are shown one way (P1) | T007, T043, T044 | T044 |
| 6. Git as a JetBrains IDE has it (P2) | T058 to T074 | T074 |
| 7. Link a repository (P2) | T008, T076 to T079 | T079 |
| 8. The person's own is kept on the computer (P2) | T028, T033, T035 | T035 |
| 9. Start a real workspace on a clone (P2) | T026, T027, T080, T081 | T080 |
| 10. Sign in to a real workspace (P2) | T029 to T032, T034 | T034 |

## Requirements and the tasks that claim them

Every requirement and every success criterion of the specification is claimed by at least one task above; the claims are the bracketed references at the end of each task. None is met by the shape of a document alone, so none is left without a task.

## How it is built

- **The showcase first.** Phases 1 to 3 change what the showcase is built from and how it reads its hierarchy, and build nothing a person starts. After each, the recording is compared with the stable one.
- **Then the smallest program that is safe.** Phase 4 is the program with its doors and its sign-in, before it can read anything.
- **Then one story at a time**: reading, writing, git, links. After each there is something to try on a clone.
- **Where the runs go**: the checks and the tests of a phase run in the Build workflow's `hosted-experiment` job, about ten minutes. The runs of ten thousand files and commits are a job of their own. The runs on Windows and macOS (T042, T080, T081) are done on Peter's computers.
