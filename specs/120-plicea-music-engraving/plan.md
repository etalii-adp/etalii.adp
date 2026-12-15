# Implementation Plan: Music Engraving Designer, a Designer in Plicea That Shows and Edits LilyPond Scores

**Branch**: `claude/project-thread-o3tibt` (a cloud session's branch; the feature's name is `120-plicea-music-engraving`) | **Date**: 2026-12-15 | **Spec**: [plicea-music-engraving.spec.md](plicea-music-engraving.spec.md)

**Input**: Feature specification from `specs/120-plicea-music-engraving/plicea-music-engraving.spec.md`, approved by Peter on a card on 2026-12-15 (23:06 UTC, "Approve as written"), with Plicea engraving the score itself (22:53 UTC, "Plicea engraves itself"). Made against etalii.adp.ide.plicea `develop` at `4090d33`.

## Summary

The designer `arts-music-engraving` (kind `adp/arts-music-engraving`, file `.ly`, family Arts) opens a LilyPond file and the files it includes as one score. Its files are read by a Lark grammar of LilyPond 2.26 through `@etalii/lark` into a tree that keeps every part's place, resolved (includes, variables, pitch language, relative pitch) into a music model of books, staves, voices and events, engraved by Plicea itself into pages, and changed only by splices of the text, so that a file read and written without an edit comes back byte for byte.

Engraving is the tool's own code (spacing, line and page breaking, the placement LilyPond's conventions ask) on top of VexFlow 5 (MIT), which draws the signs of one system from the SMuFL font Bravura (SIL OFL 1.1) that it carries; VexFlow is packaged as the library tool `library-vexflow` (research R2). Export to PDF goes through `jspdf` and `svg2pdf.js` (both MIT), packaged as `library-pdf` (R8). LilyPond 2.26 itself never runs in Plicea: it makes the reference engravings the tests compare with, by a dump script that writes what LilyPond placed where as JSON (R5).

Two things are made for every tool rather than for this one: a kind may name a second ending its tool opens (`.ily`), and the hierarchy face saves several files beside a level as one step of Undo (part A).

| Part | What it does | Spec |
| --- | --- | --- |
| A | Kind `also` endings (`.ily`); `ide-hierarchy` `saveFiles` (several files, one step of Undo, refused whole on a conflict); the service reads files beside an item's level for checks | FR-002, FR-003, FR-012, FR-014, FR-036 |
| B | The language: `format/lilypond.lark`, the reader with places and modes (R1), includes and system files, variables, pitch languages, relative and absolute pitch, `\\version`; the writer of splices; round trip on the examples and LilyPond's regression inputs | FR-007 to FR-013, FR-015, SC-001 |
| C | The music model (data-model.md) built from the tree: books, groups, staves, voices, events, marks, lyrics, headers, paper; what is not drawn recorded as gaps | FR-016, FR-017, FR-019 |
| D | Library tools `library-vexflow` (VexFlow 5 with Bravura) and `library-pdf` (jspdf, svg2pdf.js), each with its licence recorded | FR-022, FR-026, FR-056 |
| E | The engraver: horizontal spacing by duration, line breaking over systems, page breaking, vertical spacing of staves and lyrics, placement of accidentals, dots, ties, slurs, beams, dynamics and texts by LilyPond's conventions; engraved by system, only in view, again only where changed | FR-018, FR-020, FR-021, FR-023, SC-002 |
| F | The designer: pages, zoom, fit, page modes, page indicator, book dropdown, selection by click and frame on Plicea's mouse map, text view in step with the drawing, light and dark paper, Export SVG and PDF | FR-004, FR-019, FR-024 to FR-028, FR-054 |
| G | Editing: operations as splices (format/edit.ts), the Properties sheets, the Toolbox groups, keyboard entry at a cursor, the context menu, refusals in the Problems, new document starter | FR-005, FR-029 to FR-039 |
| H | Service: checks on every change of any file of a score, agent functions with meta, collaboration of the files, items index | FR-014, FR-050 to FR-052 |
| I | The reference: `tests/reference/dump.ly` for LilyPond 2.26, the script that makes the reference JSON of every example and construct score, the comparison tests (content, breaks, positions within a tolerance), Mutopia's PDFs read for page count and the bar numbers that start systems, the record of differences | FR-040 to FR-044, SC-003 to SC-005 |
| J | The examples: area Arts in the Atlas Platform example with the seven scores, each with LICENSE, PROVENANCE.md and what it does not show; a licence check | FR-045 to FR-049, FR-060 |
| K | Documentation (Plicea `docs/`, plicea.net page, akmeon.net catalogue entry with a screenshot), `record.md` with SC-001 to SC-008 | FR-006, FR-058 |

A first; B can start beside A; C needs B; D beside B; E needs C and D; F needs E; G needs F and B's writer; H needs B and G; I can start once C exists and grows with E; J can go at once (it needs only B to check that the examples read); K last.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: Preact, `@preact/signals-core`, esbuild, `yaml` as today; `@etalii/lark` 0.4.0 (already a dependency); new: `vexflow` 5.11 (MIT, with Bravura under SIL OFL 1.1), `jspdf` 4.2 (MIT), `svg2pdf.js` 2.9 (MIT), each only inside its library tool. Tools it needs: `ide-shell`, `ide-hierarchy`, `ide-symbols`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-settings`, `ide-links`, `ide-collaboration`, `library-vexflow`, `library-pdf`; optional `ide-agent`, `collaborate`.

**Storage**: the `.ly` file the item names and the `.ly`/`.ily` files it includes, beside it in its level's folder or in folders under it, read and saved through `ide-hierarchy` (`file`, `saveFile`, new `saveFiles`). Nothing else is kept; the chosen book and page mode are per person and window, not in a file.

**Testing**: `npm run check`; `node test/unit/run.mjs <file>` for the grammar, the round trip, the resolver, the model, the engraver's decisions, the edits, the checks and the agent functions; reference comparisons against committed JSON made by LilyPond 2.26 (part I); page walks `node test/e2e/run.mjs '<names>'` for opening, selecting, editing through the Properties and the Toolbox, keyboard entry and export; the speed test of SC-002. Full runs on the Mac mini or in the pull request's checks, never in the cloud container.

**Target Platform**: the program on a person's own computer, a host instance, the online version (all of it, FR-059), the desktop app.

**Project Type**: web pages plus a local program, one repository.

**Performance Goals**: SC-002: the first page of the Haydn quartets (183 files) within 3 s of opening; an edit of one note engraved within 200 ms (one system engraved again, the following systems of the page shifted, R4).

**Constraints**: Plicea II: no title, instrument or note of an example in code. Plicea IV: the tool reads no file outside the project (includes outside it are warned of, R3). Plicea V: three new dependencies, each in a library tool, each MIT or OFL. Constitution VIII: one folder, meta for every agent function, problems only through `ide-problems`, the files checked on the service, no generated gatherer. LilyPond (GPL-3) is never shipped, vendored or run by Plicea; its regression inputs are fetched by the test job at tag `v2.26.0`, never committed (R6).

**Scale/Scope**: part A about 6 core files; the tool about 60 files; two library tools of about 5 files each; seven example scores (about 400 files, 60,000 lines).

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types; checks in `checks.mjs`; one logger | Pass |
| Constitution VIII, tools taken away | One folder; needs with ranges; agent meta for every function; problems through `ide-problems`; the files checked on the service; VexFlow and PDF only through library tools; removing the tool leaves part A's faces unused but valid | Pass |
| Plicea I, one set of pages | The designer is the same page in the program, the online version and the desktop app; no install (FR-020) | Pass |
| Plicea II, example data is data | The scores are files of the example with their licences; tests read them from there | Pass |
| Plicea III, specified here | Differences go to `record.md` | Pass |
| Plicea IV, safe on a computer | Includes only inside the project; no process and no host (`io` empty) | Pass |
| Plicea V, simplicity | Three dependencies, justified below; the engraver is the tool's own, the glyphs VexFlow's | Pass with Complexity Tracking |
| Licences | MIT and OFL only in what ships; LilyPond only as a test oracle outside the repository; examples CC0 only, licence read from their own files | Pass |
| Spec Kit process | Plan and tasks after approval; tasks ticked only once their plicea pull request merged | Pass |

Re-checked after Phase 1: the contracts add `also` to the kind and `saveFiles` to `ide-hierarchy`, both for every tool; no stored form but LilyPond's own. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/120-plicea-music-engraving/
├── plicea-music-engraving.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── core-faces.md    # kind also, ide-hierarchy saveFiles, service reading files beside an item
│   ├── language.md      # what the grammar reads, the tree, the resolver, the writer and the round trip
│   ├── engraving.md     # the drawn set, the engraver's input and output, the reference dump and its comparison
│   └── agent.md         # the agent functions
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code (etalii.adp.ide.plicea)

```text
src/tools/kind.ts                                       # ToolKind.also (A)
src/tools/ide/ide-hierarchy/...                         # saveFiles (A)
src/core/client/common/tool/contract.ts                 # HostHierarchy.saveFiles (A)
src/core/storage/... , src/core/service/workspace/...   # several files saved as one command, one step of Undo (A)
src/tools/_service/tool-service.ts                      # files beside an item for a tool's checks (A)
src/tools/adp-users/library-vexflow/                    # tool.ts, public.ts, client/public.ts, LICENSE, PROVENANCE.md (D)
src/tools/adp-users/library-pdf/                        # tool.ts, client/public.ts, LICENSE, PROVENANCE.md (D)
src/tools/adp-users/arts-music-engraving/
├── tool.ts, document.ts, kind.ts, settings-schema.json
├── public.ts                  # the reader and the model for other tools (FR-015)
├── format/
│   ├── lilypond.lark          # the grammar (B)
│   ├── grammar.ts, modes.ts   # parser made once; the lexer's modes (B, R1)
│   ├── read.ts, places.ts     # the tree with places (B)
│   ├── resolve.ts             # includes, system files, variables, languages, relative pitch (B)
│   ├── pitch.ts, duration.ts  # pitches and durations in every language (B)
│   ├── write.ts, edit.ts      # splices and the edits as text (B, G)
│   └── system-files.ts        # the names LilyPond's own includes go by (B)
├── model/                     # score, book, staff, voice, event, mark, lyrics, gaps (C)
├── engrave/
│   ├── spacing.ts, breaking.ts, pages.ts, vertical.ts   # (E)
│   ├── system.ts              # one system drawn with library-vexflow (E)
│   └── placement.ts           # accidentals, dots, ties, slurs, beams, dynamics, texts (E)
├── client/
│   ├── client.ts, opened.ts, view.tsx, view.css, pages.tsx, toolbar.tsx   # (F)
│   ├── selection.ts, cursor.ts, keys.ts       # (F, G)
│   ├── properties.ts, toolbox.tsx, menu.ts, operations.ts   # (G)
│   └── export.ts              # SVG and PDF (F)
├── disk/starter.ts            # the new score (G)
├── service/
│   ├── service.ts, checks/checks.ts, agent/agent.ts, agent/meta.ts, collaborate/collaborate.ts, items/items.ts   # (H)
└── tests/
    ├── reference/dump.ly, reference/make.mjs, reference/*.json   # (I)
    ├── constructs/*.ly        # one short score per construct of FR-016 (I)
    └── *.test.ts
examples/atlas-platform/arts/                           # .adp, one group per score, LICENSE and PROVENANCE.md each (J)
.github/workflows/build.yml                             # job music-reference: LilyPond 2.26, regenerate and compare (I)
docs/tools.md, docs/kinds.md, plicea.net page, akmeon.net catalogue  # (K)
```

**Structure Decision**: all of the designer in its tool folder; VexFlow and PDF making in library tools it declares; the two faces every tool can use (a second ending, several files saved at once) in the tool contract and `ide-hierarchy`.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| VexFlow 5 as a dependency (library tool) | Drawing the SMuFL signs of a system, stems, beams and their collisions is years of work done well in VexFlow (R2) | Verovio engraves better whole pages but is LGPL-3.0, a 7 MB WebAssembly build, and reads MEI rather than LilyPond, so every edit would go through a translation; writing glyph placement from nothing would delay the designer by months |
| jspdf and svg2pdf.js (library tool) | Export as one PDF (FR-026) in the online version too | Printing through the browser gives no file and no control of page size |
| `saveFiles` in `ide-hierarchy` | An edit to a variable used in two files, or Transpose over a selection that spans includes, must be one step of Undo (FR-035, FR-036) | Two `saveFile` calls are two steps and can half-succeed on a conflict |
| A CI job that downloads LilyPond 2.26 | The references must be made by LilyPond itself and checked when the examples or the dump change (FR-040) | Committing the references alone would let them drift from what LilyPond makes |
