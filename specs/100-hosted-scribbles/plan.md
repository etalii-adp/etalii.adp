# Implementation Plan: Scribbles, a Drawing Canvas of the Solution IDE Concept, Kept in Its `.adp` File

**Branch**: `claude/project-thread-ds7a54` (the cloud session's harness names it; in place of `features/100-hosted-scribbles`) | **Date**: 2026-12-05 | **Spec**: [hosted-scribbles.spec.md](hosted-scribbles.spec.md)

**Input**: the specification, approved by Peter on 2026-12-05 (decision card "Approve the Scribbles specification, so that I plan and build it?", option "Approve, plus copy, paste and order"), which added copying, pasting and duplicating objects and their order (the specification's Amendments).

## Summary

The concept gets a tool a person draws in. A Scribbles document is one file `<name>.adp` whose every line under `objects:` is one object: a stroke with its points as a stream, a shape made of a primitive, a connection line, or a text. It opens as a surface with the zoom and pan of a level's canvas. What a person works with (Select, five pens, two erasers, four routes of line, a label, a memo, and the primitives) is in the Toolbox, and what is chosen or selected shows in the Properties: the tool has no bar of its own.

It is built in eight steps, each a pull request that leaves the concept working: the form of the file, drawing, selecting with copying and order, primitives, connection lines, erasers, texts, and the examples with the record.

Two things are built for it that the concept did not have. The storage reads a document that is an `.adp` through one module that knows what identifies a document and hands the rest to the reader of its kind, where it knew the knowledge table alone. And the Toolbox can offer a way to work that is chosen and stays chosen, beside what is added.

## Technical Context

- **Language**: TypeScript, as the concept. The pages run in a browser and draw through Preact templates; the program runs on Node.js 22 or newer.
- **Dependencies**: none new. The identity lines of the file and the keys of an object are read with the `yaml` package the concept reads every `.adp` with; the streams of a stroke are read and written by the reader itself ([research.md](research.md), R6).
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else.
- **Storage**: the files of the project. A Scribbles document is its own file `<name>.adp` ([contracts/scribbles-file.md](contracts/scribbles-file.md)); the `.adp` of its level holds its id and its file's name, as for a knowledge table.
- **What changes in the concept**:
  - `project-format.md`: section 11 says that a document that is an `.adp` is of a kind that names what its file holds; a new section for what a Scribbles document's file holds; the rows of the errors.
  - `src/storage/disk/document.ts` (new): what identifies a document that is an `.adp` (its header, id, name, kind, icon and colour), read and stamped for every such kind, and the reader and writer of the rest by the kind the file names. `src/storage/disk/table.ts` keeps the table and gives up the identity; `src/storage/disk/scribbles.ts` (new) reads and writes a drawing. The places that call the table's reader for an `.adp` call `document.ts`: `src/storage/stores/content.ts`, `src/storage/disk/project.ts`, `src/storage/backends/common/server/{project,starters,solution,files}.ts`, `workspace/hierarchy.ts`, `workspace/project.ts`.
  - `src/tools/adp/knowledge-scribbles/` (new): `tools-kind.ts`, `tools-document.ts` (the objects as the contract has them), `tools-starter.ts`, `tools-settings-schema.json`, `tools-geometry.ts` (boxes, turning, scaling, hits, the cut of an eraser, simplifying and smoothing a stroke), `tools-routes.ts` (the four routes and the ends of a line), `tools-operations.ts` (one function a gesture, from a drawing to a drawing), `tools-primitives.ts` with one file a group (`tools-primitives-basic.ts`, `-arrows.ts`, `-flowchart.ts`, `-callouts.ts`, `-people.ts`, `-symbols.ts`), `tools-view.ts` (the gestures), `tools-view.tsx` and `tools-objects.tsx` (the templates), `tools-view.css`.
  - `src/ide/canvas.ts`, `src/ide/canvas.tsx`: the zoom around a point, the wheel's pace and the zoom controls become what a tool can use too, unchanged for the canvas of a level.
  - `src/ide/toolbox.ts`, `src/ide/toolbox.tsx`: an entry that is a way to work: chosen by a click, marked while it is chosen, and not added. `src/ide/properties.ts`: the sheet of the chosen way where nothing is selected.
  - `src/ide/titlebar.ts`, `src/ide/keys.ts`: Cut, Copy, Paste, Duplicate and Select All in the Edit menu, offered where what shows takes them.
  - `src/common/css/tokens.css`: three colours the palette needs beside the ones the concept has (lime, pink, brown), in the light and in the dark theme.
  - `examples/atlas-platform/`, `examples/smart-charging-strategy/`: three Scribbles documents and their entries; the generated example data of the showcase (`npm run generate`).
  - `test/unit/` (`scribbles-file`, `scribbles-geometry`, `scribbles-routes`, `scribbles-operations`, `scribbles-primitives`, `scribbles-colours`, `scribbles-examples`, `real-scribbles`), `test/merge/two-clones.mjs`, `test/e2e/scribbles.mjs` (new, on a clone), the showcase's tests in `test/e2e/run.mjs` and `test/e2e/scribbles-walk.mjs` (new: the gestures both make), `test/golden/allowed.json` for the new documents alone.
  - `README.md`, `kinds.md`: the kind, the tool, what a real workspace does with it, and the tests.
- **What does not change**: every other kind and its tool; the form of a folder's `.adp`, of a level's entries and of a knowledge table's file, byte for byte; the canvas of a level; the Toolbox and the Properties for every other tool.
- **Tests**: written first and seen failing, as in spec 096 (its research R20). The reader, the geometry, the routes and the operations are tested in Node; each gesture is made in a browser, in the showcase and on a clone (SC-004), by one walk both run. The checks are the concept's own, `npm run check` and `npm test`.
- **Target platform**: Linux, macOS and Windows, as spec 096. The Build workflow runs Linux; the run on Windows is on Peter's computer (SC-009).
- **Performance**: a change is in its file within a second (FR-038, SC-002); a change from outside shows within two seconds (FR-039); in a document of five thousand objects with two hundred thousand points a stroke follows the pointer and a selection of a hundred objects moves with it (SC-005). The stroke that is being drawn and the selection that is being moved are drawn by themselves, without the document being drawn again; a line of the file that did not change is not read again (research R6, R7).
- **Constraints**: one file a document and no second one (FR-002); a line an object (FR-003); a union merge without a conflict (FR-006); nothing of one person in the file (FR-007); no bar of its own (FR-009); a primitive is its description and nothing else (FR-019); no font from another site (FR-033); no drawing from a file that could only partly be read (FR-039); the showcase beside the new documents as it was (FR-041).
- **Unknowns**: none left open. What had to be decided is in [research.md](research.md); two numbers are measured in step 1 and written into the record (R6).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of a project on disk stays `project-format.md`, which gets the drawing's file as a section; [contracts/scribbles-file.md](contracts/scribbles-file.md) is what that section is written from. No ADP specification is changed, and no definition is added under `definitions/` (out of scope). |
| II. Implementable from the document alone | The contract gives the file key by key, how it is written, how it is read after a merge and its errors; the three example documents are its examples, and a unit test holds each to the contract byte for byte. |
| III. Precise normative language | The contract uses the RFC 2119 key words. |
| IV. Versioned specifications | The kind has its version in the file (`adp/knowledge-scribbles@0.0.1`). |
| V. Simplicity | One reader and writer for the file, one function a gesture, plain data for a primitive, and SVG that the browser draws. No drawing library is added. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept's own rules, from its readme, are held: what one tool is, is in that tool's folder; a page imports only the storage's modules; a template holds no state; no page says of itself that it is a mockup; the storage names no folder of one tool (the kind names what reads it); a tool has no bar of its own.

No gate is failed.

## Project Structure

```text
specs/100-hosted-scribbles/
├── hosted-scribbles.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── scribbles-file.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── project-format.md                                   a document that is an .adp, of a kind; a drawing's file
├── src/storage/disk/document.ts                        what identifies an .adp document, and its kind's reader (new)
├── src/storage/disk/scribbles.ts                       reads and writes a drawing's file (new)
├── src/storage/disk/table.ts                           the table alone
├── src/tools/adp/knowledge-scribbles/                  the tool (new)
│   ├── tools-kind.ts, tools-document.ts, tools-starter.ts, tools-settings-schema.json
│   ├── tools-geometry.ts, tools-routes.ts, tools-operations.ts
│   ├── tools-primitives.ts, tools-primitives-<group>.ts
│   └── tools-view.ts, tools-view.tsx, tools-objects.tsx, tools-view.css
├── src/ide/{canvas,toolbox,properties,titlebar,keys}.ts the zoom a tool can use, a way to work, the Edit menu
├── examples/atlas-platform/…/*.adp, examples/smart-charging-strategy/…/*.adp
├── test/unit/{scribbles-file,scribbles-geometry,scribbles-routes,scribbles-operations,scribbles-primitives,scribbles-colours,scribbles-examples,real-scribbles}.test.ts
├── test/merge/two-clones.mjs                           a drawing merged ten times
└── test/e2e/{scribbles,scribbles-walk}.mjs             every gesture in a browser, in the showcase and on a clone (new)
```

**Structure decision**: the concept's own folder, with what is of the tool in the tool's folder and what is of the form on disk in `src/storage/disk/`.

## How it is delivered

Eight pull requests into `develop`, each leaving every check green and the showcase beside the new documents as it was. Each adds what one user story needs, in the showcase and in a real workspace at once.

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The form, and a drawing that shows | `document.ts` with the table moved onto it and no byte of a table's file changed; `scribbles.ts`; the contract in `project-format.md`; the kind, its schema and its starter; the surface with the zoom and pan of a canvas, which draws strokes read from a file; the row of views with Text; the merge test; the two measurements on the large document | 1 | A Scribbles document is added, is one `.adp`, opens as an empty surface, and a file written by hand shows its strokes |
| 2. Drawing | A way to work in the Toolbox; the five pens, the stroke types, the widths and the palette; the Properties of the chosen way; a stroke as one command and one line, with Undo and Redo, a second window, a change from outside and read-only | 1 | A person draws, and each stroke is one added line of the file |
| 3. Selecting, copying and order | Select with click, Shift and click, the frame, Select All and Escape; the frame with its handles; move, scale, turn; the Properties of a selection; Delete; Cut, Copy, Paste and Duplicate; to the front and to the back | 3 | A selection of strokes is moved, turned, scaled, recoloured, copied and reordered |
| 4. Primitives | The six groups with at least forty primitives; the Toolbox with their drawings and its search; drag and double click; a shape's fill, line and stroke type; anchor points; the test that adds a primitive by its description | 2 | A primitive of every group is dropped, coloured and transformed |
| 5. Connection lines | The four routes, the ends attached and loose, the seven types of begin and end, the bend of a curve, lines that follow their shapes, a shape that is deleted | 2 | Shapes are joined by lines that stay attached |
| 6. Erasers | The stroke eraser and the area eraser with its sizes, each drag one command | 4 | Strokes are taken whole and in part |
| 7. Texts | Labels and memos, the fonts, sizes and weights, editing in place, the text of a shape and of a line | 5 | A drawing carries words that are edited again |
| 8. The examples and the record | Three example documents, the check that lists what the tool offers against them, the large document, the readme and `kinds.md`, the record of every requirement and success criterion, and the run on Windows | 6 | SC-001 to SC-009 are each shown by a test or a run that is written down |

## What changes for the showcase

FR-041 lets the new kind and its example documents change the showcase and nothing beside them. What a person who knows the showcase will meet:

- **Three more documents in the examples**, two in Atlas Platform and one in Smart Charging Strategy, each a row of the Explorer and a card on the canvas of its level. They arrive with step 8, so that the showcase is as it was until the tool is whole. The walk's record differs by those rows and cards; the meant differences are lines of `test/golden/allowed.json`.
- **"Scribbles" among what can be added**, in the Toolbox and the New menu of a level that takes it, from step 1.
- **Cut, Copy, Paste, Duplicate and Select All in the Edit menu**, from step 3, each offered only where what shows takes it.

## Complexity

Two things are built beside the tool itself, each because a requirement cannot be met without it. `document.ts` is there because a second kind is kept as an `.adp` of its own (FR-002) and the storage read such a file as a table in ten places. The way to work in the Toolbox is there because the tool has no bar of its own (FR-009) and a pen is chosen, not added. Nothing is added to the contract of the storage: a gesture writes one document, as every tool does. No gate is failed.
