# Record: spec 110, Plicea tool modularity

What the build of this feature met on the way: where it started, what it measured, and every place where the code differs from the plan or the tasks, with why. Tasks were taken from etalii.adp commit `0f7dc554`.

## 1. Where it started (T001, T003)

- Spec 109's part 3 merged into `develop` of etalii.adp.ide.plicea on 2026-12-09 (plicea PR 111). The work started from `develop` at `611dcb3`, on the session's branch `claude/project-thread-dyedtf`.
- The inventory of research.md held at that commit, with one exception: the example data's folder was `src/service/backends/_example/` (research.md read it at `b0b2ef3` under the same name).

## 2. Measures (T002, T074, SC-008)

The baseline was taken from the Build workflow of etalii.adp.ide.plicea on `develop` at `611dcb3` (run 48229740490), not on Peters-Mac-mini: the hosted runners are the machine every pull request is measured on, and the same steps are compared below. Times are of the steps "Check the types and build the pages" (the build) and "Run the tests of this part" of each part.

| Step | Before (611dcb3, run 48229740490) | After (PR 115's head e429716, run 48251350308) | Change |
| --- | --- | --- | --- |
| The build, summed over the eight parts | 258 s | 261 s | +1% |
| The unit tests | 287 s (run 48192889636 on 8c151ab; at 611dcb3 the part hung until its limit, 1211 s) | 306 s | +7% |
| The tests in a browser, the four page parts | 2007 s | 1923 s | -4% |
| The tests of the program, the three program parts | 598 s | 656 s | +10% |

SC-008 holds: no step took more than 10% longer, the program's tests at the limit. Each figure is one run on a hosted runner, whose times vary by several percent between runs of the same commit; the program's parts were the closest, and the next runs on `develop` are where a lasting change would show.

## 3. The pull requests

| Part | Tasks | Pull request |
| --- | --- | --- |
| A1 | T004 to T009 | etalii.adp.ide.plicea PR 112 |
| A2, B1, B2, C1, C2, C3, D1 | T010 to T048 | etalii.adp.ide.plicea PR 113 |
| D2, E | T049 to T059 | etalii.adp.ide.plicea PR 114 |
| F, G, H | T060 to T071 | etalii.adp.ide.plicea PR 115 |

## 4. Differences from the plan and the tasks

- T073 (the Plicea principles, PATCH 1.2.2: principle I names the host a tool is handed, principle II names `examples/source/` and the tools' folders) was approved by the owner on 2026-12-09 and made in a pull request of its own.

### Part A

- `ToolKind`'s `lookup: 'model'` of data-model.md was first added as `lookedUp` (`model` is the name of a kind, which the rule against kind names in shared code refused). Part B removed it with `readsAsText` and `startsEmpty`, as nothing needed them (see part B).
- `checks.names.json` keeps the administration portal's gatherers and the data folder's entries as exceptions, each with its reason, until part D removed the gatherers.

### Part B

- The modules of the example (what the example data is shaped as, how a document is kept, the other projects) went to `src/service/example/`, not `src/service/workspace/example/`: the pages read them, and no page may import the program. The YAML went to `examples/source/` as planned.
- T023: the page and the stores still ask whether a kind's `tool` is `code`, but `code` is no longer a tool that can be taken away: it is the code designer (`src/tools/designers/code/`, part G), and the rule against kind names in shared code does not refuse it. `readsAsText` was not needed and was removed.
- T024: no starter names a language any more; each source tool brings its own starter in its folder, so `startsEmpty` was not needed and was removed.
- T025: the entity tool finds its ontology model itself, among the items of the kinds its `needs` names; `modelNamed` left the contract, and `lookedUp` was not needed.
- T026: the YAML moved with `git mv`, but no JSON Schema was written beside each file; the YAML is read through its typed shape in `src/service/example/shape.ts`, and a mistake in it fails the build of the example.

### Part C

- The combined schema of all tools is composed by the tests (`test/unit/all-schemas.ts`), not written into the build's output.
- Adding, converting and adopting an item still does not refuse a tool its level does not accept; only the system's rules refuse. The Toolbox offers only what a level accepts, and the existing tests rely on adding anything.
- `ADMIN_PORTAL_TYPE` was corrected to `adp/admin-portal`.
- `test/e2e/accepts.mjs` has no step in a collaboration.

### Part D

- `tools-document.ts`, `client/tools-reads.ts` and `disk/tools-html.ts` are still gathered by their being there, so that neither side takes in what only the other reads.
- T051: the page entries already handed the client gatherers to the shell, so there is no separate `providePage`.

### Part E

- The test tools' types are `adp/test-note` and `adp/test-folder-note`, not `test/test-note`: every kind's type is `adp/<called>`.
- There are two test tools, not one: a kind is either an `.adp` of its own or the files of a folder.
- `tools.mjs` gathers the test set always, not only with `PLICEA_TEST_TOOLS=1`; no entry point gives it, so no build includes it.
- A shared test that names a tool in a string is not refused yet; imports are, which is what removing a tool needs.

### Part F

- A public face is split by side: `public.ts` for what both sides read, `client/public.ts` and `service/public.ts` for what only a page or only the service reads, so that no page imports service code through a face.
- `tools-shared.ts` stays with `data-knowledge-graph`, exposed through its `client/public.ts`, because it reads that tool's kind; only the query, grammar, layout and drawing went to `_lib/graph-query/`. `_lib/geo/` also took drawing on a map and the plain half of the base layers; the Settings half (`baseFor`, `basesMenu`) stays with `data-geojson`.

### Part G

- The code designer is the page's text editor, which a tool shows through `documents.text`; typing, saving, annotations and history stay in the page, and the highlighter moved into `src/tools/designers/code/`.
- A designer's configuration is given in the tool's `client/tools-view.ts`, which `client/tool.ts` already reads.
- T066 (the looks and the walk on Peters-Mac-mini) was left to the page checks of PR 115.

### Part H

- `perView(make)` answers a function of the area, instead of the plan's `perView(area, make)`, so that a tool states the state of a view once, at the top of its module.
- `toolBy` makes a tool once for each host rather than once for the page. The page's own views (contents, code, difference, merge) are `PageTool = (area, item)`, as the page calls them with its host in scope.
- A tool's Properties, the link's statement and a tool's menu are handed the host too (`ToolClient.properties`, `linked` and `menu` take `(item, host)`), and a sheet gets it as `Sheets.host`.
- What a tool keeps of an item for as long as the window is there (where a map was left, the width an HTML document is looked at in, the view of a locked table) stays keyed by the item's id. The pen and the Toolbox entry of Scribbles stay at module level: the page has one Properties and one Toolbox.
- The guard "one flow open in two tabs side by side keeps its selection per tab" is a unit test, `test/unit/two-views.test.ts`: the page shows one document area at a time.
- `checks.mjs`'s "Host" rule refuses a module of a tool or of the kit that holds a host for others to import, and an import of the page's `src/client/common/ide/tool-host.ts` from outside the page.
