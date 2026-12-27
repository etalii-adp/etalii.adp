# Record: Jupyter Notebook Editor (spec 123)

The editor `science-computation-jupyter-notebook` was built in etalii.adp.ide.plicea in six pull requests, all merged with a merge commit:

| Part | Pull request | What it brought |
| --- | --- | --- |
| The editor | [PR 373](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/373), [PR 374](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/374) | The format (reader, writer, edits, ids, upgrade), the checks against nbformat's schemas, the column of cells with its two modes and keys, the outputs, the Toolbox, the Properties, the context menus, collaboration, the agent's functions; `analysis-notebook` replaced; Peter's feedback on dragging and folding |
| Python in the page | [PR 521](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/521) | The library tool `library-jupyter` with Pyodide in a worker, the run keys, the status, each run one step of Undo |
| Jupyter on this computer or by address | [PR 534](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/534) | Jupyter started on this computer by the program, a Jupyter server by its address, the kernel picker with the choice kept, the agent's `run_cells` behind the setting that is off |
| The Atlas example | [PR 537](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/537) | `science/charging-load-analysis.ipynb` with its data, links from Markdown cells that open project items, the walk `notebook: first use` |
| The last criteria | [PR 543](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/543) | An edit the format would refuse is refused, the speed test, the walks `notebook: sandbox` and `notebook: edit`, every agent function run in a test |

The tool's row in the Notion "Tools" database, from which akmeon.net's catalogue is refreshed every hour, was updated by hand for running.

## Success criteria

Measured on 2026-12-27 in a cloud container, on a build of every part, online version (`?backend=browser`).

| Criterion | Where it stands |
| --- | --- |
| SC-001 | Met for the 50 notebooks of `tests/corpus/` (from the nbformat, notebook and nbconvert repositories, of several nbformat versions): the unit tests read and write each without an edit byte for byte, and read every cell and output. |
| SC-002 | Met for reading: a notebook of 500 cells and 20.4 MB of outputs is read and checked in 138 ms (`notebook-speed.test.ts`, which fails beyond 2 seconds). The column leaves cells out of view undrawn (`content-visibility: auto`); the time until the first cells show in a page was not measured on a reference machine. |
| SC-003 | Met. The 28 notebooks of `tests/invalid/` give the findings that `nbformat.validate` gives (`tests/reference/findings.json`); the job `notebook-reference` of the Build workflow runs nbformat 5.11.1 on them and fails when they differ. |
| SC-004 | Met for `nbformat.validate`: the unit tests change every notebook of the corpus and read it back as nbformat does, and the walk `notebook: edit` makes each kind of edit (adding, typing, the three types, moving, clearing outputs, deleting, bringing back, Undo, merging) and holds the file to the format after each. Opening the results in JupyterLab was not done. |
| SC-005 | Not measured with a person. The walk `notebook: first use` opens the Atlas notebook, runs it, changes a cell and runs it again within a minute. |
| SC-006 | Met. In the walk `notebook: run in the page`, the example notebook ran to the end in 9.8 s the first time, packages loaded included, and in 0.6 s the second time. |
| SC-007 | Met. The walk `notebook: sandbox` shows HTML with a script and a picture from the network, an SVG with a script, JavaScript and a widget: no script runs, nothing is asked of the network, and the page is not touched. The walk was seen to fail with scripts allowed in the frame. |
| SC-008 | Met. `notebook-agent-every.test.ts` runs every function of the agent and fails when one is left out; `notebook-jupyter.test.ts` runs `run_cells`; every function carries its title and effect (`agent-meta.test.ts`). |

## Differences from the specification and the plan

- The checks use the tool's own draft-04 schema checker (`format/schema-checker.ts`) instead of Ajv's draft-04 support (T003): it gives the same findings as nbformat on the invalid set, and the tool needs no package.
- Several files are named and placed otherwise than the plan's tree: the checks live in `format/`, the outputs and their frame in `client/outputs.tsx` (no `sandbox.ts`), the keys and menus in `client/use-notebook.ts`, running in `client/running.ts`, `run-cells.ts`, `run-bar.tsx` and `kernels.ts`, and the service's Jupyter files in `service/calls/`, as the check of tool folders allows only folders that are capabilities.
- The tool's origin in the catalogue stays `adp/notebook`, the row it already had.
- The online version offers no Jupyter server by address: its pages may only connect to their own origin. A Jupyter server for the online version is Peter's decision, as it loosens that rule.
- Z brings back a deleted cell only while the column stays open; after another view was shown, Undo does.
- The walk `notebook: edit` found that the lines of the context menu of a cell that was not chosen yet, such as Move Down and Clear Outputs, did nothing; they act on the cell right-clicked since the last part.

## What is left

- SC-002's time to the first cells, and SC-005, on the reference machine and with a person.
- Opening the edited notebooks in JupyterLab (SC-004).
- A Jupyter server for the online version, if Peter wants one.
