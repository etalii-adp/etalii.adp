# Contract: The Rules the Checks Add

Each rule names the file and what it found, and fails `node checks.mjs` (and so `npm run check`).

| Rule | Refuses | Exceptions | Spec |
| --- | --- | --- | --- |
| Kind names | Outside `src/tools/<set>/<tool>/` and `src/tools/<set>/_lib/`: a kind name, tool name or type of a tool that is not a system tool, in quotes or in an import; a quoted ordinary word where it is compared with a kind, given as a kind or listed as accepted | Lines of `checks.names.json`, each with a file and a reason; generated `gen/` folders; the test set | FR-010 |
| System tools | A build where a kind of `SYSTEM` has no folder, or a tool says `system: true` and is not in `SYSTEM` | none | FR-002 |
| Gatherers | An import of a set's gatherers outside the entry points of [tool-set.md](tool-set.md); a call of `providePage` outside them | none | FR-020 |
| Public face | An import, from a tool, of another tool's file other than its `public.ts`; an import of a library's file from outside its set | none | FR-027 |
| Tests | A test in a tool's folder that imports from `test/unit/`; a shared test that names a tool that is not a system tool or the test tool | none | FR-030, FR-031 |
| Form on disk | An import of `src/disk/` from anything but the page's storage, the program, the worker and the tools' `disk/` folders; an import of the service from `src/disk/` | none | FR-034 |
| Host | An import of a module that holds the host (once part H is done) | none | FR-032 |

The removability test (`npm run test:tools`) adds, per tool or batch of tools: the unit tests of the shared code and `test/tools/run-without.mjs` (every recipe of every size, every example), failing on any error logged.
