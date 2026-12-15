# Tasks: Search Visibility of akmeon.net, etalii.net and plicea.net

**Input**: [search-visibility.spec.md](search-visibility.spec.md) (approved by Peter, 2026-12-15 12:32 UTC), [plan.md](plan.md)

**Repositories**: paths carry their repository as prefix. Each repository gets its own pull request on the session's `claude/` branch; a task is ticked here only once its pull request has merged.

## Phase 1: etalii.net forwards (US2)

- [ ] T001 [US2] Remove `noindex` from `redirectPage` in `etalii.adp.site/assemble.mjs`; refuse a forwarding page under `/adp/` that says `noindex` (FR-001, FR-003, SC-003)

## Phase 2: Search titles, structured data and links on akmeon.net (US1, US3)

- [ ] T002 [P] [US1] `etalii.adp.ide.akmeon/src/data/search.ts`: search title and description for the seven tools of FR-006 (FR-004, FR-006, FR-007)
- [ ] T003 [P] [US3] `etalii.adp.ide.akmeon/src/data/further-reading.ts`: three to five links for the same seven tools (FR-017, FR-018)
- [ ] T004 [P] [US1] `etalii.adp.ide.akmeon/src/lib/structured-data.ts`: `breadcrumbList`, `softwareApplication`, `definedTerm`, `webSite`, `jsonLdText` (FR-009 to FR-013)
- [ ] T005 [US1] [US3] `etalii.adp.ide.akmeon/src/components/catalogue/ToolPage.astro`: search title and description, `SoftwareApplication`, Further reading after Background without repeating its links, Related tools (FR-005, FR-010, FR-014, FR-017, FR-019)
- [ ] T006 [US1] `etalii.adp.ide.akmeon/src/components/PageTitle.astro`: the breadcrumb trail as `BreadcrumbList` (FR-009)
- [ ] T007 [US1] [US3] `etalii.adp.ide.akmeon/src/pages/[language]/index.astro`: a description that says what the language is, `DefinedTerm`, the tools specified in it (FR-008, FR-011, FR-016)
- [ ] T008 [US1] `etalii.adp.ide.akmeon/src/pages/index.astro`: `WebSite` (FR-012)
- [ ] T009 `etalii.adp.ide.akmeon/scripts/assemble-root.mjs`: refuse structured data that is not JSON and a tool page without a `SoftwareApplication`; `tests/search.test.ts` for FR-006, FR-007, FR-018 (SC-001, SC-002)

## Phase 3: IndexNow on the three sites (US4)

- [ ] T010 [P] [US4] `etalii.adp.site`: `indexnow.mjs`, `forwarded.txt` from `assemble.mjs`, a root that holds one key file, and the `indexnow` job of `.github/workflows/deploy.yml` with the input `forwarded` (FR-020 to FR-024)
- [ ] T011 [P] [US4] `etalii.adp.ide.akmeon.site`: key file, copied and required by `assemble.mjs`; `indexnow.mjs`; the `indexnow` job of `.github/workflows/publish.yml` (FR-020 to FR-023)
- [ ] T012 [P] [US4] `etalii.adp.ide.plicea.site`: key file in `OWN`, required by `assemble.mjs`; `indexnow.mjs`; the `indexnow` job of `.github/workflows/publish.yml` (FR-020 to FR-023)

## Phase 4: After publication

- [ ] T013 Run etalii.adp.site's `deploy` by hand once with `forwarded` set, and read the `indexnow` job of each site's next publication for a 200 or 202 (SC-004)
- [ ] T014 Record the pull requests and the outcome in `etalii.adp/specs/118-search-visibility/record.md`
