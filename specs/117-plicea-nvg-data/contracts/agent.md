# Contract: agent functions

Each with a title and an effect in `service/agent/meta.ts`; every parameter typed and asserted (no JSON strings). A refused call names the parameter and why, and changes nothing.

## data-gis-nvg

| Function | Parameters | Effect |
| --- | --- | --- |
| `read_overlay` | `item: string` | reads: version, chosen version, base layer, elements (key, type, label, symbol, symbol name, places), problems |
| `add_point` | `item`, `longitude: number`, `latitude: number`, `label?: string`, `scheme?: string`, `code?: string`, `modifiers?: { name: string; value: string }[]` | adds a point |
| `add_line` / `add_area` | `item`, `places: { longitude: number; latitude: number }[]`, `label?`, `scheme?`, `code?`, `style?: string` | adds a polyline / polygon |
| `add_circle` | `item`, `longitude`, `latitude`, `radius: number` (metres), `label?`, `style?` | adds a circle |
| `move_element` | `item`, `key: string`, `longitude`, `latitude` | moves an element by its first place |
| `set_places` | `item`, `key`, `places` | reshapes a line or area |
| `set_symbol` | `item`, `key`, `scheme: string`, `code: string` | sets a symbol (code asserted by `isSymbolCode`) |
| `set_modifier` | `item`, `key`, `name: string`, `value?: string` | sets or removes a modifier |
| `set_label` / `set_style` | `item`, `key`, `value?: string` | sets or removes |
| `delete_element` | `item`, `key` | deletes |
| `set_version` | `item`, `version: '2.0.2'` | sets the entry's `nvg` |
| `set_base` | `item`, `base?: string` | sets or forgets the entry's `base` |
| `find_symbols` | `scheme: string`, `search: string` | reads: matching symbols with codes and names |

Ranges: longitude −180..180, latitude −90..90, radius > 0.

## analysis-map (changed)

`add_layer` takes an NVG item as `data`; its drawing functions apply through the layer's geo source, so they work on NVG layers unchanged.
