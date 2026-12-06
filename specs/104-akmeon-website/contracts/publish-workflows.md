# Contract: the workflows

| Repository | Workflow | Runs on | Does | Publishes |
| --- | --- | --- | --- | --- |
| etalii.adp.ide.akmeon | `Build` (as etalii.adp.site's today, minus nothing) | PR, push to `develop` | `check`, `page-checks` shards, `terminology`, `complete` | nothing |
| etalii.adp.ide.akmeon | `refresh`, `refresh-checks`, `catalogue-sync` | as today | open and merge refresh PRs in akmeon | nothing |
| etalii.adp.ide.akmeon.site | `Build` | PR, push to `develop` | checkout akmeon `develop`, `npm ci`, `npm run build`, `check:links`, `assemble.mjs` | nothing |
| etalii.adp.ide.akmeon.site | `publish` | push to `develop`, `workflow_dispatch`, cron `*/15` (skips when `version.json`'s akmeon commit is akmeon's head) | as Build, then `deploy-pages` | akmeon.net |
| etalii.adp.site | `Build` | PR, push to `develop` | as deploy, without deploying; checks the principles page's links and that every redirect leads to a page of the akmeon build | nothing |
| etalii.adp.site | `deploy` (name kept) | push to `develop`, `workflow_dispatch` (Notion), cron `*/15` (skips when akmeon and plicea heads equal those in `/adp/version.json`) | build akmeon, generate redirects and schemas, add principles, Notion add-ons, Plicea | etalii.net |

Every step that fails stops the run before `deploy-pages` (FR-007). No workflow holds a token that writes to another repository, except Notion's existing `SITE_DEPLOY_TOKEN` dispatch, unchanged.
