# Implementation Plan: A Quicker New Project Wizard in Plicea

**Branch**: `claude/project-thread-2g8zx0` (a cloud session's branch; the feature's name is `125-plicea-new-project-wizard`) | **Date**: 2026-12-24 | **Spec**: [plicea-new-project-wizard.spec.md](plicea-new-project-wizard.spec.md)

**Input**: The feature specification, approved by Peter on a card on 2026-12-24 ("Approve: keep steps, add short way"). Made against etalii.adp.ide.plicea `develop` at `392c39c`. This plan was approved by Peter on a card (2026-12-24, 12:54 UTC, "Approve, write tasks and build").

**Status**: Built on 2026-12-24, parts A to F, in Plicea pull requests 469, 473, 477, 478, 479 and 480 and plicea.net pull request 31; see [record.md](record.md).

## Summary

Today the wizard's answers are loose variables of one function in `wizard.ts`, and what a step has not asked yet does not exist. The plan makes the answers one plain value with everything usual filled in from the moment a kind of solution is chosen. Then every requirement is a small thing said of that value: the short way sends it as it is, the summary reads it, leaving the wizard writes it down, and another kind of solution is a function from one such value to the next.

Nothing changes in what a project is made of, and almost nothing behind the storage: one field for an empty project, and the rule for a name moves to where both sides read it.

The work is six parts, each a pull request of its own into etalii.adp.ide.plicea:

| Part | What it does | Spec |
| --- | --- | --- |
| A | The answers as one value ([data-model.md](data-model.md)); the name on the first step; Create Project and the summary on every step; a name said while it is typed | FR-001 to FR-004, FR-006, FR-021, FR-022, FR-025 to FR-028 |
| B | An empty project: a card on the first step, one field of the request ([create-project.md](contracts/create-project.md)), and the service that makes it | FR-005 |
| C | Less to read: a question is one line of what is chosen and usual, with the rest on request; a search on three steps; recipes by area; a recipe marks what it adds; examples that can be read | FR-007 to FR-012 |
| D | Nothing lost: choices kept across kinds; answers kept when the wizard is left; the last project's repository, workspace, branch and choices remembered; "Forget" ([kept-answers.md](contracts/kept-answers.md)) | FR-013 to FR-020 |
| E | What stops a project, said where the person is: a location that is taken, a refusal that goes to its step | FR-023, FR-024 |
| F | The documentation, the screenshots, plicea.net's page on starting a project, and `record.md` with SC-001 to SC-009 measured | FR-029 |

A comes first. B, C, D and E each need only A, but all four change the same three files of the wizard, so they are made one after another in that order and not at once. F comes last. After A the gain of SC-001 is there already: a project in two presses and a name.

## Technical Context

**Language/Version**: TypeScript 7 for Plicea's own code (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: As today (Preact for the page). None is added: the search is a plain comparison of text (research R6).

**Storage**: One new field in the storage contract, `CreateProjectRequest.empty` (part B). In the browser, one new name per person, `plicea-wizard-<person>`, for kept answers and remembered preferences (part D). No file of a project changes its form.

**Testing**: `npm run check`. Unit tests of the answers (`test/unit/wizard-answers.test.ts`, new) and of the empty project and the name rule (`test/unit/wizard.test.ts`). Page walks in `test/e2e/run.mjs`, where the wizard's nine walks are today: the short way of every kind compared with the detailed way, the search, the kept answers, a narrow window, the keyboard alone. Each bug found leaves a test. Full runs on the Mac mini or in a pull request's checks, never in the cloud container; one walk at a time can be run there.

**Target Platform**: The pages in the browser, for the online version, the program, the hostable download and the desktop app alike.

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: SC-009: the wizard shows as soon after New Project as today. The page loads nothing more than today, and the kept answers are read from the browser, not asked of the storage. A search answers within one frame for the 42 choices and 26 recipes of the largest kind.

**Constraints**: The same answers make the same project as today (FR-026), held by a walk that compares both ways for every kind. Nothing kept holds a secret (FR-017). The content security policy stays as it is.

**Scale/Scope**: Three files of the page rewritten in part (`wizard.ts`, `wizard.tsx`, `wizard.css`), two new beside them, one field of the contract, one function moved, and about five walks changed and six added.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution V, simplicity | One value for the answers and plain functions on it; no dependency, no new page, no new step | Pass |
| Constitution VII, TypeScript | Strict types and the checks of `checks.mjs`; the `.tsx` keeps only the view, the logic is in `.ts` (Peter, 2026-12-18) | Pass |
| Constitution VIII, tools taken away | The wizard stays ignorant of every tool: choices and recipes still come from each tool's `disk/wizard.ts`, and one a new tool brings appears by itself (FR-012). A kept answer that names a tool that was taken away is left out (FR-016) | Pass |
| Constitution VIII, parity, Problems, checks | The wizard is no tool and makes no file a tool checks; the agent works within a project and does not make one (spec, Assumptions). Nothing to keep in step | Pass, not applicable |
| Plicea I, one set of pages | The same page for every backend; the empty project is a field of the contract every backend answers, not a second way in the page | Pass |
| Plicea II, example data is data | No name of an example in the page; the examples' texts are read as today | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a computer | Kept answers stay in the person's browser under their own name, hold no address with a credential and no token, and are never sent to the storage (research R4). A project is still made only by the person's press | Pass |
| Plicea V, simplicity | No dependency. One field added to the contract, with its alternative in research R3 | Pass |
| Plicea conventions | No menu item ends in "..."; no row of tabs is added; ids stay as they are, since nothing new gets an id | Pass |
| Spec Kit process | Tasks after Peter's approval of this plan; ticked only once their pull request merged | Pass |

Re-checked after Phase 1: the contracts add one field and one name in the browser, no import across a boundary and no stored form in a project. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/125-plicea-new-project-wizard/
├── plicea-new-project-wizard.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── create-project.md
│   └── kept-answers.md
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks, after approval
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/client/wizard/
├── wizard-answers.ts        # new (A): the answers, what is usual, the request they make, the summary, what stops it;
│                            #          (D) the answers of another kind, what is kept and remembered
├── wizard-kept.ts           # new (D): reads, writes and forgets what the browser keeps
├── wizard.ts                # draws the steps of the answers; Create Project on every step (A); search (C)
├── wizard.tsx               # the name and the summary (A), the empty card (B), lines of choices, areas, search (C),
│                            # the offer to go on and "Forget" (D)
├── wizard-shared.ts         # what both read
└── wizard.css
src/core/storage/
├── rules.ts                 # the rule for a name, moved here from the service (A); what fits an empty project (B)
├── local.ts                 # the name the wizard keeps under, with the others (D)
└── contract/adp/storage/v1/projects.proto   # CreateProjectRequest.empty (B)
src/core/service/
├── common/wizard-plan.ts    # the name rule read from rules.ts (A); the plan of an empty project (B)
└── workspace/stores/projects.ts, workspace/create.ts   # an empty project is made (B)
test/unit/wizard-answers.test.ts (new), test/unit/wizard.test.ts, test/e2e/run.mjs
docs/program.md, docs/storage.md, docs/where-things-are.md (each part); etalii.adp.ide.plicea.site/docs (F)
```

**Structure Decision**: everything a person's answers are and become is in one file without markup or storage, `wizard-answers.ts`, which a unit test reads without a browser. The page draws it; the browser's keeping of it is a file of its own, so that FR-017 and FR-020 are checked in one place.

## Risks

- **FR-007 on the largest kind.** A platform solution is asked eight questions with ten usual choices. Shown as today's cards they need 1,410 pixels where 511 show, so the plan shows a question as one line (research R7). Whether that line stays readable is seen only on the page: part C starts with it, on all six kinds and a narrow window, before the search is built.
- **The walks of the wizard assume today's order.** Five of them press Next before a name exists, and one asserts that a cancelled wizard remembers nothing. Part A and part D change them in the pull request that changes the behaviour, and say which.
- **Kept answers that outlive the tools.** A choice or recipe can be gone when the answers come back. The answers are restored through the same function that checks them against what is offered now, never drawn as they were kept (research R5).
- **Four parts in the same files.** B to E are made in order, each from `develop` after the one before it merged.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A field of the storage contract for an empty project | FR-005, and the service refuses a project of no kind today | A seventh kind of solution called "Empty" would be asked the questions of every kind and counted in the scale of sizes, and every backend would have to know that one kind makes nothing |
