# Contract: the workflows

## Build of `etalii.adp.ide.plicea` (`.github/workflows/build.yml`)

Follows etalii.adp `specs/001-ci-and-badges/contracts/build-workflow.md`: name `Build`, on `pull_request` into `develop`, `push` to `develop`, `workflow_dispatch`; every job on `ubuntu-latest`.

| Job | What it runs | Source |
| --- | --- | --- |
| `terminology` (PRs) | the organization's vocabulary check against etalii.adp's glossary | spec 001 contract |
| `hosted-experiment (unit, program 1, program 2, pages 1, pages 2)` | exactly the matrix of etalii.adp's `build.yml` today, with `working-directory` removed (root) | FR-019 |
| `hosted-large` | as today, its `measured` paths without the `hosts/_experiments/hosted/` prefix | FR-019 |

## Build of `etalii.adp.ide.plicea.site` (`.github/workflows/build.yml`)

Same triggers and runner. Jobs: `terminology` (PRs); `website`, which runs the build steps of Publish below up to and including the address check, without uploading or deploying (FR-009).

## Publish of `etalii.adp.ide.plicea.site` (`.github/workflows/publish.yml`)

- Triggers: `push` to `develop`; `workflow_dispatch`; `schedule` every 15 minutes.
- On the schedule only: read `version.json` of the live site and `etalii.adp.ide.plicea`'s `develop` head; stop with success when the Plicea commit is the same (FR-006).
- Permissions: `contents: read`, `pages: write`, `id-token: write`; `concurrency: pages`, a newer run cancels an older pending one.
- Steps: checkout of `etalii.adp.ide.plicea.site`; checkout of `etalii-adp/etalii.adp.ide.plicea` at `develop` into `plicea/`; setup Node 24; `npm ci` and `npm run check` in `plicea/`; `node assemble.mjs` writes `site/` from `plicea/dist/`, `docs/`, `404.html` and `version.json` (both commit SHAs, the time); the address check of site-layout.md on `site/`; `actions/upload-pages-artifact` with `path: site`; job `deploy` with `environment: github-pages` running `actions/deploy-pages`.
- A failing step stops the run before `deploy-pages`, so the previous publication stays (FR-007).
- `assemble.mjs` refuses to overwrite a file of Plicea's `dist/` with one of the website (a `docs/` or `404.html` in Plicea would be an error), so the two never silently shadow each other.
- Action versions pinned as in the organization's other workflows.
