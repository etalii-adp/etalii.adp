# Data Model: Plicea website and source move (spec 103)

No stored data. The entities are what the workflows and the cut-over work with.

| Entity | Fields | Rules |
| --- | --- | --- |
| Cut-over commit | etalii.adp commit SHA, time | Named in the move PR and in the removal PR; no commit after it touches `hosts/_experiments/hosted/` (contract cut-over.md) |
| Moved history | the commits that touched the folder, paths rewritten to the root | Every moved file's `git log` reaches back past the cut-over (SC-006) |
| Publication | `etalii.adp.ide.plicea` and `etalii.adp.ide.plicea.site` commit SHAs, run id, time (`version.json`) | Only from `develop` or a manual run; replaces the previous one only when every step passed (FR-007) |
| Address | path, page file in `dist/`, title | The set in contracts/site-layout.md; each checked to exist before deployment (FR-008) |
| Documentation page | path under `/docs/`, title, links | Linked from `/docs/index.html`; links inside plicea.net resolve (FR-014) |
| Carried PR | etalii.adp PR number, its diff, new branch in plicea | Exists only for a PR open at the cut-over that did not merge before it (FR-023) |
