# Implementation Plan: Akmeon, the ADP Documentation as Its Own Website at akmeon.net

**Branch**: `features/104-akmeon-website` (this plan on `claude/project-thread-nbo0tk`) | **Date**: 2026-12-06 | **Spec**: [akmeon-website.spec.md](akmeon-website.spec.md)

**Input**: Feature specification from `specs/104-akmeon-website/akmeon-website.spec.md`, approved by Peter on 2026-12-06 (card "Approve spec 104", 19:49 UTC), amended the same minute with his "json schemas also need to be moved" (FR-033 to FR-038).

## Summary

Spec 103 moved one folder; this feature moves a whole repository and then the address of every JSON Schema. It runs in two stages.

**Stage A, the site.** At a named commit of `etalii.adp.site`'s `develop`, its whole history goes into `etalii.adp.ide.akmeon` (R1), where the site is changed to live at the root of `https://akmeon.net` instead of under `/adp` (R2) and named Akmeon (FR-012, FR-013). `etalii.adp.ide.akmeon.site` publishes it the way `etalii.adp.ide.plicea.site` publishes Plicea (R4). `etalii.adp.site` is then reduced to the publisher of etalii.net (R5): the new principles page at `/adp/`, one redirect page for every page that moved (generated from akmeon's own build, so there is no second copy of the page list), the schemas at their old addresses, the Notion add-ons and Plicea's showcase.

**Stage B, the schemas.** Once akmeon.net serves every schema at `/<language>/schema/<version>/<file>` (Stage A already does, R6), etalii.adp changes every `$id` and every reference from `https://etalii.net/adp/` to `https://akmeon.net/`, and teaches its validator the old address as an alias (R7). The hosts then follow by refreshing their copies and changing their own fixtures, one pull request each (R8). The old addresses keep serving the schemas throughout, so no document anywhere stops validating at any moment.

## Technical Context

**Language/Version**: TypeScript and Node 24 (the site: Astro 5 with Starlight, as today), Python 3 (etalii.adp's checks), GitHub Actions YAML; plain HTML for the principles page.

**Primary Dependencies**: none new. The site's own (Astro, Starlight, Playwright, linkinator); `actions/upload-pages-artifact` and `actions/deploy-pages`, as plicea.site uses them.

**Storage**: N/A.

**Testing**: the site's existing checks unchanged in kind (`npm run build`, `npm test`, `npm run check` with the page checks in shards, `check:reference`, the refresh checks), now in `etalii.adp.ide.akmeon`; a page-presence and redirect check in both publish workflows (contracts/publish-workflows.md); etalii.adp's `validate-examples.py` with an alias test for the old address; each host's existing validation and fixture tests.

**Target Platform**: GitHub Pages: `etalii.adp.ide.akmeon.site` with the custom domain `akmeon.net`; `etalii.adp.site` keeps `etalii.net`.

**Project Type**: static website plus its content procedures.

**Performance Goals**: SC-001 start page within 3 s; SC-004 merged change live within 30 minutes (15-minute polling, R4).

**Constraints**: history kept (FR-016); one source of each page (no copy on etalii.net, R5); schemas reachable at both addresses during and after Stage B (FR-023, FR-036); refresh procedures never write to two repositories (edge case); standalone's full gates run on Peters-Mac-mini (project rule).

**Scale/Scope**: about 34 MB and ~960 occurrences of `/adp` in the site's source, scripts and tests; about 3,300 files naming an etalii.net schema address in six repositories (etalii.adp ~2,330, the site ~500, vscode ~230, standalone ~230, intellij 25, notion 4).

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
| --- | --- | --- |
| I. One Source of Truth | The site has one source after the cut-over (`etalii.adp.ide.akmeon`); etalii.net's redirect pages are generated from it, not kept (R5); the schemas' source stays in etalii.adp | Pass |
| II. Implementable from the Document Alone | Each language specification states its schema address and the older one (FR-037) | Pass |
| III. Precise Normative Language | The spec uses RFC 2119 key words | Pass |
| IV. Versioned Specifications | The `$id` change keeps every version number (FR-035): only the address changes, never what a schema accepts; each specification's change log records it (R7) | Pass, recorded |
| V. Simplicity | No new dependency; the principles page is one HTML file; publication by GitHub's own Pages actions | Pass |
| VI. No Rider Warnings in C# | Standalone changes data files only (fixtures) | N/A |
| Structure and Naming | Every reference to the old address is changed in the same stage (FR-034), guarded by a search in the check (SC-008) | Pass |
| Development Workflow | Both new repositories get Build per spec 001; constitution lists the hosts; `docs/new-repository.md` gains the third Pages pair | Pass |
| Repository principles | `etalii.adp.site.md` describes the documentation site: it becomes `etalii.adp.ide.akmeon.md` (FR-020); a new `etalii.adp.site.md` for the etalii.net publisher and a new `etalii.adp.ide.akmeon.site.md` modelled on plicea.site's | Pass, written here |
| etalii.adp.site principles (today's) | "Sourced, never retyped": unchanged in akmeon; the redirect pages are generated, not typed | Pass |

## Project Structure

### Documentation (this feature)

```text
specs/104-akmeon-website/
├── akmeon-website.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── site-layout.md         # what akmeon.net and etalii.net answer, address by address
│   ├── publish-workflows.md   # Build and publish of akmeon, akmeon.site and etalii.adp.site
│   ├── cut-over.md            # the order of Stage A across repositories, threads and routines
│   └── schema-move.md         # the order of Stage B across repositories
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code

```text
etalii.adp.ide.akmeon/                       # = etalii.adp.site's history at the cut-over commit
├── astro.config.mjs                         # site https://akmeon.net, base /, outDir dist (R2)
├── src/ scripts/ tests/ procedures/ sources/  # every /adp/ address rewritten to the root; Akmeon in title and header
├── src/content/docs/index.mdx               # the start page (was about.mdx), /about/ redirects to /
├── README.md  CLAUDE.md                     # Akmeon, akmeon.net, the publication in akmeon.site
└── .github/workflows/                       # build, page-checks, refresh, refresh-checks, catalogue-sync, auto-assign; no deploy

etalii.adp.ide.akmeon.site/                  # publishes akmeon.net, no site code
├── README.md  CLAUDE.md  LICENSE  .gitattributes  .gitignore  CNAME
├── assemble.mjs                             # checks the required pages, writes version.json
└── .github/workflows/{build.yml, publish.yml}

etalii.adp.site/                             # publishes etalii.net only, after the cut-over
├── principles/index.html                    # becomes /adp/ (FR-027 to FR-031)
├── root/                                    # /, robots.txt, the domain verification file (kept)
├── assemble.mjs                             # redirect pages + schemas from akmeon's build, principles, add-ons, Plicea
├── README.md  CLAUDE.md
└── .github/workflows/{build.yml, deploy.yml}   # deploy keeps its name: etalii.adp.ide.notion starts it

etalii.adp/
├── specifications/*/                        # $id and references to https://akmeon.net/ (Stage B)
├── definitions/  docs/                      # references
├── .github/scripts/validate-examples.py     # old address as alias
├── docs/new-repository.md  .specify/memory/{constitution.md, repositories/*.md}
etalii.adp.ide.vscode/ .notion/ .intellij/ .standalone/   # copies refreshed, own fixtures changed (Stage B)
.github/profile/README.md                    # build rows for the two new repositories
```

**Structure Decision**: the documentation site keeps its form and moves whole (R1, R2); what differs between akmeon.net and etalii.net is decided at publication, from one build (R5).

## Phases (for /speckit-tasks)

1. **Prepare**: principles files and constitution in etalii.adp; announce the cut-over to the threads and routines on the site (refresh, nightly docs check, catalogue sync, upkeep) and collect open PRs of `etalii.adp.site` (contracts/cut-over.md steps 1 to 3).
2. **Move (Stage A)**: bring `etalii.adp.site`'s history into `etalii.adp.ide.akmeon` at the cut-over commit; first PR green with every Build job (SC-005).
3. **Re-root and rename**: base `/`, akmeon.net addresses, Akmeon in title, header, sharing card and start page; schemas served at `/<language>/schema/...` whatever prefix their `$id` names (R6).
4. **Publish akmeon.net**: `etalii.adp.ide.akmeon.site` standard files, Build, `assemble.mjs`, `publish.yml` with the 15-minute poll; Peter's domain steps.
5. **Reduce etalii.adp.site**: remove the site's source, add the principles page and the etalii.net assembly (redirects, schemas, add-ons, Plicea), deploy on its changes, by hand, from Notion, and every 15 minutes when akmeon or Plicea moved.
6. **Links (FR-026)**: README, CLAUDE.md and docs links to documentation pages across the repositories, and the build-table rows.
7. **Schemas in etalii.adp (Stage B)**: `$id`s and references, the alias in the validator, the specifications' notes (FR-033 to FR-038); then refresh akmeon's reference.
8. **Schemas in the hosts**: vscode, notion, intellij, standalone, Plicea if any, one PR each; SC-008 search.
9. **Check**: quickstart.

## Complexity Tracking

No violations.
