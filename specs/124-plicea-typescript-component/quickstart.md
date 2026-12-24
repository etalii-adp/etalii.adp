# Quickstart: validating spec 124

Run from `etalii.adp.ide.plicea` on `develop` with every part merged. Long runs go on the Mac mini or in a pull request's checks. On Fractal, in PowerShell, under `C:\git\adp\etalii.adp.ide.plicea`.

## 1. Checks and tests

```powershell
npm run check
node test/unit/run.mjs tool-worker
node test/unit/run.mjs folder-checks
node test/unit/run.mjs typescript-check
npm run test:tools
node test/e2e/run.mjs 'typescript component'
```

Expected: all pass, and `removable.mjs` takes away `component-tscript` and `library-typescript` with Plicea still building.

## 2. The same errors as the compiler by hand (SC-003)

`typescript-check` compares each component of the test set, with its packages installed, with what `tsc --noEmit` of the same version recorded for it. Imports of files that are no code are a set of their own (research R7).

## 3. Online version (SC-001, SC-002, SC-005, SC-006)

1. Open a project without a TypeScript component with the network panel open: no `worker.js` of `library-typescript` is fetched.
2. Open the Atlas Platform example, Components, Live outage map. Within 5 s its canvas says that it was checked, with no errors; the Problems holds one warning that names the packages without types.
3. In `types.ts`, change the type of `homesAffected` to `string`. Within 2 s the Problems lists errors in the files that use it. Choose one: the file opens there. Undo: they go.
4. Build is unavailable, with one line that says why.
5. Ask someone who has never used Plicea to do step 3, without help.

## 4. On a person's own computer (SC-004)

1. Open the same example in the program and press Build. The packages are installed, the output shows as it comes, and `dist` holds `index.js`, `index.d.ts` and `outage-map.css`.
2. Run `npm run build` in the component's folder by hand and compare `dist`.
3. Press Build and then Stop: no process of the build is left.
4. Break a type and press Build: it ends as failed, with the error listed once.
5. Repeat 1 and 2 on macOS and Linux.

## 5. New component, agent, collaboration

1. Add a TypeScript component from the Toolbox: no errors, and Build succeeds.
2. Ask the agent to break and repair it; it reports what `check` answers.
3. Join a collaboration as a guest: the guest's Problems follows the host's, and offers no Build.
4. In Settings, Tools, TypeScript component, switch the check off for the project: its findings go.
