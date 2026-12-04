# Quickstart: checking the map documents in a real workspace

How to see that the feature works, end to end, once its tasks are done. Each scenario names the success criteria it shows. The commands are for PowerShell on Windows, in a clone of etalii.adp at `C:\git\adp\etalii.adp`; on macOS and Linux only the paths differ. The shapes of the files and the errors are in [contracts/map-documents.md](contracts/map-documents.md).

## What is needed

- Node.js 22 or newer, and git 2.38 or newer, on the `PATH`.
- A clone of etalii.adp.

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm ci
npm run check
```

## 1. Each map document opens in its tool, as in the showcase (SC-001)

```powershell
node test/e2e/maps-same.mjs
```

- It starts the program on a clone of each example, opens each of the eleven map and GeoJSON documents there and in the showcase, and compares what the document area draws.
- It names each document it compared and reports no difference.

By hand: `npm run workspace -- examples/smart-charging-strategy`, sign in, and open "Charging options" and "Charging value chain"; then the same on `examples/atlas-platform` with "Grid map" and "Transformers". Each opens in its tool, and none as text.

## 2. A change is in the file, and only there (SC-002, SC-003)

```powershell
node test/e2e/maps.mjs
```

- For each of the four kinds it makes the changes the showcase offers, and after each reads the file and asks git: the file holds the change within a second, `git status` names that file alone, and `git diff` shows the lines of the element that changed.
- It stops the program, starts it again, and finds the changes in the documents.
- Undo takes each change back, and the clone is as it was.

By hand, in the clone the program runs on: change the colour of a layer of "Loaded transformers", then

```powershell
git status --short
git diff
```

shows `data-analysis/maps/loaded-transformers.gmap` alone, with one line removed and one added.

## 3. A map view finds its data (SC-001, FR-009)

Part of `maps.mjs`: a map view draws every layer while the level that holds its data was never opened, the Properties of a layer offer the GeoJSON documents of the project, and a value changed in the data shows on the open map.

## 4. A change from outside shows, and a broken file is an error (SC-004, SC-005)

```powershell
node test/e2e/maps.mjs "from outside"
node test/e2e/maps.mjs "cannot read"
```

- The first changes a map's file ten times as a terminal would and times how long the open map takes to show each: within two seconds in at least nine, and never more than five.
- The second leaves a file empty, then cut short, then as JSON that is not a map: each is a row in the Problems within two seconds that names the file and what is wrong, the tool shows no document and writes nothing, "Open as Text" opens the file, and saving the text as it was takes the row away and draws the map again.

## 5. Everything else is as it was (SC-006)

```powershell
npm test
node test/e2e/record.mjs dist test/out/after.json
node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json
```

- `npm test` passes: the unit tests, the tests on the program and the walks of the showcase.
- `diff.mjs` reports no difference with the stable state of the showcase.
- A document of any other kind, such as "Outage report" under "API schemas", still opens as text in a real workspace.

These are run on Linux by the Build workflow, and once on Windows, with the results written down in `record.md`.
