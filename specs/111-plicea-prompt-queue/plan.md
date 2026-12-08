# Implementation Plan: The Prompt Queue, a Designer for the Prompts Still to Be Sent to an AI

**Branch**: `claude/project-thread-40lavs` (the cloud session's harness names it; in place of `features/111-plicea-prompt-queue`) | **Date**: 2026-12-08 | **Spec**: [plicea-prompt-queue.spec.md](plicea-prompt-queue.spec.md)

**Input**: the specification, approved by Peter on 2026-12-08 (decision card "Approve spec 111 (Prompt queue) so I plan and build it?", option "Approve as written", 13:54 Berlin), and his amendments of the same day: one file is one queue, kept as `.prompts.md` (card, 14:13 Berlin), and filters for type and status with the knowledge designer's concepts (FR-035 to FR-037).

## Summary

A new designer in `etalii.adp.ide.plicea`, the Prompt queue, whose document is the text of one `.prompts.md` file (one file, one queue) in the form of [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md): the DED envelope, a title, a few fields, then a task list of entries, each a box for its state, a bold type and its prompt indented under it. A small line reader in the tool's folder turns the text into a header, entries and notes with their lines (research R3); the Designer view draws them as rows separated by lines, with a filter bar on type and status (R10), selection, a context menu (Copy, Copy + Set state to "Processing", Set state, add, move, delete) and the clipboard, and writes every gesture as one splice of the entry's lines and one step of Undo (R5 to R7). The same designer type is defined in etalii.adp for every host (R4), and the tool is listed in Notion's "Tools" and Akmeon's catalogue with the description of why it is useful (R8).

1. **Phase 1, the definition**: etalii.adp `definitions/designers/prompt-queue.*`, its example and its validation.
2. **Phase 2, the Plicea tool**: the kind, the reader, the Designer view, the example in Atlas Platform, the tests.
3. **Phase 3, the catalogue**: Plicea's `kinds.md`, the Notion row, Akmeon's refresh.

## Technical Context

- **Language**: TypeScript, as Plicea (Preact templates in the pages, Node.js 22 for the program); JSON and Markdown for the definition, Python for the check of examples in etalii.adp.
- **Dependencies**: none new (R3).
- **Storage**: the queue's file in a project ([contracts/prompt-queue-file.md](contracts/prompt-queue-file.md)); no change to the storage contract: a `text` kind's document is its text, read and written through the calls every text tool uses.
- **What changes in etalii.adp.ide.plicea**:
  - The one shared change, which names no tool (R10): the knowledge designer's filter bar, removable condition items and all/any switch moved to `src/tools/client/`, the knowledge designer importing them from there and looking as it did (`test/e2e/table-look.mjs`).
  - `src/tools/adp/ai-prompt-queue/` (new): `disk/tools-kind.ts` (R1), `disk/tools-starter.ts` (title, legend, `## Prompts`, no entries), `disk/tools-relations.yml` (solution, area, group), `disk/tools-settings-schema.json`; `tools-document.ts` (the text); `client/tools-view.ts` (`later`, `shows = ['text', 'designer']`, `thumb`), `client/tools-opened.ts`, `client/tools-queue.ts` (the reader and writer of the contract, and Copy's text), `client/tools-rows.tsx` (the template), `client/tools-menu.ts` (the context menu and keys), `client/tools-filter.ts` (the conditions on type and status, search, and which rows show), `client/tools-view.css`, `client/tools-thumb.tsx`, `client/tools-language.ts` (highlighted as Markdown); `tests/` (R9).
  - `examples/atlas-platform/ai/prompts/next-for-the-agent.prompts.md` and its entry among the `children` of the folder's `.adp` (FR-029); the generated example data; `test/golden/allowed.json` for the new item.
  - `kinds.md` (a row for the kind), `test/e2e/prompt-queue.mjs` and its place in `test:e2e`.
- **What changes in etalii.adp**: `definitions/designers/prompt-queue.{des,fbl,schema.json,md,atd,markdown.atd,trace.json}`, `definitions/designers/examples/next-for-the-agent.prompts.md`, `definitions/designers/README.md` (a row), `.github/scripts/validate-examples.py` (`DESIGNERS`, `queues_from_markdown`).
- **What changes elsewhere**: the Notion "Tools" row; `etalii.adp.ide.akmeon/sources/` through its refresh procedure only.
- **What does not change**: every other shared file of Plicea (no shared file names the tool; `checks.mjs` and the tool tests hold it), the Prompt and the Markdown document, every other host (FR-034).
- **Tests**: written first and seen failing (R9). Targeted runs in the cloud session; full runs on the Mac mini or the pull request's checks.
- **Target platform**: Linux, macOS and Windows; the Build workflow runs Linux.
- **Performance**: SC-004: the reader is one pass over the lines; a row draws again only when its lines or selection change; a prompt's textarea grows by its rows, measured once per change.
- **Unknowns**: none left. See [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The file form is said once, in the contract, and the binding, the reader of `validate-examples.py` and Plicea's reader are held to it by the same example. |
| II. Implementable from the document alone | The contract gives every line form, what each change writes and Copy's text, with examples. |
| III. Precise normative language | The contract uses RFC 2119 key words. |
| IV. Versioned specifications | The designer type starts at 0.1.0; the Plicea kind at `@0.0.1`; DED 0.2's envelope. |
| V. Simplicity | No dependency; a line reader of one file; three fixed columns instead of the table's machinery. |
| VI. No Rider warnings in C# | No C#. |

| Plicea principle | How this feature meets it |
| --- | --- |
| I. One set of pages | The tool reaches the page through the tool contract only; nothing differs between the showcase and a real workspace. |
| II. Example data is data | The example queue is a file under `examples/`. |
| III. Specified in etalii.adp | This feature; a difference found while building is raised here and recorded in `record.md`. |
| IV. Safe on a person's computer | The tool runs nothing of a prompt; it writes only its own file through the storage; the clipboard is written only on a person's gesture. |
| V. Simplicity | No dependency; plain functions on lines. |

No gate is failed.

## Project Structure

```text
specs/111-plicea-prompt-queue/
├── plicea-prompt-queue.spec.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/prompt-queue-file.md
├── quickstart.md
├── checklists/requirements.md
└── tasks.md            (/speckit-tasks)
```

```text
etalii.adp.ide.plicea/
├── src/tools/client/                 the filter bar, shared with the knowledge designer (R10)
├── src/tools/adp/ai-prompt-queue/
│   ├── disk/            tools-kind.ts, tools-starter.ts, tools-relations.yml, tools-settings-schema.json
│   ├── client/          tools-view.ts, tools-opened.ts, tools-queue.ts, tools-rows.tsx, tools-menu.ts,
│   │                    tools-view.css, tools-thumb.tsx, tools-language.ts
│   ├── tests/           queue-file.test.ts, queue-copy.test.ts, queue-filter.test.ts, queue-large.test.ts, real-queue.test.ts
│   └── tools-document.ts
├── examples/atlas-platform/ai/prompts/next-for-the-agent.prompts.md
└── test/e2e/prompt-queue.mjs

etalii.adp/
├── definitions/designers/prompt-queue.{des,fbl,schema.json,md,atd,markdown.atd,trace.json}
├── definitions/designers/examples/next-for-the-agent.prompts.md
└── .github/scripts/validate-examples.py
```

**Structure Decision**: the tool is one folder of Plicea's `src/tools/adp/`, added and removed by that folder alone, as Plicea's `docs/tools.md` lays a tool out; the definition sits beside the other designers in etalii.adp.

## Delivery

- etalii.adp: the plan and tasks in one pull request; the definition (phase 1) in another; the ticks once the Plicea and Akmeon pull requests are merged. Each with auto-merge (merge commit).
- etalii.adp.ide.plicea: one pull request for phase 2, naming this folder and the etalii.adp commit its tasks were taken from, with auto-merge (merge commit) on.
- etalii.adp.ide.akmeon: the refresh procedure's own pull request, after the Notion row exists.
- Specs 109 and 110 reshape Plicea's core at the same time; the tool touches only the shared filter parts (R10), so it merges beside them with at most a regenerated gatherer.

## Complexity Tracking

None.
