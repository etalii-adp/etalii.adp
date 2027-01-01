# Record: The New Project Wizard for Every Field of Work (spec 127)

The wizard was changed in one pull request into etalii.adp.ide.plicea, [PR 500](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/500), merged on 2026-12-26, with one commit per part: part A, the fields of work and the tools in the catalogue; part B, the first step that asks what the project is for; part C, a description that proposes tools; part D, the card of a tool and Help me choose; part E, the step Tools and the steps of software for software alone; part F, Plicea's documentation. plicea.net's Getting started is [site PR 34](https://github.com/etalii-adp/etalii.adp.ide.plicea.site/pull/34).

## Success criteria

Measured on 2026-12-25 and 2026-12-26 in a cloud container, on a build of all parts, in a window of 1280 by 800, online version (`?backend=browser`).

| Criterion | Where it stands |
| --- | --- |
| SC-001 | Met. The first step offers eight fields of work, of which one is software; the six kinds of software show only once it is chosen. |
| SC-002 | Met. The catalogue hands the wizard 78 tools, every tool of the build that says what a person finds it by; the unit tests of the catalogue hold that none is left out. |
| SC-003 | Met: 19 of the 20 descriptions written beforehand (`test/unit/fixtures/wizard-descriptions.json`) have the expected tool among the first three. The one that misses is "Describe how customers, orders and products relate to each other". |
| SC-004 | Met. A field and Create Project, beside the name; held by the page walk of part B. |
| SC-005 | Met. Software, a kind and Create Project; two presses where the field is remembered. |
| SC-006 | Held by `test/unit/tool-added.test.ts`: a tool added by its package, with a discovery of its own, shows in the wizard's catalogue and is proposed for its words. Building it found a gap, which was closed: a tool added by its package did not reach the wizard at all. |
| SC-007 | Not measured: it needs a person who has not used Plicea. Left to Peter's own trial. |
| SC-008 | Met. A proposal shows in a median of 1 to 2 ms after a key (9 ms at most). The wizard is ready after New Project in a median of 2453 and 2446 ms (two rounds), against 2481 and 1976 ms before; both builds vary in steps of about 500 ms, and no difference shows beyond that step. |
| SC-009 | Held by the page walk "what a person types of what they want to do": it reads the browser's local storage, session storage and IndexedDB for a word of the description after the project is made, and after the wizard is left. The walk was seen to fail with the description written to the session storage. |

## Differences from the specification and the plan

- The parts were to be six pull requests. The merge queue refused part A once, for a walk of the settings that waited five seconds for the page of the IDE; with one branch to work on and about an hour in the queue for each, parts B to F went into the same pull request, a commit each. That walk now waits as every other does.
- T007, the small pictures, was done with part D, where they are first shown.
- A tool's small picture is served as `tools/packages/pictures/<tool>.webp`, and a tool without one shows its card without a picture; there is no index of pictures, since a page asks the storage and fetches nothing itself.
- A choice of a question is proposed when the description holds a word of its name, where rule 7 of contracts/proposals.md said its name: the names are several words long ("TypeScript on Node.js") and nobody types one whole. The rule is reworded with this record.
- The tools a field offers keep the options they had (`km-<id>`, `knowledge-<id>`), as rule 5 of contracts/wizard-catalogue.md allows.
- Every purpose has tools, so "a field appears with its first tool" is held by the catalogue's unit test on a made-up purpose and not by a tool added in a walk.
- While a description is typed, the proposals stand in the place of the examples: both together do not fit the first step without scrolling.
- The kept answers are of version 3 (the fields in version 2, the step Tools in version 3); versions 1 and 2 are still read.
- What says which pictures the tools have is `scripts/small-pictures.mjs`, and `docs/screenshots/small.mjs` only draws them: the check that takes each tool away copies `scripts/` and not `docs/`.

## What is left

- SC-007 with a person.
- One of the twenty descriptions (SC-003) proposes no fitting tool among its first three.
