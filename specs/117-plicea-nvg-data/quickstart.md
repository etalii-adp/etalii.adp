# Quickstart: validating spec 117

Run from `etalii.adp.ide.plicea` on `develop` with every part merged. Long runs go on the Mac mini or in a pull request's checks. On Fractal, in PowerShell, under `C:\git\adp\etalii.adp.ide.plicea`.

## 1. Checks and unit tests

```powershell
npm run check
node test/unit/run.mjs nvg
node test/unit/run.mjs kinds-formerly
node test/unit/run.mjs entry-keys
npm run test:tools
```

Expected: all pass; `removable.mjs` removes `data-gis-nvg` and `library-mil-sym` and Plicea still builds, map views with GeoJSON only.

## 2. Findings match xmllint (SC-001)

For each file in `src/tools/adp-users/data-gis-nvg/tests/fixtures/`, compare the tool's findings with:

```powershell
xmllint --noout --schema src/tools/adp-users/data-gis-nvg/schemas/2.0.2/nvg.2.0.xsd <file>
```

The unit test `nvg-xsd.test.ts` does this against recorded `xmllint` output.

## 3. In the program (`npm run application`, or the online version)

1. Open the Atlas Platform example. Under Data analysis, Map data, open "Outage response": it opens on its Map with its symbols; Problems shows nothing for it (US1, US7, FR-037).
2. In Text, change `<point` to `<pont`: within a second Problems shows an error at that line; choose it, and Text shows that line (US2).
3. In the Properties, NVG version shows 2.0.2; read `map-data/.adp`: the entry holds `nvg: 2.0.2` (US3).
4. Change the base layer to OpenTopoMap; reopen: it is kept, and the entry holds `base: opentopomap` (US5).
5. Draw a point with a 2525D symbol, move it, Undo; `git diff` shows only that element's lines (US4, SC-006).
6. Ask the agent to add a circle of 500 m around a place; it appears; a call with latitude 95 is refused naming `latitude` (US6).
7. Share the item with a second browser; move different elements in both at once: both kept (US6).
8. Open the map view "Outages", add the overlay as a layer, filter `symbolName CONTAINS 'incident'`, draw into it (US9).
9. Open a project whose `.adp` names `adp/data-geojson`: it opens without problems; after a change the entry says `adp/data-gis-geojson` (US8).

## 4. Measures

`record.md` gets SC-002 (time to findings on 1,000 elements), SC-004 (5,000 elements), SC-005 (first page bytes and first draw against `develop` before part D), SC-009, and the new-user pass of SC-007.
