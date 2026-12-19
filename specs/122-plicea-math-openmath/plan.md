# Implementation Plan: OpenMath Designer, a Designer in Plicea That Writes the Meaning of Mathematics on an Infinite Canvas

**Branch**: `claude/project-thread-c60ii4` (a cloud session's branch; the feature's name is `122-plicea-math-openmath`) | **Date**: 2026-12-19 | **Spec**: [plicea-math-openmath.spec.md](plicea-math-openmath.spec.md)

**Input**: Feature specification from `specs/122-plicea-math-openmath/plicea-math-openmath.spec.md`, approved by Peter on a card on 2026-12-19 (23:20 UTC, "Approve as written"), with one file per sheet (Peter's card on spec 121, 22:56 UTC). Made against etalii.adp.ide.plicea `develop` at `332ae36` and the shared library `library-math` of spec 121 at `1da79be` (branch `claude/project-thread-jfye4a`).

## Summary

The designer `science-math-openmath` (kind `openmath-sheet`, file `.omt`, family Science) opens an `.omt` file of XML-encoded OpenMath 2.0 as a sheet of formula cards on the shared canvas of `library-math`. The file is read with the library's XML reader, which keeps the span of every element, into OpenMath objects (the meaning tree, `library-math/meaning.ts`), and the sheet's cards, steps, branches, frames and definitions are read from attributions by symbols of Plicea's own content dictionary `plicea_sheet1` (R2). Each step's object is turned into the library's edit tree by a notation per symbol (`library-math/notation.ts`, R3), edited with the library's keyboard, and turned back into an object by the inverse of the same table; every token a notation writes carries the CD and name of its symbol, so that an object comes back exactly as it went in. Edits are written as splices of the elements they change (R4), so a file read and saved without an edit comes back byte for byte.

The OpenMath Society's 39 official content dictionaries and their small type system signatures are copied verbatim into the tool (R5) and give the symbol list, the Toolbox, the descriptions and the argument counts the checks use; `.ocd` files in the project add theirs. Popcorn, the Society's linear form, is read by a grammar on `@etalii/lark` (R6) for the linear view, the clipboard and the agent.

| Part | What it does | Spec |
| --- | --- | --- |
| A | `library-math/meaning.ts`: OpenMath objects (OMS, OMV, OMI, OMF, OMSTR, OMB, OMA, OMBIND, OMATTR, OME, OMR, OMFOREIGN), read from and written as XML with spans, equality, paths, ids; written for both designers (Strict Content MathML is the same tree) | FR-002, FR-005, FR-006, FR-045 |
| B | Content dictionaries: the official `.ocd` and `.sts` files verbatim under `cd/`, their reader (symbols, roles, descriptions, signatures, groups), the index the symbol list and Toolbox search, the project's `.ocd` files | FR-012, FR-030, FR-033, FR-035 |
| C | `library-math/notation.ts`: object to edit tree by a notation table, edit tree back to object (operators by precedence, names to symbols, empty places, ambiguity marks); the notation table of every official symbol | FR-011, FR-013, FR-016, FR-017, FR-027, FR-028, SC-004 |
| D | Popcorn: grammar on `@etalii/lark`, reader to objects, writer from objects; the linear view and Copy as Popcorn | FR-007, FR-010 |
| E | The sheet in the file: `plicea_sheet1.ocd`, reading an `.omt` into the library's sheet (one object, a stream, or a list of cards), writing changes as splices; starters | FR-003 to FR-006, FR-008, FR-026 |
| F | The designer: canvas of cards (library `SheetPlane`), typing with the symbol list of the CDs, steps with relation symbols and reasons, branches, frames, definitions by `OMR`, tree view, hover of symbols and bound variables, Toolbox and Properties, context menu, exports (OpenMath JSON, Content MathML, LaTeX, SVG, PNG) | FR-009, FR-014, FR-015, FR-019 to FR-024, FR-029 to FR-034, FR-036, FR-046 |
| G | Service: checks (XML, schema, references, ids, unknown CDs, arity by signature, empty places, variables bound twice), items and links, collaboration of the file, agent functions with meta | FR-037 to FR-044, FR-051, FR-052 |
| H | Examples: the Science area of the Atlas Platform example with the OpenMath sheet; the CD example corpus as test fixtures | FR-058, FR-059, SC-001, SC-002 |
| I | Documentation and screenshots: the tool's `docs/readme.md` and screenshot, `docs/` of Plicea, the akmeon.net catalogue entry and page, the Notion Tools row; `record.md` | FR-048 to FR-050 |

A and B first (A depends only on the library's XML reader); C needs A and B; D needs A; E needs A; F needs C, D and E; G needs E and C; H can start with E; I last.

## Technical Context

**Language/Version**: TypeScript (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: Preact, `@preact/signals-core`, esbuild as today; `@etalii/lark` 0.4.0 (already a dependency) for Popcorn; the library tool `library-math` (spec 121), which reads XML with `saxes` and draws formulas with the browser's MathML. No new npm dependency. Tools it needs: `ide-shell`, `ide-hierarchy`, `ide-symbols`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-links`, `ide-collaboration`, `library-math`; optional `ide-agent`, `collaborate`.

**Storage**: the `.omt` file the item names, read and saved through `ide-hierarchy`. The content dictionaries of the tool are files of its folder; those of a project are its `.ocd` files.

**Testing**: `npm run check`; `node test/unit/run.mjs <file>` for the meaning tree, the CD reader, the notation round trip over every official symbol and the 348 CD examples, Popcorn, the sheet reader and writer, the checks and the agent; page walks `node test/e2e/run.mjs '<names>'` for typing, steps, definitions, tree view and exports. Full runs in the pull request's checks, never in the cloud container.

**Target Platform**: the program on a person's own computer, a host instance, the online version, the desktop app.

**Project Type**: web pages plus a local program, one repository.

**Performance Goals**: SC-003: a sheet of 200 formulas pans without a frame over 50 ms; a keystroke drawn within 50 ms (notation of one step only, R3).

**Constraints**: Plicea II: no formula of an example in code. Plicea V: no new dependency. Constitution VIII: one folder, meta for every agent function, problems only through `ide-problems`, the file checked on the service, no generated gatherer. The official CDs are never changed (their licence allows verbatim copies; R5).

**Scale/Scope**: two files added to `library-math`; the tool about 40 files plus 39 `.ocd` and their `.sts`; one example sheet.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types; checks in `checks.mjs` | Pass |
| Constitution VIII, tools taken away | One folder; needs with ranges; agent meta for every function; problems through `ide-problems`; the file checked on the service; the shared code only through `library-math` | Pass |
| Plicea I, one set of pages | The same designer in the program, the online version and the desktop app; CDs carried in the tool, no network (FR-060) | Pass |
| Plicea II, example data is data | The example sheet is a file of the Atlas example; the CD examples are fixtures read from the CD files | Pass |
| Plicea III, specified in etalii.adp | This spec; differences go to `record.md` | Pass |
| Plicea IV, safe | The tool reads only the project's files and its own | Pass |
| Plicea V, simplicity | No new dependency; one notation table, used both ways | Pass |

Re-checked after Phase 1: no change.

## Project Structure

### Documentation (this feature)

```text
specs/122-plicea-math-openmath/
├── plicea-math-openmath.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── file-format.md
│   └── agent.md
├── checklists/requirements.md
└── tasks.md
```

### Source Code (etalii.adp.ide.plicea)

```text
src/tools/libraries/library-math/
├── meaning.ts             # part A: OpenMath objects, XML read/write with spans
├── notation.ts            # part C: object <-> edit tree, by a table each designer supplies
└── tests/math-meaning.test.ts, math-notation.test.ts

src/tools/external/science-math-openmath/
├── tool.ts, kind.ts, package.json, settings-schema.json, document.ts
├── cd/                    # part B: official .ocd and .sts verbatim, LICENSE note, plicea_sheet1.ocd
├── format/
│   ├── dictionaries.ts    # CD and STS reader, index, groups
│   ├── notations.ts       # the notation table of every official symbol
│   ├── popcorn.ts         # part D: grammar on @etalii/lark, reader, writer
│   ├── sheet.ts           # part E: .omt <-> sheet, splices
│   ├── edit.ts            # edits as splices
│   ├── export.ts          # OpenMath JSON, Content MathML, LaTeX
│   └── findings.ts        # what the checks report
├── disk/starter.ts        # newExampleFile, newEmptyFile
├── client/                # client.ts, view.ts, opened.ts(x), toolbox, properties, tree view, operations, view.css
├── service/               # service.ts, agent/agent.ts + meta.ts, checks/, items/, collaborate/
├── docs/readme.md, docs/science-math-openmath.png
└── tests/                 # format, notation, popcorn, sheet, edit, checks, agent, items, with-collaborate/

examples/atlas-platform/science/   # part H, beside the MathML designer's sheet
```

**Structure Decision**: the tool lives in `src/tools/external/` beside the other designers of outside standards (chemistry, music), as one folder; what it shares with the MathML designer is in `library-math`, the two files of it this feature adds named by agreement with spec 121's thread (meaning.ts, notation.ts).

## Complexity Tracking

None.
