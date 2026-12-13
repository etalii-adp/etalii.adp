# Contract: The Boundary Check

`scripts/checks.mjs`, part of `npm run check`:

1. A file under `src/tools/` outside `tests/` and outside `src/tools/ide/` **imports nothing of `src/core/`** (type-only imports included) except a contract module, unless `scripts/checks.boundary.json` lists the pair with its reason.
2. The same files use no `node:fs`, `node:child_process`, `node:net`, `node:http(s)`, global `fetch(`, `WebSocket` or `XMLHttpRequest`, unless the list names the file.
3. An entry of the list that no longer matches an import is refused ("no longer crosses; take it off the list"), so the list only shrinks.
4. The message of a refusal names the face that offers what was imported, from a table in `checks.mjs` (core module → face).

The check is seen to fail before it is trusted: `test/unit/boundary.test.ts` runs it over a temporary tool that imports `src/core/disk/identity` and over one that imports `node:fs`, and expects both refusals.

Contract modules: `src/core/log.ts`, `src/core/storage/gen/**`, the contract part of `src/core/client/common/tool/kit.ts` after part G.
