# Data Model: NATO Vector Graphics Data (spec 117)

## NVG item

| Field | Where | Rules |
| --- | --- | --- |
| `id`, `name`, `file`, `kind` | The file entry of its level's `.adp` | `kind` is `adp/data-gis-nvg@0.0.1`; `file` ends in `.nvg` |
| `nvg` | The same entry (key of the kind, contract [adp-entry.md](contracts/adp-entry.md)) | One of the versions held (`2.0.2`); absent: the declared version where held, else the newest (FR-018) |
| `base` | The same entry | A base layer id of `library-geo`, or `own`; absent: what Settings > Maps say |

## NvgDocument (as read, `document.ts`)

| Field | Meaning |
| --- | --- |
| `text` | The file's text, as kept |
| `version` | The root's `version` attribute, as written |
| `namespace` | The root's namespace |
| `elements` | The top-level `NvgElement`s, in the file's order |
| `head` | The place of `metadata`, `Schema`, `ExtendedData`, `extension` (kept as text) |
| `fault` | Where the text stops being well-formed XML, if it does; the last readable document stays shown (FR-012) |

## NvgElement

| Field | Meaning | Rules |
| --- | --- | --- |
| `type` | point, multipoint, polyline, polygon, circle, ellipse, rect, arc, arcband, corridor, orbit, text, g, composite | NVG 2.0 |
| `key` | `uri` where present, else `@` and its place (`@3`, `@3.1`) | Unique in a document |
| `uri`, `label` | As written | |
| `symbol` | `{ scheme, code }` from `<scheme>:<code>` | Drawn where `library-mil-sym` draws the scheme (R2) |
| `modifiers` | Name to value, from the `modifiers` attribute | |
| `style` | As written (CSS-like) | |
| `places` | Longitude, latitude pairs (`x`,`y` or `points`) | −180..180, −90..90 |
| `measures` | `r`, `rx`, `ry`, `minr`, `maxr`, `width`, `startangle`, `endangle`, `rotation`, `height` as the type has them | metres and degrees |
| `time` | `TimeStamp` or `TimeSpan` | |
| `children` | For `g` and `composite` | |
| `span` | Start and end offset of its text in the file | Used by every splice |

## Finding (service checks, contract [findings.md](contracts/findings.md))

`{ message, severity: 'error' | 'warning', line?, column?, action? }`. Sources: XSD (error), not well-formed (error), version mismatch (warning, action "Set the file's version"), symbol not drawn (warning), base layer not shown (warning).

## Library symbol (`library-mil-sym` face)

`{ scheme, code, name, standard, drawn: boolean, why?, points: { min, max }, modifiers: readonly string[] }`, and pictures as SVG text with an anchor point.

## Map view layer (changed)

`MapLayer.data` may name an NVG item; `MapLayer.filter` reads the attributes of the layer's geo source (for NVG: `type`, `uri`, `label`, `symbol`, `symbolName`, each modifier by its name).

## State transitions

- Version: absent → chosen (written to the entry) → changed (entry rewritten, file checked again). The file's own `version` changes only by the action of FR-019.
- Document: readable → not well-formed (last readable kept, marked out of date) → readable.
