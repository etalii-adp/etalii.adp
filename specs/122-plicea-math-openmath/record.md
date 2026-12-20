# Record: OpenMath Designer (spec 122)

The designer was built in Plicea [PR 372](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/372) (merged 2026-12-20) as `src/tools/external/science-math-openmath`, with its OpenMath meaning and notation in the shared library tool `library-math`. Its catalogue entry is Akmeon [PR 44](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/44) and the Notion Tools row `openmath/math-notation`.

## Success criteria

| Criterion | Where it stands |
| --- | --- |
| SC-001 | Every example object of the carried dictionaries is read and written back as it was (`tests/openmath-notation.test.ts`); the carried files are held to their checksums (`tests/openmath-dictionaries.test.ts`). Validation against the OpenMath schema after an edit is not tested. |
| SC-002 | Not shown by a page walk yet (T018). |
| SC-003 | Not measured. |
| SC-004 | Every symbol of the official dictionaries has a form of its own (`tests/openmath-notation.test.ts`). |
| SC-005 | Left to Peter's own trial. |
| SC-006 | The Atlas Platform example "Losses on a feeder" was written through the agent's functions alone, and `tests/openmath-agent.test.ts` builds a derivation the same way. |
| SC-007 | Two participants changing different cards at once both keep their changes (`tests/with-collaborate/openmath-collaborate.test.ts`); the five-minute run is not done. |
| SC-008 | Not tried against GAP. |

## Differences from the spec, and what is left

- The content dictionaries live in the tool's `format/cd/` (the tool folder admits no `cd/` of its own), with the official 39 plus five experimental ones the notations use (`combinat1`, `prog1`, `moreerrors`, `setname2`, `mathmlkeys`) and Plicea's own `plicea_sheet1`.
- The client mirrors the MathML Designer's client; the shared controller moves to `library-math` once both tools have settled.
- Left for a later change (open tasks): ambiguity marks (T012); hover on symbols and variables, the Properties show a symbol's meaning instead (T013); SVG and PNG export and Show Tree (T015, the views Popcorn and OpenMath stand in for the tree); a symbol picker of the same arity in the Properties (T017); the page walks (T018); a screenshot in the light theme (T025).
