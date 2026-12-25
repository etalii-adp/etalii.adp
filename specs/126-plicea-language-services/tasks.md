# Tasks: Language Services in Plicea

**Input**: [plicea-language-services.spec.md](plicea-language-services.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `il/` is `plicea/src/tools/ide/ide-language/0.0.1/`; `lang/` is `plicea/src/tools/languages/`; `core/` is `plicea/src/core/`; `site` is `etalii.adp.ide.plicea.site`; `akmeon` is `etalii.adp.ide.akmeon`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to I) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; the ticks are pull requests here, several parts at once. Full test runs on the Mac mini or in the pull request's checks, never in the cloud container. Every new tool has `runsOn`, `discovery`, agent functions with a title and an effect, typed and validated parameters, ids as base36 UUIDs of 25 characters, and reports only through the Problems.

## Phase 1: Setup

- [x] T001 Read what the shared part is made from: `plicea/src/tools/ide/ide-debug/0.0.1/` (`dap.ts`, `sessions.ts`, `client/part.ts`, `client/reach.ts`), `core/service/workspace/tool-calls.ts`, `tool-host.ts`, `tool-io.ts`, `project.ts`, `core/platform/kind.ts`, `core/platform/service/statement.ts`, `tool-service.ts`, `core/client/common/ide/tools/code.ts` and `code.tsx`, `plicea/src/tools/libraries/library-dotnet/0.0.1/debug-install.ts`, `plicea/docs/tools.md` and `docs/system-tools.md`; build with `npm ci`, `npm run generate`, `npm run build`

## Phase 2: Foundational (blocks every user story)

### Part A: the shared part

- [x] T002 Test first in `plicea/test/unit/tool-serves.test.ts`: a tool without a kind that says `serves: ['.x']` answers a call asked by its type for an item of the project with a `file` argument ending in `.x`, without having been added; it is refused for a file of another ending, for an address outside the project, and for a tool that says no `serves` [FR-002, R3]
- [x] T003 `ToolShared.serves` in `core/platform/kind.ts`, gathered into the tools' set (`core/loader/set.ts`, `plicea/scripts/tools.mjs`) and told to the page with the tools it is given; `core/service/workspace/tool-calls.ts` answers a serving tool as T002 says; `plicea/docs/tools.md` says it [FR-002, FR-004]
- [x] T004 Test first in `plicea/test/unit/found-by-service.test.ts`: findings a call tells with `found(source, { file: findings })` are listed in the Problems of the project at their files, replace what the same source said of the same file before, stand beside the findings of `checks`, leave when the tool is unloaded, and one equal in file, line, column and message to a finding of another source is listed once [FR-010, FR-020, R6]
- [x] T005 `Finding` gets `endLine`, `endColumn`, `code`, `source` and the severity `remark` in `core/platform/service/statement.ts`; `ToolServiceHost.found` in `core/platform/service/tool-service.ts` and `core/service/workspace/tool-host.ts`, kept by `core/service/workspace/project.ts` in the store of findings by file (spec 124, part B); the Problems show the code and the source (`plicea/src/tools/ide/ide-problems/0.0.1/`) [FR-010, FR-020]
- [x] T006 [P] Test first in `il/tests/lsp.test.ts`, against a small server written for the tests (`il/tests/server.mjs`, started as a program): initialize, a request and its answer, a notification either way, a request that is cancelled, a request that times out after 5 s, a server that ends in the middle, and a frame split over several chunks [R1]
- [x] T007 `il/tool.ts` (a system tool: `system: true`, `runsOn` web and local, needs `ide-debug`, `ide-io`, `ide-problems`, `ide-settings`, `ide-shell`), `il/lsp.ts`: the client of T006 on `ToolCallIo.start` with `input` and `bytes`, with the framing of `ide-debug`; registered in `core/loader/system.ts` (`IDE_TOOLS`) [FR-001, R1]
- [x] T008 Test first in `il/tests/sessions.test.ts`, with the test server and a clock of the test: a session starts on the first `opened` and not before; two projects have two programs; it ends after the idle time and starts again on the next ask; a program that ends by itself is started again three times at most and then `stopped`, with one finding of the project that says why; `restart` starts it again; switching it off or unloading the tool ends it and takes its findings away; the states are exactly `not-installed`, `off`, `untrusted`, `starting`, `running`, `stopped` [FR-005 to FR-009, data-model]
- [x] T009 `il/served.ts` (`LanguageSaid` of [contracts/language-tool.md](contracts/language-tool.md): `name`, `endings`, exactly one of `program` and `builtIn`, `needs`) and `il/sessions.ts`: one session per project and language, its state, open files with their versions, idle end, restarts, what the program is told at the start, findings told through `found`, and the topic `language` to the pages [FR-005 to FR-011]
- [x] T010 Test first in `il/tests/calls.test.ts`: each call of [contracts/language-calls.md](contracts/language-calls.md) takes and answers what its row says; an answer for an older `version` is nothing; `offers` holds only what the server said it can; `definition` and `uses` answer files of the project only; a built-in language answers the same calls through a worker [FR-011, FR-018, FR-019]
- [x] T011 `il/calls.ts` (`languageCalls`), `il/functions.ts` (`languageFunctions`: `_findings` and `_state` of [contracts/agent.md](contracts/agent.md), with `meta`), `il/public.ts`; settings `toolSettings.<language>.on` and `toolOwn.language.idle` (ten minutes by default) with their panel rows; `il/tests/words.test.ts` fails on a word of any language tool's `tool.ts` or description in `il/` [FR-001, FR-008, FR-042, SC-010]
- [x] T012 `il/client/part.ts`, `reach.ts`, `state.ts`: the page's part tells the session the text of a shown file at most every 150 ms (`opened`, `typed`, `closed`), follows the topic `language`, and shows the state of the shown file's language in the status bar with its row (state, version, memory, Restart, what is missing and the way to the settings); `il/docs/readme.md`, `plicea/docs/system-tools.md`, `docs/architecture.md` [FR-007, FR-011]

**Checkpoint**: with the test server as a language of the tests, its findings are in the Problems, and nothing in `il/` names a language. Part A is a pull request.

## Phase 3: User Story 2 and User Story 1 - install with one press, and Python (P1)

**Independent test**: quickstart 4.

### Part B

- [x] T013 [US2] Test first in `il/tests/install.test.ts`, against a file server of the test on the loopback: a good archive of each `unpack` (`zip`, `tar.gz`, `tgz`, `gz`, `nupkg`) ends as `<programs>/<name>-<version>/` with its `program` there; a wrong `sha256`, a refused address, a cancelled signal and an archive with an entry that leaves the folder or a link each leave nothing behind and are refused with a sentence; progress is told; a system without an entry gives a message and no fetch; Remove deletes the folder [FR-022 to FR-028, contracts/installable.md]
- [x] T014 [US2] `il/install.ts` (`Installable`, download with `ToolCallIo.ask`, SHA-256, unpacking without a shell) and `languageFound` in `il/public.ts`: what the setting comes to, or a `ToolFetchable` labelled `Download and install` whose message names the program, publisher, version, licence and size [FR-022, FR-023, FR-025, FR-026]
- [x] T015 [US2] `ToolFetchable.fetch.run` is handed `{ progress, signal }`, and a found setting may say `removes`, in `core/platform/service/tool-service.ts` and `core/service/workspace/tool-calls.ts`; the Settings dialog (`plicea/src/tools/ide/ide-settings/0.0.1/`) shows the progress, Cancel and Remove, and reports a failure in the Problems; the .NET debugger's button (`library-dotnet/0.0.1/debug-install.ts`) keeps working [FR-024, FR-026, FR-027]
- [x] T016 [US1] `lang/language-python/0.0.1/`: `tool.ts` (`serves: ['.py', '.pyi']`, `named`, `io`, `runsOn: ['local']`, `discovery`), `service/service.ts` with the language and its installable (ty, one stated version, per system the address, size and SHA-256 from Astral's release), `settings.ts`, `settings-schema.json`, `docs/readme.md`, `package.json` by `node scripts/tool-npm.mjs`; `tests/` with the description's shape and, under `LANGUAGE_PROGRAMS=1`, a deliberate error in a copy of the Reading collector example found within 2 s and gone after its correction [FR-031, FR-039, US1, SC-002]
- [x] T017 [US1] A served file whose language is `not-installed` shows one line with the way to the tool's settings; in the online version one line that its language service needs Plicea on one's own computer (`il/client/state.ts`); page walk in `plicea/test/e2e/run.mjs` for both, with the test server [US1 scenario 5, US2 scenario 1]

**Checkpoint**: SC-001, SC-007 (Linux) and SC-012 hold for Python. Part B is a pull request.

## Phase 4: User Story 3 - every `.adp` format (P1)

**Independent test**: quickstart 3, first half.

### Part C

- [x] T018 [P] [US3] Test first in `plicea/src/tools/libraries/library-language-data/0.0.1/tests/`: JSON and YAML texts against a schema give the expected findings with their places (wrong type, value not allowed, unknown key, missing key, broken form), completion offers the keys and the allowed values of a place as text of the language, and a described key answers its description; a test set of good and broken files with the findings expected of each [FR-034, FR-037, SC-005]
- [x] T019 [US3] `library-language-data/0.0.1/`: `tool.ts`, `public.ts`, `worker/worker.ts` bundling `vscode-json-languageservice`; `yaml.ts` turns a text read with `yaml` into the tree that service checks, and completes and describes from the schemas that match a place; no `eval` or `new Function` in `worker.js` (a check of `tests/`) [R4]
- [x] T020 [US3] `lang/language-adp/0.0.1/`: serves `.adp`; the schema of a file is that of the tool its `kind` names (each tool's `settings-schema.json`, the common definitions inlined), and for a file without a `kind` what its owner says; its findings are the `checks` of those files; descriptions added to the schemas of keys that have none [FR-034]
- [x] T021 [US3] One definition: compare the findings of `core/service/workspace/settings-checks.ts` and of `language-adp` over every example and the test set in `lang/language-adp/0.0.1/tests/same.test.ts`; where equal, the service's findings replace the check's in the program and the online version; a difference goes to `record.md` and is listed once [FR-035, R5]
- [x] T022 [US3] `lang/language-adp/0.0.1/tests/examples.test.ts`: every `.adp` file under `plicea/examples/` has no finding; the agent's `adp_findings` answers them; `docs/readme.md` [SC-005, FR-042]

**Checkpoint**: online, a broken `.adp` value is in the Problems. Part C is a pull request.

## Phase 5: User Story 4 - help in the editor (P2)

**Independent test**: quickstart 3 and 5.

### Part D

- [x] T023 [US4] Walks first in `plicea/test/e2e/run.mjs`, online with an `.adp` file and in the program with the test server: an underline at a finding's place in its severity's colour and its message under the pointer; a description after the pointer rests; completion on Ctrl+Space and while typing, put in by Enter as one Undo of the field; Go to Definition into another file and Back; Find Usages lists and opens; nothing is offered that `offers` lacks; with a server that never answers, a typed key is drawn within 50 ms [FR-012 to FR-016, FR-018, FR-019, SC-004]
- [x] T024 [US4] `PageLanguage` in `core/client/common/tool/contract.ts` and `given-parts.ts` (`languagePart`), served by `il/client/part.ts` as [contracts/page-language.md](contracts/page-language.md) says [FR-012 to FR-016]
- [x] T025 [US4] `core/client/common/ide/tools/code.ts` and `code.tsx`: a layer of underlines over the lines, drawn from `marks`; the place of the pointer and of the cursor as line and column by the measured letter; asks made after a key was drawn, answers for an older text dropped [FR-012, FR-019]
- [x] T026 [US4] `core/client/common/ide/tools/code-help.ts` and `code-help.tsx`: the description popup, the completion list (arrows, Enter, Tab, Escape, typing narrows it) and the list of uses, with `tools.css`; the keys of the contract in `core/client/common/keys.ts` and the keyboard settings; the commands in the editor's context menu, no item ending in an ellipsis [FR-013 to FR-016, FR-021]
- [x] T027 [US4] `il/functions.ts` gains `_describe`, `_definition` and `_uses` with `meta`; tests in `il/tests/functions.test.ts`; `plicea/docs/ide-page.md` says the editor's help [FR-042]

**Checkpoint**: SC-002 to SC-004 hold online for `.adp` and with Python in the program. Part D is a pull request.

## Phase 6: User Story 5 - JSON, YAML, CSS and HTML (P2)

**Independent test**: quickstart 3, second half.

### Part E

- [x] T028 [P] [US5] `plicea/src/tools/adp-users/source-json/0.0.1/`, `source-yaml/0.0.1/` and `source-css/0.0.1/`: editor tools (`tool: 'code'`, `word: 'Editor'`, `files: true`, `adopts: true`) with `client/language.ts`, `disk/` starters for a person and for the agent, `discovery`, `runsOn` web and local, docs, ids and rows in `plicea/docs/tools.md`; a file another tool opens in a form of its own stays with it, with Open In for the text editor [FR-036, FR-038]
- [x] T029 [P] [US5] `lang/language-json/0.0.1/` and `lang/language-yaml/0.0.1/` on `library-language-data`: the schema a file names by `$schema` (JSON) or its first comment line (YAML) where it is in the project or comes with Plicea; one from the internet only with the setting `toolOwn.<language>.fetchSchemas` on, off by default, and one line that says why a file is checked for its form only [FR-037]
- [x] T030 [P] [US5] `lang/language-css/0.0.1/` and `lang/language-html/0.0.1/`: workers bundling `vscode-css-languageservice` and `vscode-html-languageservice`; the HTML editor (`document-html`) keeps its tool and gets the service [FR-036]
- [x] T031 [US5] Tests in each tool's `tests/` (a good and a broken file, completion, description, no generated code in `worker.js`) and a walk online that adds one file of each of the four, breaks and corrects it; a walk that opens a project and no served file downloads no worker [US5, SC-006]

**Checkpoint**: Part E is a pull request.

## Phase 7: User Story 6 - C#, Rust and TypeScript (P3)

**Independent test**: quickstart 6.

### Part F

- [x] T032 [US6] Test first in `il/tests/trust.test.ts`: a language whose `program.runsCode` is true stays `untrusted` and starts nothing until `trust` was called with true by a page of the person; the agent's functions and a guest cannot call it; the answer is kept per person in the data folder and not in the project; a project the wizard made on this computer is trusted; trust can be taken back [FR-029, FR-030, FR-043, SC-008]
- [x] T033 [US6] `il/trust.ts`, `ToolServiceHost.madeHere` noted by `core/service/workspace/create.ts`, the question on the page (`il/client/trust.ts`: what trusting allows, Trust Project, Not Now) and the same from the language's row [FR-029, FR-030]
- [x] T034 [P] [US6] `lang/language-csharp/0.0.1/`: serves `.cs`; the Roslyn language service as an installable and the .NET runtime as a second one with a setting of its own; told the solution or project to open; started with its telemetry off; `runsCode: true`; tagged `preview` [FR-031, FR-039, US2 scenario 5]
- [x] T035 [P] [US6] `lang/language-rust/0.0.1/`: serves `.rs`; rust-analyzer as an installable; `runsCode: true`; the Rust tools it needs get a button only where they install into Plicea's folder with no change of the computer, and otherwise FR-028's line [FR-028, FR-039]
- [x] T036 [P] [US6] `lang/language-tscript/0.0.1/`: serves `.ts`, `.tsx`, `.js`, `.jsx`, `.mts`, `.cts`; TypeScript's platform package as an installable; findings equal to those of spec 124's check or of a build are listed once (T004) [FR-020, FR-039]
- [x] T037 [US6] Each of the three: `tests/` for the description's shape and, under `LANGUAGE_PROGRAMS=1`, the walk of quickstart 5 on its Atlas example; `docs/readme.md`; rows in `plicea/docs/tools.md` [US6]

**Checkpoint**: Part F is a pull request.

## Phase 8: User Story 7 - ADP's own languages (P3)

### Part G

- [x] T038 [P] [US7] `lang/language-adp-specifications/0.0.1/`: serves `.dis`, `.did`, `.des`, `.ded`, `.fbl` with copies of their published schemas, each with a `PROVENANCE.md` (repository, path, commit, SHA-256) and a script that refreshes and checks them; `tests/` hold every example of those languages in `etalii.adp/specifications/` to no finding (read through `plicea/test/unit/etalii-adp.ts`) [FR-040, SC-005]
- [ ] T039 [US7] `lang/language-atd/0.0.1/`: serves `.atd` with the language service of spec 035, in the online version by its build for a browser and in the program the same; where that build cannot be had from here, the task stops with a card for Peter and `record.md` says so [FR-040]

**Checkpoint**: Part G is a pull request.

## Phase 9: User Story 8 - renaming (P3)

### Part H

- [ ] T040 [US8] Test first in `il/tests/rename.test.ts` and a walk: `rename` without `apply` lists the files and changes nothing; with `apply` every file changes as one step of the history, and one Undo takes all back; a file that cannot be changed refuses all of it with the reason [FR-017, FR-033, SC-011]
- [ ] T041 [US8] `rename` in `il/calls.ts` writes through the project's history as one step; the page asks the new name beside the old one, shows the files first, and applies on OK (`core/client/common/ide/tools/code-help.ts`); `_rename` for the agent with `meta` saying that it changes files [FR-017, FR-042]

**Checkpoint**: Part H is a pull request.

## Phase 10: User Story 9 and polish - agent, guests, documentation, measurements

### Part I

- [ ] T042 [US9] `plicea/test/unit/agent-language.test.ts`: with the test server, the agent reads findings, asks what a name is, where it is defined and used, renames, and is told in one sentence where a language is not installed, off or untrusted; it reaches no install and no trust [FR-042, FR-043, US9]
- [ ] T043 [US9] Guests: the findings of language services are in a guest's Problems, and a guest's editor gets the help of the built-in services where a guest edits text; what spec 124's part F leaves open goes to `record.md` [FR-044]
- [ ] T044 [P] Documentation: `plicea/docs/tools.md` (how a language tool is written, FR-004), each language's page with what FR-041 names, `site/docs/` pages for a person using it, and the catalogue of `akmeon` through its refresh procedure, with screenshots that only illustrate [FR-041]
- [ ] T045 Try every installable on Windows (Fractal) and macOS (Mac mini): install, check a file, remove, nothing left; no program and no download before a press or the trust answer; no connection but those asked for while each service runs [SC-007, SC-008, SC-009]
- [ ] T046 `specs/126-plicea-language-services/record.md`: SC-001 to SC-012 as measured, the differences found while building, and what was not tried

## Phase 11: User Story 10 - findings as in a JetBrains IDE, and context actions (P2)

Added 25 December 2026 on the owner's report of the C# language service.

### Part J

- [ ] T047 [US10] Test first in `il/tests/typed-and-fixes.test.ts` with the test server: a language service that takes changes as pieces is told the piece that changed and stays; one that reads a project first is asked for findings only once it said so; a finding said under two names is one; the cause of an ending is the error it wrote [FR-045, FR-046, FR-048, FR-051]
- [ ] T048 [US10] `il/sessions.ts` and `il/client/state.ts`: changes as pieces, the wait for the project, a call made for the file's own item so a file under a link has its path on disk; `lang/language-csharp/0.0.1/service/service.ts` names what Roslyn tells once it read the project [FR-045, FR-046]
- [ ] T049 [US10] `core/client/common/ide/tools/code-marks.ts`, `code.tsx` and `core/client/common/css/tools.css`: the looks of a finding (wave by severity, dotted hint, faded, struck through), every finding of a place with its rule in the hover; `plicea/test/unit/code-marks.test.ts` [FR-047, FR-048]
- [ ] T050 [US10] The calls `fixes` and `fix` in `il/calls.ts`, both functions of the agent with their meta; Show Context Actions in `core/client/common/ide/tools/code-help.ts` (Alt+Enter, Alt+Shift+Enter for the first, first line of the context menu, links in the hover, Navigate menu), groups as submenus; Roslyn's nested and fix-all actions in `lang/language-csharp`; the walk `plicea/test/e2e/language-code.mjs` [FR-049, FR-050]
- [ ] T051 [US10] Try on Windows (Fractal) with the real Roslyn language server: an hour's typing in the C# example, the marks, a fix applied and taken back [SC-013]

**Checkpoint**: Part J is a pull request, after part I.

## Dependencies

- Phase 2 (part A) blocks everything. Part A itself waits for spec 124's part B (plicea PR 470) for the store of findings by file.
- B and C need A and are independent of each other. D needs A; its walks need B's test server and C's `.adp`.
- E needs C and D. F needs B and D. G needs C and D. H needs D. I comes last; T044 can start once D merged.
- Within a part, the test task comes first and is seen failing.

## Parallel examples

- T006 beside T002 to T005; T018 beside part B; T028, T029 and T030 at once; T034, T035 and T036 at once.

## Implementation strategy

The first increment a person can use is parts A, B and C: Python checked on one's own computer with one press to install, and every `.adp` file checked online. Part D makes it visible while typing. Each later part adds languages on the same mechanism and can wait without holding up the others.
