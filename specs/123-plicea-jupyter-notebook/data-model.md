# Data Model: Jupyter Notebook Editor

The document is the text of the `.ipynb` file. The model below is what `format/model.ts` reads from it, each part with the span of its JSON value (R1), so that an edit is a splice.

## Notebook

| Field | From | Notes |
| --- | --- | --- |
| `version` | `nbformat`, `nbformat_minor` | 4.0 to 4.5 checked; 3 or older read only to be upgraded |
| `metadata` | `metadata` | `kernelspec` (`name`, `display_name`, `language`), `language_info` (`name`, `version`, `file_extension`, …), `title`, `authors[]`, others kept as they are |
| `cells` | `cells[]` | in order |
| `fault` | the reader | where the text is no JSON: the place of the first error |

## Cell

| Field | From | Notes |
| --- | --- | --- |
| `index` | position | 0-based; shown 1-based |
| `id` | `id` | required from 4.5: `^[a-zA-Z0-9-_]+$`, 1 to 64; new ids are base36 UUIDs (25 characters, Plicea's id shape) |
| `type` | `cell_type` | `code`, `markdown`, `raw`; anything else kept as an unknown cell, read-only |
| `source` | `source` | one string or a list of lines; the form is kept |
| `metadata` | `metadata` | `tags[]`, `jupyter.source_hidden`, `jupyter.outputs_hidden`, `collapsed`, `scrolled`, `name`, others kept |
| `attachments` | `attachments` | Markdown and raw cells: name → MIME bundle |
| `executionCount` | `execution_count` | code cells: number or null |
| `outputs` | `outputs[]` | code cells |

## Output

| `output_type` | Fields |
| --- | --- |
| `stream` | `name` (`stdout`, `stderr`), `text` (string or lines) |
| `display_data` | `data` (MIME type → string or lines, or JSON for `application/json`), `metadata`, `transient` is never written |
| `execute_result` | as `display_data`, plus `execution_count` |
| `error` | `ename`, `evalue`, `traceback[]` (lines with ANSI codes) |

## Finding

| Field | Notes |
| --- | --- |
| `severity` | `error` or `warning` |
| `message` | the sentence (R2) |
| `cell` | index and id where the finding is inside a cell |
| `path` | JSON path (`/cells/3/outputs/0/output_type`) |
| `line`, `column` | from the span of the value at `path`, or of its nearest parent that exists |
| `schema` | the schema's own keyword and message, for the details |
| `fix` | `give-ids`, `new-ids`, `upgrade`, where the fix is certain |

## Run state (page memory, not in the file)

| Field | Notes |
| --- | --- |
| `way` | `page`, `local`, `address` |
| `kernel` | the kernel's name and display name, language |
| `status` | `none`, `starting`, `idle`, `busy`, `dead` |
| `queue` | cell ids waiting, the one running, its outputs so far, when it started |

What is chosen per notebook (way, kernel, address) is kept in the person's settings under `toolOwn.science-computation-jupyter-notebook`, keyed by the notebook's item id; the address's token likewise, never in the project.
