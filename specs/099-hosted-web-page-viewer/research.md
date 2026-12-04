# Research: Web Pages in a Real Workspace of the Solution IDE Concept, Shown Read-Only From Their HTML and CSS

What had to be found out before the plan could be written, each with what was decided, why, and what was weighed against it. The paths are in `hosts/_experiments/hosted/` unless they say otherwise.

## R1. What a web page is today

- **Found**: the kind (`src/tools/adp/web-page/tools-kind.ts`) is kept as `['page.ded', 'page.html', 'page.css']`. The six example pages (five under `examples/atlas-platform/portal/pages/`, one at `examples/components/identity-access/sign-in-page/`) hold everything in `page.ded`, as JSON: 24 sections, each with `type`, `name`, `html`, `binding`, `refresh`, and one with `component` and one `unbound`; the names of eight components; and `from`. `page.html` and `page.css` are three lines that say they are the stored form.
- **Found**: the page tool (`tools-view.ts`, `tools-view.tsx`) hands the `html` of a section to the browser as HTML (`dangerouslySetInnerHTML`), in a box the tool draws (`.bk`, with the section's name in `.bl`). How a section looks is 130 lines of the tool's own style sheet (`tools-view.css`: `.b-nav`, `.b-hero`, `.b-cards`, `.ptable`, `.pbars` and the like), which name their colours as the custom properties of the IDE's theme for a page (`--page`, `--page-fg`, `--page-mut`, `--page-line`, `--page-soft`, `--page-brand`).
- **Found**: the HTML of the 24 sections uses `div`, `span`, `p`, `b`, `h2`, `label`, `table` with its parts, and one `svg` with `g`, `path` and `circle`; the attributes `class`, `style` (16 times: `display:flex`, a `margin`, the `height` of a bar) and those of the `svg`.
- **Found**: in a real workspace the catalogue gives a kind that is kept as the files of a folder no tool, unless it says `files: true` (`workspace/stores/catalogue.ts`), so a page opens as its folder and each file as text.

## R2. Where what a page shows, and what is known of it, are kept

- **Decision**: three files, each saying one thing ([contracts/web-page-files.md](contracts/web-page-files.md)): `page.html` holds the sections as the elements directly in `body`, `page.css` how they look, and the `.adp` of the folder a line for each section, which names its part of `page.html` by the `id` of its element. `page.ded` is gone. The order of the sections is the order of `page.html`.
- **Why**: FR-009 to FR-011. An `id` is what HTML has for naming a part, a browser and every HTML tool keep it, and it stays when the part is moved (FR-011). A line a section is the form of every list of an `.adp`, so git merges it line by line (FR-010).
- **Weighed**: the place of a section in `page.html` as its name: it changes when a section is moved. A comment before each section: a tool that formats HTML moves or drops it. The metadata as `data-` attributes in `page.html`: FR-009 asks for it in the `.adp`.

## R3. One document for the page tool, whoever holds the files

- **Decision**: the page tool goes on reading one document (`PageDocument`): its sections, each now with its `id` and its element as `page.html` has it; `components` and `from`; and `css`, the text of `page.css`. The storage of the showcase holds that document, as today, and writes the three files from it wherever it shows files. The program of a real workspace reads the three files into that document and answers it as the document of the page.
- **Why**: FR-014 asks that the showcase works as before, the Toolbox and the changes of a page included. With one document a change of a page in the showcase stays one write and one step of Undo, and the tool is the same code in both.
- **Weighed**: three reads by the page (the document, and the two other files beside it): a change in the showcase would be two or three writes, and one Undo would take back a part of it. A new call that writes several files as one command (spec 098 plans one, for its phase 6): not there yet, and not needed when the storage composes.

## R4. Reading `page.html`

- **Decision**: `page.html` is read with `parse5`, a parser of HTML that follows the HTML Standard, in Node alone: by the program of a real workspace and by the build that reads the examples. A section's `html` is the slice of the source its element is, from the parser's own positions, so nothing is written anew to read it. The reader is a module of its own (`src/storage/disk/page-html.ts`), which no page imports; writing `page.html` (`src/storage/disk/page.ts`) is the joining of lines and needs no parser.
- **Tried**, with `parse5` 8.1.1: a whole file gives the two sections with their offsets and no error; a file cut inside a tag gives the error `eof-in-tag` with its line; a file cut inside the text of a section gives no error, and that section has no end tag in its positions; a file that ends after a section, without `</body>`, gives no error and is a whole page. So "ends inside" is read from the tokenizer's errors of the end of the file and from a section that has no end tag.
- **Why**: HTML cannot be cut into its elements with patterns: a `>` in an attribute, a comment, and the text of a `script` all read as tags to a pattern. A parser of the Standard reads what a browser reads.
- **Weighed**: the browser's own parser, in the page: the program, which finds the errors of a page (FR-017), runs in Node and has none. A reader of the one written form alone: a page somebody wrote by hand or with another tool would be an error. `parse5` is MIT, and depends on `entities` (BSD-2-Clause) and nothing else; it is pinned like every dependency of the concept and is in the program's bundle and in no page's.

## R5. Showing HTML of a repository without running it

- **Decision**: the page tool builds each section node by node from a closed list of elements and attributes (the contract, section 5). It parses the section's `html` with the browser's own parser into a document that is not shown (`DOMParser`), in which no script runs and nothing is loaded, walks it, and makes what the list knows as Preact elements. Nothing of `page.html` reaches the browser as HTML: the tool has no `dangerouslySetInnerHTML` any more.
- **Why**: FR-016. Building from a list of what is known fails closed: an element or attribute nobody thought of is not shown. Since no HTML is written and read again, what the list let through is what the browser gets.
- **Weighed**: taking out what is known to be dangerous: the list of that is never whole. A frame with `sandbox` and a content security policy: the strongest wall, and a page that cannot be drawn as the showcase draws it: the frame of a section, its mark, the drop of the Toolbox and the tests of the showcase all work on the sections as elements of the IDE (FR-013, FR-014). A library that cleans HTML: one more dependency in every page for a hundred lines.
- **Where it is tested**: in a browser (SC-005), with a page whose `page.html` holds a script, a frame, a form, a link, a picture from the network, an `onclick` and a `style` with a `url(`: the test counts the requests and the scripts, and reads the elements that were made.

## R6. Keeping `page.css` to the page

- **Decision**: each section is drawn in a shadow tree of its own, inside the box the tool draws for it, with the page's style sheet as a constructed style sheet that all sections of the page share. Before it is used the tool walks its rules: `@import`, `@font-face` and `@namespace` are taken out, and so is every declaration whose value holds `url(`, `image-set(`, `image(`, `src(`, `element(` or `cross-fade(`, and every rule whose selector names `:host`. Of a rule for `:root`, `html` or `body` the custom properties and what text inherits are given to the box of each section. The box of a section is the containing block of what is in it and clips it (`contain: layout paint`).
- **Why**: FR-016 asks both ways: no rule of the page reaches the IDE, and nothing of it covers the IDE. A shadow tree is what the browser has for that, and it also keeps the IDE's own rules and ids out of the page. The rules are read from the style sheet as the browser parsed it, so an escape in the text of the file hides nothing. A constructed style sheet does not load an `@import`.
- **Found**: the custom properties of the IDE's theme are inherited into a shadow tree, so `var(--page-brand, #…)` in `page.css` gives the colour of the theme in the IDE, in the light and in the dark, and the value to fall back on in a browser.
- **Weighed**: one shadow tree for the whole page: the tool's own boxes would have to be in it, where a rule of the page could reach them. `@scope` around the rules: the sections stay elements of the IDE, whose ids and rules they then meet. Writing a prefix before every selector: selectors are a language of their own.
- **What it costs**: a selector that names two sections at once matches nothing, and what a page sets on `body` beside its text is not shown. The contract says so.

## R7. The look, before and after

- **Decision**: before anything of the look is touched, a test writes down what the browser computed for the parts of the six pages in the showcase, in the light and in the dark theme and at the three widths: fonts, colours, spacing and radii of the sheet, a section's box, its mark, and every kind of content (the header, the hero, a card, the map, a bar, a table's header and cell, a form's label and field, the footer, a warning), and the width and height of every section. The same test then holds the page tool to that record, in the showcase and on a clone.
- **Why**: FR-013 and FR-014 ask for the same look, and the rules move from the tool's style sheet into `page.css`. Spec 098 found a lost class this way (`test/e2e/table-look.mjs`).
- **How it reads a section**: through the open shadow tree of its box.

## R8. Read-only, and the reason

- **Found**: the IDE has one place that says why a document is not changed where its item can be (`unwritable` in `src/ide/model.ts`): the storage answered the document as one that is not written, and the IDE says "Read-only on disk". The fields of the Properties are locked by it (`src/ide/tools/shared.ts`); the Toolbox is locked for what a link brought alone (`lockedBy` in `src/ide/toolbox.ts`).
- **Decision**: the storage's answer of a document gets one string beside "not written": why. The program gives a web page "A web page is shown here, and not changed.", and refuses a write of it with the same words; the IDE shows the reason it was given, and "Read-only on disk" where it was given none. The Toolbox is locked by that reason as well, as it is for what a link brought. The page tool asks nothing about where it runs.
- **Why**: FR-006 and FR-007, and FR-015: the tool has nothing in a real workspace that the showcase has not. The reason is the storage's to give, as it is the storage that does not write.
- **Weighed**: the page tool, or the IDE, asking whether it is a real workspace: the tools know of no such thing today.

## R9. A change from outside

- **Found**: the program already marks an element as changed when one of the files its kind is kept as changes (`workspace/project.ts`), and a document that is held goes on showing while it is read again (spec 097, its map view).
- **Decision**: for a web page the `.adp` of its folder counts as one of those files, since a line of `sections` is a part of its document. Nothing else is needed for FR-004 and FR-018.

## R10. What the errors are, and who finds them

- **Decision**: the program finds them when it reads the project, as it finds those of every file (spec 096): a file of the page that is gone, empty, no text or cut short; one `id` on two sections; a line of `sections` whose `id` no section has. Each names its file and is repaired as text. A page with an error has no document, so its tool draws no page.
- **Why**: FR-017. The reader of `page.html` and the check of the lines are the same code that makes the document, so a page that has a document has none of these errors.

## R11. The files of a new page

- **Found**: a new element of a kind that is kept as the files of a folder gets the text of its document as the first of them and the others empty (`workspace/create.ts`, `workspace/hierarchy.ts`).
- **Decision**: a new page is written in the form of the contract: its `.adp`, its `page.html`, and `page.css` with the style sheet the concept's components are drawn with, in the showcase and in a real workspace. In a real workspace, and in a project of the showcase that started from nothing, its `page.html` has no section. In the showcase a new page of the example starts as it does today, with a header and an empty section (FR-014), which are two sections of its `page.html` and two lines of its `.adp`. That style sheet is one text, in the page tool's folder; the six example pages have it as their `page.css`, and a unit test holds them to it.
- **Why**: an empty `page.css` is an error (FR-017), and a page that is added in the showcase has to look as it does today (FR-014).
