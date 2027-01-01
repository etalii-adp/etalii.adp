# Data Model: Language Services in Plicea (spec 126)

Nothing here is stored in a project. Sessions live in the program's memory; installed programs and trust live in the program's data folder.

## Language (what a language tool says)

| Field | Meaning |
| --- | --- |
| `name` | What a person reads, as "Python" |
| `endings` | The endings of the files it serves; the same as `serves` of its `tool.ts` |
| `program` | For a program: how it is found (a setting, an installable, the PATH), its arguments, what it is told at the start, and `runsCode` where it can run code of a project |
| `builtIn` | For a part of Plicea: the tool whose worker answers |
| `needs` | The installables it cannot run without, the program itself among them |

Exactly one of `program` and `builtIn` is there.

## Session (one per project and language, in memory)

| Field | Meaning |
| --- | --- |
| `state` | `not-installed`, `off`, `untrusted`, `starting`, `running`, `stopped` |
| `version`, `memory` | As the program says them, where it does |
| `open` | The files it was told of, each with the version of its text |
| `restarts` | How often it was started again in the last minutes; three at most |
| `idle` | When it was last asked; ended after the time of the setting (ten minutes by default) |

`starting → running → (idle) → ended → starting` on the next ask. `running → stopped` after the third restart, until a person restarts it.

## Finding (extends the one Plicea has)

`message`, `severity` (`error`, `warning`, and now `remark`), `line`, `column`, and new: `endLine`, `endColumn`, `code`, `source` (the name of the language service). Findings of one source for one file replace those it said before.

## Installable

| Field | Meaning |
| --- | --- |
| `name`, `publisher`, `version`, `licence` | Shown on the button |
| `systems` | Per system and processor: `address` (https), `bytes`, `sha256`, `unpack` (`zip`, `tar.gz`, `gz`, `nupkg`, `tgz`), `program` (its path inside) |
| `setting` | The key of the tool's setting that holds its location |

Installed at `<data>/tools/<tool>/programs/<name>-<version>/`. A person's own location in the setting wins.

## Trust

Per person: the ids of the projects they trust, kept by `ide-language` in the program's data folder. Changed by a person's answer, by the wizard making a project, and from the status of a language.
