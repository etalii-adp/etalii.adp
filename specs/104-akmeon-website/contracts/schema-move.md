# Contract: the order of Stage B

Precondition: akmeon.net serves `/<language>/schema/<version>/<file>` for every schema (R6), and etalii.net serves the old addresses (R5).

1. etalii.adp: one PR (R7). `$id`, `$ref`, `$schema` and links to `https://akmeon.net/...`; validator alias; one kept example per language with the old address; specification notes; search guard. Versions unchanged.
2. etalii.adp.ide.akmeon: `npm run reference:refresh -- <language>` for every language, so the reference pages show the new `$id` (a refresh PR).
3. Hosts, in any order, each one PR: vscode (`npm run sync-definitions`, own fixtures, `-- --check` green), notion (sync scripts, `--check` green), intellij (fixtures, `./gradlew test`), standalone (fixtures and examples; four gates on Peters-Mac-mini), plicea (search; change if any).
4. SC-008: a search over all repositories' `develop` finds the old schema address only in the kept examples.
