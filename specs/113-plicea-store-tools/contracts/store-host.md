# Contract: what the program hands a store tool (`StoreHost`) and what the port hands git's adapters (`GitHost`)

**Feature**: `113-plicea-store-tools` | Research [R4](../research.md#r4-what-git-storage-is-handed-by-the-program), [R5](../research.md#r5-what-gits-adapters-are-handed-through-the-port)

This contract is internal to etalii.adp.ide.plicea. It replaces the 55 imports that `checks.layers.json` lists under `git-store`. Member names below are the plan's; the tasks may rename a member, but not add a facet without amending this file.

## The service statement

A tool's `service/tool.ts` (`ToolService`, `src/tools/service/statement.ts`) gains one optional member:

| Member | Shape | Meaning |
| --- | --- | --- |
| `serve` | `(host: StoreHost) => void` | Called once by every service that serves a storage (the workspace service of the program and of the showcase's worker, and the administration service), with the host of that service. The tool registers its handlers on `host.server`. A tool without `serve` answers no service of its own. |

## `StoreHost` (`src/tools/service/store-host.ts`)

Declared in the tools framework layer; implemented once by the program (`src/core/service/workspace/store-host.ts`) for the workspace and administration services. It is grouped in the five facets the measured imports fall into.

| Facet | Members | Replaces imports of |
| --- | --- | --- |
| `server` | `handle(service, method, answer)`, the call type (`Call`: who calls, for which project) | `service/common/core` |
| `accounts` | `accountOf(call)`, `commitsAs(account)` | `service/workspace/accounts`, `stores/shared` (`accountOf`) |
| `projects` | `opened(call)` → an `OpenedProject` (its disk, its revisions, its git repository and status, `gitChanged()`), `readOnly(node)`, `localPathOf(repository, from)`, `versionOf(text)` | `stores/opened`, `project`, `nodes`, `where`, `text` |
| `history` | `inTurn(opened, work)`, `carryOut(opened, change)`, `conflictedIn(opened)` | `stores/history`, `stores/status` |
| `own` | `folders.data` (where an account's changelists and shelf are kept), `clock()` | `workspace.folders`, `workspace.clock` |

Rules:

- **SH-1** A store tool imports nothing under `src/core/service/`; the layering check refuses it with no exception listed.
- **SH-2** `OpenedProject` is an interface of `store-host.ts`, not the program's `Opened` class; the program's `Opened` satisfies it.
- **SH-3** What a store tool keeps per account (changelists, shelf) stays where it is kept today, under `folders.data`, so no file of a person's data folder moves.

## `GitHost` (`src/core/git/port.ts`)

Handed to an adapter when it is made.

| Member | Shape | Node adapter is given | Browser adapter is given |
| --- | --- | --- | --- |
| `kept.read(path)` / `kept.write(path, text)` | a file of the program's own | `readKept` / `writeKept` of `service/workspace/system` | its own store in the browser |
| `watch(folder, changed, timing)` | watching a folder | `watch` of `service/workspace/watch` | nothing to watch (no-op) |
| `hosting` | the address of the showcase's hosting | none | the generated hosting address |

Rules:

- **GH-1** Nothing under `src/core/git/` imports `src/core/service/`; `port.ts` imports nothing of `program/` (the type it shares moves into the port).
- **GH-2** The Node adapter keeps reading `git-settings.yaml` (which git, which identity) at the same place; only who opens the file changes.

## The fallback where no tool serves git (FR-024)

`src/core/service/workspace/no-git.ts` is served when no tool of the set has `serve` for the Git service: the status call answers with `gitMissing` set to a sentence that says git is not part of this program, and every other Git call is refused with that sentence.
