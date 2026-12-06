# Record: Plicea website and the move of its source (spec 103)

What happened while the tasks were carried out, and what differs from the plan. Times are Berlin time.

## 1. The cut-over (T006 to T014)

| Item | Value |
| --- | --- |
| Cut-over commit | `25aac4f24b824d0e46ffd378f5bcefd2296bb072`, etalii.adp `develop` on 2026-12-06 at 19:16 (the merge of #1056) |
| Threads told | admin portal, architecture review, Atlas diagrams, user interface mockup, through the coordinator (T006); each answered that it had no open PR on the folder |
| PRs to carry | none (T007, T014) |
| Moved history | `git filter-repo --subdirectory-filter hosts/_experiments/hosted` of a full clone at the cut-over commit: 437 commits; `git log --follow src/splash/splash.ts` reaches 2026-11-27 (T009, SC-006) |
| etalii.adp.ide.plicea | PR #1 merged on 2026-12-06 at 19:36 with every Build job green: the history, `CLAUDE.md`, `LICENSE` with its copyright line, `.gitignore`, the badge, `.github/workflows/build.yml` (T010, T011) |
| Removed from etalii.adp | the removal PR shows `git log 25aac4f2..origin/develop -- hosts/_experiments/hosted` empty (T012) |
| etalii.adp.site `deploy` | PR #440 reads etalii.adp.ide.plicea (T013) |

Differences from the plan:

- The two repositories started on `main`. `develop` was pushed from `main` in both and Peter made it the default, with merge commits only, auto-merge and the deletion of head branches, on 2026-12-06 at 19:36.
- Two unit tests read documents of etalii.adp (`definitions/designers/knowledge.md` and spec 102's `contracts/protocol.md`) by a path that left the folder. They read them now through `test/unit/etalii-adp.ts`, from `../etalii.adp` or the folder `ETALII_ADP` names, and the Build workflow checks etalii.adp's `develop` out beside the repository.
- The examples' links named their projects by their path in etalii.adp (`hosts/_experiments/hosted/examples/...`); they name `examples/...` now, with the tests that expected the old path (`test/e2e/links.mjs`, `test/e2e/run.mjs`, `test/unit/stores.test.ts`).
- Links of the experiment's documents into etalii.adp (`../../../specs/...`, `../../../definitions/...`) are GitHub addresses now.
- `hosted-large`'s measured paths named `src/ide/explorer.*` and `src/ide/git.*`, which had moved to `src/common/ide/` on 2026-12-05; they name the files where they are.
- The README note that PR numbers in commit messages before the move refer to etalii.adp (T010) was left out of PR #1 and follows in the next PR of etalii.adp.ide.plicea.

## 2. The website

- etalii.adp.ide.plicea.site PR #1 merged on 2026-12-06 at 19:38: `assemble.mjs`, `publish.yml` (with the 15-minute schedule of T031), `build.yml`, `404.html`, a first `docs/index.html`, the standard files (T005, T015 to T018, T029, T031). `assemble.mjs` also checks the links of the documentation, so T029's link check is part of it in both workflows.
- The first Publish built the site and was refused at `deploy-pages`: Pages was not yet switched to "GitHub Actions". Peter took the domain steps on a card on 2026-12-06 at 19:40 (T019).
