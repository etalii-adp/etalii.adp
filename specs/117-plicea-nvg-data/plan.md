# Implementation Plan: NATO Vector Graphics Data, a Designer in Plicea for NVG Overlays Drawn with MIL-STD Symbols

**Branch**: `claude/project-thread-4gjn10` (a cloud session's branch; the feature's name is `117-plicea-nvg-data`) | **Date**: 2026-12-14 | **Spec**: [plicea-nvg-data.spec.md](plicea-nvg-data.spec.md)

**Input**: Feature specification from `specs/117-plicea-nvg-data/plicea-nvg-data.spec.md`, approved on 2026-12-14 ("Approve, plus NVG in map views"; NVG "2.0.2 only, add more later"). Made against etalii.adp.ide.plicea `develop` at `b778cfb`. Plan approved by Peter on 2026-12-14 (18:19 UTC, "Do A, but make the XSD validation into its own tool so that it can be reused": option "Approve, tasks and build", with `'wasm-unsafe-eval'` in the policy, and XSD checking as the library tool `library-xsd`, contract [library-xsd.md](contracts/library-xsd.md)).

## Summary

A new designer `data-gis-nvg` in the set `adp-users` reads `.nvg` files with a reader of its own that keeps the place of every element in the text, so that every change (designer, agent, collaborator, map view) is a splice of only the element it touches. The service checks each file against the vendored NVG 2.0.2 XSD through the new library tool `library-xsd`, which any tool can need to check XML against schemas it holds, with libxml2 compiled to WebAssembly, and the findings reach Problems as errors with their line and column, which needs the checks of a tool and the Problems to carry a severity and a place. The NVG version and the base layer are kept in the item's entry of its level's `.adp`, which needs the project format to let a kind declare keys of its own on a file entry. mil-sym-ts's browser package becomes the library tool `library-mil-sym`, whose public face turns a symbol code into a picture and a tactical graphic into geometry; the map of `library-geo` learns to draw a feature's own mark, so NVG items draw on the same map as GeoJSON data and become layers of map views. GeoJSON data is renamed `data-gis-geojson`, and the catalogue learns to read a kind by a former name. The work is nine parts, each its own pull request:

| Part | What it does | Spec |
| --- | --- | --- |
| A | Rename `data-geojson` to `data-gis-geojson`: folder, kind `adp/data-gis-geojson`, schema, mentions; the catalogue reads a kind by its `formerly` names and writes the new one | C9 FR-039 to FR-042 |
| B | Problems with a place: `DocumentChecks` may return findings with a severity, a line and a column; `Problem` carries them (status.proto fields 8 and 9); choosing one opens the Text view at that place | C3 FR-011, FR-013, FR-014 |
| C | Keys of a kind on a file entry: a kind names them in its settings schema (`$defs/entry`), `settings.ts` reads and writes them, the `ide-hierarchy` and `ide-properties` faces read and set them as one step of Undo | C4 FR-016; C6 FR-028 |
| D | `library-mil-sym`: the library tool around `@armyc2.c5isr.renderer/mil-sym-ts-web`, loaded only when drawn, its licence recorded; `library-xsd`: the library tool that checks XML against a set of XSDs a tool hands it, with libxml2-wasm, giving findings with places (Peter's ask at plan approval) | C5 FR-020 to FR-022, FR-025, FR-026; C3 FR-010 |
| E | `data-gis-nvg`, read and checked: the reader with places, the vendored XSDs, the check on the service through `library-xsd`, the version in the Properties, Text and Elements views, a starter | C1, C2, C3, C4 FR-001 to FR-019 |
| F | The Map: `library-geo` draws a feature's own mark; NVG shapes become features; symbols through `library-mil-sym`; base layer; Toolbox and Properties edits as splices | C5 FR-023, FR-024; C6 FR-027 to FR-029; FR-036 |
| G | Agent functions, collaboration, linkable items | C7 FR-030 to FR-035 |
| H | NVG layers in map views: a geo source face, the filter over element attributes, drawing into an NVG layer | C11 FR-049 to FR-054 |
| I | The example, the documentation and the record: Atlas Platform overlay, `docs/` of Plicea and plicea.net, `record.md` with SC-001 to SC-009 | C8 FR-037, FR-038; FR-048 |

A and B and C can go in any order and at once; D waits for plicea PR 237 (library tools from packages); E needs B and C; F needs D and E; G and H need F; I comes last.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: Preact, `@preact/signals-core`, esbuild, `@bufbuild/protobuf`, `yaml`, Ajv, `semver` as today. New: `@armyc2.c5isr.renderer/mil-sym-ts-web` (Apache-2.0, range `>=2.11.1 <3.0.0`, only inside `library-mil-sym`), `libxml2-wasm` (MIT, libxml2 itself MIT; only inside `library-xsd`), `saxes` (ISC; the reader of NVG with places, on both sides). Research R2 to R4 say why each, and what was weighed.

**Storage**: `.nvg` files as NVG 2.0.2 XML. A file entry of a level's `.adp` may carry keys its kind declares: `{ id, file: outage-response.nvg, name, kind: adp/data-gis-nvg@0.0.1, nvg: 2.0.2, base: opentopomap }` (contract [contracts/adp-entry.md](contracts/adp-entry.md)). Map view documents may name an NVG item as a layer's `data`. Projects naming `adp/data-geojson` keep opening.

**Testing**: `npm run check` (types, lint, `checks.mjs`), `node test/unit/run.mjs <file>` for the reader, splices, XSD findings, entry keys, kind renames, agent functions and sharing; `npm run test:tools` (`addable.mjs`, `removable.mjs`); page walks with `node test/e2e/run.mjs '<names>'` for the Map, Problems at a line, the base layer and a map view with an NVG layer. A corpus of valid and broken NVG files under the tool's `tests/fixtures/` compared with `xmllint --schema` (SC-001). Full runs on the Mac mini or in the pull request's checks, never in the cloud container.

**Target Platform**: The pages in the browser (online version, shared view, guests), the program on Node, the hostable download and the desktop app (Electron).

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: SC-002 (findings within 1 s for 1,000 elements), SC-004 (5,000 elements open within 3 s), SC-005 (first page loads no byte of mil-sym-ts; first draw grows less than 2%), SC-009 (map view with the overlay within 3 s).

**Constraints**: Plicea principle IV: the content security policy keeps running only scripts Plicea serves; WebAssembly compiled from bytes Plicea serves itself needs `'wasm-unsafe-eval'` in `script-src`, the one change of the policy (research R3). Principle V: each new dependency is justified by a requirement here and Apache-2.0 compatible. Constitution VIII: the tool is removable by its folder, its agent functions carry meta, problems go to Problems only, its file is checked on the service. Spec 116: tools reach Plicea only through the system tools' faces; parts B and C add to `ide-problems`, `ide-hierarchy` and `ide-properties`, never a core import from a tool.

**Scale/Scope**: About 14 files renamed and 13 touched for A; one new library tool; one new designer of about the size of `data-geojson` plus its reader and its splices; `library-geo`'s map gains one hook; `analysis-map` gains a source face. The XSDs are 6 files, about 1,100 lines.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types; checks in `checks.mjs`, not review; one logger; no git outside `src/core/git/` | Pass |
| Constitution VIII, tools taken away | `data-gis-nvg`, `library-mil-sym` and `library-xsd` each one folder, named in needs with ranges; `analysis-map` needs `data-gis-nvg` optionally, so removing it leaves map views working with GeoJSON only; agent meta for every function; problems only through `ide-problems`; the `.nvg` file checked on the service on every change | Pass |
| Plicea I, one set of pages | The reader, the splices and the check are the same code in the program, the online version and guests; the XSD check runs where the service runs, in a worker for the online version | Pass |
| Plicea II, example data is data | The overlay's names, places and codes are in `examples/atlas-platform/data-analysis/map-data/outage-response.nvg` and its `.adp` entry | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a computer | `'wasm-unsafe-eval'` lets the page and the service compile only WebAssembly they fetched from their own origin (`script-src 'self'` still governs where code comes from); no network reach is added; the symbols are drawn without fetching anything | Pass, with the one policy change recorded in complexity tracking |
| Plicea V, simplicity | Three dependencies, each for a requirement: mil-sym-ts (FR-020, named by Peter), libxml2-wasm (FR-010, no pure-script XSD 1.0 checker exists that gives lines), saxes (FR-007, places of elements); all Apache-2.0 compatible | Pass |
| Spec 116, the tool boundary | The new faces (findings with places, entry keys) are added to the system tools `ide-problems`, `ide-hierarchy`, `ide-properties`; no tool imports the core | Pass |
| Spec Kit process | Plan and tasks after approval; tasks ticked only once their plicea pull request merged | Pass |

Re-checked after Phase 1: the data model and contracts add no import of the core from a tool and no stored form beyond the entry keys and the renamed kind. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/117-plicea-nvg-data/
├── plicea-nvg-data.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── adp-entry.md     # keys of a kind on a file entry, and kinds read by a former name
│   ├── findings.md      # DocumentChecks findings with a place, Problem fields 8 and 9
│   ├── library-mil-sym.md  # the public face of the library tool
│   ├── library-xsd.md   # the public face of the XSD checking tool
│   ├── geo-source.md    # how a map draws a feature's mark, and what a map view layer reads
│   └── agent.md         # the agent functions of data-gis-nvg and of map views over NVG
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks, after Peter's go
```

### Source Code (etalii.adp.ide.plicea)

```text
src/tools/adp-users/
├── data-gis-geojson/            # renamed from data-geojson (part A)
├── data-gis-nvg/                # new (parts E to G)
│   ├── tool.ts                  # kind adp/data-gis-nvg, stored .nvg, needs (library-geo, library-mil-sym, ide-*)
│   ├── settings-schema.json     # $defs/entry: nvg, base
│   ├── public.ts                # the kind, the geo source (part H)
│   ├── document.ts              # NvgDocument, NvgElement (data-model.md)
│   ├── nvg/
│   │   ├── read.ts              # saxes reader with places
│   │   ├── write.ts             # splices: insert, replace, remove one element; set attribute
│   │   ├── features.ts          # NVG shapes to features of library-geo (arcs, corridors, orbits to geometry)
│   │   └── versions.ts          # the versions held, their namespaces and schema files
│   ├── schemas/2.0.2/           # vendored XSDs + PROVENANCE.md + LICENSE (MIT, NCIA)
│   ├── disk/starter.ts
│   ├── client/                  # client.ts, reads.ts, view.tsx (Text, Elements, Map), properties.ts, picker.tsx
│   ├── service/
│   │   ├── service.ts
│   │   ├── checks/checks.ts     # XSD findings with places, version and drawing warnings
│   │   ├── agent/agent.ts, meta.ts
│   │   ├── collaborate/collaborate.ts, objects.ts
│   │   └── items/items.ts
│   └── tests/
├── library-mil-sym/             # new (part D): tool.ts, public.ts, client/public.ts, symbols.ts, LICENSE notice
├── library-xsd/                 # new (part D): tool.ts, public.ts (schema sets, findings), validate.ts (libxml2-wasm, a cache of loaded schema sets)
├── library-geo/                 # map.tsx gains a feature's mark (part F)
└── analysis-map/                # layers of any geo source (part H)
src/core/
├── service/workspace/project.ts # findings with places (part B)
├── storage/contract/adp/storage/v1/status.proto  # Problem.line = 8, Problem.column = 9
├── disk/settings.ts             # entry keys of a kind (part C)
└── catalogue …                  # formerly (part A)
src/tools/ide/ide-problems, ide-hierarchy, ide-properties   # faces (parts B, C)
src/service/http.ts              # 'wasm-unsafe-eval' (part E)
examples/atlas-platform/data-analysis/map-data/outage-response.nvg (part I)
docs/ide-page.md, docs/kinds.md, docs/project-format.md (parts A, C, I)
```

**Structure Decision**: everything of NVG in its own tool folder; what other tools draw with is in the library tools; the core changes are the three general ones every tool can use (former kind names, findings with places, entry keys), each through a system tool's face.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| `'wasm-unsafe-eval'` in the content security policy (Plicea IV) | XSD 1.0 checking with lines and columns needs libxml2; it exists for scripts only as WebAssembly | A checker written here would be a second XSD implementation to keep right; checking only in the program would leave the online version and guests without FR-010 |
| Three new dependencies (Plicea V) | FR-010 (XSD), FR-007 (places), FR-020 (named by Peter) | Each alternative is weighed in research.md R2 to R4 |
| A core change to the `.adp` entry (project format section 4) | FR-016 and FR-028 ask the version and base layer in the `.adp` | A sidecar file per item, or keys in the level's own settings, would split an item's settings from its entry and need a second writer |
