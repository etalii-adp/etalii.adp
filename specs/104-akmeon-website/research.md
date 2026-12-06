# Research: Akmeon website (spec 104)

## R1 - How the site's history moves

- **Decision**: Fetch `etalii.adp.site`'s full history at the cut-over commit into a clone of `etalii.adp.ide.akmeon`, merge it into `develop` with `--allow-unrelated-histories` (taking the site's `LICENSE`, which is the same licence), and open it as the repository's first pull request. No `git filter-repo`: the site is the whole repository, so every commit and path is kept as it is.
- **Rationale**: FR-016 asks for the history of every file; spec 103 needed `filter-repo` only because Plicea was a folder of etalii.adp. A merge of unrelated histories keeps akmeon's own first commit and needs no force-push to `develop`.
- **Alternatives**: renaming `etalii.adp.site` to `etalii.adp.ide.akmeon` (rejected: Peter created the akmeon repositories, and etalii.net still needs a publisher, R5); a squashed copy (rejected: loses history).

## R2 - The site at the root of akmeon.net

- **Decision**: `astro.config.mjs` gets `site: 'https://akmeon.net'`, `base: '/'` and `outDir: './dist'`; every literal `/adp/` address in `src/`, `scripts/`, `tests/`, `procedures/` and the content (about 960 places) is rewritten to the root in one commit, by a script whose output is reviewed, then by hand where an address is built from parts. `about.mdx` becomes the start page at `/`, and `/about/` joins `src/data/redirects.ts`. `scripts/assemble-root.mjs` no longer writes a root redirect into `/adp/`.
- **Rationale**: FR-010 and FR-011; keeping `/adp` under akmeon.net would put the family's old prefix on its new home.
- **Alternatives**: keep `base: '/adp'` and redirect `/` to `/adp/` (rejected: the addresses would not be those of FR-010).

## R3 - The name Akmeon

- **Decision**: Starlight `title: 'Akmeon'`; the header's logo text, the sharing card's `og:image:alt` and the start page's hero say Akmeon with "where every tool is forged for its task"; the start page's first paragraph says Akmeon is where ADP's tools and languages are documented. Page bodies keep ADP. The mark stays the ADP mark until Akmeon has its own.
- **Rationale**: FR-012, FR-013; Plicea did the same (etalii.adp PR 1055).

## R4 - Publishing akmeon.net

- **Decision**: As `etalii.adp.ide.plicea.site`: `publish.yml` runs on a push to `develop`, by hand and every 15 minutes; on the schedule it compares `etalii.adp.ide.akmeon`'s `develop` head with the commit in the live `https://akmeon.net/version.json` and stops when equal. It checks out akmeon, runs `npm ci`, `npm run build` and `npm run check:links`, runs `assemble.mjs` (required pages present, `version.json`, `CNAME`) and deploys. The page checks are not repeated: they ran on akmeon's pull request, and akmeon's `develop` ruleset requires them (FR-017).
- **Rationale**: FR-005 to FR-009; no cross-repository token (FR-006).
- **Alternatives**: a dispatch from akmeon on merge (rejected: needs a token that writes to another repository).

## R5 - What etalii.adp.site becomes

- **Decision**: After Stage A, `etalii.adp.site` holds the principles page, `root/`, `assemble.mjs`, `README.md`, `CLAUDE.md` and two workflows. Its `deploy.yml` (name kept, because `etalii.adp.ide.notion` starts it by that name) checks out and builds `etalii.adp.ide.akmeon` exactly as akmeon.site does, then writes the etalii.net tree: for every HTML page of that build at `<path>`, a redirect page at `/adp/<path>` to `https://akmeon.net/<path>` (canonical link, `meta refresh`, and a script that keeps the query and fragment); for every redirect page akmeon's build itself writes, the same, so no chain forms; every schema file at `/adp/<language>/schema/...`; a `404.html` that sends any other `/adp/...` address to akmeon.net the same way; then the principles page at `/adp/`, the Notion add-ons at `/adp-notion/` and Plicea's showcase at `/adp/experiment/hosting/` as today. It runs on its own changes, by hand, from Notion, and every 15 minutes when akmeon's or Plicea's `develop` moved.
- **Rationale**: FR-019, FR-022 to FR-025, FR-027; one source of every page (constitution I) and of the page list.
- **Alternatives**: a fixed list of redirects in etalii.adp.site (rejected: a second copy that goes stale); only a 404 redirect (rejected: answers with status 404 and not without scripts).

## R6 - Serving the schemas at akmeon.net before Stage B

- **Decision**: `src/pages/[language]/schema/[version]/[file].ts` accepts a `$id` under either `https://etalii.net/adp` or `https://akmeon.net` and serves the file at `/<language>/schema/<version>/<file>`. With base `/` that path is the akmeon.net address of FR-033, and etalii.net's copy (R5) is the old one.
- **Rationale**: lets Stage B change `$id`s in etalii.adp at any time after Stage A, without a moment where an address answers nothing.
- **Note**: reference snapshots of published versions are never rewritten (etalii.adp.site spec 002); a version whose snapshot predates Stage B keeps its old `$id` text and is served at both addresses. FR-033 applies to the schemas in etalii.adp's `develop`; this is recorded in each specification's change log (R7).

## R7 - Changing the schemas in etalii.adp

- **Decision**: One pull request rewrites `https://etalii.net/adp/` to `https://akmeon.net/` in every `$id`, `$ref`, `$schema` and link to a schema under `specifications/`, `definitions/` (including the schemas of designer types under `definitions/designers/*.schema.json`, which name `etalii.net/adp/definitions/...`), `docs/` and `.github/scripts/`; version numbers unchanged (FR-035). `validate-examples.py` maps the old address to the same schema, and keeps one example per language that names the old address, checked to validate (FR-036, FR-038). Each specification gains a sentence that names both addresses (FR-037). Checks: `validate-examples.py`, `atd-grammar.py --check`, the licence check, and a search that refuses the old schema address outside the kept examples (SC-008).
- **Rationale**: the schemas' source is etalii.adp (FR-021); everything else copies it.
- **Note**: the designer definition schemas are not served by the site today; their names move with the rest, and whether they are served is left as it is.

## R8 - The hosts

- **Decision**: After R7 merges, each host refreshes its copies with its own sync script (`npm run sync-definitions` in vscode; `sync-specifications.mjs`, `sync-examples.mjs` in notion) and rewrites the address in its own fixtures and documentation; standalone and intellij change their fixtures in place (their tests compare documents, so a fixture and its expected output change together). Code that compares a `$schema` string (none found in vscode and standalone at planning time; each PR searches again) accepts both addresses (FR-036). Standalone's full gates run on Peters-Mac-mini.
- **Rationale**: FR-034, FR-036, FR-038.

## R9 - Owner steps for Peter

Both repositories: `develop` default, merge commits only, auto-merge, delete head branches. `etalii.adp.ide.akmeon`: a `develop` ruleset requiring Build's `complete` and `refresh-checks` (as etalii.adp.site's ruleset 24683814); install the "ADP site refresh" GitHub App on it and set `REFRESH_APP_ID`, `REFRESH_APP_PRIVATE_KEY` and `NOTION_TOKEN` as repository secrets. `etalii.adp.ide.akmeon.site`: Pages source "GitHub Actions", custom domain `akmeon.net`, Enforce HTTPS; organization: verify `akmeon.net`. DNS: done by Peter on 2026-12-06.
