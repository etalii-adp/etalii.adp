# Research: Markdown and HTML Documents in Plicea

What had to be found out before the plan, each as a decision, why, and what else was weighed. Read at `etalii.adp.ide.plicea` develop `8bc2fe4` and later, 2026-12-07.

## R1. What Plicea has today

- **Decision**: build on three things that exist and change two that are in the way.
- **Found**:
  - The kind Document (`adp/document-markdown`, `src/service/tools/adp/document-markdown/`, `src/client/tools/adp/document-markdown/`) keeps `.md`, opens in a tool whose document is `{ html }`, and draws that HTML with `dangerouslySetInnerHTML`. `src/service/backends/_example/kept.ts` turns a file into `{ html: text }` and back (`tool === 'doc'`), so the example files `examples/**/*.md` of that kind hold HTML on one line. The kind has no `files: true`, so a real workspace opens it as text.
  - The web page (spec 099) has `tools-safe.ts`: a section built node by node from a closed list of elements and attributes, from a tree the browser parsed and does not show, and a style sheet walked as rules without what loads. It lives in the web page's folder, so another tool cannot import it (`checks.mjs`).
  - The views row (`src/client/common/ide/views.ts`) has `rich` ("Rich text") and `designer` ("Designer"); a tool says its `shows`. The Text view of a document kept as a text file is the code editor on that file, and typing there is a person's write (etalii.adp #982).
  - Collaborate (spec 102) shares a document as objects with ids, each written as one line (`src/storage/collaborate/patch.ts`); a change sets objects whole and removes ids; the host carries it out and sends it to all. A tool says how in `src/service/tools/adp/<tool>/collaborate/tools-collaborate.ts` (a `SharedForm`). Presence carries `live`, an opaque text the tool alone reads.
  - Shared code still names the Document kind by its name `doc`: `kept.ts`, `_example/index.ts`, `_example/knowledge.ts`, `common/server/wizard-plan.ts`, `common/catalogue/kinds.ts` (`DEFAULT_ACCEPTS`), `common/catalogue/wizard.ts`, `common/server`'s empty seed, `src/client/wizard/wizard.ts`. FR-027 forbids that for both tools.
- **Why**: FR-027 and principle I: whatever the new tools need of the page goes through the tool contract, and what the shared code needs of a kind is declared by the kind.

## R2. Reading Markdown

- **Decision**: `micromark` with `micromark-extension-gfm`, through `mdast-util-from-markdown` and `mdast-util-gfm`, which give a tree of the document in which every node has its place in the text (line, column and offset of its start and end). All MIT, no other dependencies of note, ECMAScript modules that run in a browser and in Node.
- **Why**: editing in place needs to know which characters of the file a block and a word come from (FR-009, R4); this tree says it for every node, inline ones too. It follows CommonMark and GFM exactly (FR-002), and HTML within Markdown comes out as `html` nodes with their text, which the HTML side reads (FR-003).
- **Alternatives**: `markdown-it` (MIT) gives line ranges for blocks only, not for inline nodes, and is built to produce an HTML string, which the tool would then have to parse again; `marked` gives neither; writing a reader of our own is far from CommonMark's edge cases. Turning Markdown into HTML and drawing that HTML is refused outright: nothing of a document is handed to the browser as HTML (spec 099's contract, section 5).
- **Size**: about 70 KB minified, in the Markdown tool's own bundle, loaded when a Markdown document is first drawn (the kit's `later`, as Scribbles is).

## R3. Reading HTML so that it can be changed

- **Decision**: `parse5` (already a dependency, MIT) with its locations of source code, in the HTML tool's own bundle, loaded when an HTML document is first drawn. `checks.mjs` names that one module as the only page module that may import it.
- **Why**: FR-020 asks that an edit change only the elements it touches, to the character; that needs the place of every element's start tag, content and end tag in the file. The browser's `DOMParser` gives a tree without places. parse5 follows the HTML Standard as the browser does, so what the tool shows is what a browser would read (edge case of a document that is not well formed).
- **Alternatives**: the program parsing and sending places with the document: refused, because the published showcase runs the stores in the browser anyway (spec 105), and a second form of the document in the storage contract is more than one module in a bundle; parsing with `DOMParser` for showing and parse5 for places: refused, two trees that must agree.
- **Size**: about 45 KB minified gzipped, in that bundle alone.

## R4. Editing in place without touching other lines

- **Decision**: a document is its text and a list of **blocks**, each a range of the text (data-model). The rich view draws each block as its own element, which is `contenteditable` where the tool can write it back (an **editable block**). When a change of a block ends (R5), the tool writes the block's new text from what the element holds, and the document's text becomes the text before the block, the new block text, and the text after it, unchanged. A block whose text the tool cannot write back from what it shows (a construct it does not show, HTML it leaves out) is not editable in the rich view, says so on hover, and is edited in the Text view.
  - **Markdown**: the blocks are the top-level nodes of the tree, each from its first line to the line before the next block, blank lines included, so that the blocks put together are the file, byte for byte. A changed block is written in one form (contract, section 3): `**bold**`, `*italic*`, `` `code` ``, `~~struck~~`, `[text](address)`, `#` headings, `-` and `1.` lists, `- [ ]` and `- [x]`, `>` quotes, fenced code with the fence and language it had. Inline nodes the person did not change keep their own text: a word that was `__bold__` and was not touched stays `__bold__` (the element of each inline node carries its range, and an unchanged one is written as the text of its range).
  - **HTML**: the blocks are the children of `<body>` and the text around them; what is before `<body>`'s content (the head, the start tag of body) and after it are blocks of their own that the Designer view never edits. Within an editable block the same rule holds: an element whose content did not change is written as the text of its range, start tag with every attribute included, and a changed element as its original start tag, its new content and its original end tag. An element the view leaves out (FR-015) makes the block that holds it editable only around it: the editable units are the innermost elements of text whose whole content is shown.
- **Why**: FR-009 and FR-020 hold by construction: a byte outside the changed block is never rewritten, and inside it only what changed is.
- **Alternatives**: a WYSIWYG editor library (ProseMirror, Tiptap, Lexical) holds its own model of the document and writes it out whole, which changes lines nobody touched and adds a large dependency; showing a block's Markdown while its caret is in it (as some editors do) was weighed and kept as the fallback for blocks the tool cannot write back, because Peter asked for editing where a person reads (User Story 2).

## R5. One step of Undo

- **Decision**: a change of a block is one edit of the document through `host.documents.edit`, so it is one step of Plicea's Undo. Typing ends a change after 700 ms without a key, on leaving the block, on Enter, and before any button or key of the bar; a button or key of the bar is a change of its own.
- **Why**: FR-011 and FR-023; typing a word should not be a step a letter, and a format should be undone on its own, as in every text editor.

## R6. Typing of several people in one block

- **Decision**: a shared Markdown or HTML document is its blocks as objects (`{ id, after, text }`; data-model). A guest's change of a block carries the text the guest changed it from (`was`). Where the host's block no longer has that text, the host merges: the guest's change is the one stretch between the common start and the common end of `was` and the guest's text; the host's own change since is found the same way; the two are put together where they do not overlap, and where they do, both are kept, the one that reached the host first first (FR-036). `patch.ts` gets one optional member of `Lines`, `merged(held, incoming)`, which `applied` calls at the host and which knows no kind; the text forms provide it.
- **Why**: a block is small and a person types in one place at a time, so one stretch each is what happens; the merge then loses no character, in a few lines and without a dependency (principle V).
- **Alternatives**: a CRDT for text (Yjs, Automerge): it would be the only part of Plicea that keeps a document as something else than its file's text, and a large dependency for what blocks already make rare; diff-match-patch's fuzzy patches: they can drop a change they cannot place, which FR-036 forbids.
- **Ids**: the ids of blocks are made when a document is first shared and live as long as the collaboration; they are never written to the file (FR-033). A block that is added gets an id from its participant's counter, and its place is the block it comes `after`, so that two blocks added at one place at once both land, in the order they reached the host.

## R7. Carets of others

- **Decision**: the caret and selection of a participant travel in `live` of `presence`, as `{ block, from, to }` in offsets of the block's text, written as one line by the tool; the others draw a coloured bar or band with the name at the place, as Scribbles draws a live object. No message of the protocol changes.

## R8. Pictures that are files of the project

- **Decision**: one new call of the storage contract, `content.ReadPicture` (a project, a path relative to the document): the bytes of a file of the project whose content starts as a PNG, JPEG, GIF or WebP picture does, at most 5 MB, refused otherwise and for a path that leaves the project's root folder. The tool shows them as a `blob:` address, which the content security policy already allows.
- **Why**: FR-015 lets a picture show where it is a file of the project; `ReadFile` reads text only. Checking the first bytes, not the ending, keeps an SVG (which can hold script) and anything else out.

## R9. Links

- **Decision**: a click on a link does nothing but put the caret there; Ctrl-click (Cmd-click on a Mac) on an address that is relative and leads to a file of the project opens its item (one new member of the tool host's core, `items.byPath(from, path)`); on any other address it offers "Copy address" in a menu.

## R10. Where the shared parts go

- **Decision**: `src/client/common/tool/shared/safe-html.ts` takes `tools-safe.ts` of the web page, rewritten to build from a small interface of a node that both the browser's and parse5's trees provide; the web page imports it from there and keeps its look (its tests and `test/golden/page-look.json` hold that). `shared/blocks.ts` holds what both rich views share: the blocks, writing a block back into the text, the bar, typing that ends a change, carets of others. `shared/widths.ts` holds the width buttons of the web page, which the HTML tool offers too (FR-017).
- **Why**: FR-027: a tool's folder may not import another tool's, and the shared parts name no tool.

## R11. Shared code that names the Document kind

- **Decision**: the kind declares what the shared code asked by its name. `ToolKind` gets `text: true` (the document a tool reads is its file's text as it is, which replaces `TEXT` and `tool === 'doc'` in `kept.ts`), `everywhere: true` (a level takes it where it says nothing of what it takes, which replaces `DEFAULT_ACCEPTS`'s `doc`), and `brief: true` (a new project's brief is a document of it, which replaces `kind('doc')` in the wizard). The wizard's recipes name the type of the kind they add (`adp/document-markdown`), which is data. A unit test holds that nothing outside the tool folders names `doc` or `htmldoc` as a kind.

## R12. Converting the examples

- **Decision**: a script of the feature's tasks (not kept) turns each example `.md` of the kind from its one line of HTML into Markdown, and the e2e test of the examples compares the text each shows before and after; the YAML of `src/service/backends/_example/` that writes a document's HTML (`documents.otherwise`) is written as Markdown. One HTML example is added: `examples/atlas-platform/documentation/release-notes.html`, a page with its own style, a table, a list, a picture as a `data:` URL, and a script and a remote picture that do not show.
