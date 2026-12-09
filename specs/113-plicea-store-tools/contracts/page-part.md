# Contract: what a tool adds to the page (`PagePart`), and the sharing facet the shell reads (`PageSharing`)

**Feature**: `113-plicea-store-tools` | Research [R7](../research.md#r7-what-of-the-pages-git-user-interface-moves-into-the-tool), [R9](../research.md#r9-how-the-page-reaches-collaboration)

Internal to etalii.adp.ide.plicea, in `src/core/client/common/tool/contract.ts` beside `ToolHost`, under spec 110's rules (the contract is the only thing tools and the shell share).

## The client statement

A tool's `client/tool.ts` (`ToolClient`) gains one optional member:

| Member | Shape | Meaning |
| --- | --- | --- |
| `page` | `PagePart` | What the tool adds to the IDE page besides views of its own items. Gathered by `tools.mjs` into the set's client gatherer; the shell reads every part of the sets it is given. |

## `PagePart`

| Member | Shape | Used by |
| --- | --- | --- |
| `start(reach: PageReach)` | called once when the IDE page mounts | both tools |
| `windows` | tool windows: name, icon, dock, `draw()` | git storage (Git window) |
| `titleEntries` | entries of the title bar's menus, by menu | git storage (branches, commit, update, push, remotes), collaborate (Collaborate) |
| `explorerMarks` | a mark beside an Explorer item (changed, shared) | git storage, collaborate |
| `commands` | key commands by id | git storage (commit, update) |
| `capabilities` | entries of `ToolCapabilities` it provides, such as `collaborate` | collaborate |
| `sharing` | a `PageSharing` | collaborate |

## `PageReach`

What the page hands a part, instead of the part importing the shell: the state (`state.ts` signals, read-only plus `update`), the model of the open project, the storage of the page, the card places of the canvas, and `shown(name, stores, draw)` to register a drawing part (`parts.ts`).

## `PageSharing`

What the shell reads of sharing (today imported from `collaborate/hosted.ts` by seven shell modules):

| Member | Today |
| --- | --- |
| `hostings()` | `hostings` |
| `sharingShown()` | `sharingShown` |
| `tabsShared()` | `tabsShared` |
| `changed(kind, id)` | `changedShared` |
| `hostingScope()` | `ScopeHosting` |

Where no part offers `sharing`, the shell uses an empty one: nothing is hosted, no tab is shared.

Rules:

- **PP-1** No module under `src/core/client/` imports `src/tools/base/`; the shell imports only the contract and its sets.
- **PP-2** No module of a part imports a module of the shell (`src/core/client/common/ide/`); it is handed `PageReach`.
- **PP-3** `host.capability('collaborate')` on a page without the tool says the page offers none, as any capability does (spec 110).
