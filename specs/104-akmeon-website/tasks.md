# Tasks: Akmeon, the ADP Documentation as Its Own Website at akmeon.net

**Input**: [akmeon-website.spec.md](akmeon-website.spec.md) (approved by Peter, 2026-12-06 19:49 UTC, with the schema amendment), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Repositories**: paths carry their repository as prefix: `etalii.adp/`, `etalii.adp.site/`, `etalii.adp.ide.akmeon/`, `etalii.adp.ide.akmeon.site/`, `etalii.adp.ide.vscode/`, `etalii.adp.ide.notion/`, `etalii.adp.ide.intellij/`, `etalii.adp.ide.standalone/`, `etalii.adp.ide.plicea/`, `.github/`. Each repository gets its own pull request on the feature's branch (or the session's `claude/` branch); a task is ticked here only once its pull request has merged.

**Tests**: no new suites; the site's existing checks move with it (FR-017), the publish workflows check the required pages and the redirects (FR-008), etalii.adp's validator gains the old-address alias test (FR-036).

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup (principles and records)

- [ ] T001 [P] Move `etalii.adp/.specify/memory/repositories/etalii.adp.site.md` to `etalii.adp.ide.akmeon.md` (title Akmeon, akmeon.net, publication by akmeon.site; MAJOR bump of that file's version) (FR-020)
- [ ] T002 [P] Write `etalii.adp/.specify/memory/repositories/etalii.adp.ide.akmeon.site.md` at 1.0.0 from `etalii.adp.ide.plicea.site.md`: no site code, every address answers, version.json, 15-minute poll
- [ ] T003 [P] Write a new `etalii.adp/.specify/memory/repositories/etalii.adp.site.md` at 2.0.0: the etalii.net publisher; one principles page; redirects and schemas generated from akmeon's build, never typed; Notion add-ons and Plicea's showcase
- [ ] T004 Amend `etalii.adp/.specify/memory/constitution.md` through `/speckit-constitution` (MINOR): Akmeon's two repositories, the principles files, the schema address (depends on T001 to T003)
- [ ] T005 [P] Update `etalii.adp/docs/new-repository.md` (a third Pages pair) and etalii.adp's `CLAUDE.md` list of repositories specified here
- [ ] T006 [P] Write the standard files of `etalii.adp.ide.akmeon.site/` per `docs/new-repository.md`: `README.md` with Build badge, `CLAUDE.md`, `LICENSE` (Apache-2.0, `Copyright © Peter Vrenken 2026`), `.gitattributes`, `.gitignore`, `CNAME` (`akmeon.net`)

---

## Phase 2: Foundational (the cut-over, blocks every story)

- [ ] T007 Tell, through the coordinator, every thread and routine that writes to `etalii.adp.site` (refresh, nightly docs check, catalogue sync, upkeep, open PRs) the cut-over time (contracts/cut-over.md step 2)
- [ ] T008 List the open PRs of `etalii.adp.site`; record each in `etalii.adp/specs/104-akmeon-website/record.md` as merged or "to carry" with its head SHA; disable `refresh.yml` and `catalogue-sync.yml` there (step 3)
- [ ] T009 Name the cut-over commit (`etalii.adp.site` `develop` head) in `record.md` (step 4)
- [ ] T010 Merge `etalii.adp.site`'s full history at the cut-over commit into `etalii.adp.ide.akmeon/` `develop` with `--allow-unrelated-histories` (R1); first PR with every Build job green; `git log -- astro.config.mjs` reaches 2026-09-26 (SC-005)

---

## Phase 3: User Story 1 - akmeon.net shows the documentation (P1)

- [ ] T011 [US1] Re-root the site in `etalii.adp.ide.akmeon/`: `astro.config.mjs` (`site` akmeon.net, `base` `/`, `outDir` `dist`), every `/adp/` address in `src/`, `scripts/`, `tests/`, `procedures/`, `linkinator.config.json`, `root/` handling in `scripts/assemble-root.mjs` (R2); `npm run build`, `npm test`, `npm run check` green
- [ ] T012 [US1] Start page at `/` from `src/content/docs/about.mdx`; `/about/` → `/` in `src/data/redirects.ts`; retire the `/` → `/adp/about/` redirect (FR-011)
- [ ] T013 [US1] Name the site Akmeon: Starlight title, `Logo.astro`, sharing card, start page hero and first lines (FR-012, FR-013, R3); `README.md`, `CLAUDE.md` of `etalii.adp.ide.akmeon/` say Akmeon, akmeon.net and where it is published
- [ ] T014 [US1] Schemas served at `/<language>/schema/<version>/<file>` whatever prefix their `$id` names, in `etalii.adp.ide.akmeon/src/pages/[language]/schema/[version]/[file].ts` and `scripts/reference/check.ts` (R6)
- [ ] T015 [US1] [P] `etalii.adp.ide.akmeon.site/assemble.mjs`: required pages of contracts/site-layout.md, `version.json`, `CNAME`; refuse a missing page
- [ ] T016 [US1] `etalii.adp.ide.akmeon.site/.github/workflows/build.yml` and `publish.yml` per contracts/publish-workflows.md (R4)
- [ ] T017 [US1] Peter's owner steps on both akmeon repositories (R9): settings, ruleset, Pages source, custom domain, organization verification, HTTPS; then the first publication answers every akmeon.net address (quickstart 2)

## Phase 4: User Story 4 - work goes on in akmeon (P2)

- [ ] T018 [US4] Peter: the refresh App on `etalii.adp.ide.akmeon` and its secrets (R9); re-enable `refresh.yml` and `catalogue-sync.yml` there; one run of each procedure opens and merges its PR in akmeon (SC-005)
- [ ] T019 [US4] Carry the PRs recorded "to carry" in T008 to akmeon; close them in `etalii.adp.site` with a link
- [ ] T020 [US4] [P] Update the briefs: project memory, the nightly docs check routine and the upkeep routine name `etalii.adp.ide.akmeon` (through the coordinator)

## Phase 5: User Stories 2 and 5 - etalii.net (P1)

- [ ] T021 [US5] `etalii.adp.site/principles/index.html`: the principles page from Peter's guidance (Appendix A), both themes, phone width, links to akmeon.net and plicea.net (FR-027 to FR-031); wording settled with Peter in its PR
- [ ] T022 [US2] `etalii.adp.site/assemble.mjs`: from akmeon's build write a redirect page per page and per akmeon redirect, the schemas, `404.html`, `version.json`; add principles, Notion add-ons and Plicea's showcase (R5, contracts/site-layout.md)
- [ ] T023 [US2] `etalii.adp.site/.github/workflows/build.yml` and `deploy.yml` per contracts/publish-workflows.md; remove the site's source and its other workflows; `README.md` and `CLAUDE.md` describe the etalii.net publisher and name akmeon (FR-019); merge only after T017 (cut-over step 7)
- [ ] T024 [US2] [P] Links to documentation pages in `README.md`, `CLAUDE.md` and `docs/` of every repository, and in `.github/profile/README.md`, name akmeon.net; build rows for the two akmeon repositories (FR-026); a link to Plicea's start page names plicea.net (FR-032)

## Phase 6: Stage B - the schemas (FR-033 to FR-038)

- [ ] T025 In `etalii.adp/`: rewrite the schema addresses to `https://akmeon.net/` in `specifications/`, `definitions/`, `docs/`, `.github/scripts/` (R7); old address as alias in `validate-examples.py`, one kept example per language; a sentence per specification naming both addresses; a guard search; every check green (depends on T017)
- [ ] T026 In `etalii.adp.ide.akmeon/`: `npm run reference:refresh -- <language>` for every language (contracts/schema-move.md step 2)
- [ ] T027 [P] `etalii.adp.ide.vscode/`: `npm run sync-definitions`, own fixtures and docs; `-- --check` and tests green; `CHANGELOG.md` line only if users see it
- [ ] T028 [P] `etalii.adp.ide.notion/`: the three sync scripts and their `--check`; tests green
- [ ] T029 [P] `etalii.adp.ide.intellij/`: fixtures and docs; `./gradlew test` green
- [ ] T030 [P] `etalii.adp.ide.standalone/`: fixtures, examples and docs; the four gates on Peters-Mac-mini
- [ ] T031 [P] `etalii.adp.ide.plicea/` and any other repository the search finds: change or confirm none
- [ ] T032 SC-008 search over every repository's `develop`; record in `record.md`

## Phase 7: Polish

- [ ] T033 Run quickstart.md 1 to 10 and record the results in `record.md`; the onboarding check (SC-006) by a person new to ADP
- [ ] T034 Delete the merged branches; update project memory with the final state

## Dependencies

Phase 1 → Phase 2 → T011 to T017 → (Phase 4 ∥ Phase 5) → Phase 6 → Phase 7. T023 merges only after akmeon.net answers (T017). T025 needs akmeon.net serving the schemas (T014, T017). Host tasks T027 to T031 need T025 merged and run in parallel.
