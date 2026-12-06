# Implementation Plan: Plicea, the Hosted Experiment as Its Own Website at plicea.net

**Branch**: `features/103-plicea-website` (this plan on `claude/project-thread-ne7a48`) | **Date**: 2026-12-06 | **Spec**: [plicea-website.spec.md](plicea-website.spec.md)

**Input**: Feature specification from `specs/103-plicea-website/plicea-website.spec.md`, approved by Peter on 2026-12-06 with the source moving to `etalii.adp.ide.plicea`.

## Summary

Move the hosted experiment (`etalii.adp/hosts/_experiments/hosted/`, 331 commits) to the root of the new repository `etalii.adp.ide.plicea` with its history, give that repository the organization's standard files and a Build workflow that runs every check the experiment has today, add a `/docs` section and a not-found page to the pages the experiment builds, and publish the built pages with GitHub Pages at `https://plicea.net` from a `publish` workflow on every change to `develop`. Then remove the folder from etalii.adp (leaving a README that names the new home), point etalii.adp.site's deploy at the new repository so `etalii.net/adp/experiment/hosting/` keeps working, and record the new host in etalii.adp's constitution and `docs/new-repository.md`.

The move is one cut-over at a named etalii.adp commit, announced to the threads working on the experiment beforehand (research R3), because two copies of the source that both take changes would diverge within hours.

## Technical Context

**Language/Version**: TypeScript and Node 24, as the experiment today (`package.json`, `.github/workflows/build.yml` of etalii.adp); GitHub Actions YAML.

**Primary Dependencies**: none new. The experiment's own (esbuild, Preact, buf, `@etalii/lark`, Playwright for tests); `git filter-repo` once, for the move; the official `actions/upload-pages-artifact` and `actions/deploy-pages` actions.

**Storage**: N/A (the published website uses the in-browser example data, the showcase).

**Testing**: the experiment's own suites, unchanged (`npm run check`, `test:unit`, `test:merge`, `test:workspace:1/2`, `test/e2e/run.mjs` in two shards, `test:looks`, `collaborate.mjs`, `many-files.mjs`), plus a page check of the five addresses and the not-found page in the publish workflow.

**Target Platform**: GitHub Pages with the custom domain `plicea.net`; GitHub-hosted `ubuntu-latest` runners.

**Project Type**: static web application (the experiment's pages) plus its Node program, as today.

**Performance Goals**: SC-001 splash page within 3 s; SC-003 merged change live within 30 minutes (the publish run takes about 3 minutes, the check and build; the tests run on the pull request before the merge).

**Constraints**: history kept (FR-018); no open work lost (FR-023); etalii.net publication unbroken (FR-022); no second copy of the source after the cut-over.

**Scale/Scope**: about 13 MB of source and examples, 331 commits; three repositories change (etalii.adp.ide.plicea, etalii.adp, etalii.adp.site) and the organization profile (`.github`).

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Result |
| --- | --- | --- |
| I. One Source of Truth | The experiment has one source after the cut-over (etalii.adp keeps only a README pointer); specs 096 to 103 stay in etalii.adp | Pass |
| II. Implementable from the Document Alone | No specification format changes | N/A |
| III. Precise Normative Language | The spec uses RFC 2119 key words | Pass |
| IV. Versioned Specifications | No specification changes | N/A |
| V. Simplicity | No new dependency: `/docs` is written as HTML pages in the experiment's existing page frame (R4), the publish workflow uses GitHub's own Pages actions | Pass |
| VI. No Rider Warnings in C# | No C# | N/A |
| Structure and Naming | Every reference to the moved folder in etalii.adp is updated in the removal PR (FR-020): `build.yml`, `cld-grammar-check.py`, links in docs | Pass |
| Development Workflow | The new repository gets `.github/workflows/build.yml` named Build per spec 001's contract; the constitution gains the host and `.specify/memory/repositories/etalii.adp.ide.plicea.md` (MINOR, through `/speckit-constitution`) | Pass |
| Repository principles | There is no `etalii.adp.ide.plicea.md` yet; it is written in this feature (T-phase 1) from the experiment's README rules ("How the code is written", the storage boundary, the tool contract) | Pass, created here |
| etalii.adp.site principles | The site's deploy changes only its source repository for `/adp/experiment/hosting`; its content procedures are untouched | Pass |

## Project Structure

### Documentation (this feature)

```text
specs/103-plicea-website/
├── plicea-website.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── site-layout.md       # the addresses plicea.net serves
│   ├── publish-workflow.md  # the publish workflow of etalii.adp.ide.plicea
│   └── cut-over.md          # the order of the move across repositories and threads
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks, after Peter approves this plan
```

### Source Code

```text
etalii.adp.ide.plicea/                 # repository root = the former hosts/_experiments/hosted/
├── README.md                          # the experiment's README, renamed Plicea, with the build badge
├── CLAUDE.md  LICENSE  .gitattributes  .gitignore
├── .github/workflows/
│   ├── build.yml                      # Build: terminology + the hosted-experiment matrix + hosted-large (moved from etalii.adp)
│   └── publish.yml                    # Pages: check, build, verify the addresses, deploy to plicea.net
├── src/
│   ├── index.html  splash/            # /         (gains a link to /docs)
│   ├── login/  admin/  ide/           # /login /admin /ide
│   ├── projects/ wizard/ collaborate/ offline/
│   ├── docs/                          # /docs     NEW: index.html and one page per topic
│   └── 404.html                       # NEW: not-found page naming Plicea
├── build.mjs                          # roots gain docs/*.html and 404.html
├── workspace/  test/  examples/  ...  # unchanged

etalii.adp/
├── hosts/_experiments/hosted/README.md   # only file left: "moved to etalii.adp.ide.plicea"
├── .github/workflows/build.yml           # hosted-experiment and hosted-large jobs removed
├── .github/scripts/cld-grammar-check.py  # NOT_TEXT path removed
├── docs/new-repository.md                # Pages: two repositories now serve a site
└── .specify/memory/{constitution.md, repositories/etalii.adp.ide.plicea.md}

etalii.adp.site/.github/workflows/deploy.yml   # checks out etalii.adp.ide.plicea for /adp/experiment/hosting
.github/profile/README.md, etalii.adp.site/src/data/builds.ts  # a row for the new repository's Build
```

**Structure Decision**: the experiment's folder becomes the repository root (R1). Everything the experiment builds stays where it is; only `src/docs/`, `src/404.html` and two workflows are new.

## Phases (for /speckit-tasks)

1. **Prepare** (no cut-over yet): principles file and constitution bump in etalii.adp; announce the cut-over to the threads on the experiment and collect their open PRs (contract `cut-over.md`, steps 1 to 3).
2. **Move**: at the named etalii.adp commit, filter the folder's history to the root, add the standard files, Build and README badge, and open the first PR into `etalii.adp.ide.plicea`'s `develop`; every check green (SC-006).
3. **Remove from etalii.adp**: the folder becomes its README, the jobs and references go, in one PR that names the cut-over commit (FR-020).
4. **Keep etalii.net working**: the site's deploy reads `etalii.adp.ide.plicea` (FR-022); build-table rows.
5. **Website**: `/docs` pages, the 404 page, the splash link to `/docs`, the shared-view link to plicea.net, and `publish.yml` (FR-005 to FR-017).
6. **Domain**: Peter's owner steps (DNS records, domain verification, Pages source "GitHub Actions" and custom domain, HTTPS), then the quickstart checks.

## Complexity Tracking

No violations.
