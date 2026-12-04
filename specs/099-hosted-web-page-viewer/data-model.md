# Data Model: Web Pages in a Real Workspace of the Solution IDE Concept, Shown Read-Only From Their HTML and CSS

What this feature keeps, where, and what holds it together. The form of the files, key by key, is in [contracts/web-page-files.md](contracts/web-page-files.md); this page says what the things are and how they relate.

## What is kept, and where

| Thing | Where it is kept | Who writes it |
| --- | --- | --- |
| The entry of a page: its id and the name of its folder | One line of the `.adp` of its level, `{ id, folder }` | The commands of the hierarchy: add, move, delete, and rename for the folder's name |
| What identifies a page: its id, name, kind and icon | The first lines of the `.adp` of its folder | The commands of the hierarchy: add, rename, icon |
| Where the page's components come from, and the names of the components that can be added | `from` and `components` of that `.adp` | The storage of the showcase. In a real workspace: a person, as text |
| What is known of a section beside its HTML: its name, the kind of section, the component it is, its binding, its refresh, and whether it lacks a binding | One line of `sections` of that `.adp`, with the `id` of the section | The storage of the showcase. In a real workspace: a person, as text |
| What a section shows | Its element in `page.html`, directly in `body` | The storage of the showcase. In a real workspace: a person, with any tool for HTML |
| How the page looks | `page.css` | A person, with any tool for CSS |
| The width a page is looked at in, and the section that is marked | Nowhere: it is of the window (FR-002) | Nobody |

Nothing of a page is kept in a fourth file. `page.ded` is no file of a page any longer (FR-011).

## The things

- **Web page**: an element of a level of the kind `adp/web-page`. A folder with its `.adp`, `page.html` and `page.css`. It has an id that no other element of the project has, a name and optionally an icon of its own.
- **Section**: an element directly in the `body` of `page.html`. It has a place, which is its place among those elements, and optionally an `id` that no other section of the page has. What it shows is its element; nothing else of it is in `page.html`.
- **Section line**: a line of `sections` in the page's `.adp`, for the section whose `id` it carries: a name, optionally the kind of section (`nav`, `hero`, `cards`, `map`, `chart`, `form`, `table`, `footer`, `title`, `drop`), optionally the id of the item of the project the section is, its binding and its refresh in words, and `unbound: true` where it needs a binding and has none. A section has at most one line; a line has exactly one section.
- **Component**: what a section is an instance of. Either an item of the project, named by its id on the section's line, or one that comes from where `from` says, named on `components` by its name alone.
- **Style sheet**: the text of `page.css`. It is of the page alone.
- **The page's document**: what the page tool is handed: the sections in the order of `page.html`, each with its `id`, its element as `page.html` has it and what its line says; `components`; `from`; and the style sheet. It is made of the three files and is no file itself.

## What holds them together

- A section line names its section by the `id` of the element, never by its place: a section that is moved in `page.html` keeps its line.
- An `id` is on at most one section of a page and on at most one line of `sections`.
- A line whose `id` no section has is an error. A section without a line shows, under its `id` or its element's name.
- `component` names an item by its id, which stays when the item is renamed or moved. An id that no item of the project has is no error: the Properties say that the component is not found.
- The order of the sections is the order of `page.html`. The order of the lines of `sections` says nothing.

## States of a page in a real workspace

| State | When | What shows |
| --- | --- | --- |
| Shown | The three files are read into a document | The page, at the chosen width; a section that is clicked in the Properties |
| Read again | One of the three files changed on disk | The page as it was, until the new document is there (FR-018) |
| An error | A file is gone, empty, no text, cut short or in conflict; one `id` on two sections; a line without its section | The error panel names the file and what is wrong; the tool says it cannot read the file and draws no page |

A page of a real workspace has no state in which it is changed: its document is answered as one that is not written (FR-006).

## What the page tool makes of a section

| From | Made |
| --- | --- |
| The section's element in `page.html` | Elements of the IDE's page, built one by one from the closed list of the contract's section 5, in a shadow tree of the section's box |
| `page.css` | One style sheet for all sections of the page, with what would load something taken out |
| The section's line | The name on its mark, and what the Properties show |
