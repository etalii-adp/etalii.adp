# Tasks: A New Project Wizard for Every Field of Work in Plicea

**Input**: [plicea-wizard-every-field.spec.md](plicea-wizard-every-field.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `wz/` is `plicea/src/core/client/wizard/`; `cat/` is `plicea/src/core/service/common/catalogue/`; `site` is `etalii.adp.ide.plicea.site`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to F) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; plicea.net's page is a pull request into `etalii.adp.ide.plicea.site`; the ticks and the record are pull requests into etalii.adp. The parts change the same files, so each is pushed after the one before it merged.

## Phase 1: Setup

- [ ] T001 Read the wizard and the catalogue as they are: `wz/wizard.ts`, `wz/wizard.tsx`, `wz/wizard-answers.ts`, `wz/wizard-kept.ts`, `cat/wizard.ts`, `plicea/src/core/platform/kind.ts` (`PURPOSES`, `ToolDiscovery`, `ToolOffer`), `plicea/src/core/service/common/starters.ts`, `plicea/src/core/client/common/settings/tool-words.ts`, and the wizard's walks in `plicea/test/e2e/run.mjs`; build with `npm ci`, `npm run generate`, `npm run build`

## Phase 2: Foundational (blocks every user story), part A

- [ ] T002 Tests first in `plicea/test/unit/wizard.test.ts`, on the real catalogue and on one with a tool made up for the test: the rules 2 to 7 of [contracts/wizard-catalogue.md](contracts/wizard-catalogue.md): no tool without `discovery`, without a kind or of the purposes `parts` and `together`; a tool that is not loaded is not handed out and a field left without tools is not either; a recipe `tool-<id>` holds one item of the tool's kind; `km-<id>` and `tool-<id>` name the same; a request with no size and one option is accepted; every field has one to four usual tools [FR-017, FR-019 to FR-022]
- [ ] T003 `plicea/src/core/platform/kind.ts`: every purpose of `PURPOSES` says the field it is of (itself; `code`, `app` and `run` say `software`; `parts` and `together` say none), the field of software says its label, sentence and icon beside them, and `ToolDiscovery` gains the optional `usual: true` [FR-004, FR-020, R1, R8]
- [ ] T004 `plicea/src/core/storage/contract/adp/storage/v1/catalogue.proto`: `WizardField` (`id`, `label`, `about`, `icon`, `tools`, `software`) and `WizardTool` (`id`, `kind`, `label`, `about`, `keywords`, `field`, `icon`, `picture`, `usual`, `here`, `option`) as [data-model.md](data-model.md) says them, `ProjectWizard.fields` and `.tools`, `SolutionSize.field`, `WizardQuestion.fields`, `ProjectExample.field`; `npm run generate` [FR-017]
- [ ] T005 `cat/wizard.ts`: the fields and the tools made of what is loaded, in the order of `PURPOSES` and of the catalogue; a recipe `tool-<id>` per tool, needing the option `tool-<id>`, with one item of the tool's kind in an area named after its field, made by the starter New uses; `km-<id>` kept as another name of the same option; the sizes and the questions of today say the field of software; `WIZARD_VERSION` raised [FR-017, FR-019 to FR-022, R2, R3, R12]
- [ ] T006 [P] `usual: true` in the `tool.ts` of the tools a project of each field starts with, one to four a field, and each example says its field in its own files [FR-007, R8]
- [ ] T007 [P] `plicea/docs/screenshots/capture.mjs` writes `docs/<name>.small.webp` (480 wide) beside each tool's picture, the build copies the small ones to the pages, the catalogue names them, and `plicea/test/unit/tool-discovery.test.ts` holds that a tool with a picture has its small one [FR-018, R7]

**Checkpoint**: the wizard looks and behaves as today; the catalogue holds every field and tool. Part A is a pull request.

## Phase 3: User Story 1 - a person from any field sees their own work on the first step (P1), part B

**Independent test**: quickstart 1 to 3.

- [ ] T008 [US1] Tests first: in `plicea/test/unit/wizard-answers.test.ts`, choosing a field adds it and keeps its usual tools, choosing it again takes it and the tools nobody touched away, more than one field holds, a kind is held only while software is chosen, kept answers of version 1 are read as software with their kind; in `plicea/test/e2e/run.mjs`, a walk makes a project of every field with the field, a name and Create Project and finds the usual tools' items in the Explorer, a walk counts the choices about software first offered (one), and the walks of spec 125 that compare the two ways pass with software chosen first [FR-001, FR-005, FR-006, FR-023, FR-024, FR-027, SC-001, SC-004, SC-005]
- [ ] T009 [US1] `wz/wizard-fields.ts` (new, no markup, names no tool): what the chosen fields offer, ask and start with, from the catalogue; `wz/wizard-answers.ts`: `fields` in the answers, `tool-<id>` among the options, the request of a project of no software, kept answers version 2 with version 1 still read [FR-005, FR-027, R11]
- [ ] T010 [US1] The first step in `wz/wizard.tsx`, `wz/wizard.ts` and `wz/wizard.css`: the question what the project is for, the fields as one grid in the catalogue's order with software as one of them and no larger, the six kinds in a row once software is chosen and a field's usual tools in that row otherwise, the examples with their field as a label; the step keeps its height at 1280 by 800 in both themes [FR-001 to FR-004, FR-006, FR-007, FR-028, R9]
- [ ] T011 [US1] The fields of the last project are chosen when the wizard opens, and "As last time" of spec 125 still makes a project in one act; the wizard's walks choose software first through one helper in `plicea/test/e2e/page.mjs` [FR-024, FR-027, R13]

**Checkpoint**: SC-001, SC-004 and SC-005 hold. Part B is a pull request.

## Phase 4: User Story 2 - a person says what they want to do and is led to the tools (P1), part C

**Independent test**: quickstart 4.

- [ ] T012 [US2] The twenty descriptions first, as their own commit before any matching exists: `plicea/test/unit/fixtures/wizard-descriptions.json`, two from each of ten kinds of work (music, chemistry, mathematics, mapping, strategy, research, writing, planning, data, software), each with the tool a person of that work would choose [SC-003, R5]
- [ ] T013 [US2] Tests first in `plicea/test/unit/wizard-guide.test.ts`: each rule of [contracts/proposals.md](contracts/proposals.md) with tools made up for the test (a proposal only with a keyword, a word of the name or two words of the sentence; never without reasons; a shared word counts less; a tool that does not run here last; equal fits in the catalogue's order; a choice of the detailed way by its name; nothing for an empty or unfitting description), and the twenty descriptions against the real catalogue, eighteen among the first three [FR-008 to FR-011, FR-014, FR-015]
- [ ] T014 [US2] `wz/wizard-guide.ts` (new, pure, names no tool): `proposalsOf(description, tools, choices)` returning at most six proposals with `reasons` and `fit` [FR-009, FR-010, FR-015, R4]
- [ ] T015 [US2] The field to type in on the first step and the proposals in the place of the row under the fields, each with its reason and a way to keep it; keeping one adds its tool and its field and changes nothing else; a choice of the detailed way that is kept chooses software with that choice made; "Nothing fits" with the fields when there is none [FR-008, FR-011, FR-013, FR-014]
- [ ] T016 [US2] A tool's keywords are added to, in its own `tool.ts`, wherever the twenty descriptions miss it; the count goes to the record [SC-003]
- [ ] T017 [US2] A walk in `plicea/test/e2e/run.mjs` types a description with a marker word, keeps a proposal, makes the project, and finds the marker in neither the browser's storage, nor the project's files, nor any request; a second leaves the wizard and finds no description in what is kept; a third measures a proposal within one frame of a key [FR-016, SC-008, SC-009]

**Checkpoint**: SC-003, SC-008 and SC-009 hold. Part C is a pull request.

## Phase 5: User Stories 3 and 4 - questions for a person who is unsure, and a tool seen before it is kept (P2), part D

**Independent test**: quickstart 5 and 6.

- [ ] T018 [US4] Walk first: pointing at or focusing a tool shows its sentence, its picture where it has one and what the project starts with; a tool that does not run here says so and cannot be kept; no picture is asked for when the wizard opens [FR-018, FR-022]
- [ ] T019 [US4] A tool's card in `wz/wizard.tsx` and `wz/wizard.css`, wherever a tool is shown (a field's usual tools, a proposal), reached by the keyboard alone and said to a screen reader [FR-018, FR-022, FR-028]
- [ ] T020 [US3] Tests first: in `plicea/test/unit/wizard-guide.test.ts`, the questions made of a catalogue are at most four, the first of the fields' sentences and the others of the tools' sentences of at most three chosen fields without the tools' names, each passable, and their answers give tools as a proposal; a walk answers them and keeps the proposal, and a second passes them all [FR-012, R6]
- [ ] T021 [US3] `questionsOf` and `proposalsOfAnswers` in `wz/wizard-guide.ts`, and "Help me choose" beside the field to type in, in `wz/wizard.tsx` and `wz/wizard.ts`; the answers are state of the open page only [FR-012, FR-013, FR-016]

**Checkpoint**: part D is a pull request.

## Phase 6: User Story 5 - a new tool joins without a change to the wizard (P2), and the detailed way, part E

**Independent test**: quickstart 7.

- [ ] T022 [US5] A tool made for the test under `plicea/test/e2e/fixtures/`, of a purpose no other tool has, and a walk that adds it to a build: its field shows, it is proposed for its own words, a project starts with its item, and with it taken away neither shows; `plicea/test/unit/wizard.test.ts` reads the wizard's files for the names of every loaded tool and field and finds none but `software` [FR-020, FR-021, SC-002, SC-006]
- [ ] T023 [US1] Walk first: with no software chosen, the detailed way shows Tools, Recipes, Name and location and Repository and asks nothing about languages, hosting or delivery; with software chosen it shows the steps of today as well; the summary, the search, the empty project and the kept answers of spec 125 work for a project of another field [FR-025, FR-026]
- [ ] T024 [US1] The step Tools in `wz/wizard.tsx` and `wz/wizard-fields.ts` (the tools of the chosen fields, kept or not, with the search of spec 125 and the card of T019), the steps and the questions shown by field, the summary naming the fields [FR-025, FR-026, R10]

**Checkpoint**: SC-002 and SC-006 hold. Part E is a pull request.

## Phase 7: Polish, part F

- [ ] T025 [P] `plicea/docs/program.md`, `plicea/docs/tools.md` ("What a person finds a tool by": `usual`, the small picture, how a tool reaches the wizard) and `plicea/docs/where-things-are.md` [FR-029]
- [ ] T026 [P] `site/docs/getting-started/index.html` and its pictures: starting a project of any field, with software as one example among others; no commit named, pictures only to illustrate [FR-029]
- [ ] T027 Measure SC-001 to SC-006, SC-008 and SC-009 as [quickstart.md](quickstart.md) says, SC-008 against a build of the commit before part A on the same computer, and write `record.md` here with what was measured, what was not (SC-007 needs a person) and every difference found while building
- [ ] T028 Tick the tasks whose pull requests merged, set the status lines of the specification and the plan, run `python .github/scripts/thinkrail-specs.py`

## Dependencies

Phase 2 before all. Phase 3 before 4 and 5; 6 after 4 and 5; 7 last. Within a phase the test task comes first. T006 and T007 touch other files than T003 to T005 and can be made beside them; T025 and T026 are in different repositories.

## Coverage

Every FR-001 to FR-029 is named by a task above. SC-007 (a person who has not used Plicea, under a minute) is claimed by no task that can show it: T027 says so in the record.

## Implementation strategy

Parts A and B are the smallest thing worth having: software is one field among others and every field makes a project. C adds the guidance, D and E the rest.
