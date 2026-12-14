# Record: NATO Vector Graphics data in Plicea (spec 117)

What the build of this feature found and decided along the way. Every pull request named here is in `etalii.adp.ide.plicea` unless another repository is named, and took its tasks from etalii.adp commit `f3774b3`.

## Pull requests

| Part | Pull request | Tasks |
| --- | --- | --- |
| A: GeoJSON data becomes `data-gis-geojson` | 242 | T003 to T006 |
| B: findings with a line and a column in Problems | 243 | T008 to T011 |
| C: keys of a file's entry (the NVG version in the `.adp`) | 244 | T012 to T014, T029 |
| D: `library-xsd` (libxml2-wasm 0.7.2) and `library-mil-sym` (mil-sym-ts-web 2.11.2) | 245 | T002, T015 to T017 |
| E: the tool `data-gis-nvg` | 247 | T001, T018 to T020, T023, T025, T026, T031, T035 to T037 |
| F: the Map, the base layer, the Atlas example, Link | 248 | T021, T022, T024, T034, T042 |
| G: editing in the Toolbox, on the map and in the Properties | 250 | T033, T035, T036 |
| H: NVG data as layers of map views | 252 | T038, T039, T041, T044 |
| The version of the entry in the checks | 253 | T030 |
| What a symbol stands for (with a fix of a race in `agent.test.ts` that failed the merge queue) | 254 | T023, T024, T040 |
| Fixtures held to xmllint, speed | 255 | T027, T028 |
| The symbol picker | 256 | T032 |
| plicea.net FAQ | `etalii.adp.ide.plicea.site` 28 | T045 |

## Deviations from the plan

- T007: plicea.net never serves the `$id` of a tool's settings schema, so there is no former address to keep. Nothing was built.
- T002: the content security policy is tested where it was already tested, `test/unit/program.test.ts`. The published pages have no policy of their own (GitHub Pages sends none), so only the program's changed.
- T016: `package.json` pins mil-sym-ts-web `2.11.2` exactly, as Plicea pins its packages, rather than the range the task named.
- Part C: the contract names `ide-hierarchy` and `ide-properties` faces; the hierarchy and the item sheet live in the core today, so the command `SetEntryKey` and the Properties row are there, beside SetIcon and SetColour.
- Part D: a package's client side is split into chunks. Three faults followed and were fixed: the address of a package on Windows, CommonJS modules lent as a default only (`namedOf` in `loaded.ts`), and a package imported later from a chunk lent without its names (a `lent-later` shim in `scripts/tool-package.mjs`; without it maps, the knowledge graph and diagrams failed on the pages with "Lark is not a constructor"). A collaboration whose package is refused still waits without saying so; that is not fixed.
- Part E: an NVG document is text, so the shared editor of the kit got a `text` option (the document boxed as `{ text }`, changed through `editSeveral`), rather than a designer of its own.
- Part G: the attributes of an element are changed in its Properties (Label, Symbol, Modifiers, Style, Place) rather than in a separate attribute list; the agent's `set_attribute` covers the rest.
- Part H: the plan made `data-gis-nvg` an optional need of `analysis-map`, but a tool that imports another's public face must need it, not optionally. The dependency was turned round: `library-geo` keeps a registry of geographic sources (`source.ts`), the map view reads a layer through the source of its item's kind, and NVG offers its source when its code is loaded. The map view knows no NVG. Moving an element on a map view is a reshape of its places.
- T030: the warning names the fix in words ("Set the file's version to 2.0.2, or the NVG version of its entry in Properties"). Problems from the service carry only Open as Text, so there is no one-click action; that would be a change to Problems of its own.
- T032: the picker is two rows of the Properties (Find, Found) rather than a `picker.tsx` of its own.
- T046: akmeon.net names no tool of Plicea by its id; its catalogue comes from the Notion refresh. Nothing changed there.

## Success criteria

- SC-001: 24 files (10 valid, 14 broken) in `data-gis-nvg/tests/fixtures/conformance/`, with what xmllint (libxml 2.9.14) found in each; `nvg-conformance.test.ts` holds library-xsd's findings to the same lines and words. Met.
- SC-002: a file of 1,000 elements is checked in 42 ms, and again after a change in 26 ms, in a cloud container (`nvg-speed.test.ts`, limit 1 s). Met for the check; the way to Problems adds the service's notice of the change.
- SC-003: the six units of the Atlas example are drawn as mil-sym pictures (e2e `nvg.mjs`). A test set of 50 codes of 2525D, 2525E and APP-6D is not yet measured.
- SC-004, SC-005, SC-009: to be measured on the Mac mini. `scripts/build.mjs` refuses a build whose pages, boot or worker carry mil-sym-ts or libxml2, so the first page loads none of their bytes (SC-005's first half).
- SC-006: edits are splices of the elements they change (`nvg-write`, `nvg-edit` tests); comments and the rest of the file stay.
- SC-007: the new-user pass in the online version waits on a person (T043 open).

## Left open

- T007: not needed (above).
- T043: the new-user pass of SC-007.
- T048: SC-003's set of 50 codes, and SC-004, SC-005 (time to first draw) and SC-009, to be measured on the Mac mini.
- SC-008: projects naming `adp/data-geojson` open as GeoJSON data (`formerly.test.ts`); the repository names `data-geojson` only where older files are read.
