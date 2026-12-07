# Implementation Plan: Markdown and HTML Documents in Plicea, Shown as They Look and Edited in Place

**Branch**: `claude/project-thread-3pcfp3` (the cloud session's harness names it; in place of `features/107-plicea-html-markdown-tools`) | **Date**: 2026-12-07 | **Spec**: [plicea-html-markdown-tools.spec.md](plicea-html-markdown-tools.spec.md)

**Input**: the specification, approved by Peter on 2026-12-07 with Collaborate added, and his card that made the kind Document the Markdown document.

## Summary

Two editors in `etalii.adp.ide.plicea`, built on one model: a document is its file's text and a list of **blocks**, each a stretch of that text. The rich view (Rich text for Markdown, Designer for HTML) draws each block as an element of its own, from a closed list of elements, and lets a person type in it; when a change of a block ends, the block's text is written again from what it shows and spliced into the text, so nothing outside it changes (research R4). The Text view is the code editor on the same file. Collaborate shares the blocks as spec 102 shares objects, and merges typing of several people in one block at the host (research R6).

1. **Phase 1, Markdown**: the kind Document becomes the Markdown document: real Markdown read with micromark (R2), drawn safely, edited in place, outline and word count in the Properties; the shared code that names the kind asks the kind instead (R11); the examples are rewritten as Markdown (R12).
2. **Phase 2, HTML**: a new kind, the HTML document, read with parse5 (R3), drawn with spec 099's closed lists from a part shared with the web page (R10), edited in place element by element, with the web page's widths; pictures that are files of the project (R8) and links (R9) for both kinds.
3. **Phase 3, Collaborate**: both kinds shared, with the merge of typing in one block and the carets of others; an amendment of spec 102's data model.

## Technical Context

- **Language**: TypeScript, as Plicea; pages in a browser with Preact templates, the program on Node.js 22 or newer.
- **Dependencies**: new: `micromark`, `micromark-extension-gfm`, `mdast-util-from-markdown`, `mdast-util-gfm` (MIT; R2), in the Markdown tool's lazily loaded bundle. `parse5` (MIT, already used by the program) enters one page bundle, the HTML tool's (R3).
- **Storage**: the files of the project ([contracts/text-documents.md](contracts/text-documents.md)); one new call of the storage contract, `content.ReadPicture` (R8).
- **What changes**:
  - `src/client/tools/kind.ts`: `text`, `everywhere`, `brief` (R11). `src/service/backends/_example/kept.ts`, `_example/index.ts`, `_example/knowledge.ts`, `common/server/wizard-plan.ts`, `common/catalogue/kinds.ts`, `common/catalogue/wizard.ts`, `backends/empty/seed.ts`, `src/client/wizard/wizard.ts`: ask the kind, name no kind.
  - `src/service/tools/adp/document-markdown/disk/`: `tools-kind.ts` (label, tool `markdown`, `files`, `text`, `everywhere`, `brief`), `tools-starter.ts` (new), schema unchanged. `src/client/tools/adp/document-markdown/`: `tools-view.ts` (`later`), `tools-opened.ts`, `tools-view.tsx`, `tools-view.css`, `tools-document.ts` (the text), `tools-blocks.ts` (blocks of Markdown, writing a block back), `tools-properties.ts`, `tools-language.ts`, `tools-thumb.tsx`.
  - `src/service/tools/adp/document-html/` (new): `disk/tools-kind.ts`, `tools-relations.yml`, `tools-settings-schema.json`, `tools-starter.ts`; `collaborate/tools-collaborate.ts` (phase 3). `src/client/tools/adp/document-html/` (new): the same files as Markdown's, with `tools-blocks.ts` for HTML. Both gatherers (`tools-kinds.ts`, `tools-starters.ts`, `tools-views.ts`, `tools-properties.ts`, `tools-languages.ts`, `tools-documents.ts`, `tools-collaborate.ts`); `tools-settings-all-schemas.json` written again.
  - `src/client/common/tool/shared/`: `safe-html.ts` (from the web page's `tools-safe.ts`, R10), `blocks.ts`, `bar.tsx`, `carets.tsx`, `widths.tsx`; the web page imports them; `checks.mjs` lets the HTML tool's `tools-opened.ts` import parse5, and no other page module.
  - `src/client/common/tool/contract.ts` and `src/client/common/ide/tool-host.ts`: `items.byPath` (R9), `documents.picture` (R8). `src/storage/contract/adp/storage/v1/content.proto`, the stores of the program, of the showcase and of the published showcase: `ReadPicture`.
  - `src/storage/collaborate/patch.ts`: `Lines.merged` (R6); `src/storage/collaborate/text.ts` (new): the shared blocks and the merge of text, which every text form uses and which names no kind.
  - `examples/**/*.md` of the kind, `src/service/backends/_example/*.yml` where a document is written, `examples/atlas-platform/documentation/release-notes.html` and its entry; the generated example data.
  - `project-format.md` (a section for the two kinds), `docs/tools.md`, `kinds.md`, `test/golden/allowed.json` (the label, the new item, the Rich text and Designer views).
  - Tests: `test/unit/text-documents.test.ts` (blocks, writing back, every change of the contract's section 3 on a corpus, the merge), `test/unit/kinds-named.test.ts` (no shared file names either kind), `test/e2e/markdown.mjs`, `test/e2e/html.mjs`, `test/e2e/text-harm.mjs` (the harmful document of SC-003, in both views and within Markdown), `test/e2e/text-collaborate.mjs`; `test:e2e` and the workspace parts name them.
- **What does not change**: the web page tool's look and behaviour (its tests and `page-look.json` hold it); the kinds whose own endings end in `.md`; the protocol's messages (only the data model gains `merged`).
- **Tests**: written first and seen failing, as in spec 099: each line of a change is taken out once and a test is seen to fail. Targeted runs in the cloud session; full runs on the Mac mini or the pull request's checks.
- **Target platform**: Linux, macOS and Windows; the Build workflow runs Linux.
- **Performance**: SC-004: blocks are worked out once a change, and only the changed block is drawn again (each block is a template that draws again only when its text changes, as Scribbles' objects are).
- **Unknowns**: none left. See [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | What a document is, is its file; the contract says what is shown and written, and points to spec 099's section 5 for the safe lists rather than restating them. |
| II. Implementable from the document alone | The contract gives, change by change, what is written; the examples and the unit corpus hold it. |
| III. Precise normative language | The contract uses RFC 2119 key words. |
| IV. Versioned specifications | The kinds are versioned in their types; the new storage call is added to `v1` as a new method, which older callers never send. |
| V. Simplicity | One block model for both tools; a text merge of a few lines in place of a CRDT; the parsers of the standards instead of readers of our own. |
| VI. No Rider warnings in C# | No C#. |

| Plicea principle | How this feature meets it |
| --- | --- |
| I. One set of pages | Both tools reach the page through the tool contract; `items.byPath` and `documents.picture` are added to it, and `checks.mjs` keeps parse5 to one tool bundle. |
| II. Example data is data | The examples are files under `examples/` and YAML of `_example/`; the conversion script is not kept. |
| III. Specified in etalii.adp | This feature; the amendment of spec 102's data model is made in etalii.adp before the code that relies on it. |
| IV. Safe on a person's computer | Nothing of a document runs or loads (contract, section 2); `ReadPicture` reads only inside the project's root, only pictures by their bytes, at most 5 MB; a guest's change is checked at the host. |
| V. Simplicity | Five small dependencies, MIT, each for a current requirement (R2). |

No gate is failed.

## Project Structure

```text
specs/107-plicea-html-markdown-tools/
├── plicea-html-markdown-tools.spec.md
├── plan.md
├── research.md
├── data-model.md
├── contracts/text-documents.md
├── quickstart.md
├── checklists/requirements.md
└── tasks.md            (/speckit-tasks)
```

```text
etalii.adp.ide.plicea/
├── src/client/tools/adp/document-markdown/    the Markdown tool (view, blocks, properties, language)
├── src/client/tools/adp/document-html/        the HTML tool (new)
├── src/client/common/tool/shared/             safe-html, blocks, bar, carets, widths
├── src/service/tools/adp/document-markdown/   its kind and starter
├── src/service/tools/adp/document-html/       its kind, starter, collaborate form (new)
├── src/storage/collaborate/                   patch.ts (merged), text.ts (new)
├── src/storage/contract/adp/storage/v1/       content.proto (ReadPicture)
├── examples/                                  Markdown examples, release-notes.html
└── test/unit, test/e2e                        the tests above
```

**Structure Decision**: a tool's own code in its two folders, what both rich views share under `src/client/common/tool/shared/`, and what every text form of a collaboration shares under `src/storage/collaborate/`, as Plicea's `docs/tools.md` lays a tool out.

## Delivery

One pull request into `etalii.adp.ide.plicea`'s `develop` per phase, each naming this folder and the etalii.adp commit its tasks were taken from, with auto-merge (merge commit) on. Phase 3 amends spec 102's data model in etalii.adp (an object a kind merges), in a pull request of its own that merges before Plicea's phase 3. Tasks are ticked in etalii.adp once each pull request is merged.

## Complexity Tracking

None.
