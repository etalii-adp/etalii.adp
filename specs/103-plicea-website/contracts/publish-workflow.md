# Contract: the workflows of etalii.adp.ide.plicea

## Build (`.github/workflows/build.yml`)

Follows etalii.adp `specs/001-ci-and-badges/contracts/build-workflow.md`: name `Build`, on `pull_request` into `develop`, `push` to `develop`, `workflow_dispatch`; every job on `ubuntu-latest`.

| Job | What it runs | Source |
| --- | --- | --- |
| `terminology` (PRs) | the organization's vocabulary check against etalii.adp's glossary | spec 001 contract |
| `hosted-experiment (unit, program 1, program 2, pages 1, pages 2)` | exactly the matrix of etalii.adp's `build.yml` today, with `working-directory` removed (root) | FR-019 |
| `hosted-large` | as today, its `measured` paths without the `hosts/_experiments/hosted/` prefix | FR-019 |

## Publish (`.github/workflows/publish.yml`)

- Triggers: `push` to `develop`; `workflow_dispatch`. Not on pull requests (FR-009 is met by Build's `npm run check`).
- Permissions: `contents: read`, `pages: write`, `id-token: write`; `concurrency: pages`, a newer run cancels an older pending one.
- Steps: checkout; setup Node 24; `npm ci`; `npm run check`; the address check of site-layout.md; `actions/upload-pages-artifact` with `path: dist`; job `deploy` with `environment: github-pages` running `actions/deploy-pages`.
- A failing step stops the run before `deploy-pages`, so the previous publication stays (FR-007).
- Action versions pinned as in the organization's other workflows.
