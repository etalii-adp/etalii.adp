# Data Model: Git Storage and Collaboration as Tools in Plicea

**Feature**: `113-plicea-store-tools` | **Plan**: [plan.md](plan.md)

No file a person keeps changes: no project file, no settings file and no file of the data folder (spec Edge Cases, SH-3). The entities are the code's own declarations.

## Tool that cannot be placed

| Field | Rule |
| --- | --- |
| `kind` | absent (R2) |
| `system` | on the statement, where the tool cannot be taken away either (FR-009); absent for both tools of this feature (R10) |
| `needs` | as any tool (spec 110) |
| `serve` (service statement) | present where it answers a storage service (git storage) |
| `page` (client statement) | present where it adds to the page (both) |

Validation: the kinds gatherer lists no kind for it; an item whose kind names its folder is refused as an unknown kind; `checks.mjs` refuses a quoted name of it outside its folder and `src/tools/system.ts`, as for any tool.

## The set `base` (`src/tools/base/`)

| Tool | Folder | Sides |
| --- | --- | --- |
| `git-storage` | `src/tools/base/git-storage/` | `service/` (the Git service's handlers, today `src/core/git/stores/`), `client/` (the Git window and dialogs), `public.ts` |
| `collaborate` | `src/tools/base/collaborate/` | `client/` (host, join, panel, presence), the helpers (registry of forms, JSON form, canvas forms, order), `public.ts` |

Given to: the IDE page, the administration page, the guest's shared view, the worker of the showcase, the program (workspace and administration services). Not given to: login, projects, wizard (FR-026, the build guard of F1).

## `needs`

Names folders, looked up in every set (R3). After this feature: the thirteen sharing tools (`ai-prompt-queue`, `analysis-map`, `data-geojson`, `document-html`, `document-markdown`, `knowledge-causal-loop`, `knowledge-designer`, `knowledge-mind-map`, `knowledge-scribbles`, `structure-area`, `structure-group`, `structure-solution`, `github-spec-kit`) name `collaborate`. No tool names `git-storage` today.

Relationship: taking a tool away takes every tool whose `needs` names it, transitively (spec 110, FR-027).

## `StoreHost`, `GitHost`, `PagePart`, `PageReach`, `PageSharing`

Defined in [contracts/store-host.md](contracts/store-host.md) and [contracts/page-part.md](contracts/page-part.md).

## Layers (`checks.mjs`, `LAYERS`)

| Change | Why |
| --- | --- |
| `git-stores` layer goes | its folder goes into the tool |
| `src/tools/base/<tool>/` is in the `tool` layer like every tool | spec 110 |
| `checks.layers.json` group `git-store` goes (55 entries) | SC-001 |
| `collaborate-kit` covers only the channel's files that stay | R8 |
