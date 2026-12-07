# Record: what was built, traced and found

This is what task T025 of [tasks.md](tasks.md) asks to be written down. Every path is relative to `etalii.adp.ide.plicea/` unless it starts with `specs/` or names another repository. The runs named here were made on 7 December 2026 in a cloud container with Node.js 22 and Chromium, and by the Build workflow on every pull request.

## 1. The pull requests

| Tasks | Pull request | What it brought |
| --- | --- | --- |
| spec, plan, tasks | etalii.adp 1089 | This feature's folder |
| T001 to T008, T010 | Plicea 48 | The Markdown document. "Document" became Markdown (Peter's card). The rich view kit `src/client/common/tool/shared/rich.tsx`. The blocks of `document-markdown/tools-blocks.ts`. The examples rewritten as Markdown |
| T011 to T015 | Plicea 50 | The HTML document `adp/document-html`, pictures of the project (`src/storage/pictures.ts`), the example "Release notes" |
| T019 | etalii.adp 1092 | Spec 102's data model: a text document's blocks |
| T020 to T022, T024 | Plicea 51 | Collaborate on both kinds: blocks, merges, carets, Undo of one's own, look-only guests, both kinds in a shared hierarchy |
| T009, T017 | Plicea 54 | A 1 MB document read in parts and drawn a stretch at a time. A README and an `.html` dropped into a real workspace |
| T016, T018, T023 | Plicea 55 | The harmful document on a guest's page. A block deleted under the other's caret and the host's text afterwards. The walk's item "Release notes". Fixes for Enter, emptied blocks and Ctrl-click on links (section 4) |
| T025 | Plicea 62 | The two hurdles of the walk of section 6: Enter at the end of a block, and a new document's name |
| ticks | etalii.adp 1093, 1094, 1096, and the pull request of this record | The tasks ticked once their pull requests merged |

## 2. Each requirement and where it is held

Test names are the names the tests print. Folders: `md/` is `src/client/tools/adp/document-markdown/`, `html/` is `src/client/tools/adp/document-html/`, and `rich` is `src/client/common/tool/shared/rich.tsx`.

| Requirement | Code | Test |
| --- | --- | --- |
| FR-001 | `src/service/tools/adp/document-markdown/disk/tools-kind.ts`, the examples' `.md` files | `examples-files.test.ts` "every Markdown document of the examples is Markdown…" |
| FR-002, FR-005 | `md/tools-blocks.ts` (mdast with GFM and front matter; what it does not show is a kept block) | `text-documents.test.ts` "the blocks have their types…", "a block that shows as it was is written as it was" |
| FR-003, FR-015, FR-016, FR-041, SC-003 | `src/client/common/tool/shared/safe-html.ts`, the closed list of spec 099 | `test/e2e/text-harm.mjs`: four tests, one per kind open in Plicea and one per kind on a guest's page |
| FR-004, FR-017 | `md/tools-view.ts`, `html/tools-view.ts` (`shows`) | `markdown.mjs` "a word typed in a paragraph…", `html.mjs` "Text and Designer switch…" |
| FR-006 | `src/client/common/tool/shared/rich-links.ts`, `byPath` of `src/client/common/ide/model.ts` | `markdown.mjs` "a click on a link follows nothing; Ctrl-click opens a file of the project…" |
| FR-007, FR-008, FR-009, SC-002 (Markdown) | `rich`, `md/tools-blocks.ts` `writeBlock`, `formOf` | `markdown.mjs` "a word typed…", "bold by its key and a heading by the bar…", "Enter splits a paragraph…", "a heading whose words are all taken out…"; `text-documents.test.ts` "typing in a paragraph changes the lines of that paragraph alone…" and the five after it |
| FR-010, FR-022 | The Text view of the kinds (`text`), Markdown and HTML highlighting in `tools-language.ts` | `markdown.mjs` (`textOf` reads every change through it), `write.mjs` README test |
| FR-011, FR-023 | `host.documents.undo`, `src/client/common/ide/undo.ts` | `markdown.mjs` "…Undo and Redo take it back and make it again" |
| FR-012, FR-018 | `md/tools-properties.ts`, `html/tools-properties.ts` | `markdown.mjs` "the Properties count the words and list the headings, and Show brings a heading into sight" |
| FR-013, FR-014 | `src/service/tools/adp/document-html/disk/tools-kind.ts`, `html/tools-blocks.ts`, `html/tools-view.ts` | `html.mjs` "the release notes show with their own style, their pictures and their table, at each width" |
| FR-019, FR-020, FR-021, SC-002 (HTML) | `html/tools-blocks.ts` `writeBlock` | `html.mjs` "a paragraph becomes a heading by the bar…"; `text-documents.test.ts` "typing in an HTML paragraph changes only its line…", "an item added to an HTML list…", "an HTML block takes another form…" |
| FR-024 | `tools-kind.ts` of both kinds (`offer`) | `markdown.mjs` and `html.mjs` "a new … document from the Explorer … is typed in at once" (New menu) |
| FR-025, FR-028, FR-033 | `src/service/disk/` (kinds by file name), `tools-kind.ts` | `write.mjs` "a README.md and an .html dropped into a level show as a Markdown document and an HTML document…" |
| FR-026, FR-027 | `tools-starters.ts`, each tool's `tools-kind.ts` | `kinds-named.test.ts` "no shared file names the kind of a text document", `tool-interface.test.ts` |
| FR-029, FR-039 | `locked` of `rich`, `ONLY_LOOKED_AT` of `src/service/backends/guest/index.ts` | `text-collaborate.mjs` "a guest who may only look cannot type, and is told why" (both kinds) |
| FR-031, SC-001 | The examples, `test/golden/markdown-text.json` | `examples-files.test.ts` and `markdown.mjs` "every Markdown document of the example shows in Rich text the words it showed as HTML" |
| FR-032, SC-007 | `checks.mjs` (no shared part names a tool), `test/golden/allowed.json` | `npm run check`, the Build workflow's five parts on every pull request |
| FR-034 | `src/service/tools/adp/document-*/collaborate/tools-collaborate.ts`, Collaborate in the context menu of `rich` (Plicea 58) | `text-collaborate.mjs` "the host starts collaborating from the bar…" |
| FR-035, FR-036, SC-006 | `src/storage/collaborate/text.ts`, `patch.ts`, `host.ts` (`from`) | `text-collaborate.mjs` "a word the guest types shows at the host…", "two people typing in different blocks at once…", "fifty characters each typed in one paragraph at once are all kept…", "the host deletes the paragraph the guest's caret is in…", "the host's own text afterwards keeps all that was typed…"; `text-documents.test.ts` "two people typing in one block at once…" |
| FR-037 | `src/client/common/tool/shared/carets.tsx` | `text-collaborate.mjs` "each sees the other's caret, with its name" |
| FR-038 | `reversal` of `src/storage/collaborate/patch.ts` | `text-collaborate.mjs` "the guest's Undo takes back its own words and keeps the host's" |
| FR-040 | `tools-collaborate.ts` of both kinds | `hierarchy-collaborate.mjs` "hierarchy: a Markdown document under the area opens at the guest, and a word it types shows at the host" |
| SC-004 | `blocksWithin` of `md/tools-blocks.ts`, `KeptBlock` and the stretches of `rich` | `test/e2e/text-large.mjs` (open about 0.2 s and 0.5 s, a key 4 to 20 ms) |

## 3. Two traces read back

- **FR-033 to `write.mjs`.** The test compares the dropped `README.md` after the change with `'# Read me\n\nDropped in from elsewhere. Changed here.\n'`, so the file holds Markdown and no id. It then checks that the level's `.adp` has no entry for the README before the level changes, and has one for the README and one for the HTML file after a rename of another item. That is FR-033's own evidence: id and kind kept where every document keeps them, not in the file.
- **SC-004 to `text-large.mjs`.** `OPENS = 2000` and `KEY = 100` are asserted for each kind, for a 1 MB document, for a key typed at once and for a key typed after a change was written. That is SC-004's two numbers, measured on the program in a browser.

## 4. Found while tracing, and fixed in Plicea 55

- A heading whose words were all taken out was written as `## \`. The browser leaves a line break in an emptied block, and it was read back as a hard break. Now a block emptied of words is taken away.
- The rich view did not show what it wrote itself until the page drew the document again. The page draws the Explorer and the Properties after a change, not the document. So Enter left a paragraph as one block on screen, and what was typed next went into the following block. The view now shows its own text at once, and Enter puts the caret in the new block.
- The first Ctrl-click on a link to a file of the project offered to copy the address. The list of every item it searched is asked for the first time it is needed. When it did find the item it only selected it, where FR-006 says open. Now it is found in the hierarchy as drawn, and opened.

Each fix has a test in `markdown.mjs` that failed against the code before it.

## 5. Not covered, or not measured

- **FR-024**: the Toolbox is not tested, only the New menu. **FR-026**: what the New Project wizard offers is held only by the check that no shared file names the kinds.
- **FR-029**: tested for a guest who may only look, not for a level of a linked repository.
- **FR-030**: the light and dark themes are not compared.
- **FR-037**: carets are tested in Rich text, not in the Text view.
- **SC-006**: one change per step is tested, not 95% of 200 changes. About two of twelve local runs of `text-collaborate.mjs` failed in the Undo test, where the two pages were not yet alike when the wait ended.
- **SC-005**: the walk of section 6 was made by an agent in a browser, not by a person new to Plicea.
- **Known limits**: a 1 MB HTML document is parsed whole again after each written change (about 300 ms, after the key has shown). The carets of others in blocks not yet drawn do not show. At a guest, a picture of the project shows as its alt text.
- **The stable walk**: `diff.mjs` against `stable.json.br` reports 611 differences on `develop` that no entry explains. They come from earlier features (the canvas header, `autocomplete` of the Explorer's search, ids moved by earlier examples). This feature added one entry, for "Release notes".

## 6. Windows, and a person new to Plicea

**Windows.** Peter ran the quickstart on Fractal on 7 December 2026, at `develop` after Plicea 58: `git pull; npm ci; npm run check; node test/e2e/markdown.mjs; node test/e2e/html.mjs; node test/e2e/text-collaborate.mjs` in PowerShell. Every step passed: the check, the 8 tests of `markdown.mjs`, the 4 of `html.mjs` and the 18 of `text-collaborate.mjs`.

**A person new to Plicea.** An agent walked through both tools in the showcase as a newcomer would, at 1440 by 900, without the tests' helpers. It took these steps:

1. Right-click the level Documentation in the Explorer, then New, then Markdown document.
2. Type a name.
3. Open the document and type in its paragraph.
4. Press Enter and type a second paragraph.
5. Right-click the page.
6. Do the same for an HTML document.

The New menu offers both kinds with their icons. The document opens in Rich text with the format bar above it. The page's menu offers Collaborate. The Properties count the words and list the headings. It met two hurdles, both fixed in Plicea 62 with tests that failed before the fix:

- Enter at the end of a paragraph opened no new paragraph, and what was typed next joined the paragraph before it. Enter in the middle of a paragraph worked, which is the case the tests had covered.
- After the new document was named "Meeting notes", its heading still said "New Markdown document" (for HTML, its title and heading said "New HTML document"). A new document that is still what its kind starts one with now takes the name it is given.

Left as it is: the Toolbox says "Nothing can be added to Meeting notes here." for a text document, and the Properties cut a long heading short in the outline.
