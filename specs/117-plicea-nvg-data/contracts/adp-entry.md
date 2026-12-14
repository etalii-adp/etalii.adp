# Contract: keys of a kind on a file entry, and kinds read by a former name

## Keys of a kind

A kind's `settings-schema.json` may hold `$defs/entry`, an object schema whose properties are the keys its file entries may carry beside the common keys (`id`, `file`, `name`, `kind`, `icon`, `colour`). `data-gis-nvg`:

```json
"$defs": { "entry": { "type": "object", "properties": {
  "nvg": { "enum": ["2.0.2"] },
  "base": { "type": "string", "pattern": "^[a-z0-9-]+$" }
}, "additionalProperties": false } }
```

On disk:

```yaml
children:
  - { id: k2v9s0d4b1m7x3c8a6p5q0r1t, file: outage-response.nvg, name: "Outage response", kind: adp/data-gis-nvg@0.0.1, nvg: 2.0.2, base: opentopomap }
```

Rules:

- A reader accepts on a file entry only the keys its kind declares; any other key stays an error (project format section 9). A key whose value breaks the schema is an error of that entry.
- A writer writes the kind's keys after the common keys, in the order the schema lists them, and rewrites only that entry's line.
- `ide-hierarchy` (service face): `entryKeys(itemId)` and `setEntryKey(itemId, key, value | undefined)`, one step of the level's Undo. `ide-properties` (page face): a row bound to an entry key.
- `docs/project-format.md` section 4 gains the column "Keys of its kind" for a file element.

## Kinds read by a former name

`ToolKind.formerly?: readonly string[]`, former `called` names. Wherever a type `adp/<name>@<version>` or `adp/<name>` is read (entries, `accepts`, settings files, links, map view layers), a former name reads as the kind; every writer writes `adp/<called>`. No problem is reported for a former name.

`data-gis-geojson`: `called: 'data-gis-geojson'`, `formerly: ['data-geojson']`.
