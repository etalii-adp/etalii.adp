# Data model: Akmeon website (spec 104)

| Entity | Fields | Rules |
| --- | --- | --- |
| Publication (akmeon.net) | akmeon commit, akmeon.site commit, time | Written to `/version.json`; a failed run writes none (FR-005, FR-007) |
| Publication (etalii.net) | etalii.adp.site commit, akmeon commit, plicea commit, notion commit, time | Written to `/adp/version.json` |
| Page | path at akmeon.net | One per HTML file of akmeon's build; old address `/adp/<path>` on etalii.net (FR-010, FR-022) |
| Redirect page | old address, new address | Generated, never typed; leads to a page, never to another redirect (R5) |
| Schema | language, version, file, `$id` | Served at `/<language>/schema/<version>/<file>` on akmeon.net and `/adp/...` on etalii.net, same bytes (FR-023, FR-033) |
| Principles page | one HTML file in etalii.adp.site | At `/adp/`; links akmeon.net and plicea.net (FR-027 to FR-031) |
