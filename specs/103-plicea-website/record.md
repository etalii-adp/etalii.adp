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
- etalii.adp.ide.plicea.site PR #2 merged on 2026-12-06 at 19:48: the documentation (start page, getting started, tools, the IDE, administration) on Plicea's colours in both themes (T025 to T028). After Pages was switched over, Publish ran green from `develop` (by push and by hand) at 19:56 and 19:57.
- etalii.adp.ide.plicea PR #3 merged on 2026-12-06 at 20:05: the start page has a "Docs" button beside Sign In leading to `https://plicea.net/docs/` (T020), `PUBLISHED_SHARED_VIEW` names `https://plicea.net/collaborate/` (T022), and no link in `src/` or `workspace/` names `etalii.net/adp/experiment/hosting` any more (T023). The README note of T010 merged in PR #2 of the same repository.
- etalii.adp.site PR #440 merged on 2026-12-06 at 20:03: `deploy` builds the showcase from `etalii.adp.ide.plicea`. The Build of `develop` that followed started `deploy`, which ran green at 20:09, after PR #3 above, so the showcase at etalii.net has the Docs button too (T013).
- Both new repositories have a row in the build tables: `.github` PR #13 and etalii.adp.site PR #441 (T034). Project memory names the new repositories (T035).

## 3. Checks (T021, T024, T030, T032, T033)

| Check | Result |
| --- | --- |
| Addresses and walk on plicea.net (T021, T024, SC-001, SC-002) | Peter, 2026-12-06 at 20:08: "it all works" (start page, `http://` and `www.` to `https://plicea.net/`, the docs and the administration portal). The cloud sessions cannot reach plicea.net, so this was checked in his browser. |
| Documentation rules (T030) | No page names a commit, no page shows a screenshot, the `terminology` and `website` jobs were green on PR #2. "Commit" appears once, as the name of Plicea's Commit tool window. |
| Onboarding (T030, SC-005) | A first visit, from the site assembled from `develop` and walked in a browser: the start page offers Sign In, Docs and About; every docs page answers; Sign In, any email with `42!`, then Atlas Platform opens the IDE with the Explorer, the canvas and the Git window, with no error in the console, in under a minute. Getting started says the same steps in that order. One thing a new visitor sees: in the status bar at the bottom right, at 1280 pixels wide, the item id overlaps the next items. |
| A failed build publishes nothing (T032, FR-007, SC-004) | Publish started by hand on a branch without `docs/index.html` (run 47689757191): `assemble.mjs` stopped with "/docs/index.html is missing or empty", the upload and `deploy` were skipped, and plicea.net kept what it had. |
| A PR builds without deploying | Every PR of etalii.adp.ide.plicea.site ran `Build` (`terminology`, `website`) and no Publish. |
| Freshness (T033, SC-003) | PR #5 of etalii.adp.ide.plicea merged at 22:15:53. Its Build on `develop` failed one Scribbles test in `program 2` ("the colour of two red strokes says that they differ", which passed on the PR and on its one re-run), so its `publish` job started Publish only after the re-run, at 22:29:23. plicea.net had it at 22:30:20: 14.5 minutes, nothing started by hand. Without the re-run, it is the Build's six minutes plus a minute of Publish. |

Differences found:

- **Pages builds the branch as well.** Pages is set to build from the `develop` branch, so every push to `develop` also starts GitHub's own "pages build and deployment" (Jekyll over the repository's files), which deploys beside Publish. Both pushes so far ended with Publish deploying last, so plicea.net shows the right pages. But if the branch build finishes last, plicea.net shows this repository's files in place of Plicea. The source must be "GitHub Actions" (repository Settings, Pages, Build and deployment, Source). The API path for that setting is refused to the cloud sessions, so the change is Peter's.
- **The schedule.** Publish's `*/15` schedule had not run once by 21:00. The workflow arrived while `main` was the default branch, so PR #3 of etalii.adp.ide.plicea.site (merged at 20:34) changes the file on `develop` to register the schedule. Freshness is measured on the first change merged into etalii.adp.ide.plicea after a scheduled run is seen.

## 4. Publication after a merge (Peter's card, 2026-12-06 at 22:09)

GitHub never ran Publish's schedule: not once in the 95 minutes after it was registered again on `develop`. Peter chose a trigger from Plicea's Build over waiting for the schedule or publishing by hand. Plicea PR #5 adds the `publish` job to its `build.yml`. It runs on a push to `develop` after `hosted-experiment` and `hosted-large`, and starts the Publish workflow of etalii.adp.ide.plicea.site with the secret `PLICEA_SITE_DISPATCH_TOKEN` (a fine-grained token with Actions write on that repository only, added by Peter at 22:19). Without the secret it passes with a warning. Plicea's `CLAUDE.md` says so. Publish's schedule stays in place as a fallback. Peter switched the Pages source to "GitHub Actions" at 22:07, so a push no longer starts GitHub's branch build.

The quickstart was run end to end with the results in sections 1 to 3 (T036): history and checks (steps 1 and 2) in section 1, etalii.adp (step 3), publication and addresses (steps 4 and 5) and onboarding (step 8) in section 3, freshness (step 6) above, and etalii.net (step 7) in section 2.
