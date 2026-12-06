# Research: Plicea website and source move (spec 103)

## R1. Where the experiment sits in the new repository

- **Decision**: the contents of `hosts/_experiments/hosted/` become the repository root.
- **Rationale**: the folder is self-contained (no import or path reaches outside it; checked with a search for `../../..`, `hosts/`, `specifications/` and `definitions/` on 2026-12-06), its `package.json`, `build.mjs` and tests already run from its own root, and every other host repository has its code at the root.
- **Alternatives**: a subfolder such as `app/` keeps room for other things, but nothing else is planned and every path in the tests, the workflows and `README.md` would grow a prefix.

## R2. Keeping the history

- **Decision**: `git filter-repo --subdirectory-filter hosts/_experiments/hosted` on a fresh clone of etalii.adp at the cut-over commit, then merge that history into `etalii.adp.ide.plicea`'s `develop` through a pull request (`--allow-unrelated-histories` if the new repository already has a first commit).
- **Rationale**: keeps every commit that touched the folder, with its author, date and message, rewritten to paths at the root, so `git log --follow` of a moved file shows its earlier commits (SC-006). Commit messages keep their PR numbers, which then refer to etalii.adp; the README says so.
- **Alternatives**: `git subtree split` gives the same history but is slower on 331 commits and keeps merge commits of unrelated work; a plain copy loses the history, which FR-018 refuses.

## R3. Cutting over without losing work

- **Decision**: one cut-over at a named etalii.adp commit, after a short freeze: the threads working on the experiment (admin portal, Atlas and tool settings, the rename, any other with an open PR touching the folder) are told the time beforehand; their open PRs merge or are listed to be carried; then the filter runs, and the removal PR in etalii.adp checks that no commit touched the folder after the cut-over commit before it merges.
- **Rationale**: two writable copies diverge within hours (the experiment had more than twenty merges on 2026-12-05 and 2026-12-06). A PR that misses the cut-over is carried by applying its diff (paths shortened) to a branch of the new repository.
- **Alternatives**: syncing both copies for a while; refused, it doubles every change and a sync conflict has no owner.

## R4. The documentation at /docs

- **Decision**: hand-written HTML pages under `docs/` of `etalii.adp.ide.plicea.site`, using Plicea's colour tokens and page style sheet from the built `dist/common/` (linked, not copied), with both themes; content taken from the user-facing parts of Plicea's `README.md`, written for users per ADP's web documentation rules. A `404.html` beside them.
- **Rationale**: Peter put the website in its own repository (2026-12-06 18:12 UTC), so what exists only for the website lives there; linking Plicea's built style keeps one look without a copy; no new dependency (Principle V); a handful of pages does not need a static-site generator.
- **Alternatives**: Markdown rendered at build time (a new dependency and a second styling path); Astro like etalii.adp.site (a second build system in the repository).

## R5. Publishing to GitHub Pages

- **Decision**: `publish.yml` in `etalii.adp.ide.plicea.site`, with the Pages source set to "GitHub Actions". Triggers: push to its `develop`, `workflow_dispatch`, and a schedule every 15 minutes that first compares `etalii.adp.ide.plicea`'s `develop` head with the commit of the last publication (kept as `version.json` in the published site) and stops when they are equal. Steps: checkout of both repositories, `npm ci` and `npm run check` in Plicea's, `node assemble.mjs` (Plicea's `dist/` + `docs/` + `404.html` + `version.json`), the address check, `actions/upload-pages-artifact`, `actions/deploy-pages`. The full test suites run in Plicea's Build on its pull requests, not again here.
- **Rationale**: Pages from a workflow can publish any folder; a failed step means no deployment, so the last publication stays (FR-007). The schedule meets FR-006's 30 minutes without a cross-repository token; a push-triggered dispatch from `etalii.adp.ide.plicea` would need a secret that only Peter can create, and can be added later to make it immediate.
- **Alternatives**: a `repository_dispatch` from Plicea's Build on `develop` (needs a token with write access to the site repository); publishing from `etalii.adp.ide.plicea` itself (Peter chose a separate website repository).
- **Alternatives**: a `gh-pages` branch (a second history to keep clean); publishing from Build (couples the checks of a pull request to deployment).

## R6. The custom domain

- **Decision**: custom domain `plicea.net` set in the Pages settings of `etalii.adp.ide.plicea.site` (a workflow-published site ignores a `CNAME` file); apex A records 185.199.108.153, .109.153, .110.153, .111.153 and AAAA 2606:50c0:8000::153 to 8003::153; `www` CNAME to `etalii-adp.github.io`; domain verified for the organization; "Enforce HTTPS" once the certificate is issued. These are Peter's steps (registrar and organization owner).
- **Rationale**: GitHub's documented setup; verification stops another account claiming the domain (FR-003); GitHub redirects `www` and HTTP itself (FR-002).

## R7. Links that name the old address

- **Decision**: `workspace/deployment.ts` `PUBLISHED_SHARED_VIEW` becomes `https://plicea.net/collaborate/`; the splash page's "About" link to `https://etalii.net/adp/about/` stays (it is ADP's site, not Plicea's); `APP_ID = 'etalii.net/adp/collaborate'` in `src/storage/collaborate/channel.ts` stays, because it is the protocol name peers match on and changing it would split collaborations between versions; the `$id`s of the tool schemas stay (identifiers, not links).
- **Rationale**: FR-013 asks that links stay on plicea.net; identifiers are not links.

## R8. etalii.net after the move

- **Decision**: etalii.adp.site's `deploy.yml` checks out `etalii-adp/etalii.adp.ide.plicea` (whole repository, its `develop`) in place of a sparse checkout of etalii.adp, and builds it the same way; addresses unchanged.
- **Rationale**: FR-022; the smallest change to a working deploy. Whether `/adp/experiment/hosting` later redirects to plicea.net is a separate decision (spec assumption).
