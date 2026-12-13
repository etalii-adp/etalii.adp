# Data Model: Every Tool of Plicea Reaches Plicea Only Through Its System Tools

## System tool

| Field | Meaning |
| --- | --- |
| `name` | `ide-<concern>`, folder `src/tools/ide/<name>/` |
| `system: true` | Cannot be taken away; has no kind |
| `version` | Semantic version of its faces (R7) |
| page face | Member of `ToolHost`, by `IDE_FACES` |
| service face | Member of `ServiceHost`, by `SERVICE_FACES` |

After this feature: `ide-shell`, `ide-hierarchy`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-agent`, `ide-git`, `ide-commit`, `ide-collaboration`, `ide-symbols` (other work), `ide-administration`, `ide-io`, `ide-settings`.

Rules: a system tool depends on no removable tool; only a system tool may import `src/core/` beyond the contract modules.

## Face

| System tool | Page face (`ToolHost`) | Service face (`ServiceHost`) |
| --- | --- | --- |
| `ide-shell` | `shell` | none |
| `ide-hierarchy` | `hierarchy` | `hierarchy`: identity, documents, texts, changes, merges of texts, views, rules |
| `ide-properties` | `properties` | none |
| `ide-toolbox` | `toolbox` | none |
| `ide-problems` | `problems` | `problems`: findings of a file check (plicea PR 197) |
| `ide-agent` | part window | `agent`: the agent statement's kit (`_service/agent-kit.ts`) |
| `ide-git` | part window | `git`: the git port, changelists, shelves, status readers |
| `ide-commit` | part window | none |
| `ide-collaboration` | `collaboration`, engine | `collaboration`: sharing types and kit |
| `ide-settings` | `settings` (was `shell.setting`, `settingsOf`) | `settings`: a tool's settings by level, schema-checked |
| `ide-io` | none | `io.files`, `io.processes`, `io.network`, each declared on its own |
| `ide-administration` | `administration` (accounts, administration; was `capability`) | `administration`: repository facts |
| `ide-symbols` | `symbols` (other work) | icon library (other work) |

## Contract module

A module of `src/core/` any tool may import: the tool contracts (`src/tools/kind.ts`, `_service/*.ts`, `_client/*.ts` and the kit's contract part), the generated storage contract (`src/core/storage/gen/`) for store tools, and the logger (`src/core/log.ts`).

## Boundary exception

`{ file, imports: [core module], reason }` in `scripts/checks.boundary.json`; starts at 171 crossings; at the end of part G only contract modules remain, and the file is empty.

## Package (`tool.json`)

| Field | Meaning |
| --- | --- |
| `tool`, `version` | As today |
| `dependencies` | The tool's dependency declarations, with ranges for each system tool and library (R7) |
| `imports` | `{ "<lent module>": ["<export>", …] }` (R9) |
| `client`, `style`, `service` | As today |
| ~~`plicea`~~ | Removed |

States of a found package: **fits** (loaded), **refused** (reason: a system tool out of range, an export missing, no dependencies, or what `packageRefused` refuses today).

## Build-time index (part I)

`dist/tools/index.json`: `{ kinds: [{ tool, type, version, set, at, label, icon, accepts, settingsSchema, package }] }`.
