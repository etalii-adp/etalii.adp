# Tasks: Plicea, the Hosted Experiment as Its Own Website at plicea.net

**Input**: [plicea-website.spec.md](plicea-website.spec.md), [plan.md](plan.md) (approved by Peter, 2026-12-06 18:12 UTC), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Repositories**: paths carry their repository as prefix: `etalii.adp/`, `etalii.adp.ide.plicea/`, `etalii.adp.ide.plicea.site/`, `etalii.adp.site/`, `.github/`. Each repository gets its own pull request on a branch named as the feature (or the session's `claude/` branch); a task is ticked here only once its pull request has merged.

**Tests**: no new test suites; the experiment's own suites run in its Build (FR-019), and the website's address check runs in the website's Build and Publish (FR-008, FR-009).

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup (principles and records)

- [ ] T001 [P] Write the principles of the code repository in `etalii.adp/.specify/memory/repositories/etalii.adp.ide.plicea.md` at 1.0.0, from the rules in the experiment's README ("How the code is written", the storage boundary of spec 096, the tool contract of the architecture review: tool folders import only host, kit, contract), and that its specifications live in etalii.adp
- [ ] T002 [P] Write the principles of the website repository in `etalii.adp/.specify/memory/repositories/etalii.adp.ide.plicea.site.md` at 1.0.0: it holds no Plicea code, builds Plicea from `etalii.adp.ide.plicea`'s `develop`, its documentation follows ADP's web documentation rules (no commits, screenshots only as illustration)
- [ ] T003 Amend `etalii.adp/.specify/memory/constitution.md` through `/speckit-constitution` (MINOR): the preamble names Plicea, the hosted host, with its two repositories; Structure and Naming lists both principles files; Sync Impact Report updated (depends on T001, T002)
- [ ] T004 [P] Update `etalii.adp/docs/new-repository.md`: `etalii.adp.ide.plicea.site` serves GitHub Pages with the `plicea.net` domain, so two repositories now have a Pages site
- [ ] T005 [P] Write the standard files of `etalii.adp.ide.plicea.site/` per `etalii.adp/docs/new-repository.md`: `README.md` with the Build badge (spec 001 contract badge.md), `CLAUDE.md` (copy of eclipse's shape, website-only rule, PR-only delivery), `LICENSE` (Apache-2.0, `Copyright © Peter Vrenken 2026`), `.gitattributes` (`*.sh` LF), `.gitignore` (`.claude/settings.local.json`, `plicea/`, `site/`, `node_modules/`)

---

## Phase 2: Foundational (the move, blocks every story)

**Purpose**: one cut-over per contracts/cut-over.md; nothing in Phase 3 on can publish before T010 has merged.

- [ ] T006 Tell every thread with work on `etalii.adp/hosts/_experiments/hosted/` the cut-over time through the coordinator, and list each open PR touching that folder (cut-over steps 1 and 2)
- [ ] T007 Wait until every listed PR has merged, or record it in `etalii.adp/specs/103-plicea-website/record.md` as "to carry", with its number and head SHA (FR-023)
- [ ] T008 Name the cut-over commit (etalii.adp `develop` head) in `etalii.adp/specs/103-plicea-website/record.md` (data model: "Cut-over commit: SHA, time")
- [ ] T009 Produce the moved history: fresh clone of etalii.adp at the cut-over SHA, `git filter-repo --subdirectory-filter hosts/_experiments/hosted`, check `git log --follow src/splash/splash.ts` reaches commits before the cut-over date (SC-006)
- [ ] T010 Merge that history into a branch of `etalii.adp.ide.plicea/` (`--allow-unrelated-histories` if the repository has a first commit) and add in the same PR: `CLAUDE.md`, `LICENSE`, `.gitattributes` (`*.sh` LF, the experiment's own `.gitattributes` rules kept), `.gitignore`, the Build badge at the top of `README.md`, and a README note that PR numbers in older commit messages refer to etalii.adp (depends on T009)
- [ ] T011 Write `etalii.adp.ide.plicea/.github/workflows/build.yml` per contracts/publish-workflow.md: `terminology`, the `hosted-experiment` matrix (unit, program 1, program 2, pages 1, pages 2) and `hosted-large` copied from `etalii.adp/.github/workflows/build.yml` with `working-directory` removed and `measured` paths without the `hosts/_experiments/hosted/` prefix; open the PR with T010 and merge only when every job is green (FR-019, SC-006)
- [ ] T012 In `etalii.adp/`, one removal PR: `hosts/_experiments/hosted/` reduced to a `README.md` naming `etalii-adp/etalii.adp.ide.plicea`; the `hosted-experiment` and `hosted-large` jobs and their comments removed from `.github/workflows/build.yml`; `NOT_TEXT` removed from `.github/scripts/cld-grammar-check.py`; links into the folder in `docs/` and `README.md` pointed at the new repository; the PR description shows `git log <cut-over SHA>..origin/develop -- hosts/_experiments/hosted` empty (FR-020, depends on T011 merged)
- [ ] T013 In `etalii.adp.site/.github/workflows/deploy.yml`, check out `etalii-adp/etalii.adp.ide.plicea` (its `develop`, whole repository) in place of the sparse checkout of etalii.adp, with the build and copy steps' paths adjusted; after merge, start `deploy` and check `https://etalii.net/adp/experiment/hosting/` and `https://etalii.net/adp/` load (FR-022, depends on T011 merged)
- [ ] T014 Carry each PR recorded as "to carry" in T007 into `etalii.adp.ide.plicea/` (its diff with the folder prefix removed), and tell its thread (FR-023)

**Checkpoint**: Plicea's code lives only in `etalii.adp.ide.plicea`, its checks are green there, etalii.net still serves it.

---

## Phase 3: User Story 1 - A visitor opens plicea.net and lands on the splash page (P1) 🎯 MVP

**Goal**: plicea.net serves Plicea's splash page over HTTPS from `etalii.adp.ide.plicea.site`.

**Independent Test**: open `https://plicea.net/` and `http://plicea.net/` in a fresh browser; both end on the splash page over HTTPS.

- [ ] T015 [US1] Write `etalii.adp.ide.plicea.site/assemble.mjs`: copies `plicea/dist/` to `site/`, adds `docs/` and `404.html`, refuses when a website file would overwrite one of Plicea's, writes `site/version.json` with both commit SHAs and the time (data model: Publication)
- [ ] T016 [US1] Write `etalii.adp.ide.plicea.site/404.html` (Plicea's name and tagline, link to `/`, Plicea's colour tokens from `/common/css/tokens.css`, both themes) and a placeholder `etalii.adp.ide.plicea.site/docs/index.html` so the address check passes before Phase 5
- [ ] T017 [US1] Write `etalii.adp.ide.plicea.site/.github/workflows/publish.yml` per contracts/publish-workflow.md (push to `develop`, `workflow_dispatch`; checkout of both repositories, `npm ci` and `npm run check` in `plicea/`, `node assemble.mjs`, the address check of contracts/site-layout.md on `site/`, `upload-pages-artifact`, `deploy-pages`; permissions, `concurrency: pages`) (FR-005, FR-007, FR-008)
- [ ] T018 [US1] Write `etalii.adp.ide.plicea.site/.github/workflows/build.yml`: `terminology` and `website` (the publish steps up to the address check, no upload) on pull requests, `develop` and dispatch (FR-009)
- [ ] T019 [US1] Ask Peter, as a card, for the owner steps of research R6 on `etalii.adp.ide.plicea.site`: Pages source "GitHub Actions", custom domain `plicea.net`, the A, AAAA and `www` CNAME records at the registrar, the domain verified for etalii-adp, then "Enforce HTTPS" (FR-001 to FR-003)
- [ ] T020 [US1] In `etalii.adp.ide.plicea/src/index.html` (and `src/splash/` if the link is drawn there), add a "Docs" link to `docs/index.html` beside Sign In (FR-010)
- [ ] T021 [US1] Run quickstart.md steps 4 and 5 for `/`, `http://` and `www.`; record the result in `etalii.adp/specs/103-plicea-website/record.md`

**Checkpoint**: US1 works on its own: plicea.net shows the splash page.

---

## Phase 4: User Story 2 - A visitor tries the IDE and the administration portal (P1)

**Goal**: `/login/`, `/ide/`, `/admin/` and the other pages work at plicea.net and their links stay there.

**Independent Test**: from `https://plicea.net/`, sign in, open the example project in `/ide/`, open a document, open `/admin/`; no page fails, no link leads to the old address.

- [ ] T022 [US2] In `etalii.adp.ide.plicea/workspace/deployment.ts`, set `PUBLISHED_SHARED_VIEW` to `https://plicea.net/collaborate/` and update the README sentence that names the old address; keep `APP_ID` in `src/storage/collaborate/channel.ts` unchanged (research R7)
- [ ] T023 [US2] Search `etalii.adp.ide.plicea/src/` and `workspace/` for links to `etalii.net/adp/experiment/hosting`; change each link (not identifiers or schema `$id`s) so it stays relative or names plicea.net (FR-013)
- [ ] T024 [US2] Walk sign-in, IDE, a tool, administration, projects, wizard and collaborate on plicea.net in a browser, reload at `/ide/` with a project open, and record the result in `etalii.adp/specs/103-plicea-website/record.md` (SC-002)

---

## Phase 5: User Story 3 - A visitor reads the documentation at /docs (P2)

**Goal**: `/docs/` explains Plicea to the people who use it.

**Independent Test**: open `https://plicea.net/docs/`, follow every link, every page opens.

- [ ] T025 [P] [US3] Write `etalii.adp.ide.plicea.site/docs/index.html` (start page linking every topic) and a shared style `etalii.adp.ide.plicea.site/docs/docs.css` on Plicea's tokens, both themes (FR-014)
- [ ] T026 [P] [US3] Write `etalii.adp.ide.plicea.site/docs/getting-started/index.html`: what Plicea is, splash, sign-in, opening the example project, that the website's data lives in the browser (FR-015)
- [ ] T027 [P] [US3] Write `etalii.adp.ide.plicea.site/docs/tools/index.html`: the tools Plicea offers, by kind (diagram, designer, editor) as ADP's terminology defines them (FR-015, FR-016)
- [ ] T028 [P] [US3] Write `etalii.adp.ide.plicea.site/docs/ide/index.html` (Explorer, levels, document area, toolbox, Settings) and `etalii.adp.ide.plicea.site/docs/admin/index.html` (the administration portal as the showcase shows it) (FR-015)
- [ ] T029 [US3] Add a link checker to the `website` job of `etalii.adp.ide.plicea.site/.github/workflows/build.yml` and to `publish.yml`: every `href` in `site/docs/` resolves inside `site/` or is an absolute https link (FR-014, edge cases)
- [ ] T030 [US3] Check the docs against ADP's web documentation rules (no commits, screenshots only as illustration, terminology job green) and run SC-005's onboarding check; record it in `etalii.adp/specs/103-plicea-website/record.md`

---

## Phase 6: User Story 4 - A change to Plicea reaches plicea.net by itself (P2)

**Goal**: a merge into either repository's `develop` is live within 30 minutes with nothing started by hand.

**Independent Test**: merge a visible change into `etalii.adp.ide.plicea`, wait, check plicea.net shows it.

- [ ] T031 [US4] Add to `etalii.adp.ide.plicea.site/.github/workflows/publish.yml` a `schedule` every 15 minutes whose first step reads `https://plicea.net/version.json` and `etalii.adp.ide.plicea`'s `develop` head and ends the run with success when the Plicea commit is unchanged (FR-006, research R5)
- [ ] T032 [US4] Check a failed build publishes nothing: a manual run on a branch of `etalii.adp.ide.plicea.site` without `docs/index.html` stops before `deploy-pages`, and plicea.net keeps its `version.json` (FR-007, SC-004)
- [ ] T033 [US4] Merge a visible text change into `etalii.adp.ide.plicea` and time its arrival on plicea.net (SC-003); record it in `etalii.adp/specs/103-plicea-website/record.md`

---

## Phase 7: Polish & Cross-Cutting

- [ ] T034 [P] Add a row for each new repository's Build to `.github/profile/README.md` and `etalii.adp.site/src/data/builds.ts` (new-repository.md, "A row in both build tables")
- [ ] T035 [P] Update project memory and the coordinator's briefs: Plicea's code is in `etalii.adp.ide.plicea`, the website in `etalii.adp.ide.plicea.site`, specs stay in etalii.adp (cut-over step 7)
- [ ] T036 Run quickstart.md end to end and close the record in `etalii.adp/specs/103-plicea-website/record.md`; tick these tasks only for merged PRs

---

## Dependencies & Execution Order

- Phase 1: T001, T002, T004, T005 in parallel; T003 after T001 and T002.
- Phase 2: T006 → T007 → T008 → T009 → T010 with T011 (one PR) → T012 and T013 in parallel → T014.
- US1 (Phase 3) needs T010/T011 merged (it builds from `etalii.adp.ide.plicea`) and T005; T019 is Peter's and can be asked as soon as T017 is up.
- US2 needs US1's publication. US3 can be written in parallel with US1 and US2 (it only needs T015 to be assembled). US4 needs US1.
- Polish last; T034 can go right after T010 and T005.

## Parallel Opportunities

- T001, T002, T004, T005 (different files and repositories).
- T025 to T028 (one documentation page each).
- T012 and T013 (different repositories), after T011 merged.

## Implementation Strategy

1. **MVP**: Phases 1 and 2, then US1: plicea.net shows Plicea's splash page, built from its own repository.
2. Then US2 (the whole experiment usable at plicea.net), US3 (documentation), US4 (publication without hands).
3. Each phase is its own pull request per repository; ticks here follow merges, batched into one etalii.adp PR where several merged together.
