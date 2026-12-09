# Quickstart: Verifying Spec 110

How each part is shown to work. Commands run from a clone of etalii.adp.ide.plicea with etalii.adp beside it; full runs (`npm test`, `npm run test:tools`) go on Peters-Mac-mini.

## Before starting

- Spec 109's part 3 (T041 to T053) has merged into `develop` of etalii.adp.ide.plicea.
- `npm install` (which now also writes the gatherers), `npm run check` and `npm test` pass on `develop`; their times are noted in `record.md` as the baseline for SC-008.

## Part A: system tools and the checks

1. `node checks.mjs` passes; then put `'datastore'` into `src/service/workspace/project.ts` and see it refused, naming the file and `platform-data-store`.
2. Remove `src/tools/adp/structure-group/` in a copy: `node tools.mjs` refuses it as a system tool.
3. `npm run test:tools -- data-ontology` runs the unit tests and `test/tools/run-without.mjs` without the tool and passes; with a recipe that still names `ontology` in `wizard.ts`, it fails (the guard is seen to fail before it is trusted).

## Part B: what a tool says of itself, and the example data

1. `grep -rn "'csapp'\|'datastore'\|'ontology'" src --include=*.ts | grep -v "^src/tools/"` finds nothing.
2. The New Project wizard, every size and every option, makes the same projects as before: the test "a project that starts empty, and one the wizard made of every recipe" passes unchanged.
3. `src/service/backends/_example/` does not exist; `examples/source/` holds the five YAML files; the showcase opens with the same workbench, agent conversations and runs as before (`npm run test:e2e` walk).
4. `examples/source/` is listed nowhere by the wizard and is in no commit of the example repository (`history.schema.json` refuses it).

## Part C: what a container accepts

1. No `disk/tools-relations.yml` exists; adding a sample tool folder in a copy changes no committed file outside it (`git status` after `node tools.mjs`).
2. In the showcase: add a group, open its context menu, choose **Accepted tools…**, check Scribbles: the Toolbox and "New" offer Scribbles there at once; Undo takes it back in one step.
3. Uncheck a kind the group holds items of: the items stay, and the popup says new ones cannot be added.
4. With two pages collaborating on the project, the change arrives at the other.
5. On a read-only or linked level the entry is disabled with its reason.

## Part D: statements and sets

1. `grep -rln "tools/\(adp\|admin\)/" src | grep -v "^src/tools/"` lists only the entry points.
2. Misspell `view` in a tool's `client/tool.ts`: the type check fails naming the tool.
3. A fresh clone: `npm install && npm run typecheck` passes.

## Part E: tests

1. `test/tools/removable.json` does not exist, and `npm run test:tools` passes for every tool that is not a system tool.
2. `grep -rlE "'(scribbles|knowledgetable|page|mindmap)'" test/unit` finds nothing.

## Part F: public faces and libraries

1. Import `data-knowledge-graph/client/tools-query.ts` from `data-graph-view`: `node checks.mjs` refuses it.
2. `npm run test:tools -- data-knowledge-graph` removes it with the three tools that need it and with `_lib/graph-query` when no other tool needs it.

## Part G: designers and the contract

1. `HostTools` and `modelNamed` are not in `src/client/common/tool/contract.ts`; `test/unit/tool-interface.test.ts` passes with no member used by one tool alone except those listed with a reason.
2. Every tool that shows a form, flow, check or code designer shows the same as before (`npm run test:looks`).

## Part H: host, state, form on disk

1. `src/client/common/tool/host.ts` and `src/service/disk/` do not exist; `node checks.mjs` passes.
2. Open the same flow in two tabs side by side: selecting a step in one does not select it in the other.
3. `npm test` passes, and the times of build, unit tests and browser tests are each within 10% of the baseline (SC-008).
