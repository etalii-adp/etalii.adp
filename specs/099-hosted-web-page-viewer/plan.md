# Implementation Plan: Web Pages in a Real Workspace of the Solution IDE Concept, Shown Read-Only From Their HTML and CSS

**Branch**: `claude/project-thread-ds7a54` (the cloud session's harness names it; in place of `features/099-hosted-web-page-viewer`) | **Date**: 2026-12-04 | **Spec**: [hosted-web-page-viewer.spec.md](hosted-web-page-viewer.spec.md)

**Input**: the specification, whose reading Peter chose on 2026-12-04 (decision card "Choose what the HTML and CSS viewers open in a real workspace", option "Web pages of the project (recommended)"), and which he approved the same day (decision card "Approve the specification for the read-only web pages (spec 099)?", option "Approve as written (recommended)").

## Summary

A web page of the concept is a folder whose `page.html` and `page.css` are three lines of placeholder; everything of the page is in `page.ded`, as what the showcase's tool reads, and in a real workspace a page opens as text. This feature does three things with it:

1. **The three files of a page each say one thing.** `page.html` holds the sections as HTML, `page.css` how they look, and the `.adp` of the folder a line for each section with what is known of it beside its HTML. `page.ded` is gone. The six pages of the examples are converted, and the showcase shows its pages from the same files, looking and working as before.
2. **The page tool shows HTML and CSS of a repository safely.** A section is built node by node from a closed list of elements and attributes, in a tree of its own, with the page's style sheet kept to the page. No script runs, no form is sent, no link is followed and nothing is loaded.
3. **In a real workspace a page opens as the page, and is not changed there.** The program reads the three files into the document the page tool reads, answers it as one that is not written and says why, follows a change on disk, and reports a file it cannot read as an error.

The page tool stays one tool: it is handed one document in the showcase and in a real workspace, and asks nothing about where it runs.

## Technical Context

- **Language**: TypeScript, as the concept. The pages run in a browser and draw through Preact templates; the program runs on Node.js 22 or newer.
- **Dependencies**: one new, `parse5`, a parser of HTML that follows the HTML Standard (MIT; it depends on `entities`, BSD-2-Clause, and nothing else). It reads `page.html` in the program and in the build that reads the examples, and is in no page's bundle (research R4). The `.adp` is read with the `yaml` package, as every `.adp`.
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else.
- **Storage**: the files of the project: the `.adp`, `page.html` and `page.css` of a page's folder ([contracts/web-page-files.md](contracts/web-page-files.md)).
- **What changes in the concept**:
  - `project-format.md`: a section for the files of a web page, written from the contract; the keys `from`, `components` and `sections` among the keys of an `.adp` (section 3); the errors (section 9); the pages among the examples (section 10).
  - `src/storage/disk/settings.ts`: the three keys of a page's `.adp`, read, kept and written, with `sections` a line an entry. `src/storage/disk/page.ts` (new): the page's document from and to its three texts, without a parser: the lines of `sections`, and `page.html` written in its one form. `src/storage/disk/page-html.ts` (new): `page.html` read with `parse5` into its sections and what is wrong with it; imported by the program and the build alone. `checks.mjs`: the rule for the modules of the form on disk names `parse5` for that one module, and a new rule that no page imports it.
  - `src/tools/adp/web-page/`: `tools-kind.ts` (`stored: ['page.html', 'page.css']`, `files: true`), `tools-document.ts` (a section's `id`, the page's `css`), `tools-starter.ts` (new: what a new page starts with, and the style sheet of the concept's components), `tools-safe.ts` (new: a section built from the closed list, and the style sheet made safe), `tools-view.ts`, `tools-view.tsx`, `tools-view.css` (the frame of a section stays; how the content looks moves to `page.css`), `tools-settings-schema.json` (the three keys).
  - `src/storage/backends/common/server/` and `example.mjs`: the storage of the showcase writes the three files from the page's document wherever it shows files, and the build reads the examples' three files into it.
  - `src/storage/contract/`: one string in the answer of a document that is read: why it is not written. `src/storage/stores/content.ts`, `src/ide/model.ts`, `src/ide/toolbox.ts`: the reason is kept, said where "Read-only on disk" is said today, and locks the Toolbox.
  - `workspace/stores/content.ts`, `workspace/project.ts`, `workspace/create.ts`, `workspace/hierarchy.ts`: the document of a page read from its three files and refused when written; its errors; a page read again when its `.adp` changes; a new page written in the form.
  - `examples/atlas-platform/portal/pages/*/` and `examples/components/identity-access/sign-in-page/`: the six pages in the form, `page.ded` gone; the generated example data of the showcase (`npm run generate`).
  - `test/unit/` (`page-file`, `real-page`), `test/e2e/page-look.mjs` with `test/golden/page-look.json` (new), `test/e2e/pages.mjs` (new, on a clone), the showcase's tests in `test/e2e/run.mjs`, and `test/golden/allowed.json` for the page alone.
  - `README.md`, `kinds.md`: the rows of what a real workspace does, the kind, and the tests.
- **What does not change**: every other kind and its tool; the theme of the portal and the components (out of scope); a loose `.html` or `.css` file, which is text (FR-019); the page tool's bar, which has the three widths and nothing else (FR-015); the Toolbox and the changes of a page in the showcase (FR-014).
- **Tests**: written first and seen failing, as in spec 096 (its research R20): each line of a change is taken out once and a test is seen to fail. The checks are the concept's own, `npm run check` and `npm test`. Reading and writing the files are tested in Node; what a section is built of, and that nothing runs or loads, in a browser, where the building happens (SC-005).
- **Target platform**: Linux, macOS and Windows, as spec 096. The Build workflow runs Linux; the run on Windows is on Peter's computer (SC-007).
- **Performance**: a change on disk shows within two seconds (FR-004, SC-004); a page of a hundred sections opens and scrolls while the IDE goes on answering: one style sheet is shared by all sections of a page, and a section is built once for a document.
- **Constraints**: nothing of a page runs, sends or loads (FR-016); no page drawn from a part of a file (FR-017); the same look in both themes and at the three widths (FR-013); the showcase as it was (FR-014); nothing new in the page tool (FR-015); nothing written in a real workspace (FR-008).
- **Unknowns**: none left open. What had to be found out is in [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of a project on disk stays `project-format.md`, which gets the files of a web page as a section; [contracts/web-page-files.md](contracts/web-page-files.md) is what that section is written from. What a section shows is in `page.html` alone, how it looks in `page.css` alone, and what else is known of it in the `.adp` alone. No ADP specification is changed. |
| II. Implementable from the document alone | The contract gives each file, key by key and element by element, what is shown of it and what never, and the errors; the six example pages are its examples, and a unit test holds each to the contract byte for byte. |
| III. Precise normative language | The contract uses the RFC 2119 key words. |
| IV. Versioned specifications | The kind keeps its version in the `.adp` (`adp/web-page@0.0.1`). The form of a project on disk gets a section and three keys, and no version of its own, as before. |
| V. Simplicity | One document for the page tool, whoever holds the files; the browser's own parser and style sheets in the page, and one parser of the Standard in Node; a closed list in place of rules for what to take out. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept has no principles file of its own under `.specify/memory/repositories/`. Its own rules, from its readme, are held: what one tool is, is in that tool's folder; a page imports only the storage's modules; a template holds no state; no page says of itself that it is a mockup; a tool has no bar of its own.

No gate is failed.

## Project Structure

```text
specs/099-hosted-web-page-viewer/
├── hosted-web-page-viewer.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── web-page-files.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── project-format.md                                   the files of a web page
├── src/storage/disk/settings.ts                        from, components and sections of a page's .adp
├── src/storage/disk/page.ts                            the page's document from and to its texts (new)
├── src/storage/disk/page-html.ts                       page.html read with parse5 (new; Node alone)
├── src/storage/contract/                               why a document is not written
├── src/storage/backends/common/server/, example.mjs    the showcase's pages from the three files
├── src/tools/adp/web-page/
│   ├── tools-kind.ts                                   stored: page.html and page.css; files: true
│   ├── tools-document.ts                               a section's id, the page's css
│   ├── tools-starter.ts                                a new page, and the components' style sheet (new)
│   ├── tools-safe.ts                                   a section from the closed list; the style sheet made safe (new)
│   └── tools-view.ts, tools-view.tsx, tools-view.css   the page, and the frame of a section
├── src/ide/{model,toolbox}.ts                          the reason a document is not changed
├── workspace/stores/content.ts                         a page's document from its files; a write refused
├── workspace/{project,create,hierarchy}.ts             its errors; read again; a new page in the form
├── examples/**/pages/*/, examples/**/sign-in-page/     the six pages, converted
├── test/unit/{page-file,real-page}.test.ts
├── test/e2e/page-look.mjs, test/golden/page-look.json  the look, written down first
└── test/e2e/pages.mjs                                  the pages of a clone in a browser (new)
```

**Structure decision**: the concept's own folder, with what is of the page tool in its folder and what is of the form on disk in `src/storage/disk/`.

## How it is delivered

Three pull requests into `develop`, each leaving every check green. After the first the showcase shows its pages from the new files and looks and works as before; the second switches the page tool on for real files; the third is the record.

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The form and the page tool, in the showcase | The look written down first. `project-format.md`, the three keys of the `.adp`, `page.ts` and `page-html.ts`, the kind's files, the six examples converted, the showcase's storage and the build on the three files. The page tool builds a section from the closed list in a tree of its own, with `page.css` kept to the page; the rules of the content move from the tool's style sheet to `page.css`. A new page is written in the form, in the showcase and by the program. A page of a clone still opens as its folder | 2 | `page.html` and `page.css` of each example hold the page, and the showcase shows it as before |
| 2. A page of a real workspace | `files: true`; the program reads the three files into the page's document; the reason a document is not written, in the contract of the storage, the Properties and the Toolbox; a write refused; the errors of a page; a page read again when a file of it changes; a component opened from its section; the pages of a clone in a browser | 1, 3, 4 | A page of a clone opens as the page, follows its files, and nothing changes it |
| 3. The record | The look compared on a clone (SC-001), the readme and `kinds.md`, the record of every success criterion, how a person who is new comes to a page, and the run on Windows | all | SC-001 to SC-007 are each shown by a test or a run that is written down |

## What changes for the showcase

FR-014 asks that a page looks and works in the showcase as before. Three things a person who knows the showcase will meet, said here so that nobody meets them as a surprise:

- **The files of a page in the File System view are real.** `page.html` and `page.css` hold the page, the `.adp` has a line for each section, and there is no `page.ded`.
- **The walk's record changes for the page.** A section is in a tree of its own, so what the record reads of the six pages differs; the meant differences are lines of `test/golden/allowed.json`, for the page alone. The look is held by its own record (research R7).
- **A page looks the same.** The rules that drew the content were the tool's and are now the page's `page.css`, with the colours of the IDE's theme as before.

## Complexity

Two things are added beyond the page tool and its files, each because a requirement cannot be met without it:

- **One dependency, `parse5`**, because the program must say what is wrong with a page (FR-017) and has no browser to read HTML with, and HTML cannot be cut into its elements with patterns (research R4).
- **One string in the contract of the storage**, why a document is not written, because the IDE must say for a web page that it is shown and not changed (FR-007), and the page tool must have nothing that tells a real workspace from the showcase (FR-015).

No gate is failed.
