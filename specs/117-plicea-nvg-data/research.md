# Research: NATO Vector Graphics Data (spec 117)

Made 2026-12-14 against etalii.adp.ide.plicea `develop` at `b778cfb`, npm and the published sources named below.

## R1. Where the NVG schema comes from

- **Decision**: vendor the NVG 2.0.2 XSDs from `NCI-Agency/anet` (`src/main/resources/nato/common/nvg20/`: `nvg.2.0.xsd`, `nvg.data.2.0.xsd`, `nvg.types.2.0.xsd`, `nvg.filter.2.0.xsd`, `nvg.capabilities.2.0.xsd`, and the imported `stanag4774/confidentialitymetadatalabel.xsd` and `stanag4778/bindinginformation.xsd`) into `src/tools/adp-users/data-gis-nvg/schemas/2.0.2/`, unchanged, with a `PROVENANCE.md` (repository, path, commit `a548a7b`, SHA-256 per file) and NCIA's MIT licence beside them. A test holds the files to their recorded hashes.
- **Rationale**: it is published by the NATO Communications and Information Agency under MIT, compatible with Apache-2.0; `nvg.data.2.0.xsd` declares `version="2.0.2"` and the namespace `https://tide.act.nato.int/schemas/2012/10/nvg`. Peter chose 2.0.2 only (card, 2026-12-14 18:03 UTC).
- **Alternatives considered**: NATO's TIDE wiki (sign-in, licence unstated, Peter chose not to wait for it); the WSDL of ANET (the same schemas wrapped in a service description); inferring a schema from samples (not NVG's own).
- **Versions to come**: `nvg/versions.ts` is a list of `{ version, namespace, schema folder }`; adding 1.4 or 1.5 is adding their folder and a row. Their namespaces are `http://tide.act.nato.int/schemas/2008/10/nvg` and `http://tide.act.nato.int/schemas/2009/10/nvg`.

## R2. Drawing symbols: mil-sym-ts

- **Decision**: `library-mil-sym` wraps `@armyc2.c5isr.renderer/mil-sym-ts-web` (ES module `C5Ren.mjs`, 9.3 MB, no dependencies), range `>=2.11.1 <3.0.0`. Its public face (contract [library-mil-sym.md](contracts/library-mil-sym.md)) hides the library's classes: `MilStdIconRenderer` and `SVGSymbolInfo` for single symbols, `WebRenderer` for multipoint graphics as GeoJSON, `MSLookup` for names, draw rules and point counts.
- **Rationale**: Peter named it; it is Apache-2.0 from 2.1.3 (2.1.2 was GPL-3.0, below the range); the web package draws with the browser's canvas and needs no native module, so it runs in the page and in a worker. The Node package needs `node-canvas` (native), which the program does not need, since the service only checks files.
- **Scheme codes**: NVG's `symbol` is `<scheme>:<code>` (XSD `SymbolCodeType`, pattern `[a-zA-Z0-9]+:(.)+`). Schemes drawn: `2525d`, `2525e`, `app6d` (20- or 30-digit SIDCs), and `app6e` icons. `2525b`, `2525c`, `app6a`, `app6b`, `app6c` letter codes are not drawn: a plain marker and a warning (FR-024). The mapping of scheme to the library's version numbers (11, 15, 10, 16) is in `library-mil-sym/symbols.ts`.
- **Loading**: the library tool's client face is a dynamic import, so its 9.3 MB module is fetched only when a tool first draws a symbol (FR-025, SC-005); the first draw of an NVG map shows plain markers until it is there, then the symbols.
- **Alternatives considered**: `milsymbol` (MIT, 2525C/D/E and APP-6 single symbols, smaller) draws no tactical multipoint graphics and is not what Peter named; the Node package (needs native canvas).

## R3. Checking XML against an XSD with lines and columns

- **Decision** (amended at plan approval, Peter 2026-12-14 18:19 UTC: "make the XSD validation into its own tool so that it can be reused"): the library tool `library-xsd` holds `libxml2-wasm` (MIT, libxml2 2.x as WebAssembly, 1.2 MB, no dependencies) and nothing of NVG; a tool that needs it hands it a schema set and a text and gets findings with places (contract [library-xsd.md](contracts/library-xsd.md)). `data-gis-nvg` needs it and hands it the vendored 2.0.2 set. Inside it: parse with line numbers, load the vendored schema once per version, validate, and turn each structured error into a finding `{ severity: error, line, column, message }`.
- **Rationale**: XSD 1.0 with the facets NVG uses (patterns on coordinates, enumerations, `xs:any`, `anyAttribute lax`) needs a real schema processor; libxml2 is what `xmllint` runs, so SC-001 compares like with like. It runs in Node and in a worker, so the program and the online version check alike (Plicea I).
- **Policy change**: compiling WebAssembly in a page or worker needs `'wasm-unsafe-eval'` in `script-src` of the program's policy (`src/service/http.ts`) and of the published pages. Code still comes only from Plicea's own origin; recorded in the plan's complexity tracking.
- **Alternatives considered**: `xmllint-wasm` (MIT, the command line in WebAssembly: text output to be parsed, a fresh instance per run); a checker written here (a second XSD implementation); checking only in the program (the online version would have no checks, against FR-010).

## R4. Reading NVG with places, and changing only one element

- **Decision**: a reader in the tool (`nvg/read.ts`) on `saxes` (ISC, 160 kB, one dependency `xmlchars`), keeping for every element its start and end offset, its attributes as written and its children; `nvg/write.ts` makes every change a splice of the text (replace one element's text, insert one before an end tag with the indentation of its siblings, remove one with its line, set or remove one attribute in place), as the FBL library does for other formats. Comments, processing instructions, foreign namespaces, `extension` and `ExtendedData` are never re-written.
- **Rationale**: FR-007 and SC-006 ask that no byte outside the changed element moves; a DOM parsed and serialised again would re-quote, re-indent and re-order. saxes is a conforming, streaming XML 1.0 parser that reports positions; the page needs no Node module.
- **Alternatives considered**: `@xmldom/xmldom` (no end offsets); libxml2-wasm on the page too (1.2 MB on every NVG page, and line numbers only); a hand-written tokenizer (well-formedness errors are then ours to get right).

## R5. Problems with a place and a severity

- **Decision**: `DocumentChecks` may return `string | Finding` (`{ message, severity?: 'error' | 'warning', line?, column?, action? }`); strings stay warnings as today. `Problem` in `status.proto` gains `uint32 line = 8; uint32 column = 9;` and `views.ts` `Problem` gains `line?` and `column?`. A finding with a place opens the Text view at it: the page's Text view takes a place to reveal, through `ide-problems`' face. Contract [findings.md](contracts/findings.md).
- **Rationale**: FR-011 and FR-013; the change is general, so every tool with a format can use it, and it keeps today's checks unchanged.

## R6. Keys of a kind on a file entry

- **Decision**: a kind may declare keys of its own for its file entries in its settings schema as `$defs/entry` (an object schema of extra keys); `src/core/disk/settings.ts` accepts on a file entry, beside `id`, `file`, `name`, `kind`, `icon`, `colour`, exactly the keys its kind declares, checks them against that schema, keeps their order, and writes them back after the common keys. A writer that sets one rewrites only that entry's line (project format section 4 already says a writer rewrites no other line). `ide-hierarchy`'s service face and `ide-properties`' page face read and set them; a change is one step of the level's Undo. Contract [adp-entry.md](contracts/adp-entry.md).
- **Rationale**: Peter asked the version in the `.adp`; the base layer goes beside it so every clone shows the same (FR-028), as a map view keeps its own in its document.
- **Alternatives considered**: a sidecar file per item; an extension attribute in the NVG file (would change a file another system exchanges, and NVG says extensions belong to communities of interest).

## R7. Renaming a kind

- **Decision**: `ToolKind` gains `formerly?: readonly string[]` (former `called` names); the catalogue maps `adp/<former>` to the kind wherever a type is read (entries, `accepts`, links, map view layers by kind, settings files), and every writer writes the current type. `data-gis-geojson` says `formerly: ['data-geojson']`. The published `tools/adp/data-geojson/settings-schema.json` keeps answering as a copy of the new one with its old `$id` (FR-041). The examples are rewritten to the new name in the same pull request, and one fixture keeps the old name for the test of FR-040.
- **Rationale**: no project may break (FR-040, SC-008); a reader that knows former names keeps that true for any later rename.

## R8. Shapes NVG has and a GeoJSON map does not

- **Decision**: `nvg/features.ts` turns each element into features of `library-geo`: point, multipoint, polyline, polygon as themselves; circle, ellipse, rectangle, arc, arc band, corridor and orbit as lines or areas made on the sphere (distances in metres, angles from north, as NVG 2.0 defines them), with the element's id and a reference back to it; text as a point with a label; a group or composite as its parts. A symbol on a point becomes the feature's mark (contract [geo-source.md](contracts/geo-source.md)); a multipoint with a tactical graphic symbol is drawn from `library-mil-sym`'s geometry instead of its own line.
- **Rationale**: one map for GeoJSON data, NVG and map views (FR-027, FR-049).

## R9. Sharing an NVG document

- **Decision**: the shared objects of an NVG document are its top-level elements, each with its text as written; an element's object id is its `uri` where it has one and otherwise a key the host gives it on first sharing (`@` and its place), as a mind map's nodes without ids are shared. A change from a guest is applied as the splice of that one element. Metadata, `Schema`, `ExtendedData` and `extension` form one object, kept as text.
- **Rationale**: FR-030: changes to different elements made at once both stay; no byte outside an element moves.

## R10. Map views over NVG

- **Decision**: `library-geo` defines a `GeoSource` face (contract [geo-source.md](contracts/geo-source.md)): the features of an item's document, their filterable attributes, and how to apply an edit to that document. `data-gis-geojson` and `data-gis-nvg` each offer one in their `public.ts`; `analysis-map` takes layers of any kind that offers one (GeoJSON required, NVG optional in its needs), and its filter reads attributes through it, so `within` and `near` work over both.
- **Rationale**: FR-049 to FR-054 without `analysis-map` knowing NVG.
