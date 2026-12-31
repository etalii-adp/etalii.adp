# Data Model: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

Everything below lives in one visitor's browser, per site (`plicea.net`), in one IndexedDB database that `@isomorphic-git/lightning-fs` keeps as a file system (research R3).

## Browser file system (`plicea-showcase`)

| Path | Holds | Written by |
| --- | --- | --- |
| `/plicea/` | the working tree of the clone of `etalii-adp/etalii.adp.ide.plicea`: the files of `examples/`, the others being in the index alone (research R4) | the browser runner (clone, checkout) and the program (a visitor's edits) |
| `/plicea/.git/` | git's objects, refs, index, `shallow`, `info/sparse-checkout` (`/examples/`), `config` (remote `origin` at the repository's GitHub address, a promisor with the filter `blob:none`) | the browser runner |
| `/settings/` | the program's settings folder: the one showcase account, its personal settings, its projects | the program |
| `/settings/showcase.json` | the record of the clone, below | the worker |

## Clone record (`/settings/showcase.json`)

| Field | Meaning | Rule |
| --- | --- | --- |
| `published` | the commit the clone was last brought to (the page's `PLICEA_COMMIT` at that time) | a full commit id |
| `branch` | the visitor's branch, `showcase` | made at the first clone, from `published` |
| `deepest` | the oldest commit fetched so far | moves back as the log deepens |
| `differs` | set when a file stayed the visitor's though the new publication changed it too (FR-022) | cleared by "start over" or a later publication that changes none of the visitor's files |
| `begun` | set while a newer publication is put under the visitor's work | gone once that is finished; left where it was broken off, so that the next visit finishes it |
| `format` | version of this record | `1`; a record of another version is treated as no clone, after asking |

## States of the clone (per browser)

```text
none ──clone(published)──▶ current ──page has a newer PLICEA_COMMIT──▶ updating
  ▲                          │  ▲                                        │
  │                          │  └────────────────finished────────────────┘
  └──────start over──────────┘
```

- **none**: nothing kept; opening the IDE clones (FR-006, FR-007).
- **current**: the clone holds the page's published commit; nothing is fetched.
- **updating**: the worker fetches the newer commit and puts the visitor's commits and changes on it (research R8); the IDE waits for it. Broken off, it is taken up again at the next visit.
- **current** with `differs`: the page says that a file stayed the visitor's and offers to start over.
- From any state, the relay or GitHub not reachable leaves the state as it is; with **none** the page shows the message of FR-025, otherwise the notice of FR-026.

## Showcase account

Until amendment 1: one account of the program, made by the worker at the first visit with a random password and the name "Visitor of the showcase", signed in for good; its session was kept in `visitor.json` beside the settings.

Since amendment 1: accounts are made by people on the sign-in page (name, email address, password), kept in the browser's database as the program keeps them (FR-033), and signed in and out as on a computer. The first account created in a browser that holds `visitor.json` takes the visitor's account over (same id, new name, email address and password; FR-038), and `visitor.json` is removed. A commit carries the author the account's Settings name, else the visitor of the showcase (FR-012).

## Published version (in the pages)

`PLICEA_COMMIT`, written into the pages by the build (research R9); absent where the build could not name a clean commit, in which case the `clone` backend refuses to start.
