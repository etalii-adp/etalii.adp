# Tasks: A Quicker New Project Wizard in Plicea

**Input**: [plicea-new-project-wizard.spec.md](plicea-new-project-wizard.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `wz/` is `plicea/src/core/client/wizard/`; `storage/` is `plicea/src/core/storage/`; `service/` is `plicea/src/core/service/`; `site` is `etalii.adp.ide.plicea.site`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to F) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; plicea.net's page a pull request into `etalii.adp.ide.plicea.site`; the ticks pull requests here, several parts at once. Full test runs on the Mac mini or in the pull request's checks; in a cloud container one test file or one walk at a time. No menu item ends in "..."; logic in `.ts`, only the view in `.tsx`.

## Phase 1: Setup

- [ ] T001 Read the wizard as it is: `wz/wizard.ts`, `wz/wizard.tsx`, `wz/wizard-shared.ts`, `wz/wizard.css`, `service/common/catalogue/wizard.ts`, `service/common/wizard-plan.ts`, and the wizard's walks in `plicea/test/e2e/run.mjs` (those named `wizard:`, `examples:` and `knowledge management:`); build with `npm ci`, `npm run generate`, `npm run build`

## Phase 2: Foundational (blocks every user story)

### Part A, first half: the answers as one value

- [ ] T002 Test first in `plicea/test/unit/wizard-answers.test.ts`: for every kind of solution, answers made of the kind alone hold its `suggests` that it is asked about, no recipe aside, `path` empty, `branch` `main`, no remote; the request they make names every recipe those choices bring, in the wizard's order; switching a choice changes `chosen` and adds it to `touched`; the summary counts the items and recipes that would be made; what stops a project is a list with the step each is about (no start, a name that cannot be used, a repository whose fields are incomplete) [FR-003, FR-004, FR-021, contract create-project.md rule 4]
- [ ] T003 `wz/wizard-answers.ts`: the `Answers` of [data-model.md](data-model.md) (`name`, `named` `typed` or `suggested`, `start` exactly one of none, a kind, an example or empty, `chosen`, `touched`, `aside`, `workspace`, `path`, `branch`, `remote`, `step`), `startWith`, `switchChoice`, `requestOf`, `summaryOf`, `stopsOf`, as plain functions of the catalogue's sizes, questions and recipes, with no markup and no storage [FR-003, FR-004, R1]
- [ ] T004 `projectName` moves from `service/common/wizard-plan.ts` to `storage/rules.ts` ("not empty, none of `\ / : * ? " < > |`"), read by the service from there; a function beside it says which of empty, taken and cannot-be-used a name is, given the names of the projects. Tests in `plicea/test/unit/wizard.test.ts` stay green and gain the three cases [FR-022, R2]
- [ ] T005 `wz/wizard.ts` holds one `Answers` in place of its loose variables and draws every step from it; `createProject` sends `requestOf(answers)`. No behaviour changes: every walk of the wizard passes as it is

**Checkpoint**: the wizard behaves as today, on one value.

## Phase 3: User Story 1 - a project that fits in three acts (P1), with the name said while typed (part of User Story 5)

**Independent test**: quickstart 1, 2 and 9.

### Part A, second half

- [ ] T006 [US1] Walks first in `plicea/test/e2e/run.mjs`: (a) for every kind of solution and every example, a project made with a kind, a name and Create Project on the first step has the same Explorer lines, brief, branch and remotes as one made through every step with nothing changed; (b) Create Project is offered on every step once a start and a usable name are there, and not before; (c) a name that is empty, taken or holds `/` is said beside the name while it is typed, before anything is pressed; (d) the summary on every step names the name, the kind, the items and recipes and the place; (e) the first step is done with the keyboard alone [SC-001, SC-007, SC-008]
- [ ] T007 [US1] The name is asked on the first step, beside the kinds and the examples, in `wz/wizard.tsx` and `wz/wizard.ts`; the step "Name and location" keeps the workspace, the location and the branch and shows the name as well; a suggested name follows the example, a typed one never changes [FR-001, spec Edge Cases]
- [ ] T008 [US1] Create Project beside Next on every step, offered when `stopsOf` is empty; Next leads through the steps as today; on the last step only Create Project. A step that was passed over stays open to go to [FR-002, FR-006]
- [ ] T009 [US1] The summary under the list of steps in `wz/wizard.tsx` and `wz/wizard.css`: name, start, items and recipes, place, repository, and one line for what stops the project that goes to its step when pressed; one line on a narrow window; said to a screen reader when it changes [FR-021, FR-024, FR-027, R8]
- [ ] T010 [US1] The name's refusal beside it while it is typed, in words that say which of the three it is [FR-022]
- [ ] T011 [US1] The walks of the wizard that press Next before a name exists type the name first; `plicea/docs/program.md` says the two ways of making a project [R12]

**Checkpoint**: SC-001, SC-007 and SC-008 hold. Part A is a pull request.

## Phase 4: User Story 4 - an empty project (P2, first half)

**Independent test**: quickstart 8.

### Part B (needs part A)

- [ ] T012 [US4] Tests first in `plicea/test/unit/wizard.test.ts`: a request with `empty` makes a project that is the solution alone, with no area, no item and no brief, and opens; `empty` beside a kind, a choice, a recipe or an example is refused with the code `invalid`; a first area can be added to it [FR-005, contract create-project.md rules 1 and 2]
- [ ] T013 [US4] `bool empty = 10` on `CreateProjectRequest` in `storage/contract/adp/storage/v1/projects.proto`, generated; `service/common/wizard-plan.ts` plans an empty project; `service/workspace/create.ts` and `service/workspace/stores/projects.ts` make it; every backend answers it; `plicea/docs/storage.md` [FR-005, R3]
- [ ] T014 [US4] "Empty project" on the first step in `wz/wizard.tsx`, a start of its own in `wz/wizard-answers.ts`; the steps on technology, delivery and recipes ask nothing of it, as of a copy of an example. A walk in `plicea/test/e2e/run.mjs` makes one and adds its first area in the Explorer [FR-005]

**Checkpoint**: part B is a pull request.

## Phase 5: User Story 2 - a choice found without reading every choice (P1), and examples that can be read (User Story 4, second half)

**Independent test**: quickstart 3 and 4.

### Part C (needs part A)

- [ ] T015 [US2] Walks first in `plicea/test/e2e/run.mjs`, on a window of 1280 by 800: for each of the six kinds the steps on technology and delivery show every question and every chosen and usual choice with nothing to scroll, also with all eleven knowledge tools chosen; "more" shows the rest and a choice made there stays in sight; typing `rust` leaves only what matches across all questions, clearing brings all back, and nothing matching says so; the recipes show by area with kept and offered counts, an area opens and closes and is kept or put aside in one act; the focus on a recipe marks its lines in the hierarchy and brings them into sight; each example's whole description can be read, also on a narrow window [SC-003, SC-004]
- [ ] T016 [US2] A question as one line in `wz/wizard.tsx` and `wz/wizard.css`: its title, the chosen and usual choices as small switches, "N more" that opens it to today's cards; which questions are open is the page's own, not part of the answers. Tried on all six kinds and a narrow window before T017 [FR-007, R7]
- [ ] T017 [US2] The search on the steps on technology, delivery and recipes: every typed word, in any order and case, in the name or the description; a question or area with a match opens; one line and "Clear" when nothing matches. The matching is a function of `wz/wizard-answers.ts` with a unit test [FR-008, R6]
- [ ] T018 [US2] The recipes by area: kept and offered counts, open and closed, all of one area kept or put aside, beside the same for all [FR-009]
- [ ] T019 [US2] A recipe that is pointed at or has the focus marks what it adds in the hierarchy and scrolls it into sight; nothing moves for a person who asked for less motion [FR-010]
- [ ] T020 [P] [US4] The examples show their whole description and what they show [FR-011]
- [ ] T021 [US2] A unit test in `plicea/test/unit/wizard-answers.test.ts` that every choice and recipe the tools of the build bring is reachable in the page's lists, and that one a test tool brings appears without a change to the wizard [FR-012]

**Checkpoint**: part C is a pull request.

## Phase 6: User Story 3 - nothing a person answered is lost (P2)

**Independent test**: quickstart 5, 6, 7 and 10.

### Part D (needs part A; after part C, which changes the same files)

- [ ] T022 [US3] Tests first in `plicea/test/unit/wizard-answers.test.ts`: another kind keeps every touched choice it is asked about, in the direction it was touched, replaces what was only usual, and keeps the recipes aside that are still offered; a kept entry is restored through the same check, and what names a choice, recipe, example, kind, workspace or hosting service that is gone is left out and counted; an entry that is not JSON, has another `version` or shape, or is older than 30 days is absent; an entry with an address in it is not accepted; what is written holds no address [FR-013, FR-015 to FR-017, contract kept-answers.md rules 1 to 4, R5]
- [ ] T023 [US3] `anotherKind`, `kept`, `restored` and `remembered` in `wz/wizard-answers.ts`; choosing another kind in `wz/wizard.ts` uses the first in place of clearing [FR-013]
- [ ] T024 [US3] `wz/wizard-kept.ts` reads, writes and forgets `plicea-wizard-<person>` (and `plicea-wizard` where the storage has no accounts), the name listed with the others in `storage/local.ts`; written when the wizard is left with a start chosen (Cancel, Escape, `pagehide`), removed when its project is made; nothing where the browser keeps nothing [FR-014, FR-015, FR-017, R4]
- [ ] T025 [US3] The offer on the first step: what was being made, at which step and when, with "Go on" and "Start again"; one line when something was left out [FR-014, FR-016, R9]
- [ ] T026 [US3] When a project is made, its hosting service and fields, workspace and branch are remembered and filled in for the next, with "Not now" one press away; for a kind of solution its choices and recipes aside, offered as "As last time" on that kind [FR-018, FR-019, R10]
- [ ] T027 [US3] "Forget what the wizard remembers" on the first step removes the entry in one act [FR-020]
- [ ] T028 [US3] Walks in `plicea/test/e2e/run.mjs`: leave and go on; a second project remembers; forget; another person on the same browser is offered nothing; the walk that asserts a cancelled wizard remembers nothing becomes "offers, and applies none until asked" [SC-005, SC-006, R12]

**Checkpoint**: part D is a pull request.

## Phase 7: User Story 5 - told what is wrong where the person is (P3)

**Independent test**: a location that holds a repository, and a storage that refuses.

### Part E (needs part A; after part D)

- [ ] T029 [US5] Walks first in `plicea/test/e2e/run.mjs`: a location that holds a repository or a listed project is said in the summary before the project is made; a refusal by the storage goes to the step it is about, says why there and keeps every answer; a project that takes long takes no second Create Project
- [ ] T030 [US5] `ReadRepositoryAt` is asked whenever the name, the path or the workspace changes, after a short pause, on any step, and its answer is part of the summary; a path a listed project has is said from the list [FR-023, R11]
- [ ] T031 [US5] A refusal names its step (the name, the location or the repository) and the wizard goes there with every answer kept [FR-024]

**Checkpoint**: part E is a pull request.

## Phase 8: Polish

### Part F

- [ ] T032 [P] `plicea/docs/program.md`, `plicea/docs/storage.md` and `plicea/docs/where-things-are.md`: the short and the detailed way, the empty project, what is remembered and how it is forgotten; the screenshots of the wizard under `plicea/docs/screenshots/` taken again [FR-029]
- [ ] T033 [P] plicea.net's documentation in `site/docs/`: starting a project, from a person's point of view, with no commit named and screenshots only as illustration [FR-029]
- [ ] T034 `record.md` in this folder: SC-001 to SC-009 as measured, SC-002 and SC-009 by hand, and every difference between the code and this specification found while building
- [ ] T035 The status lines of the specification and the plan say what was built

## Dependencies

- T002 to T005 block everything.
- Part A (T006 to T011), then B (T012 to T014), C (T015 to T021), D (T022 to T028), E (T029 to T031) in that order, since B to E change the same files of the wizard; each needs only A in what it builds on.
- F (T032 to T035) last. T032 and T033 are in different repositories and can be made at once; T020 touches only the examples' cards.

## Covered

Every FR of the specification is claimed: FR-001 T007; FR-002 T008; FR-003, FR-004 T002, T003, T006; FR-005 T012 to T014; FR-006 T008; FR-007 T016; FR-008 T017; FR-009 T018; FR-010 T019; FR-011 T020; FR-012 T021; FR-013 T022, T023; FR-014 T024, T025; FR-015 to FR-017 T022, T024; FR-018, FR-019 T026; FR-020 T027; FR-021 T009; FR-022 T004, T010; FR-023 T030; FR-024 T009, T031; FR-027 T006, T009; FR-029 T032, T033. FR-025 (a page of its own), FR-026 (what a project is made of) and FR-028 (both backends, both themes, a narrow window) are claimed by no single task: they are what the existing walks of the wizard hold, which every part keeps passing, with T006 (a) for FR-026.

## Strategy

Part A alone is the first thing worth having: after it a project is two presses and a name. Each later part is useful without the ones after it.
