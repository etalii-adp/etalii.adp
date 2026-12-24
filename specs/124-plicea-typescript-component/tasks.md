# Tasks: The TypeScript Component Compiles in Plicea

**Input**: [plicea-typescript-component.spec.md](plicea-typescript-component.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `core/` is `plicea/src/core/`; `ts/` is `plicea/src/tools/libraries/library-typescript/0.0.1/`; `nodejs/` is `plicea/src/tools/libraries/library-nodejs/0.0.1/`; `comp/` is `plicea/src/tools/adp-users/component-tscript/0.0.1/`; `problems/` is `plicea/src/tools/ide/ide-problems/0.0.1/`; `map/` is `plicea/examples/components/outage-map/`; `site` is `etalii.adp.ide.plicea.site`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to G) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; plicea.net's pages a pull request into `etalii.adp.ide.plicea.site`; the ticks pull requests here, several parts at once. Full test runs on the Mac mini or in the pull request's checks. Every change of a tool keeps its agent functions and its collaboration in step; every error goes to the Problems and nowhere else; agent parameters are typed and checked; no menu item ends in an ellipsis; tabs are the shared ones; a library is a tool that others declare as a dependency; no tool code outside the tool folders and no generated gatherer; every id a base36 UUID.

## Phase 1: Setup

- [ ] T001 [P] Part C: `typescript` 6.0.3 under the alias `typescript-6`, `@types/react` and `csstype` in `plicea/package.json` at exact versions, their licences (Apache-2.0, MIT) in the list of open-source software that `plicea/scripts/open-source.mjs` makes; Plicea's own `tsc` stays version 7 [R1]

## Phase 2: Foundational (blocks user stories 1, 3 and 4)

### Part A: work a tool does beside the service

- [x] T002 Test first in `plicea/test/unit/tool-worker.test.ts`: a tool with `worker/worker.ts` answers an ask; one ask at a time per tool and project; an ask ended through `signal` before it began never runs, and the answer of one that runs is dropped; a worker that throws or passes `timeoutMs` is refused with a sentence and the next ask starts a new one; asking a tool that is neither the asking one nor one it needs is refused; five minutes without an ask, or the unloading of its version, ends it [contract tool-worker.md]
- [x] T003 `ToolWork` and `ToolWorkers` in `core/platform/service/tool-work.ts`; `worker` on `ToolServiceHost` in `core/platform/service/tool-service.ts` and on what an agent function is handed in `core/platform/service/agent.ts` [contract tool-worker.md]
- [x] T004 `plicea/scripts/tool-package.mjs` builds `worker/worker.ts` as one self-contained `worker.js`, with nothing lent, and names it `worker` in `tool.json`; `ToolPackage.worker` and `packageRefused` in `core/loader/loaded.ts`; a package without it stays valid; the desktop's, the hostable's and the site's copies of the packages hold it. Tests in `plicea/test/unit/packages.test.ts` [contract tool-worker.md, R3]
- [x] T005 `core/service/workspace/tool-workers.ts`: the queue, the time limits, the ending, over a port that starts a worker from the code of a package; `plicea/src/service/` gives it `worker_threads`, from the code as text with a limit on its memory, which the single executable can too [FR-012, R2]
- [x] T006 The online version: `core/client/worker/main.ts` and `core/client/worker/online.ts` ask a connected page over its control port to start a dedicated worker and are handed a port to it; `core/service/backends/worker/` starts it, under the content security policy Plicea has. A page that goes loses it: the ask is made again of another page, once, and waits for one where none is connected [R2]
- [x] T007 Page walk in `plicea/test/e2e/tool-worker.mjs`, with a tool made for the test: an answer from a worker in the online version; two tabs, of which the one that lent the worker closes in the middle of an ask; and `worker.js` is not fetched before the first ask [SC-006]
- [x] T008 `plicea/docs/tools.md` and `plicea/docs/architecture.md`: the `worker` side of a tool [contract tool-worker.md]

### Part B: checks of an item that is a folder (needs part A)

- [x] T009 Test first in `plicea/test/unit/folder-checks.test.ts`: findings listed on the file they are in, and on the item where the path is empty; checked again 150 ms after a file it read, or tried to read, changed, whoever changed it, also outside the item, and when a file is added or taken away; a newer change ends the one under way through `signal`; reading outside the project's folders answers undefined, and a link that leads out of them too; folders git ignores are left out of `files` and can be read; a failure is one warning of the item; opening the project does not wait for it; state `off` takes the findings away [FR-004, FR-006, contract folder-checks.md]
- [x] T010 `FolderChecks` and `FolderFinding` in `core/platform/service/statement.ts`, gathered in `core/loader/set.ts` and `core/loader/packaged.ts`; run by `core/service/workspace/folder-checks.ts`, which `core/service/workspace/project.ts` starts, tells of changes and takes findings of [FR-004]
- [x] T011 `Problem.tool_code` and the state of a check (`state` one of `off`, `waiting`, `checking`, `checked` or `failed`; `errors`, `warnings`, `missing`, `by`) in `core/storage/contract/adp/storage/v1/status.proto`, generated; carried through every backend; `core/storage/views.ts` [data-model.md]
- [x] T012 `host.problems.checked(item)` in `problems/client/reach.ts` and `reported.ts`, told of a change as of every change of the Problems; the Problems show the code of the tool with the message; choosing a finding opens its file at its place [FR-002, FR-006]
- [x] T013 A finished installation or build of an item asks for a new run of its folder check: a face on `ToolServiceHost` for the tool that did it [contract folder-checks.md, FR-008]
- [x] T014 `plicea/docs/tools.md` and `problems/docs/readme.md`: checks of a folder

### Part C: `library-typescript` (needs part A)

- [ ] T015 Test first in `ts/tests/typescript-check.test.ts`, with the test set `ts/tests/sets/`: components with known errors and installed packages (their declarations kept as fixtures), each with what `tsc --noEmit` of the same version recorded for it by `ts/tests/record.mjs`; the same errors at the same places with none missing and none added [SC-003]
- [ ] T016 [P] Test first in `ts/tests/findings.test.ts`: missing packages give one warning that names them all and nothing that follows from them; an own fault in a file that uses a missing package is still reported; an import of a style sheet or an image that is there is not reported, and one that is not there is; React's types are there without an installation, and the installed ones win; no `tsconfig.json`; one that cannot be read, extends another inside or outside the project, names an unknown option, references another project, has `plugins`, or names no file while there is none [FR-005, FR-009, FR-010, FR-011, edge cases]
- [ ] T017 `ts/tool.ts`, `package.json`, `settings-schema.json`, `docs/readme.md`, `ts/public.ts` with `checkTypeScript`, `ts/check.ts` (the options, the rounds of reading, what was read kept for the next check), `ts/findings.ts` (research R6 and R7) [FR-005, FR-007, FR-010, FR-011, contract library-typescript.md]
- [ ] T018 `ts/worker/worker.ts`: the compiler over the files it is handed, answering what it lacks; the last program of a component used for the next; the declarations of the language, the browser and React as text in the bundle [FR-007, FR-009, R4, R5]
- [ ] T019 [P] Time of a component of 200 source files in `ts/tests/large.test.ts`, checked and after an edit, as a guard against becoming many times slower, not as a measure [SC-007]

## Phase 3: User Story 1, a person sees type errors while working (P1), part D (needs B and C)

**Goal**: errors of a component come and go in the Problems with nothing installed. **Independent test**: quickstart section 3.

- [ ] T020 [US1] Test first in `comp/tests/component-check.test.ts`: the example component without an error; an error in one file caused by a change in another; corrected, gone; the setting switched off takes the findings away; a component linked at a fixed version is checked; a folder without TypeScript says nothing [FR-004, FR-013, edge cases]
- [ ] T021 [US1] `comp/service/service.ts` with `folderChecks` that calls `checkTypeScript`; `comp/tool.ts` with `needs` on `library-typescript`; the kind, its stored form and the canvas stay as they are [FR-001, FR-003, FR-004]
- [ ] T022 [US1] The setting `toolSettings.tscomponent.check`, "Check types", true where no level says it, at the levels of the project, the workspace and the host instance, in `comp/tool.ts` and `comp/settings-schema.json` [FR-013]
- [ ] T023 [US1] `comp/client/`: above the canvas of the component, in one line, the state of the last check: checking, no errors, the number of errors and warnings, off, or could not be checked, with the compiler and its version; choosing it opens the Problems. The canvas itself stays the shared one [FR-002]
- [ ] T024 [US1] The example: `map/src/parts.tsx` in place of `@atlas/design-system`, `map/src/env.d.ts`, `map/src/OutageMap.tsx`, `map/package.json`, `map/stories/`, `map/tests/`, `map/README.md`; its own `npm run build` and tests pass by hand; the counts in `plicea/test/unit/example.test.ts` and `examples.test.ts` [FR-023, R11]
- [ ] T025 [US1] Page walk `typescript component` in `plicea/test/e2e/`: online, open the example, break and correct a type, choose the error, and see the file at the place; no `worker.js` fetched for a project without a component [SC-001, SC-002, SC-005, SC-006]

## Phase 4: User Story 3, a person new to Plicea starts a component (P2), part D

**Goal**: a new component checks at once and builds at once. **Independent test**: quickstart section 5, step 1.

- [ ] T026 [US3] Test first in `comp/tests/starter.test.ts`: a component a person adds holds `package.json`, `tsconfig.json`, `.gitignore` and `src/index.ts` and checks without a finding; one the agent adds holds the first three alone and says nothing [FR-022, contract agent.md]
- [ ] T027 [US3] `comp/disk/starter.ts`, and what adding an item that is a folder lacks in `core/service/workspace/create.ts` or `write.ts` to start it with files [FR-022]

## Phase 5: User Story 2, a person builds a component on their own computer (P1), part E

**Goal**: Install, Build and Stop, with output as it comes. **Independent test**: quickstart section 4. T028 to T031 need nothing of the other parts; the rest needs part D.

- [ ] T028 [US2] Test first in `nodejs/tests/node-build.test.ts`, with a package that needs no network: the output of an installation and of a build told line by line as it comes; Stop ends the build and everything it started; a failed installation stops the build; a build that fails lists what the compiler said [FR-014, FR-015, FR-017]
- [ ] T029 [US2] `nodejs/calls.ts` and `nodejs/client/runner.ts`: install and build started as a run is, told as they come, stopped by their id, for the Node.js Solution and Project too [FR-015, R9]
- [ ] T030 [US2] `nodejs/calls.ts`: an item that is a folder with its `package.json` in it; the version of the compiler installed for it in the answer of a build [FR-014, data-model.md]
- [ ] T031 [US2] `plicea/src/tools/external/code-nodejs-project/` and `code-nodejs-solution/`: a Stop button while something is installed or built, and their readmes [FR-015]
- [ ] T032 [US2] Test first in `comp/tests/component-build.test.ts`: which of the five lines of data-model.md is shown in which situation; an error the check lists too is listed once; opening, checking and changing a component starts no command [FR-016, FR-017, FR-018]
- [ ] T033 [US2] `comp/service/` calls of `library-nodejs` for the component, `io` in `comp/tool.ts` as that library needs; `comp/client/`: Install, Build and Stop beside the state of the check, the state of the last build, the output, and where a build is not possible the button disabled with the line that says why [FR-002, FR-014, FR-018]
- [ ] T034 [US2] `comp/client/runs.ts`: Build as a run configuration of the title bar [FR-015]
- [ ] T035 [US2] Findings of a build in the Problems, one that the check lists at the same file, line, column and code left out [FR-017]
- [ ] T036 [US2] Walk in `plicea/test/e2e/component-build.mjs` against the program, in `test:workspace:3`: add a component, build it, stop a build, break it and build it [SC-004]

## Phase 6: User Story 4, the agent and a collaborator (P2)

**Goal**: the agent and a guest see and do what a person does. **Independent test**: quickstart section 5, steps 2 and 3.

- [ ] T037 [US4] Part D: test first in `comp/tests/agent.test.ts`, then `comp/service/agent/agent.ts` and `meta.ts`: `check` with `most` (a whole number from 1 to 200, 50 where none is given), its title and effect `reads`, waiting 30 s at most for a check under way [FR-019, contract agent.md]
- [ ] T038 [US4] Part E: `build` for the agent through the call of `library-nodejs`, under the rules of the Node.js Project, with the state of the last build in the answer of `check` [FR-019, FR-020]
- [ ] T039 [US4] Part F: test first in `plicea/test/unit/collaborate-problems.test.ts`: the host sends the findings and states of the items it shares and of no other, and each change; a message that is no list of findings is refused; no path outside what is shared is sent [FR-021]
- [ ] T040 [US4] Part F: the findings and states in the messages of a collaboration in `core/service/common/collaborate/` or where its protocol is, with the version of the protocol raised as its rules ask, and the contract of spec 102 in etalii.adp amended [FR-021]
- [ ] T041 [US4] Part F: `core/client/collaborate/main.ts`: the Problems window for a guest, read-only, for every tool; choosing one opens the shared item [FR-021]
- [ ] T042 [US4] Part F: walk in `plicea/test/e2e/problems-collaborate.mjs`: a guest sees an error come and go. With part E merged: a guest is offered no Install and no Build [FR-021]

## Phase 7: Polish, part G

- [ ] T043 `comp/docs/readme.md` with a new screenshot, `ts/docs/readme.md`, `plicea/docs/kinds.md` and `plicea/docs/ide-page.md`: what is checked and built, where, with which compiler, the defaults without a `tsconfig.json`, and what is not checked when packages are missing [FR-024]
- [ ] T044 [P] `site/docs/`: the TypeScript component from the point of view of a person using it, with a screenshot that illustrates [FR-024]
- [ ] T045 The build of the example compared with the same script run by hand on Windows, macOS and Linux; the walk of quickstart sections 3 to 5; results of SC-001 to SC-007 and what differed from this plan in `specs/124-plicea-typescript-component/record.md`. SC-001 needs a person who has never used Plicea, and is recorded as open until one has tried it [SC-001 to SC-007]

## Dependencies

- Part A (T002 to T008) comes before part B (T009 to T014) and part C (T001, T015 to T019), which can be made at once.
- Part D (T020 to T027, T037) needs B and C. Part E's changes of `library-nodejs` (T028 to T031) need nothing; the rest of E (T032 to T036, T038) needs D. Part F (T039 to T042) needs T011 for the states and is otherwise free.
- Part G (T043 to T045) comes last.

| Story | Tasks | Done when |
| --- | --- | --- |
| US1 | T020 to T025 | A type error comes and goes in the Problems online |
| US3 | T026, T027 | A new component has no finding |
| US2 | T028 to T036 | The example builds with one press |
| US4 | T037 to T042 | The agent answers the errors, and a guest sees them |

## At the same time

- After part A: B (`core/`) and C (`ts/`) touch other files. T028 to T031 can be made beside any of them.
- In part C: T016 and T019 beside T015. In part G: T044 beside T043.

## Strategy

The first version that is of use is parts A to D: user stories 1 and 3 and the agent's `check`. E adds the build, F the guests. Each part leaves `develop` working, and A, B and C change nothing a person sees.
