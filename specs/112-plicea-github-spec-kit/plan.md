# Implementation Plan: GitHub Spec Kit, a Designer in Plicea That Shows a Repository's Spec Kit Features

**Branch**: `claude/project-thread-7xt4ie` (the cloud session's harness names it; in place of `features/112-plicea-github-spec-kit`) | **Date**: 2026-12-08 | **Spec**: [plicea-github-spec-kit.spec.md](plicea-github-spec-kit.spec.md)

**Input**: the specification, approved by Peter on 2026-12-08 (decision card "Approve spec 112 (GitHub Spec Kit viewer) so I plan and build it?", option "Approve, and tick tasks too", 15:34 Berlin), with ticking added as FR-034 to FR-037.

**Open question**: how a Spec Kit item gets into the hierarchy (research R1) is on a card to Peter (2026-12-08). This plan follows the recommended answer, "Added from the Toolbox": FR-004 and FR-006 are then amended in the specification by the pull request that carries this plan. Should Peter choose "Shown by itself", R1 and the tasks of phase 2 are written again before any code of that phase lands.

## Summary

A new set of tools in `etalii.adp.ide.plicea`, `src/tools/github/`, with one tool, `github-spec-kit`: a designer whose item is one small YAML file, `<name>.speckit.yaml`, that says where a Spec Kit project is (its `.specify/` and `specs/` folders, from the file's own folder). The designer reads those folders through the files the item's level already has beside its elements, and shows them as spec-workflow's dashboard and Visual Studio Code extension showed theirs: an Overview, feature cards with their stage and task progress, a feature's documents in tabs with a table of contents, its tasks by phase with Copy prompt and ticking, an all-features task list, and the constitution. A tick is one character of `tasks.md`, written as a person's save of that file.

1. **Phase 1, the set**: `tools.mjs` gathers the tools of `src/tools/github/` with those of `src/tools/adp/` into the user portal's catalogue; `test/tools/removable.mjs` checks both sets.
2. **Phase 2, the tool**: the kind, the reader of Spec Kit's files, the views, ticking, the example, the tests.
3. **Phase 3, the record**: `kinds.md`, `docs/tools.md`, plicea.net's documentation of the tools.

## Technical Context

- **Language**: TypeScript, as Plicea (Preact templates in the pages, Node.js 22 for the program).
- **Dependencies**: none new. Markdown is rendered with what the Markdown document already uses (`mdast` with GFM, through `src/client/common/tool/shared/rich.tsx` and `shared/safe-html.ts`, research R4).
- **Storage**: the `.speckit.yaml` file is a `text` kind's document; the Spec Kit's files are files beside the elements of the item's level (`Item.files`), read with the content store's `file(owner, path)` and a tick saved with its `save(..., { owner, path })`. Two calls are added to the tool contract's `HostStores` for that, to every tool (research R2). No change to the storage contract or to how a project is read.
- **What changes in etalii.adp.ide.plicea**:
  - `tools.mjs`: the sets of the user portal are `src/tools/adp` and `src/tools/github`; a tool's type stays `adp/<folder>` as the administration portal's are, its gatherer imports reach its own set's folder, and the gatherers stay where they are (research R3).
  - `test/tools/removable.mjs`: every tool of both sets.
  - `src/client/common/tool/contract.ts`, `src/client/common/ide/tool-host.ts`, `src/client/common/collaborate/hosted.ts`: `HostStores.file` and `HostStores.saveFile` (R2).
  - `src/tools/github/github-spec-kit/` (new): `disk/tools-kind.ts`, `disk/tools-starter.ts`, `disk/tools-relations.yml`, `disk/tools-settings-schema.json`, `tools-document.ts`, `client/tools-view.ts`, `client/tools-opened.ts`, `client/tools-speckit.ts` (the reader of Spec Kit's files, R5), `client/tools-tasks.ts` (task lines, ticks, Copy prompt, R6), `client/tools-view.tsx` and `client/tools-view.css` (the views), `client/tools-thumb.tsx`, `client/tools-language.ts`; `tests/`.
  - `examples/atlas-platform/`: `.specify/memory/constitution.md`, `specs/001-*` to `specs/004-*` at the four stages, and `spec-kit.speckit.yaml` entered in the solution's `.adp` (FR-029); `test/golden/allowed.json`.
  - `kinds.md`, `docs/tools.md`, `test/e2e/spec-kit.mjs` and its place in `test:e2e`.
- **What changes in etalii.adp.ide.plicea.site**: `docs/tools/index.html`, a section for GitHub Spec Kit (FR-030).
- **What does not change**: the storage contract, the reading of projects, every other host, Akmeon and Notion (FR-031 to FR-033).
- **Tests**: written first and seen failing. Targeted runs in the cloud session; full runs on the Mac mini or the pull request's checks.
- **Target platform**: Linux, macOS and Windows; the Build workflow runs Linux.
- **Performance**: SC-003: the Overview reads, per feature, only its specification's first heading and status line, its `tasks.md` and its `.spec-context.json`; a document is read when its tab opens. What was read is kept by path and version until the file changes.
- **Unknowns**: R1 waits on Peter's card; nothing else. See [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | What is read of Spec Kit's files is said once, in [contracts/spec-kit-reading.md](contracts/spec-kit-reading.md). |
| II. Implementable from the document alone | The contract gives the folders, the feature folder's documents, the stage rule, the task line form, the tick and Copy prompt's text, with examples. |
| III. Precise normative language | The contract uses RFC 2119 key words. |
| IV. Versioned specifications | The kind starts at `@0.0.1`. |
| V. Simplicity | No dependency, no new storage form; a line reader of `tasks.md`. |
| VI. No Rider warnings in C# | No C#. |

| Plicea principle | How this feature meets it |
| --- | --- |
| I. One set of pages | The tool reaches the page through the tool contract only; the two calls it adds are added to the contract for every tool. |
| II. Example data is data | The example Spec Kit is files under `examples/`. |
| III. Specified in etalii.adp | This feature; R1's difference from the specification is raised with Peter and recorded. |
| IV. Safe on a person's computer | The tool writes only the tick of a task, through the storage's save of a file, which holds paths inside the project. |
| V. Simplicity | No dependency; plain functions on lines. |

No gate is failed.

## Project Structure

```text
specs/112-plicea-github-spec-kit/
├── plicea-github-spec-kit.spec.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/spec-kit-reading.md
├── quickstart.md
├── checklists/requirements.md
└── tasks.md
```

```text
etalii.adp.ide.plicea/
├── tools.mjs, test/tools/removable.mjs        the GitHub set gathered beside ADP's
├── src/client/common/tool/contract.ts         HostStores.file, HostStores.saveFile
├── src/tools/github/github-spec-kit/
│   ├── disk/      tools-kind.ts, tools-starter.ts, tools-relations.yml, tools-settings-schema.json
│   ├── client/    tools-view.ts, tools-opened.ts, tools-speckit.ts, tools-tasks.ts, tools-view.tsx, tools-view.css,
│   │              tools-thumb.tsx, tools-language.ts
│   ├── tests/     speckit-read.test.ts, speckit-tasks.test.ts, speckit-etalii.test.ts
│   └── tools-document.ts
├── examples/atlas-platform/{.specify,specs,spec-kit.speckit.yaml}
└── test/e2e/spec-kit.mjs
```

**Structure Decision**: the tool is one folder of a new set, `src/tools/github/`, added and removed by that folder alone; the set is gathered into the user portal's catalogue by `tools.mjs` as ADP's set is.

## Delivery

- etalii.adp: this plan, the tasks and the amendment of FR-004 and FR-006 in one pull request; the ticks once the Plicea pull requests are merged. Each with auto-merge (merge commit).
- etalii.adp.ide.plicea: one pull request for phases 1 to 7, naming this folder and the etalii.adp commit its tasks were taken from, with auto-merge (merge commit) on.
- etalii.adp.ide.plicea.site: the documentation's pull request, after the Plicea one merged.
- Specs 109 and 110 reshape Plicea's core at the same time. Spec 110's User Story 4 hands the sets to the shared code; this feature only teaches `tools.mjs` a second set of the user portal, so spec 110 takes `src/tools/github/` along when it lands.

## Complexity Tracking

None.
