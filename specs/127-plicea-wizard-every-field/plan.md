# Implementation Plan: A New Project Wizard for Every Field of Work in Plicea

**Branch**: `claude/project-thread-2g8zx0` (a cloud session's branch; the feature's name is `127-plicea-wizard-every-field`) | **Date**: 2026-12-25 | **Spec**: [plicea-wizard-every-field.spec.md](plicea-wizard-every-field.spec.md)

**Input**: The feature specification, approved by Peter on a card on 2026-12-25 (20:07 UTC, "Approve, make the plan"). On a second card he chose that the wizard understands what a person types from "The tools' own words" (20:07 UTC), so no agent is asked. Made against etalii.adp.ide.plicea `develop` at `fe6aa279`.

**Status**: Approved by Peter on a card on 2026-12-25 (21:36 UTC, "Approve, write tasks and build"); built and merged on 2026-12-26 (etalii.adp.ide.plicea PR 500, etalii.adp.ide.plicea.site PR 34), see [record.md](record.md).

## Summary

Today the wizard's first question has six answers that are all software, and the wizard itself names what it asks about. Every tool already says what it is for (`discovery` in its `tool.ts`: a purpose, a sentence, keywords), has a picture in its `docs/` and makes a first document that shows what it is for (`newExampleFile`), and none of that reaches the wizard.

The plan lets the catalogue hand the wizard two more lists, made of what the tools say: the **fields of work** and the **tools** of each. A tool that is kept becomes a recipe of one item, made the way New makes it, so the request that makes a project keeps its shape and a project of software is made of the same parts as today. The first step offers the fields, with software as one that opens to today's six kinds, and a field to type in. What is typed is matched on the page against the tools' own words by one plain function, which returns the tools that fit with the words that made them fit. A person who asks to be helped answers questions that are made of the same fields and sentences.

Six parts, each its own pull request into Plicea's `develop`:

| Part | What | Requirements |
| --- | --- | --- |
| A | The catalogue hands out fields and tools from what the tools say; a kept tool is a recipe of one item; the contract's new fields; what is usual for a field | FR-017, FR-019 to FR-022 |
| B | The first step: the fields, software as one field that opens to the six kinds, more than one field, the short way, what is remembered | FR-001 to FR-007, FR-023, FR-024, FR-027 |
| C | Guidance from a description: proposals with reasons, in order, never applied by themselves; the twenty descriptions | FR-008 to FR-011, FR-013 to FR-016 |
| D | A tool shown before it is kept (sentence, picture, what it starts with), and the questions for a person who is unsure | FR-012, FR-018 |
| E | The detailed way by field: a step Tools, the steps and questions only of the fields chosen, the summary and the search for every field | FR-025, FR-026, FR-028 |
| F | Documentation in Plicea and on plicea.net, the measurements of SC-001 to SC-009, the record | FR-029 |

B needs A; C and D need B; E needs C and D; F is last. All change the wizard's files, so each is pushed after the one before it merged, as with spec 125.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: As today (Preact for the page). None is added: matching a description is a plain comparison of words (research R4), and the small pictures are made by the script that takes the large ones (R7).

**Storage**: The storage contract's catalogue gains `ProjectWizard.fields` and `ProjectWizard.tools`, `SolutionSize.field`, `WizardQuestion.fields` and `ProjectExample.field`. `CreateProjectRequest` is unchanged. In the browser, the kept answers of spec 125 gain the fields chosen and go to version 2; version 1 is still read. A description is kept nowhere.

**Testing**: `npm run check`. Unit tests of the matching (`test/unit/wizard-guide.test.ts`, new, with the twenty descriptions of SC-003 written before the function), of the catalogue's fields and tools (`test/unit/wizard.test.ts`), of the answers (`test/unit/wizard-answers.test.ts`) and of the tools' words (`test/unit/tool-discovery.test.ts`). Page walks in `test/e2e/run.mjs`: a project of every field in the short way, a description to a project, the questions, a tool made for the test that joins, a description that is found nowhere afterwards. Each new test is seen to fail against the fault it is for.

**Target Platform**: The pages in the browser, for the online version, the program, the hostable download and the desktop app alike.

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: SC-008: a proposal within one frame of a key for the about 110 tools of a build; the wizard ready as soon after New Project as today, measured on the same computer against a build of the commit before part A. A picture is loaded only when a tool is pointed at or focused.

**Constraints**: A project of a kind of software is made of the same parts as today (FR-006), held by the unit test of spec 125 that compares the requests. The wizard names no tool and no field (FR-020). Nothing typed as a description is kept or sent (FR-016). The content security policy stays as it is.

**Scale/Scope**: Two new files of the page (`wizard-guide.ts`, `wizard-fields.ts`), three changed in part (`wizard.ts`, `wizard.tsx`, `wizard-answers.ts`), the catalogue's `wizard.ts`, five fields of the contract, one optional word in `ToolDiscovery`, a small picture beside each tool's picture, about six walks changed and seven added.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution I, one source of truth | A field's name and sentence are `PURPOSES` of `src/core/platform/kind.ts`, which Settings > Tools reads too; a tool's sentence and words are its `discovery`. Neither is written a second time | Pass |
| Constitution V, simplicity | One function for matching, plain data in and out; a kept tool reuses the recipes and the request of today; no dependency, no service, no model | Pass |
| Constitution VII, TypeScript | Strict types and the checks of `checks.mjs`; the `.tsx` keeps only the view, the logic is in `.ts` | Pass |
| Constitution VIII, tools taken away | The wizard names no tool: fields and tools are made of what is loaded, so a tool that is taken away is not offered and a field left empty is not shown (FR-021, FR-022). A walk adds a tool made for the test and takes it away again | Pass |
| Constitution VIII, parity, Problems, checks | The wizard is no tool, makes no file a tool does not make already, and the agent does not make projects. A tool that gains the word `usual` or a keyword changes nothing the agent or a collaboration sees | Pass, not applicable |
| Plicea I, one set of pages | The same page for every backend; fields and tools come through the storage contract's catalogue, which every backend answers | Pass |
| Plicea I, tools reach Plicea through faces | The catalogue reads `discovery`, `runsOn`, the kind and the starter of each loaded tool through `src/core/loader/set.ts`, as it reads `wizard` and `offer` today; no tool is imported | Pass |
| Plicea II, example data is data | An example says its field in its own files; the twenty descriptions are a fixture of the test and name no example | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a person's computer | A description stays in the page's memory: not in the kept answers, not in a request, not in a log (FR-016), held by a walk that looks for a marker word everywhere afterwards | Pass |
| Plicea V, simplicity | No new page and no new way of making an item: the starter New uses | Pass |

No violation, so Complexity Tracking is empty.

## Project Structure

### Documentation (this feature)

```text
specs/127-plicea-wizard-every-field/
├── plicea-wizard-every-field.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── wizard-catalogue.md     # what the catalogue hands the wizard, and what a tool says for it
│   └── proposals.md            # how a description becomes proposals
├── checklists/requirements.md
└── tasks.md                    # made by /speckit-tasks after this plan is approved
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/platform/kind.ts                      # PURPOSES gain the field each is of; ToolDiscovery gains `usual`
src/core/storage/contract/adp/storage/v1/
└── catalogue.proto                            # WizardField, WizardTool; field on sizes, questions, examples
src/core/service/common/catalogue/wizard.ts    # fields and tools from what is loaded; a recipe per tool
src/core/client/wizard/
├── wizard-fields.ts                           # new: what the chosen fields offer, ask and start with
├── wizard-guide.ts                            # new: a description or answers to proposals, pure
├── wizard-answers.ts                          # Answers gain the fields; kept answers version 2
├── wizard.ts                                  # the description and the questions as page state
├── wizard.tsx                                 # the fields, the proposals, a tool's card, the step Tools
└── wizard.css
src/tools/<set>/<tool>/0.0.1/
├── tool.ts                                    # `usual` where it is; keywords where the twenty descriptions show a gap
└── docs/<name>.small.webp                     # new: the small picture, made with the large one
docs/screenshots/capture.mjs                   # writes the small picture too
scripts/build.mjs                              # copies the small pictures to the pages
test/unit/wizard-guide.test.ts                 # new, with fixtures/wizard-descriptions.json
test/unit/{wizard,wizard-answers,tool-discovery}.test.ts
test/e2e/run.mjs, test/e2e/fixtures/           # the walks; a tool made for the test
docs/{program,tools,where-things-are}.md
```

etalii.adp.ide.plicea.site: `docs/getting-started/index.html` and its pictures (part F).

**Structure Decision**: what a description becomes is one file without markup, storage or a tool's name, `wizard-guide.ts`, which a unit test reads without a browser and with tools made up for the test. What the fields offer is a second such file. The page draws both.

## Risks

| Risk | What the plan does |
| --- | --- |
| The tools' keywords are too few for a description to find them, so SC-003 is missed | The twenty descriptions are written first; where one misses, the tool's own keywords are added to, in its `tool.ts`, never the wizard. The count is in the record |
| A common word fits half the tools ("data", "map") | A word many tools share counts for less (R4), a proposal needs a reason that is a keyword or a name, and at most six are shown |
| The first step no longer fits 1280 by 800 with fields, a description field, kinds and examples | Sizes show only once software is chosen, in the place of the fields' second row; a walk measures the step as spec 125's does |
| Software takes one press more | The field of the last project is chosen when the wizard opens (FR-024), and "As last time" of spec 125 still makes a kind in one act |
| 110 pictures make the pages heavier | Small pictures of about 20 KB, loaded one at a time on pointing; none is loaded when the wizard opens |
| A left wizard of spec 125 is read wrongly | Version 1 is read as the field of software with its kind; a unit test holds it |
| A tool that only runs in the program is kept online | The catalogue says where each tool runs, the page shows it as not available here and does not keep it (FR-022) |

## Complexity Tracking

None.
