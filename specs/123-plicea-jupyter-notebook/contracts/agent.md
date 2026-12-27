# Contract: Agent Functions of the Jupyter Notebook Editor

Every function carries meta (title, effect, when, examples) in `service/agent/meta.ts`; parameters are typed and asserted; none is named `item`; no parameter is JSON text. A cell is named by `cell`: its id, or its number as `#3` (1-based).

| Function | Parameters | Does |
| --- | --- | --- |
| `read_notebook` | none | reads: kernel, language, nbformat version, metadata fields, and each cell's number, id, type, tags, first line, output count, and findings |
| `read_cell` | `cell` | reads: the whole source, and the outputs as text (plain text of each bundle, stream text, error name, value and traceback without ANSI codes), images said by size |
| `add_cell` | `type` (`code`, `markdown`, `raw`), `source`, `after?` or `before?` (cell), `tags?` | adds; answers the new id |
| `change_cell` | `cell`, `source?`, `type?`, `tags?`, `hide_input?`, `hide_outputs?` | changes |
| `move_cells` | `cells[]`, `after?` or `before?` (cell), or `to: 'start' | 'end'` | changes |
| `split_cell` | `cell`, `line` (1-based, where the second part starts) | changes |
| `merge_cells` | `cells[]` (adjacent) | changes |
| `remove_cells` | `cells[]` | removes |
| `clear_outputs` | `cells?[]` (all when not given) | changes |
| `set_metadata` | `field` (`title`, `authors`, `kernel`), `value` (the title, or a kernel's name for kernel), `names` (the list of names, for authors) | changes |
| `run_cells` | `cells[]`, or none for every code cell | a call of the tool's service, offered to the agent always but refused while the person's setting "Let the agent run cells" is off, with an answer that says running is the person's (FR-058); it runs with Jupyter only, on this computer or at the server of the settings, and writes the outputs of one call as one step of Undo |

Each change answers what it made and the findings afterwards.
