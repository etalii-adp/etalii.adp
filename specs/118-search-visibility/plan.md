# Implementation Plan: Search Visibility of akmeon.net, etalii.net and plicea.net

**Branch**: `claude/project-thread-mzlv8n` (a cloud session's branch; the feature's name is `118-search-visibility`) | **Date**: 2026-12-15 | **Spec**: [search-visibility.spec.md](search-visibility.spec.md)

**Input**: The specification, approved with the proposal by Peter on 2026-12-15 ("Do indeed apply 1 to 6, but also apply the indexnow key on all sites"). Made against `develop` of etalii.adp.ide.akmeon, etalii.adp.ide.akmeon.site, etalii.adp.site and etalii.adp.ide.plicea.site of 2026-12-15.

## Summary

Four repositories, one pull request each. Akmeon's pages gain search titles and descriptions, JSON-LD, related tools, further reading and a list of the tools a language specifies, all from two site-owned data files and one module of plain functions. The three publishers each serve an IndexNow key at their host's root, refuse to publish without it, and announce the sitemap's addresses after each deployment with the same small script. etalii.net's forwarding pages lose `noindex`.

| Part | Repository | What it does | Requirements |
| --- | --- | --- | --- |
| A | etalii.adp.ide.akmeon | `src/data/search.ts` (search title and description per origin), `src/data/further-reading.ts` (3 to 5 links per origin), `src/lib/structured-data.ts` (JSON-LD builders); `ToolPage.astro` uses them and lists related tools; `PageTitle.astro` adds the `BreadcrumbList`; the language start page says what the language is, carries a `DefinedTerm` and lists the tools specified in it; the splash carries the `WebSite`; `scripts/assemble-root.mjs` refuses structured data that is not JSON and a tool page without a `SoftwareApplication`; `tests/search.test.ts` holds the data to FR-006, FR-007 and FR-018 | FR-004 to FR-019, FR-025 to FR-027 |
| B | etalii.adp.ide.akmeon.site | Key file at the root, copied by `assemble.mjs` like `CNAME` and required; `indexnow.mjs`; an `indexnow` job after `deploy` | FR-020 to FR-023 |
| C | etalii.adp.site | `redirectPage` without `noindex`; `assemble.mjs` refuses a forwarding page that says `noindex` and a root without one key file, and writes `forwarded.txt`; `indexnow.mjs`; an `indexnow` job after `deploy`, with the input `forwarded` that also announces every former address | FR-001 to FR-003, FR-020 to FR-024 |
| D | etalii.adp.ide.plicea.site | Key file among the files the repository adds to the pages (`OWN`), required by `assemble.mjs`; `indexnow.mjs`; an `indexnow` job after `deploy` | FR-020 to FR-023 |

## Technical Context

- Starlight replaces its document title when a page's `head` holds a `title` element, so the heading keeps the tool's name (FR-005).
- JSON-LD is written with `<script is:inline type="application/ld+json">`, `<` escaped, so Astro neither bundles nor breaks it.
- Related tools are those sharing a focus area, most shared first, then by name, at most five (FR-014); no new data.
- Further reading links are Wikipedia articles, each opened and answered 200 on 2026-12-15 (FR-018).
- IndexNow: one key per host (etalii.net keeps `1e1e9e9c68fa249da8ce4de1abe7a1e5`), sent to `api.indexnow.org` with `keyLocation` on the same host; the script waits for the deployed key file and sitemap, follows a sitemap index, sends at most 10,000 addresses a request, and reports a failure as a warning (FR-023).

## Constitution Check

- etalii.adp.ide.akmeon, II Sourced, Never Retyped: the search texts and further reading are site-owned editorial data, as `agent-guides.ts` and `example-exports.ts` are; nothing under `sources/` changes. III Truthful: the structured data states only what the page shows (FR-013), and the hosts named are those where the tool is usable. VI Simplicity: two data files, one module of functions, no dependency.
- etalii.adp.ide.akmeon.site and etalii.adp.ide.plicea.site: no page lives there; the key file is part of the publication, like `CNAME`.
- etalii.adp.site: the forwarding pages stay generated from Akmeon's build, never typed.
