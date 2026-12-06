# Quickstart: checking spec 104

Prerequisites: Stage A and B PRs merged; Peter's owner steps done (research R9).

1. **History** (SC-005): in a clone of `etalii.adp.ide.akmeon`, `git log --oneline -- astro.config.mjs` reaches 2026-09-26.
2. **akmeon.net** (SC-001, SC-002): in a fresh browser open `http://akmeon.net/`, `https://www.akmeon.net/`, `/docs/`, `/tools/`, `/disl/`, `/nothing`; each answers as contracts/site-layout.md says, over HTTPS, titled Akmeon. `https://akmeon.net/version.json` names both commits.
3. **Old addresses** (SC-003): take 50 paths from akmeon's build; for each, `https://etalii.net/adp/<path>?x=1` ends on `https://akmeon.net/<path>?x=1`.
4. **Schemas** (SC-003, FR-033): `curl` each schema at `https://akmeon.net/<language>/schema/<version>/<file>` and at `https://etalii.net/adp/...`; both return JSON with the same bytes; the current versions' `$id` names akmeon.net.
5. **Principles page** (SC-007): `https://etalii.net/adp/` and `https://etalii.net/` show it; its links open akmeon.net and plicea.net.
6. **etalii.net otherwise** (FR-024): `/adp/experiment/hosting/` and `/adp-notion/` load.
7. **Freshness** (SC-004): merge a visible change into akmeon; akmeon.net shows it within 30 minutes; a manual publish run on a branch that removes `docs/index.html` stops before deployment.
8. **Procedures** (SC-005): start `refresh` by hand in akmeon; its PR opens there and merges by itself.
9. **Hosts** (FR-036, FR-038, SC-008): each host opens a document that names the old schema address and one that names the new; both open and save unchanged. The search of contracts/schema-move.md step 4 is clean.
10. **Onboarding** (SC-006): a person new to ADP, sent to an old link, says within 10 seconds where they are.
