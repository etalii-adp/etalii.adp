# Tasks: NATO Vector Graphics Data, a Designer in Plicea for NVG Overlays Drawn with MIL-STD Symbols

**Input**: [plicea-nvg-data.spec.md](plicea-nvg-data.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `nvg/` is `plicea/src/tools/adp-users/data-gis-nvg/`; `geo/` is `plicea/src/tools/adp-users/library-geo/`; `map/` is `plicea/src/tools/adp-users/analysis-map/`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to I) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit) on, naming this folder and the etalii.adp commit its tasks were taken from; plicea.net's pages a pull request into `etalii.adp.ide.plicea.site`; the ticks a pull request here. Full test runs on the Mac mini or in the pull request's checks.

## Phase 1: Setup

- [x] T001 Add `saxes` to `plicea/package.json` (exact version, ISC) and record it in `plicea/scripts/open-source.vendored.json` or the list the build reads for shipped licences [Plicea V, R4]
- [x] T002 [P] Add `'wasm-unsafe-eval'` to `script-src` in `plicea/src/service/http.ts` and in the policy of the published pages (`plicea/scripts/build.mjs` or where the online version's policy is written); test in `plicea/test/unit/allowed.test.ts` that `script-src` holds `'self'` and `'wasm-unsafe-eval'` and nothing else [R3, plan complexity tracking]

## Phase 2: Foundational (blocks every story)

### Part A: GeoJSON data becomes data-gis-geojson (US8, P3, done first because every later part names it)

- [x] T003 Test first in `plicea/test/unit/kinds-formerly.test.ts`: a project whose `.adp` names `adp/data-geojson@0.0.1` in `children` and `accepts` opens its items as GeoJSON data with no problem, and a rewrite of the entry writes `adp/data-gis-geojson@0.0.1` [FR-040, contract adp-entry.md]
- [x] T004 `ToolKind.formerly?: readonly string[]` in `plicea/src/tools/kind.ts`; the catalogue maps every `adp/<former>` type to its kind wherever a type is read (`plicea/src/core/service/common/catalogue/`, `plicea/src/core/disk/settings.ts`, links, map view layers), writers write `adp/<called>` [FR-040, R7]
- [x] T005 `git mv plicea/src/tools/adp-users/data-geojson plicea/src/tools/adp-users/data-gis-geojson`; `called: 'data-gis-geojson'`, `formerly: ['data-geojson']` in its `tool.ts`; `$id` and `kind` const of its `settings-schema.json` to `data-gis-geojson`; every import and mention in `map/`, `plicea/test/unit/checks.test.ts`, `plicea/scripts/checks.*.json`, `plicea/docs/ide-page.md`, `plicea/docs/kinds.md` [FR-039, FR-042]
- [x] T006 `plicea/examples/atlas-platform/data-analysis/map-data/.adp` and every other example `.adp` to `adp/data-gis-geojson`, keeping one test fixture with the old name [FR-040, SC-008]
- [ ] T007 Keep the former schema address: the build writes `tools/adp/data-geojson/settings-schema.json` as a copy with its old `$id` [FR-041]

### Part B: Problems with a place

- [x] T008 Test first in `plicea/test/unit/findings.test.ts`: a check returning `{ message, severity: 'error', line: 3, column: 7 }` gives a Problem with that severity and place; a string stays a warning without a place [FR-011, contract findings.md]
- [x] T009 `Finding` and the wider `DocumentChecks` (with `entry`) in `plicea/src/tools/_service/statement.ts`; `plicea/src/core/service/workspace/project.ts` keeps findings with severity, place and action [FR-011, FR-014]
- [x] T010 `uint32 line = 8; uint32 column = 9;` on `Problem` in `plicea/src/core/storage/contract/adp/storage/v1/status.proto` (regenerate), `line?`/`column?` in `plicea/src/core/storage/views.ts`, carried through the browser backend [FR-011]
- [x] T011 `ide-problems` page face `reveal(itemId, line, column)`; the Problems list opens the item's Text view at the place; the code editor of the Text view scrolls to and marks it (`plicea/src/tools/ide/ide-problems/`, the Text view of `plicea/src/core/client/common/ide/`); e2e walk `problems at a line` [FR-013]

### Part C: Keys of a kind on a file entry

- [x] T012 Test first in `plicea/test/unit/entry-keys.test.ts`: a kind with `$defs/entry` accepts its keys on a file entry, refuses other keys as today, keeps their order, and a set rewrites only that line [FR-016, FR-028, contract adp-entry.md]
- [x] T013 `plicea/src/core/disk/settings.ts` reads and writes the keys a kind declares (after `ENTRY`), checked against `$defs/entry`; `plicea/docs/project-format.md` section 4 gains them [FR-016, R6]
- [x] T014 `ide-hierarchy` service face `entryKeys(itemId)` and `setEntryKey(itemId, key, value | undefined)` (one step of the level's Undo); `ide-properties` page face: a row bound to an entry key [FR-016, FR-028]

### Part D: The library tools

- [x] T015 After plicea PR 237 has merged: `plicea/src/tools/adp-users/library-xsd/` (`tool.ts` without kind, `public.ts` with `SchemaSet`, `XmlFinding`, `checkXml`, `wellFormed`, `validate.ts` on `libxml2-wasm` with a cache per set id), `libxml2-wasm` in `package.json` and the licence list; tests `library-xsd/tests/xsd.test.ts` with a small schema set: a valid text, a schema error at its line and column, a malformed text, a malformed set [FR-010, contract library-xsd.md]
- [x] T016 [P] `plicea/src/tools/adp-users/library-mil-sym/` (`tool.ts` without kind, `public.ts` with `isSymbolCode` and `schemes`, `client/public.ts` with `symbolInfo`, `symbolPicture`, `graphicGeometry`, `symbolList`, loading `@armyc2.c5isr.renderer/mil-sym-ts-web` by a dynamic import, `symbols.ts` mapping `2525d`, `2525e`, `app6d`, `app6e` to the library's versions and the older schemes to "not drawn"); the package `>=2.11.1 <3.0.0` in `package.json` and the licence list; tests of codes and pictures in a page test [FR-020 to FR-022, FR-025, FR-026, contract library-mil-sym.md]
- [x] T017 Check that Plicea's first page holds no byte of mil-sym-ts or libxml2 (a check over the built bundle in `plicea/scripts/checks.mjs` or `plicea/test/tools/`) [FR-025, SC-005]

## Phase 3: User Story 1 - an NVG overlay on a map with its symbols (P1) 🎯 MVP

- [x] T018 [US1] `nvg/tool.ts` (name `nvg`, called `data-gis-nvg`, label "NATO Vector Graphics data", icon `flag`, colour `olive`, stored `.nvg`, word `Designer`, `files: true`; needs `ide-shell`, `ide-hierarchy`, `ide-symbols`, `ide-settings`, `ide-problems`, `ide-properties`, `library-geo`, `library-mil-sym`, `library-xsd`, `ide-agent` and `ide-collaboration` and `collaborate` optional), `nvg/settings-schema.json` with `$defs/entry` (`nvg`: enum `["2.0.2"]`; `base`: pattern `^[a-z0-9-]+$`), `nvg/disk/starter.ts` (an empty NVG 2.0.2 document), `node scripts/tools.mjs` [FR-001, FR-004, FR-005]
- [x] T019 [P] [US1] Test first, then `nvg/nvg/read.ts` on saxes: the document of data-model.md with every element of NVG 2.0 (point, multipoint, polyline, polygon, circle, ellipse, rect, arc, arcband, corridor, orbit, text, g, composite), each with `key` ("`uri` where present, else `@` and its place"), `span`, symbol split into scheme and code, modifiers, places; `fault` with line and column; `nvg/tests/read.test.ts` over fixtures [FR-006, FR-012]
- [x] T020 [P] [US1] Test first, then `nvg/nvg/features.ts`: each element to `library-geo` features, circles, ellipses, rectangles, arcs, arc bands, corridors and orbits made on the sphere (metres, degrees from north), text as a labelled point, groups as their parts; `nvg/tests/features.test.ts` [FR-006, R8]
- [x] T021 [US1] `geo/` map draws a feature's `mark` (an SVG picture at its point, the same size at every zoom) and a feature's `style`, picking and selection unchanged (contract geo-source.md); page test [FR-023]
- [x] T022 [US1] `nvg/client/` (`client.ts`, `reads.ts`, `view.tsx`): views Text, Elements, Map (Map at the right, where it opens); Map draws the features, symbols through `library-mil-sym` (plain markers until it is loaded), tactical graphics from `graphicGeometry`; Fit; the last readable document kept and marked out of date while the text is not well-formed; one shared mouse map; shared tabs; no "..." in menus [FR-002, FR-003, FR-012, FR-023, FR-043 to FR-046]
- [x] T023 [US1] Elements: a table searched and sorted (type, id, label, symbol and its name, standard), one selection with the Map [FR-003, FR-046]
- [x] T024 [US1] A symbol that is not drawn shows as a plain marker; pointing at or selecting a symbol shows its name, code and modifiers in words [FR-024, US7 scenario 2]

## Phase 4: User Story 2 - what is wrong in Problems (P1)

- [x] T025 [US2] `nvg/nvg/versions.ts` (version, namespace, schema folder) and `nvg/schemas/2.0.2/` (the seven XSDs from `NCI-Agency/anet` at `a548a7b`, unchanged, `PROVENANCE.md` with SHA-256 per file, NCIA's MIT `LICENSE`); `nvg/tests/schemas.test.ts` holds the hashes [FR-009, R1]
- [x] T026 [US2] Test first, then `nvg/service/checks/checks.ts`: through `library-xsd` with the chosen version's set, every finding an error with line and column; a root that is not NVG's `nvg`; a file of no held version is one warning naming the versions held; symbol warnings at their element; `nvg/tests/checks.test.ts` [FR-010, FR-011, FR-014, FR-024]
- [x] T027 [P] [US2] `nvg/tests/fixtures/` with at least 20 valid and broken NVG 2.0.2 files and their recorded `xmllint --schema` findings; `nvg/tests/xsd-parity.test.ts` compares [SC-001]
- [x] T028 [US2] Findings are up to date within 1 s after any change for 1,000 elements, measured in `nvg/tests/speed.test.ts` [SC-002]

## Phase 5: User Story 3 - the NVG version (P1)

- [x] T029 [US3] `nvg/client/properties.ts`: NVG version as a choice of the versions held, bound to the entry key `nvg`; where the entry has none, the version used and why, without writing the `.adp` [FR-015 to FR-018]
- [x] T030 [US3] The check reads the entry's `nvg` (DocumentChecks `entry`); a changed version checks the file again at once; a declared version or namespace that differs is a warning with the action "Set the file's version" (a splice of the root's `version` and `xmlns`) [FR-017, FR-019]

## Phase 6: User Story 4 - drawing and changing an overlay (P2)

- [x] T031 [US4] Test first, then `nvg/nvg/write.ts`: replace one element, insert one before an end tag with its siblings' indentation, remove one with its line, set or remove one attribute in place; comments, foreign attributes, `extension` and `ExtendedData` untouched; `nvg/tests/write.test.ts` byte-compares before and after [FR-007, SC-006]
- [x] T032 [US4] Toolbox Select, Point, Line, Area on the Map; the symbol picker (`nvg/client/picker.tsx`, searchable, from `symbolList`, or a typed code); drag of an element and of a place; each change one splice and one step of Undo [FR-008, FR-036]
- [x] T033 [US4] Properties of a selected element: label, symbol, modifiers, style; arcs, arc bands, corridors, orbits and ellipses moved, deleted and changed there [FR-007, FR-008]

## Phase 7: User Story 5 - the base layer (P2)

- [x] T034 [US5] The base layer menu and Properties row from `data-gis-geojson`'s public `basesMenu` and `baseChoice`, the choice bound to the entry key `base`; `baseWrong` as a warning in Problems [FR-027 to FR-029]

## Phase 8: User Story 6 - the agent and collaborators (P2)

- [x] T035 [US6] `nvg/service/agent/agent.ts` and `meta.ts`: the functions of contracts/agent.md, each with title and effect, every parameter typed and asserted (longitude −180..180, latitude −90..90, radius > 0, codes by `isSymbolCode`), a refusal naming the parameter; `nvg/tests/agent.test.ts` [FR-031 to FR-034]
- [x] T036 [US6] `nvg/service/collaborate/`: the shared objects of research R9 (top-level elements by key, the head as one object), changes applied as splices; `nvg/tests/with-collaborate/` two guests changing different elements at once [FR-030, FR-034]
- [x] T037 [US6] `nvg/service/items/items.ts`: elements with a `uri` as linkable items (name from label, what = type); a link opens the item with the element selected [FR-035]

## Phase 9: User Story 9 - NVG layers in map views (P2)

- [x] T038 [US9] `GeoSource` in `geo/public.ts`; `data-gis-geojson/public.ts` and `nvg/public.ts` offer one (contract geo-source.md) [FR-049]
- [x] T039 [US9] `map/`: layers of any item whose kind offers a source; `data-gis-nvg` optional in its needs; NVG layers drawn with marks; colour for elements without a style; order, visibility, names kept in the map view's document; the table shows Elements' columns for an NVG layer [FR-049, FR-050, FR-054]
- [x] T040 [US9] `map/client/filter.ts` reads attributes through the source (`type`, `uri`, `label`, `symbol`, `symbolName`, modifiers by name); `within` and `near` over NVG and GeoJSON alike; tests [FR-051]
- [x] T041 [US9] The map view's Toolbox and agent draw, move, reshape and delete through `GeoSource.apply` in a marked NVG layer; its collaboration shares NVG companions; `map/tests/` [FR-052, FR-053]

## Phase 10: User Story 7 - the example and a new person (P3)

- [x] T042 [US7] `plicea/examples/atlas-platform/data-analysis/map-data/outage-response.nvg` (incidents and units as 2525D symbols, a cordon circle, a route polyline, an area cut off as a polygon, labels; NVG 2.0.2, no problem) and its entry in `map-data/.adp` with `nvg: 2.0.2`; `accepts` gains `adp/data-gis-nvg`; the map view "Outages" gains it as a layer [FR-037, FR-038]
- [ ] T043 [US7] The new-user pass of SC-007 in the online version, written in `record.md` [SC-007]

## Phase 11: Polish

- [x] T044 [P] `plicea/docs/ide-page.md`, `plicea/docs/kinds.md`: NATO Vector Graphics data, the two library tools, GeoJSON data's new id [FR-048]
- [x] T045 [P] `etalii.adp.ide.plicea.site/docs/`: the tool from a user's point of view, GeoJSON data by its new id (no commits, screenshots only illustrate) [FR-048]
- [x] T046 [P] Where akmeon.net describes Plicea's tools (`etalii.adp.ide.akmeon/src/content/`), the new tool and the new id [FR-048]
- [x] T047 `npm run test:tools`: `data-gis-nvg`, `library-mil-sym` and `library-xsd` removable; Plicea builds and map views work with GeoJSON only [FR-004]
- [ ] T048 `record.md` in this folder: pull requests, SC-001 to SC-009 measured (SC-004, SC-005, SC-009 on the Mac mini), differences found [SC-001 to SC-009]
- [x] T049 Ticks in this `tasks.md` and the spec's status, as one etalii.adp pull request once the plicea pull requests have merged

## Dependencies

- Phase 1 first. Parts A (T003 to T007), B (T008 to T011) and C (T012 to T014) in any order, at once. Part D (T015 to T017) after plicea PR 237.
- US1 (T018 to T024) needs A, B, D. US2 needs US1's reader and D's `library-xsd`. US3 needs C and US2. US4 needs US1. US5 needs C and US1. US6 needs US4. US9 needs US4. US7 needs US1 to US5. Polish last.

## Parallel examples

- T001 with T002; T003 to T007 with T008 to T011 with T012 to T014; T015 with T016.
- In US1: T019 with T020; in US2: T027 beside T026.
- T044, T045, T046 at once.

## Implementation strategy

MVP: parts A to D, then US1 and US2 (an NVG file shown with its symbols and checked against its XSD), delivered as the plicea pull requests of parts A, B, C, D and E. Then US3 to US6 (part F, G), US9 (part H), and the example and documents (part I). Each part is its own pull request with auto-merge on; long runs on the Mac mini or in the checks.
