# Record of spec 104: Akmeon website

What was done for each step of [contracts/cut-over.md](contracts/cut-over.md) and [contracts/schema-move.md](contracts/schema-move.md), on 6 December 2026.

## The move of the documentation

| Step | What happened |
| --- | --- |
| Cut-over commit (T009) | `etalii.adp.site` `develop` at `e23495352858d6324514193259cba9dc90791cb0` |
| Open pull requests of `etalii.adp.site` (T008, T019) | None open at the cut-over; nothing to carry. `refresh.yml` and `catalogue-sync.yml` left the repository with its source in [site PR 442](https://github.com/etalii-adp/etalii.adp.site/pull/442) |
| History in akmeon (T010) | Merged into `etalii.adp.ide.akmeon` as `b5adec0` (`--allow-unrelated-histories`); `git log -- astro.config.mjs` reaches 2026-09-26 (SC-005) |
| Re-rooted site, Akmeon name, schema route (T011 to T014) | [akmeon PR 1](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/1), merged with every Build job green |
| Publisher of akmeon.net (T006, T015, T016) | [akmeon.site PR 1](https://github.com/etalii-adp/etalii.adp.ide.akmeon.site/pull/1). The build needs Chromium for its Mermaid diagrams; the workflows install it |
| Owner steps (T017) | Peter: `github-pages` environment allows `develop`, custom domain akmeon.net, default branch `develop`, DNS; first Publish run green 2026-12-06 21:26 UTC; Peter confirmed akmeon.net shows the documentation |
| etalii.net (T021 to T023) | [site PR 442](https://github.com/etalii-adp/etalii.adp.site/pull/442), merged 21:36 UTC after Peter's confirmation; deploy green. The `etalii.adp.site` ruleset requires only `complete` |

## The move of the schemas

| Step | What happened |
| --- | --- |
| etalii.adp (T025) | [PR 1067](https://github.com/etalii-adp/etalii.adp/pull/1067): 2,315 files name `https://akmeon.net/`; the former address read as the same schema; one kept example per language (none for DED, whose documents name no schema); a guard in `validate-examples.py` |
| Akmeon's reference (T026) | [akmeon PR 2](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/2): every snapshot refreshed; the newest version of an address is served there whichever host its `$id` names |
| VS Code (T027) | [vscode PR 152](https://github.com/etalii-adp/etalii.adp.ide.vscode/pull/152): `definitions/` synced. `fixtures/` and `examples/` keep the former address until their next sync |
| Notion (T028) | [notion PR 13](https://github.com/etalii-adp/etalii.adp.ide.notion/pull/13): the specification copy synced. Test examples keep the former address until their next sync |
| IntelliJ (T029) | Done: [PR 41](https://github.com/etalii-adp/etalii.adp.ide.intellij/pull/41) took the FBL 0.8 corpus at `76c6db5`, where it changed only in the address. The FBL 0.1 corpus needed FBL 0.2 to 0.28 in IntelliJ's library, which [spec 108](../108-intellij-fbl-current/record.md) built (IntelliJ PRs 43 to 56, superseding [PR 42](https://github.com/etalii-adp/etalii.adp.ide.intellij/pull/42)); the whole corpus is copied at etalii.adp `93afc64a` and every test passes but the one fixture of issue 810 (SC-005) |
| Standalone (T030) | Done on 2026-12-07 at etalii.adp `76c6db5`: [PR 859](https://github.com/etalii-adp/etalii.adp.ide.standalone/pull/859) re-bundled the 26 definitions that changed only in the address and the four DISL test definitions. [PR 860](https://github.com/etalii-adp/etalii.adp.ide.standalone/pull/860) covered the other seven definitions, the two designers, the FBL conformance corpus and the bindings the modules embed. Kept as they were, with only their address changed: `w3c-turtle-grammar.fbl`, at FBL 0.9, since its FBL 0.16 version needs selectors and regular expression flags the library does not read yet; and the dependency graph module's binding, since etalii.adp's copy dropped `empty: remove` on a node's link, which the module's link fixes rely on. The re-copy found three stale `knowledge-equivalence` fixtures, corrected in etalii.adp [PR 1098](https://github.com/etalii-adp/etalii.adp/pull/1098). CI ran the four gates |
| Desktop | Not in the plan; its `atd` looks embedded schemas up by `$id`, so etalii.adp's `descriptions` job failed after PR 1067. Fixed in its own thread |
| Plicea and the other repositories (T031) | None names a schema address |

## Links and follow-ups

| Step | What happened |
| --- | --- |
| Links (T024) | Every repository's `README.md`, `CLAUDE.md` and `docs/` name akmeon.net and plicea.net: etalii.adp PRs 1070 and 1072, IntelliJ 39, VS Code 153, Notion 14, Plicea 10, Plicea site 4, Eclipse 9, Claude 3, ThinkRail 2, .github 14 and 15 (profile rows for both akmeon repositories) |
| Start page | Akmeon's start page tells what ADP is and where Akmeon fits (akmeon PR 3), points to the organisation's profile instead of listing repositories (akmeon PR 4), and lists Plicea as the ninth host with an illustration for Service management (akmeon PR 6, glossary in etalii.adp PR 1071) |

## The search over every repository (T032, SC-008)

Searched every repository's `develop` on 2026-12-07 for `etalii.net/adp/<language>/schema` and for the moved pages (`/about`, `/docs`, `/tools`, `/reference`, `/research`, `/catalogue`, `/experiment`).

| Repository | Schema addresses | Page addresses | Verdict |
| --- | --- | --- | --- |
| etalii.adp | 30 files | 23 files | The kept examples (one per language), the notes in each specification on the former address, and specifications of earlier features, which record history. Clean |
| etalii.adp.ide.akmeon | 456 files | none | Snapshots of earlier reference versions, which keep the `$id` they were published with. Clean |
| etalii.adp.ide.vscode | 210 files | none | `fixtures/` and `examples/` copies; they move at their next sync (T027) |
| etalii.adp.ide.notion | 3 files | none | Test example copies; they move at their next sync (T028) |
| etalii.adp.ide.intellij | 25 files | none | `fbl/testdata/` checksummed copies (T029) |
| etalii.adp.ide.standalone | 226 files | none | Bundled definitions and fixtures (T030) |
| etalii.adp.ide.plicea | none | 3 files | The forward of the former showcase described, and a sample address in two unit tests. Clean |
| etalii.adp.site, akmeon.site, plicea.site, eclipse, claude, thinkrail, .github | none | none | Clean |

## The quickstart (T033)

| Step | Result |
| --- | --- |
| 1. History | `astro.config.mjs` reaches 2026-09-26 (`4aa8299`) |
| 2 to 6. akmeon.net, old addresses, schemas, principles page, etalii.net | Checked address by address on Fractal on 2026-12-07: akmeon.net's pages, the schemas at both addresses (same bytes), the principles page and etalii.net pass. Of 50 old addresses, 49 forwarded to their page with query and fragment kept; etalii.net/adp/about/ went to akmeon.net/ because etalii.net was last published before About became a page of its own. After etalii.net was published again the same day, it lands on akmeon.net/about/ with query and fragment, so all 50 pass. Without JavaScript the meta refresh drops the query, which is accepted |
| 7. Freshness | Akmeon PRs 3, 4 and 6 were live within minutes of their merge |
| 8. Procedures | The refresh App's secrets were added on 2026-12-07 (T018); the first run opened [akmeon PR 9](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/9) (IDE host states), which merged by itself |
| 9. Hosts | Standalone done (T030); IntelliJ done (T029, through spec 108) |
| 10. Onboarding | Waits on a person new to ADP |
