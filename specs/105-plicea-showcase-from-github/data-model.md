# Data Model: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

Everything below lives in one visitor's browser, per site (`plicea.net`), in one IndexedDB database that `@isomorphic-git/lightning-fs` keeps as a file system (research R3).

## Browser file system (`plicea-showcase`)

| Path | Holds | Written by |
| --- | --- | --- |
| `/plicea/` | the working tree of the clone of `etalii-adp/etalii.adp.ide.plicea` | the browser runner (clone, checkout) and the program (a visitor's edits) |
| `/plicea/.git/` | git's objects, refs, index, `shallow`, `config` (remote `origin` at the repository's GitHub address) | the browser runner |
| `/settings/` | the program's settings folder: the one showcase account, its personal settings, its projects | the program |
| `/settings/showcase.json` | the record of the clone, below | the worker |

## Clone record (`/settings/showcase.json`)

| Field | Meaning | Rule |
| --- | --- | --- |
| `published` | the commit the clone was last brought to (the page's `PLICEA_COMMIT` at that time) | a full commit id |
| `branch` | the visitor's branch, `showcase` | made at the first clone, from `published` |
| `deepest` | the oldest commit fetched so far | moves back as the log deepens |
| `differs` | set when a new publication could not be placed under the visitor's work (FR-022) | cleared by "start over" or a later successful replay |
| `format` | version of this record | `1`; a record of another version is treated as no clone, after asking |

## States of the clone (per browser)

```text
none ──clone(published)──▶ current ──page has a newer PLICEA_COMMIT──▶ updating
  ▲                          │  ▲                                        │
  │                          │  └───────replay succeeded─────────────────┤
  │                          │                                            ▼
  └──────start over──────────┴───────────────start over────────────── differs
```

- **none**: nothing kept; opening the IDE clones (FR-006, FR-007).
- **current**: the clone holds the page's published commit; nothing is fetched.
- **updating**: the worker fetches the newer commit and replays the visitor's commits (research R8); the IDE shows the current state meanwhile.
- **differs**: the visitor's branch stays as it was; the page says it differs from the published version and offers to start over.
- From any state, the relay or GitHub not reachable leaves the state as it is; with **none** the page shows the message of FR-025, otherwise the notice of FR-026.

## Showcase account

One account of the program, made by the worker at the first visit with a random id, no password and the name "Visitor of the showcase"; its commits carry that name and `visitor@showcase.plicea.net` until the visitor sets an author in Settings (FR-012). It is never shown as a sign-in.

## Published version (in the pages)

`PLICEA_COMMIT`, written into the pages by the build (research R9); absent where the build could not name a clean commit, in which case the `clone` backend refuses to start.
