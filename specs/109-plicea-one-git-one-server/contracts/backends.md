# Contract: the backends

Feature: [plicea-one-git-one-server.spec.md](../plicea-one-git-one-server.spec.md) (FR-008 to FR-016), research R6 to R11. A backend is what a page's storage talks to, chosen by `?backend=<name>`; the page does not know which one answers (Plicea principle I).

## Rules

1. Every call of the storage contract **MUST** be answered by the program's stores (`src/service/workspace/`), in a program or in the worker. No other code answers a call, apart from a wrapper that delays, refuses or drops what it passes on (`slow`, `loopback`) and the guest's scope, which refuses what a guest may not ask.
2. A backend that runs in a page **MUST** start the worker (`src/client/worker/`) and tell it what to start on and where to keep its files, and nothing else.
3. git in the worker is the browser's git of [git-questions.md](git-questions.md) (FR-011).
4. The example agent and the example environment are connected by the worker when it starts on the examples, and by nothing else (FR-014).
5. The published showcase (`PLICEA_PUBLISH=1`) carries no example data: any name it does not have gets the clone, as today.

## The names

| Name | Server | Starts on | Files kept in | Example parts |
| --- | --- | --- | --- | --- |
| `memory` (the default of a build that is not published) | worker | the examples | memory; gone when the page is loaded again | yes |
| `browser` | worker | the examples, when its database is empty | the browser's database `plicea-examples` | yes |
| `empty` | worker | nothing: no project | memory | no |
| `slow`, `slow:<ms>`, `slow:offline`, `slow:read-only` | the `memory` backend inside `Slow` | the examples | memory | yes |
| `loopback` | worker, with the port to it inside the pair of sockets that can be given faults | the examples | memory | yes |
| `administration` | worker, in the administration portal's mode | the example data folder | memory | no |
| `clone`, `clone:admin` (the default of the published build) | worker | a clone of Plicea's repository at the published commit, through the relay | the browser's database `plicea-showcase` | no |
| `hosted`, `workspace`, `admin` | a program, over the network | what that program serves | that program's computer | no |
| `guest` (made by a page, never asked for) | worker | nothing; the page writes what the host of a shared view sends | memory | no |

## The example archive

- `dist/examples.bin`, written by the build unless `PLICEA_PUBLISH=1`: the length of an index as 4 bytes, the index as JSON (`{ "files": [[path, length], …] }`), then the bytes of every file in that order. A path that ends in `/` is a folder without files; a file with the bytes of one before it names that one's place in the list as a third value and has no bytes of its own.
- It holds one git repository with `examples/` in its root and the files of every example checked out, and a repository beside it that is its remote, as `examples/history.yaml` describes them ([data-model.md](../data-model.md)).
- The same sources **MUST** give the same bytes: names, addresses and times of the commits are fixed in `history.yaml`.
- The worker fetches it from the pages' own site and from nowhere else.

## What stays as it is

- The wire between a page and the worker, and between a page and a program.
- The New Project wizard's offers and copies of an example, now read from the archive's working trees in the worker and from `examples/` beside a program.
- `Slow`'s three modes (FR-010).

## What the checks refuse (FR-026)

- A file outside `src/service/workspace/` and the program's Git store (`src/git/stores/`) that registers an answer to a method of the storage contract (`server.on(<Store>.method.…)`); the example parts under `src/service/workspace/example/` are inside it.
- An import of `src/service/workspace/` from a page's own code; only the worker and the program's entry import it.
