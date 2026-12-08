# Record: GitHub Spec Kit designer in Plicea (spec 112)

## 1. What was built

- etalii.adp.ide.plicea PR 93 (merged 2026-12-08): the tool set `src/tools/github/` and the designer `src/tools/github/github-spec-kit/` (kind `adp/github-spec-kit@0.0.1`, name `speckit`, kept as one `.speckit.yaml` file whose `root` names the folder that holds `.specify/` and `specs/`). `tools.mjs`, `build.mjs` and `test/tools/removable.mjs` read both sets; `test/unit/tools.test.ts` checks the tools of both. Tasks T001-T020.
- Views: Overview, Features, a feature's documents as tabs (rendered Markdown with a table of contents, or highlighted source), Tasks by phase with selection, Copy prompt, Copy ids, Mark done, Mark open and Open in tasks.md, the Tasks view over every feature, and Constitution.
- Ticking (User Story 7): one save of `tasks.md` per gesture through the new `HostStores.file` and `HostStores.saveFile`, changing one character; `tests/spec-kit-real.test.ts` holds that on a clone.
- Example: Atlas Platform holds "Feature specs" with a constitution and four features at four stages.
- etalii.adp.ide.plicea.site PR 17 (merged 2026-12-08): the section on the tools page (T021).
- etalii.adp.ide.plicea PR 99 (merged 2026-12-08): "Add as Spec Kit" in the Explorer's menu of a plain `.speckit.yaml` file, through a kind that `adopts` files and `AddItemRequest.file` (T023, FR-038). The same pull request makes the lines of the tabs, toolbars and task rows run from edge to edge and draws the bar of the views in the overlay, so it is not tweened in (Peter's ask).

## 2. Differences from the plan

- T004: `src/client/common/collaborate/hosted.ts` provides no `HostStores`, so the two functions are provided in `tool-host.ts` only.
- T005: the reading of a project is `client/tools-project.ts`, not `tools-speckit.ts` (the tools test holds the names a tool's files may have; `tools-project.ts`, `tools-tasks.ts` and `tools-markdown.tsx` were added to that list).
- The example item is named "Feature specs": a tool's label may not be a name of the example data (`test/unit/checks.test.ts`).
- The showcase's storage writes no file beside the items, so there the boxes of the tasks are disabled and the list says why; ticking works in a project on a person's own computer (FileText `editable`).
- T015: where a person was is kept through `host.window.looked/look` (from spec 111); the scroll position is not kept.
- T017: `test/golden/allowed.json` needed no change.

## 3. Not met

- FR-008 "changed last": the latest features are ordered by number, since the page has no dates of files.
- "Open in tasks.md" shows the file's text inside the designer at that line, not in the code editor.
- FR-004: Peter chose the Toolbox together with "Add as Spec Kit" on a `.speckit.yaml` file (FR-038). In a level that takes Spec Kit items such a file is an item already, so the entry shows only in levels that do not take them.
