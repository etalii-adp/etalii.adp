# Quickstart: OpenMath Designer

1. `npm run generate`, then `node test/unit/run.mjs src/tools/external/science-math-openmath/tests/<file>` for each test file; `src/tools/libraries/library-math/tests/math-meaning.test.ts` and `math-notation.test.ts` for the library parts.
2. Round trip: every example object of the 39 official CDs reads, turns into an edit tree and back to an equal object, and saves byte for byte (SC-001, SC-004).
3. `npm run application` (or the pages): open Atlas Platform, Science, the OpenMath sheet; type `\defint`, Tab through its places; New Step; Make Definition; Show Tree; Export.
4. Page walks: `node test/e2e/run.mjs 'openmath:'`.
5. Screenshot: `node docs/screenshots/capture.mjs` entry for the tool, both themes.
