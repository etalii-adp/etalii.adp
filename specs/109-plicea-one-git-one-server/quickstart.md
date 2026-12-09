# Quickstart: checking One git, One Server and a Window That Follows Its State

Feature: [plicea-one-git-one-server.spec.md](plicea-one-git-one-server.spec.md). Everything runs in a clone of etalii.adp.ide.plicea with etalii.adp beside it; its sources are under `src/core/` since Plicea PR 116. A full run of the tests takes long: run it on Peters-Mac-mini or let the pull request's checks run it, and run only what failed while fixing it.

## Before anything changes

```text
npm ci
npm run check
node test/tools/measure.mjs --out test/golden/baseline-109.json
```

The last line is task T002, which adds that tool: it records how long the build, the unit tests and the tests in a browser take, and how much the IDE page loads before it shows. FR-016 and SC-007 are judged against this file, on the same machine.

## Part 1: git answers questions

```text
node test/unit/run.mjs git-answers          # both gits, the same questions, the same repositories (FR-004)
node test/e2e/run.mjs "showcase clone"     # the showcase on a clone, against the stand-in of GitHub (showcase-clone.mjs holds the tests; run.mjs runs them)
node checks.mjs                             # refuses git's text read outside run.ts and answers.ts
```

Expected: every question is compared or listed as refused; the walk refuses exactly the steps of `test/golden/clone-refused.json`, which `git diff` shows unchanged; and `src/core/git/browser/` holds no format of git's output (`rg "%x1f|porcelain|--format" src/core/git/browser` finds nothing).

## Part 2: one server

```text
npm run check                               # writes dist/examples.bin
node test/unit/run.mjs examples-archive     # the same sources give the same bytes and the same commit ids
node test/e2e/run.mjs                       # the walk, on browser, empty, slow and loopback
node test/e2e/record.mjs dist walk.json     # a trace of the walk on this build
node test/e2e/diff.mjs test/golden/stable.json.br walk.json   # against the golden walk; differences are those of record.md and no others
```

By hand, with `node test/e2e/serve.mjs`: open `ide/index.html` with `?backend=memory`, `browser`, `empty`, `slow:1500`, `slow:offline`, `slow:read-only`, `loopback` and `administration`. Each opens; Atlas Platform shows its log, its branches and incoming changes; the agent answers; the Run menu starts a run; on `browser` a commit is still there after a reload and on `memory` it is gone.

Expected at the end of the part: `src/core/service/backends/common/server/`, `src/core/git/simulated/` and `src/core/service/backends/_example/gen/` do not exist; `node checks.mjs` refuses an answer to a storage call outside `src/core/service/workspace/`; the measures are within 10% of the baseline.

## Part 3: a window that follows its state

```text
node test/unit/run.mjs window-state         # a change draws the parts that read it and no other; reads before the project is open throw
node test/e2e/run.mjs "typing"              # a field keeps its text and caret while another window changes the project, 100 times (SC-006)
node test/e2e/page-look.mjs                 # the look of the pages is unchanged
```

Expected at the end of the part: `rg "repaint\(|keep\(\)" src/core/client src/tools` finds nothing outside `state.ts` and `parts.ts`, and `node checks.mjs` refuses a new one.

## For every pull request

`npm run check`, the tests that the change touches, and the pull request's own checks (`plicea (unit, program 1 to 3, pages 1 to 4)`, `plicea-large`). After a part's last pull request: `architecture.md`, `docs/where-things-are.md` and `docs/program.md` say what is there (FR-025).
