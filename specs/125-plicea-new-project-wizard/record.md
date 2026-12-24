# Record: A Quicker New Project Wizard in Plicea (spec 125)

The wizard was changed in five pull requests into etalii.adp.ide.plicea, all merged on 2026-12-24: part A, the short way, the name on the first step and the summary ([PR 469](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/469)); part B, the empty project ([PR 473](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/473)); part C, less to read ([PR 477](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/477)); part D, nothing lost ([PR 478](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/478)); part E, clearer refusals ([PR 479](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/479)). Part F is a row in Plicea's `docs/architecture.md` ([PR 480](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/480)), plicea.net's Getting started ([site PR 31](https://github.com/etalii-adp/etalii.adp.ide.plicea.site/pull/31)) and this record.

## Success criteria

Measured on 2026-12-24 in a cloud container, on a build of all five parts beside a build of `392c39c` (the wizard before this feature), in a window of 1280 by 800, online version (`?backend=browser`).

| Criterion | Where it stands |
| --- | --- |
| SC-001 | Met. Each of the six kinds of solution is made with two presses (the kind, Create Project) beside its name; it took seven. |
| SC-002 | Not measured: it needs a person who has not used Plicea. Left to Peter's own trial. |
| SC-003 | Met. The steps Technology and Delivery and quality fit the step's 511 pixels with nothing to scroll for all six kinds; the page walk "a step shows what is chosen and usual with nothing to scroll" holds it. |
| SC-004 | Not timed with a person. A script finds and changes three named choices (Rust, the mind map, Kafka) of a platform solution in six acts: three words typed in the search field, each leaving one choice, and three presses. |
| SC-005 | Held by the page walks "a wizard that is left is offered to go on with, applies nothing until it is taken, and another kind keeps what a person chose" and "a location that holds a project already is said before the project is made", and by the unit tests of `wizard-answers.ts`. |
| SC-006 | Held by the program walk "the wizard asks where the repository goes" (`test/e2e/remotes.mjs`): the second project starts at the hosting service of the first, with its owner filled in. An address typed by hand ("another address") is not remembered, as the contract of the kept answers forbids keeping an address. |
| SC-007 | Held by the unit test that compares, for every kind and every example, the request of the short way with the one of every step walked, and by the page walks that compare the project made with what the wizard's summary said. |
| SC-008 | Held by the page walks of part A and part E: a name that is empty, taken or cannot be a folder, and in the program a location that holds a project already or a folder that is not empty, are said in the summary before anything is pressed. |
| SC-009 | Met. The wizard is ready after New Project in 1421 and 1400 ms (median of 11, two rounds), against 1439 and 1402 ms before. |

## Differences from the specification and the plan

- A kind's parts (what it is made of) are its tooltip on the first step and no longer text on its card: with the examples described in full (FR-011), the first step would not fit the window otherwise.
- The offer to go on with a wizard that was left stands in the steps column, above the summary, and not as a line across the top of the page.
- What is remembered of the last project's repository is its hosting service and the plain fields of it (owner, workspace, branch). A field that could hold an address or a secret is dropped by its shape, and "another address" is remembered only as "another address", with nothing typed.
- "For this person alone" is held by the name the answers are kept under (`plicea-wizard-<person>`), checked by a page walk that reads the browser's storage; no walk signs in as a second person.
- Plicea's `docs/screenshots/` held no picture of the wizard, so none was taken again there (T032). The pictures of plicea.net's Getting started and of its questions are new.
- A question that is opened to all its choices stays open when its last choice is chosen; "Fewer" closes it.

## What is left

- SC-002 and SC-004 with a person.
- The program walks that open the wizard twice in one browser now meet the offer to go on; the ones that do were brought along in part D.
