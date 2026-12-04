# Implementation Plan: Map Documents in a Real Workspace of the Solution IDE Concept

**Branch**: `claude/project-thread-ds7a54` (the cloud session's harness names it; in place of `features/097-hosted-map-documents`) | **Date**: 2026-12-04 | **Spec**: [hosted-map-documents.spec.md](hosted-map-documents.spec.md)

**Input**: the specification, approved by Peter on 2026-12-04 (decision card "Approve spec 097 for the map documents on the local program?", option "Approve as written (recommended)"). With it he chose that a map's data stays in its own file, which the `.adp` of its level names, and that the map view lands first, as it was built and tested when he chose. Amended by him the same day, in answer to the card on this plan: the mind map is built, and the Wardley map is taken out (the specification's Amendments).

## Summary

Spec 096 left every document of a real workspace as text, with one switch per kind for the day its tool reads real files: `files: true` in the kind's `tools-kind.ts`. This feature turns that switch for three kinds, the mind map, the map view and the GeoJSON data, and builds what the switch needs behind it so that a tool on a real file behaves as spec 096 holds for every file.

The tools themselves do not change. Each already reads its document from the content store and writes it back through one function. What changes is around them: how a document a tool wrote is laid out in its file, that each change of a tool is a command of its own, that a tool goes on showing while its file is read again, and what happens to a file a tool cannot read.

The map view and the GeoJSON data were built and merged first (etalii.adp #973), on Peter's ask and his choice on the card. The rest is the mind map, the check of a file's shape, and the cases the specification names that #973 does not cover yet.

## Technical Context

- **Language**: TypeScript, as the concept. The pages run in a browser; the program runs on Node.js 22 or newer.
- **Dependencies**: none new.
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else.
- **Storage**: the files of the project. A map document is its own file (`.mm`, `.gmap`, `.geojson`), which the `.adp` of its level lists; nothing of it is kept anywhere else (FR-004, FR-015).
- **What changes in the concept**:
  - `src/tools/adp/{knowledge-mind-map,analysis-map,data-geojson}/tools-kind.ts`: `files: true`.
  - `src/tools/adp/<the same three>/tools-reads.ts` (new): what keeps the tool from reading a document that is JSON, in words, or nothing. Gathered in `src/tools/adp/tools-reads.ts` as `tools-starters.ts` gathers the starters.
  - `src/storage/stores/content.ts`: what a tool writes to a real file is laid out one thing to a line; what was written is what is held; a document a tool shows goes on showing while it is read again, and is read once more when it changed meanwhile. In #973.
  - `workspace/project.ts`, `workspace/stores/content.ts`, `workspace/stores/status.ts`: the error of a file its tool cannot read, the tool's own write refused on such a file, "Open as Text" on its row, a tool's write as a command of its own. In #973; the shape check, the empty file and the file that is read-only on disk are added.
  - `src/ide/tools/shared.ts` and `shared.tsx`, `src/ide/open.ts`: a tool shows that it cannot read its file in place of an empty document; a file whose tool is not the text editor opens as text beside its item. In #973.
  - `test/unit/real-tools.test.ts`, `test/e2e/maps.mjs`: in #973, extended to the three kinds; `test/e2e/maps-same.mjs` (new) compares what is drawn with the showcase.
  - `README.md`: the rows of what a real workspace does, and the tests.
- **What does not change**: what a map can do; the look of any page; the showcase, which writes a document as it did; the form of a project on disk (`project-format.md`), whose section 9 already has "A file its tool cannot read"; the contract of the storage, whose `Kind.files` and `Problem.action` this feature uses as they are; every other kind, the Wardley map among them, which stays text.
- **Tests**: written first and seen failing, as in spec 096 (its research R20): each line of the change is taken out once and a test is seen to fail. The checks are the concept's own, `npm run check` and `npm test`.
- **Target platform**: Linux, macOS and Windows, as spec 096. SC-006 names Linux and Windows: the Build workflow runs Linux, and the runs on Windows are on Peter's computer, as in spec 096.
- **Performance**: a change is in its file within a second (FR-007, SC-002); a change from outside shows within two seconds in 9 of 10 tries and always within five (SC-004); a broken file is in the Problems within two seconds (SC-005); a mind map of three thousand branches opens and saves without the IDE failing to answer.
- **Constraints**: no new format (FR-005); an example file opens unchanged and is not rewritten by opening it; a document is never drawn from a file that could only partly be read (FR-012); the showcase is as it was (FR-013).
- **Unknowns**: none left open. What had to be found out is in [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of a project on disk stays `project-format.md`; this feature adds no second description of it. What a map document's file holds is said once, in [contracts/map-documents.md](contracts/map-documents.md), and checked by one function per tool, in the tool's own folder. No ADP specification is changed. |
| II. Implementable from the document alone | The contract gives the shape of each of the three files, the layout they are written in and the errors, and the ten example files are its examples; a unit test holds each example to the contract byte for byte. |
| III. Precise normative language | The contract uses the RFC 2119 key words. |
| IV. Versioned specifications | Nothing is versioned anew: the files keep the shape the showcase reads today, and a kind in an `.adp` carries its version as before. |
| V. Simplicity | One switch per kind and one small function per tool. The tools, the storage contract and the form on disk are left as they are. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept has no principles file of its own under `.specify/memory/repositories/`. Its own rules, from its readme, are held: what one tool is, is in that tool's folder (`tools-reads.ts`); a page imports only the storage's modules; a template holds no state; no page says of itself that it is a mockup.

No gate is failed.

## Project Structure

```text
specs/097-hosted-map-documents/
├── hosted-map-documents.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── map-documents.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── src/tools/adp/<three kinds>/tools-kind.ts   files: true
├── src/tools/adp/<three kinds>/tools-reads.ts  what keeps the tool from reading a document (new)
├── src/tools/adp/tools-reads.ts                the three, by the name of their kind (new, as tools-starters.ts gathers the starters)
├── src/storage/stores/content.ts               writing, holding and reading again (in #973)
├── workspace/project.ts                        the error of a file its tool cannot read
├── workspace/stores/content.ts                 a tool's write, and a file that is read-only on disk
├── test/unit/real-tools.test.ts                the page's stores on the program
├── test/e2e/maps.mjs                           the three kinds in a browser on a clone
└── test/e2e/maps-same.mjs                      the ten documents beside the showcase (new)
```

**Structure decision**: the concept's own folder, with what is of one tool in that tool's folder.

## How it is delivered

Three pull requests into `develop`, each leaving the showcase as it was and every check green.

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The map view and its data | `files: true` for the map view and the GeoJSON data, the layout of a file a tool writes, a command per change, holding and reading again, the error of a file that is not JSON | 1, 2, 3, 4 | A map view of a clone opens as the map, and a change is one line of its file. Merged: etalii.adp #973 |
| 2. The mind map, and the shape of a file | `files: true` for the mind map, `tools-reads.ts` for the three, the empty file and the file that is not the shape as errors, the file that is read-only on disk, every change the showcase offers on the three kinds tried on a clone, a new document, a second window | 1, 2, 3, 4 | Each of the three opens in its tool on a clone, and each change the showcase offers is in the file |
| 3. Beside the showcase | The ten documents compared with the showcase, the timings of SC-004 and SC-005, the large mind map, the readme, the record, and the runs on Windows | all | SC-001 to SC-006 are each shown by a test or a run that is written down |

## What differs from #973 once step 2 is merged

Two things #973 does are changed by the specification as Peter approved it, and both are said here so that nobody meets them as a surprise.

- **An empty file.** In #973 a file that holds nothing is a document nothing was written of yet. The specification's edge cases have it as an error, and so it becomes one: every one of the three kinds has a starter, so the IDE itself never leaves an empty file behind.
- **A file that is JSON and not the document.** In #973 only a file that is not JSON is an error. After step 2 a file that is JSON and not the shape its tool reads is one too (FR-011, FR-012), by the tool's own `tools-reads.ts`.

## What the amendment of 2026-12-04 changes

Peter answered the card on this plan with "work on the mindmap and knowledge designer instead". For this feature:

- **The Wardley map is taken out.** Its kind keeps no `files: true`, it gets no `tools-reads.ts`, and an `.owm` stays text in a real workspace. The tasks that were its own are gone from [tasks.md](tasks.md), which counts 29 in place of 31, and SC-001 counts ten documents.
- **The mind map is built as planned**, in step 2, with the shape of a file for the three kinds. Nothing of step 1 changes.
- **The knowledge designer is a feature of its own**, [spec 098](../098-hosted-knowledge-designer/): its data in an `.adp` file, in YAML, with the functions of the VS Code host. Nothing of it is planned here.

## Complexity

Nothing to record: no gate is failed and nothing is built beside what the specification asks.
