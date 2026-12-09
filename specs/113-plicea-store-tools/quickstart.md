# Quickstart: checking spec 113 in etalii.adp.ide.plicea

**Feature**: `113-plicea-store-tools` | **Plan**: [plan.md](plan.md)

Run in a clone of etalii.adp.ide.plicea with etalii.adp beside it (`../etalii.adp`), after `npm ci`. Commands are the same in PowerShell on Fractal (`C:\git\adp\etalii.adp.ide.plicea`).

## 1. The structure (SC-001, SC-002, FR-004, FR-019)

```
npm run check
node test/unit/run.mjs checks
```

Expected: both pass; `checks.layers.json` has no `git-store` group; `src/core/git/` holds only `port.ts`, `browser/`, `program/` and `diff/`; no file under `src/core/client/` imports `src/tools/base/`, and no file under `src/tools/base/` imports `src/core/client/common/ide/` or `src/core/service/`.

## 2. Taking either tool away (SC-003, FR-022 to FR-024)

```
npm run test:tools
```

Expected: every tool, `git-storage` and `collaborate` included, can be taken away by removing its folder; taking either away takes no other tool with it (the tools that share keep working and share nothing).

By hand, once: delete `src/tools/base/git-storage/`, `npm run build`, start the program (`npm run application`), open a project: no Git window, no Git entries in the title bar, no error. Delete `src/tools/base/collaborate/` instead: no Collaborate entry anywhere, the tools that share still open and edit their documents, no error. Restore with `git checkout -- src/tools/base`.

## 3. Never offered in the hierarchy (SC-007, FR-008)

```
node test/unit/run.mjs kinds
node test/e2e/run.mjs 'wizard|accepts'
```

Expected: neither tool is in the catalogue's kinds, the wizard, the Toolbox, New or Accepted Tools; a project item whose kind is `git-storage` is refused in words.

## 4. Nothing a person sees changes (SC-004, SC-006)

```
node test/unit/run.mjs
node test/e2e/run.mjs 'git|commit|history|blame|branches|shelf|conflicts|collaborate'
```

Expected: every test passes, and the unit test count is not lower than before. The full page and program suites run in the pull request's checks (eight parts). The build prints the size of the login, projects and wizard pages: none larger than on `develop` before the feature.
