# Quickstart: Checking Spec 116

All commands from the root of an etalii.adp.ide.plicea clone, after `npm ci`. Long runs on the Mac mini or in the pull request's checks.

1. **The boundary holds** (parts A to G): `npm run check` passes; `node test/unit/run.mjs boundary` shows the two deliberate refusals; `scripts/checks.boundary.json` lists only what the current part has not yet removed, and nothing at the end of part G.
2. **Faces are declared** (B, F): `node test/unit/run.mjs tool-interface` passes; removing `ide-collaboration` from a sharing tool's dependencies makes it fail on that tool's service side.
3. **Nothing changed for people and agents**: `npm run test:tools`, then the page walks `node test/e2e/run.mjs 'git,collaborate,admin,settings,agent'` pass as on `develop`.
4. **git-storage on its faces** (E): in the program, commit, push, update, shelve and resolve a conflict on an example clone; in the online version, a step that needs processes is refused with one row in Problems.
5. **Packages are checked** (H): `node test/unit/run.mjs packages` refuses a package that asks for `ide-hierarchy` above the offered major, one that imports a missing export, and one without `dependencies`; the same package with fitting ranges loads.
6. **Built-in tools as packages** (I): `npm run build`, then `dist/tools/index.json` lists every loadable kind; starting the program and opening each example loads only the packages of the kinds opened (network tab of the page); `npm run test:tools` passes on the packaged path.
