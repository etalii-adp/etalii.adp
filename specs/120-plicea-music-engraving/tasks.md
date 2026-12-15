# Tasks: Music Engraving Designer, a Designer in Plicea That Shows and Edits LilyPond Scores

**Input**: [plicea-music-engraving.spec.md](plicea-music-engraving.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `me/` is `plicea/src/tools/adp-users/arts-music-engraving/`; `vf/` is `plicea/src/tools/adp-users/library-vexflow/`; `pdf/` is `plicea/src/tools/adp-users/library-pdf/`; `arts/` is `plicea/examples/atlas-platform/arts/`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to K) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit, merge queue) on as soon as it is opened, naming this folder and the etalii.adp commit its tasks were taken from; the ticks are a pull request here. Full test runs on the Mac mini or in the pull request's checks. Every tool change keeps its agent functions and collaboration in step (tool parity); every error goes to Problems and nowhere else; the files are checked on the backend whenever one changes; agent parameters are typed and asserted; no menu item ends in an ellipsis; tabs and dropdowns are the shared ones; the canvas uses the one mouse map (left drag frames, right drag moves); shared and external libraries are tools the designer declares as dependencies; no tool code outside the tool folders and no generated gatherer.

## Phase 1: Setup

- [ ] T001 `me/tool.ts` with kind `{ name: 'music-engraving', called: 'arts-music-engraving', label: 'Music Engraving Designer', stored: '.ly', word: 'Designer', files: true, text: true }`, an icon and colour of the new family Arts in `plicea/src/tools/ide/ide-symbols/`, `at` after the knowledge tools, `needs` as plan.md with ranges `>=0.0.1 <1.0.0`; `document.ts`, `kind.ts`, `settings-schema.json`; `npm run typecheck` and `node test/unit/run.mjs tool-interface.test.ts kinds.test.ts removable.mjs` pass [FR-001, FR-002]
- [ ] T002 [P] Add `vexflow` 5.11, `jspdf` 4.2 and `svg2pdf.js` 2.9 to `plicea/package.json` (exact versions) and their licences to what Plicea records; `@etalii/lark` stays 0.4.0 [R2, R6, R8, FR-056]

## Phase 2: Foundational, part A: a second ending and several files in one step (blocks US2 and US3)

- [ ] T003 Test first in `plicea/test/unit/kind-also.test.ts`: a kind with `also: ['.ily']` opens a plain `.ily` file of a level in its tool and offers to make it an item of the kind; New offers only `stored`; a kind with `stored` as a list or `'@'` and `also` is refused by `checks.mjs` [contracts/core-faces.md]
- [ ] T004 `ToolKind.also` in `plicea/src/tools/kind.ts`; opening and "make an item of" read it (hierarchy and storage); `checks.mjs` rule [FR-003]
- [ ] T005 Test first in `plicea/test/unit/save-files.test.ts`: `saveFiles` of two files is one step of Undo and one of Redo; a conflict on either writes neither; answers the new versions in order [contracts/core-faces.md]
- [ ] T006 `saveFiles` in `HostHierarchy` (`plicea/src/core/client/common/tool/contract.ts`), `ide-hierarchy`, the storage command and the service's workspace; `docs/tools.md` says when to use it [FR-035, FR-036]
- [ ] T007 [P] Test first, then the service face that lets a tool's check read files beside an item's level by path, and runs the check again when any file it read changes; a path out of the project answers a problem [contracts/core-faces.md, FR-014]

## Phase 3: User Story 1, reading a score (P1), parts B to F

**Goal**: an example score opens as pages of sheet music. **Independent test**: quickstart steps 1 and 2; the comparison of T030 for KV 525 and the Pathétique.

- [ ] T008 [US1] Test first in `me/tests/grammar.test.ts`: every `.ly`/`.ily` under `arts/` and every file of LilyPond 2.26's `input/regression/` (fetched by `me/tests/reference/fetch-regression.mjs` at tag `v2.26.0` into a git-ignored folder, never committed) reads with no parse error [FR-008, SC-001, R6]
- [ ] T009 [US1] `me/format/lilypond.lark`, `me/format/grammar.ts` (parser made once) and `me/format/modes.ts` (post-lexer with the mode stack of R1); tokens keep offset, line, column and leading trivia [FR-007, FR-009, R1]
- [ ] T010 [US1] Test first in `me/tests/round-trip.test.ts`: `write(read(text)) === text` byte for byte for every file of T008, with CRLF and LF [FR-010, SC-001]
- [ ] T011 [US1] `me/format/read.ts`, `places.ts`, `write.ts` (splices, applied in one pass) [FR-010]
- [ ] T012 [P] [US1] Test first in `me/tests/pitch.test.ts`, then `me/format/pitch.ts` and `duration.ts`: every pitch language of 2.26, `\relative` (with and without a start pitch), `\fixed`, `\transpose`, octave checks, durations with dots, multipliers and tuplets [FR-011, edge case languages]
- [ ] T013 [US1] Test first in `me/tests/resolve.test.ts`, then `me/format/resolve.ts` and `system-files.ts`: includes relative to the file and the level, system files by name, missing / outside / cycle as warnings on the including line, variables and their uses, `\version` known or warned [FR-012, FR-013, R3]
- [ ] T014 [US1] `me/model/*.ts`: the model of data-model.md from the resolved tree; every construct outside FR-016 a Gap with its construct name and length [FR-016, FR-017, data-model.md]
- [ ] T015 [P] [US1] `vf/`: `tool.ts` (no kind, needs none), `client/public.ts` (draw one system's staves and events at the engraver's positions into SVG with Bravura; every sign gets `data-from`), `LICENSE` texts of VexFlow (MIT) and Bravura (OFL-1.1), `PROVENANCE.md`; `test/tools/removable.mjs` holds it [FR-022, FR-056, R2]
- [ ] T016 [US1] Test first in `me/tests/spacing.test.ts` and `breaking.test.ts` with construct scores: spacing by duration, forced breaks honoured, optimal breaks over a whole book, page filling with the file's paper or A4 [FR-018, R4]
- [ ] T017 [US1] `me/engrave/spacing.ts`, `breaking.ts`, `pages.ts`, `vertical.ts`, `placement.ts`, `system.ts` [FR-018, FR-021, R4]
- [ ] T018 [US1] `me/engrave/` incremental: re-engrave from the changed system until breaks agree; pages out of view keep only their breaks; test that one note's edit re-engraves one system [FR-023, SC-002]
- [ ] T019 [US1] `me/client/client.ts`, `opened.ts`, `view.tsx`, `view.css`, `pages.tsx`, `toolbar.tsx`: pages, zoom, fit page, fit width, page indicator, one page / side by side / continuous; paper and ink from Plicea's appearance; gaps drawn hatched with the construct's name [FR-018, FR-024, FR-026, FR-017]
- [ ] T020 [US1] Text view of the item with LilyPond's syntax coloured from the grammar's tokens, in the row of views [FR-004]
- [ ] T021 [P] [US1] Page walk `plicea/test/e2e/music-engraving-open.walk.mjs`: open KV 525 in the online build, four braced staves, page through, zoom, Problems empty [User Story 1, SC-007]

## Phase 4: User Story 2, many files and many instruments (P1)

**Goal**: multi-file, multi-instrument, multi-book scores. **Independent test**: quickstart step 5.

- [ ] T022 [US2] The book dropdown in `me/client/toolbar.tsx`: every `\book`, `\bookpart`, `\score` by title, the first by default; the choice per person and window [FR-019]
- [ ] T023 [US2] Staff groups, braces and brackets, instrument and short names on later systems, multi-bar rests compressed as the file asks, in `me/engrave/` [FR-016, User Story 2]
- [ ] T024 [US2] An `.ily` opened alone shows each variable as a staff and names the files that include it (via `also`, T004) [FR-003, User Story 2 scenario 4]
- [ ] T025 [P] [US2] Page walk: open the Tchaikovsky concerto, choose the solo violin's book, page to its end [User Story 2]

## Phase 5: The reference, part I (holds US1 and US2 to LilyPond)

- [ ] T026 `me/tests/reference/dump.ly`: an engraver for LilyPond 2.26 that writes the JSON of contracts/engraving.md (systems, first bars, pages, events with pitch, duration, staff position, extents, marks, words) [R5, FR-040]
- [ ] T027 `me/tests/reference/make.mjs`: runs LilyPond 2.26.0 with `-dinclude-settings=dump.ly` on every example book and construct score and writes `me/tests/reference/*.json`; run on the Mac mini and committed [FR-040]
- [ ] T028 [P] `me/tests/constructs/*.ly`: one short score per construct of FR-016 and the cases of FR-042 (ten instruments, more than twenty pages, a part, a grand staff, voices on one staff, several verses, each clef, key and time) [FR-042]
- [ ] T029 Job `music-reference` in `plicea/.github/workflows/build.yml`: installs LilyPond 2.26.0 from its gitlab.com release, runs `make.mjs`, fails where the JSON differs from the committed one; runs where anything under `me/tests/` or `arts/` changed [FR-040, Complexity Tracking]
- [ ] T030 `me/tests/reference.test.ts`: content per bar equal (fails on any difference a musician would read), system starts equal for at least 95% and page count equal, positions within 0.5 and 0.25 staff space, differences written to a report that `record.md` takes [FR-043, FR-044, SC-003, SC-004]
- [ ] T031 [P] `me/tests/mutopia-pdf.test.ts`: the committed text of Mutopia's PDFs (made once with `pdftotext -layout` and kept as fixtures with their source address) gives page count and the bar numbers that start systems, compared with the designer's for the same paper [FR-041]

## Phase 6: User Story 3, editing through the Properties and the Toolbox (P1), part G

**Goal**: change notes and marks with the Properties and the Toolbox, as text splices. **Independent test**: quickstart steps 3 and 4; every edit kind engraves with LilyPond without error (T040).

- [ ] T032 [US3] Test first in `me/tests/edit.test.ts`, then `me/format/edit.ts`: each edit of FR-030 to FR-034 as splices, written in the form the place uses (language, relative or absolute, implied durations, spacing), into the file or variable that defines the music; bars that do not add up warned, never refused [FR-011, FR-035 to FR-037]
- [ ] T033 [US3] `me/client/selection.ts`: click selects, left-drag frame selects notes and rests, Shift adds, right-drag moves the view (Plicea's mouse map); the selection marked in the drawing and the text view, the text cursor selecting in the drawing [FR-025, FR-028, FR-054]
- [ ] T034 [US3] `me/client/properties.ts`: the sheets of score, staff, bar, note and chord, rest, tuplet, slur/hairpin/text, and of a mixed selection, with the shared editors and dropdowns; "Defined in" row naming the file or variable [FR-029, FR-030, FR-036]
- [ ] T035 [US3] `me/client/toolbox.tsx`: the groups of FR-031, placed by drag or choose-and-click at the pitch the vertical position gives, applied to the selection where that is how it applies [FR-031, FR-032]
- [ ] T036 [US3] `me/client/menu.ts`: Transpose, Change Duration, Add Tie, Add Slur, Make Chord, Split into Voices, Delete, Export as SVG, Export as PDF; no ellipsis [FR-034, FR-053]
- [ ] T037 [US3] `me/client/operations.ts`: every edit one command through `saveFile` or `saveFiles`, one step of Undo; edits refused with a reason in the Problems on a syntax error or a kept-but-not-drawn construct [FR-035, FR-038, FR-039]
- [ ] T038 [P] [US3] `pdf/` library tool (jspdf, svg2pdf.js, licences, provenance) and `me/client/export.ts`: SVG per page and one PDF of the shown book [FR-026, R8]
- [ ] T039 [P] [US3] Page walk: select a note, change its duration in the Properties, drag a forte and a slur from the Toolbox, Undo each; the file's text changed only there [User Story 3]
- [ ] T040 [US3] `me/tests/edits-engrave.test.ts` with the references job: every kind of edit applied to a construct score gives a file LilyPond 2.26 engraves without error (run in `music-reference`) [SC-006]

## Phase 7: User Story 4, writing a new piece (P2)

- [ ] T041 [US4] `me/disk/starter.ts`: a new score of one staff, treble clef, 4/4, one empty bar, a title; LilyPond engraves it without error (in `music-reference`) [FR-005]
- [ ] T042 [US4] `me/client/cursor.ts` and `keys.ts`: keyboard entry of R7 through Plicea's shared key handling; each keystroke one command [FR-033, R7]
- [ ] T043 [US4] Lyrics typed in the staff's Properties placed one syllable per note [User Story 4 scenario 3]

## Phase 8: User Story 5, the agent and collaboration (P2), part H

- [ ] T044 [US5] Test first in `me/tests/agent.test.ts`, then `me/service/agent/agent.ts` and `meta.ts`: the functions of contracts/agent.md with typed, asserted parameters and meta; each change one command returning the problems it caused [FR-050]
- [ ] T045 [US5] `me/service/checks/checks.ts`: every problem of contracts/language.md on every change of any file of the score, through T007 [FR-014, FR-052]
- [ ] T046 [P] [US5] `me/service/collaborate/collaborate.ts`: the score shared as its files; a test that two participants' edits on different staves both land [FR-051, SC-008]
- [ ] T047 [P] [US5] `me/service/items/items.ts`: books and staves as items for links and search [FR-050]

## Phase 9: User Story 6 and the examples, part J

- [ ] T048 [US6] `arts/.adp` (area Arts, icon of the family) and one group per score, each taken from `MutopiaProject/MutopiaProject` at a named commit with its folder and includes as published: Tchaikovsky Op. 35, Mozart KV 488, Mendelssohn Op. 42, Haydn Op. 76, Mozart KV 525, Beethoven Op. 13 first movement, Schubert D 911 [FR-045, FR-049]
- [ ] T049 [US6] Beside each: `LICENSE` (CC0 1.0 text), `PROVENANCE.md` (Mutopia id, path, commit, SHA-256 per file, printed source on IMSLP, any `convert-ly` change, what it does not show) [FR-046, FR-047]
- [ ] T050 [P] [US6] `plicea/scripts/` licence check of `arts/`: every `.ly` with a `license` header of CC0, public domain or CC BY, header and tagline agreeing; run by `npm run check` [FR-046]
- [ ] T051 [US6] Every example opens with no problem and engraves with LilyPond 2.26 without error (in `music-reference`); page walk of a new person's path in the online version: open the Pathétique, select a note, change its pitch and duration within two minutes [FR-048, FR-057, FR-059, SC-007]

## Phase 10: Polish, part K

- [ ] T052 `plicea/docs/tools.md` row and a section in `plicea/docs/ide-page.md`: what the designer draws and edits of LilyPond, what it keeps without drawing [FR-006]
- [ ] T053 [P] A screenshot of KV 525 for plicea.net and the akmeon.net catalogue (the tool's row in the Notion "Tools" database and Akmeon's refresh), an illustration and never evidence [FR-058]
- [ ] T054 SC-002 speed test (first page of Haydn Op. 76 within 3 s, one-note edit within 200 ms) in `me/tests/speed.test.ts`
- [ ] T055 A person's comparison of three pages per example with LilyPond's engraving and with the printed source, recorded in `record.md` here with SC-001 to SC-008 and the deviations from this plan [FR-041, SC-005]

## Dependencies

Setup, then part A (T003 to T007) before US2's includes and US3's edits. In US1: T008 to T011, then T012 to T014; T015 beside them; T016 to T018 need T014 and T015; T019 and T020 need T017. US2 needs US1. The reference (T026 to T031) starts once T014 exists and grows with the engraver. US3 needs US1 and T011. US4 needs US3. US5 needs T032. The examples (T048 to T050) can go at once; T051 needs US1. Polish last.

## Parallel examples

- T002 beside T001; T003 to T007 beside T008 to T011.
- T012 and T015 beside T013.
- T028 and T031 beside T026 and T027.
- T038 and T039 beside T034 to T037; T046 and T047 beside T044.

## Implementation strategy

MVP is US1 over the single-file examples (the Pathétique and Einsamkeit) with the reference comparison running: a person reads a score as LilyPond would engrave it. Then the multi-file scores (US2), editing (US3), new pieces (US4), the agent and collaboration (US5), and the rest of the examples and documentation.
