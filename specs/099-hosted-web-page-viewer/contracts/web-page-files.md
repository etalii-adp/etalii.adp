# Contract: the files of a web page

What the folder of a web page holds in the solution IDE concept (`hosts/_experiments/hosted/`): its `.adp`, its `page.html` and its `page.css`, how they are read into the page its tool shows, what the tool shows of them and what it never does, and which errors they give. The key words **MUST**, **MUST NOT**, **SHOULD** and **MAY** are those of RFC 2119 and RFC 8174. `project-format.md` of the concept gets this as a section of its own, and is the one place it is said once the feature is built.

## 1. The folder

A web page is a folder element of the kind `adp/web-page` (`project-format.md`, section 4): its level enters it as `{ id, folder }`. The folder holds three files, and each says one thing:

| File | Holds | Read by |
| --- | --- | --- |
| `.adp` | What identifies the page, where its components come from, and a line for each section with what is known of it beside its HTML (section 2) | Every program that reads a level, and the page tool |
| `page.html` | What the page shows: its sections, as HTML (section 3) | A browser, and the page tool |
| `page.css` | How the page looks, as CSS (section 4) | A browser, through the `link` of `page.html`, and the page tool |

What a section shows **MUST** be in `page.html` and nowhere else, and how it looks in `page.css` and nowhere else. A file `page.ded` is no file of a web page: where a folder still holds one it is a file beside the page's own, and is text.

## 2. `.adp`: the metadata of a page

The settings of a folder element (`project-format.md`, section 3), with three keys of this kind after the keys every folder has:

| Key | Holds | Written |
| --- | --- | --- |
| `from` | Where the page's components come from, in words, as `"Design system @ develop"` | When it says something |
| `components` | The names of the components that can be added to the page, as a list on the key's own line | When it has any |
| `sections` | What is known of each section beside its HTML, a line a section | When it has any |

One line of `sections` is one section. Its keys, in the order they are written:

| Key | Holds | Written |
| --- | --- | --- |
| `id` | The `id` of the section's element in `page.html`. It is how the line names its part of the HTML, and it stays when the part is moved | Always |
| `name` | What the section is called | Always |
| `type` | The kind of section: `nav`, `hero`, `cards`, `map`, `chart`, `form`, `table`, `footer`, `title` or `drop` | When it has one |
| `component` | The id of the item of the project the section is, where its component is one of the project's own | When it is one |
| `binding` | What its data comes from, in words | When it says something |
| `refresh` | How often its data is read again, in words | When it says something |
| `unbound` | `true` where the section needs a binding and has none | When `true` |

```yaml
id: 0zqjsr2fe75sn170ak47vidiq
name: "Home"
kind: adp/web-page@0.0.1
from: "Design system @ develop"
components: ["Header", "Card grid", "Map", "Chart", "Form", "Table", "Footer", "Live outage map"]
sections:
  - { id: header, name: "Header", type: nav, binding: "Static", refresh: "On load" }
  - { id: hero, name: "Hero", type: hero, binding: "Static", refresh: "On load" }
  - { id: cards, name: "Card grid", type: cards, binding: "Data analysis / Outage heatmap", refresh: "On load" }
  - { id: footer, name: "Footer", type: footer, binding: "Static", refresh: "On load" }
```

Rules:

- The order of the sections of a page is the order of their elements in `page.html`. The order of the lines of `sections` says nothing; a writer writes them in the order of the page.
- An `id` **MUST** be on one line of `sections`, and **MUST** be the `id` of one section of `page.html` (section 7).
- A section of `page.html` that no line names shows all the same (section 5).
- What a union merge of git leaves is read as for every list of an `.adp` (`project-format.md`, section 7): `sections` more than once is one list, the same line twice is one line, and two different lines with one `id` are an error.

## 3. `page.html`: what the page shows

HTML, in UTF-8. A reader reads any HTML a browser reads, with the rules of the HTML Standard for what is not well formed.

- **The sections of a page are the elements directly in `body`**, in their order, whichever element each is. `script`, `style`, `template`, `noscript`, `link`, `meta`, `base` and `title` directly in `body` are no sections. Text directly in `body`, outside every element, is no section and is not shown.
- **A section is named by the `id` of its element.** A section without an `id` cannot be named by a line of the `.adp`.
- **Two sections of one page MUST NOT have one `id`.**
- **What is in `head` is not read**, the `link` to `page.css` included: the style sheet of a page is the `page.css` of its folder.

A program that writes `page.html`, as the storage of the showcase does and as a program that makes a new page does, writes it in one form, so that a file in that form that is read and written again is the same bytes:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Home</title>
<link rel="stylesheet" href="page.css">
</head>
<body>
<section id="header"><div class="b-nav"><b>Atlas Energy</b><span>Home</span><span>Outage map</span></div></section>
<section id="hero"><div class="b-hero"><h2>Is the power on in your street?</h2><p>Check live outages, follow repairs and see when power is expected back.</p></div></section>
</body>
</html>
```

- LF line endings, ending in one newline.
- `title` is the page's name when the file was written. Renaming a page in a real workspace does not write `page.html`.
- Every section is its element, whole, on one line, so that git merges two people's sections line by line.

Nothing in a real workspace writes `page.html` of a page that is there (section 8).

## 4. `page.css`: how the page looks

CSS, in UTF-8. Every rule of it is of the page alone. The pages of the concept name their colours as the custom properties the page tool gives its sheet (`--page`, `--page-fg`, `--page-mut`, `--page-line`, `--page-soft`, `--page-brand`), each with the value of the light theme to fall back on, as `color: var(--page-brand, #1565c0)`: a browser that opens `page.html` shows the page in those values, and the page tool shows it in the theme of the IDE.

A new page is given the style sheet the concept's components are drawn with, so that `page.css` is never empty.

## 5. What the page tool shows

The page tool shows a page as its sections, one under the other, on its sheet, at the width that was chosen. For each section:

- **Its element is built node by node** from `page.html`, from a closed list of elements and attributes. Nothing of `page.html` is handed to the browser as HTML.
- **It is in a tree of its own** (a shadow tree), with the page's style sheet: a rule of `page.css` reaches the sections of the page and nothing of the IDE, and no rule of the IDE reaches a section.
- **The frame around it is the tool's**: the mark of a section that is clicked, with its name, and the outline under the pointer.

What is shown of the HTML:

| Of `page.html` | Shown |
| --- | --- |
| Elements of text, of structure, of lists and of tables; `label`, `button`, `input`, `select`, `option` and `textarea`; `svg` with its shapes (`g`, `path`, `circle`, `rect`, `line`, `polyline`, `polygon`, `ellipse`, `text`, `tspan`) | As they are |
| `a` | As its text, without its `href`: a link is not followed |
| `form` | What is in it, without the form: nothing is sent |
| `img` | With a `src` that is a `data:` URL of a PNG, JPEG, GIF or WebP picture; otherwise as its `alt` |
| `script`, `style`, `iframe`, `frame`, `object`, `embed`, `template`, `noscript`, `link`, `meta`, `base`, `audio`, `video`, `canvas`, `math`, and in `svg`: `use`, `image`, `foreignObject`, `a`, `script`, `style` | Not at all, with what is in them |
| Any other element | What is in it, without the element |
| The attributes `class`, `id`, `title`, `lang`, `dir`, `role`, `aria-*`, `colspan`, `rowspan`, `scope`, `for`, `type`, `value`, `placeholder`, `checked`, `selected`, `disabled`, `alt`, `width`, `height`, and of `svg` the attributes of geometry and of paint | As they are, without a value that holds `url(` |
| `style` | The declarations of a closed list of properties (size, margin, padding, how a box is laid out, text and colour) whose value names nothing to load |
| Any other attribute: `href`, `src`, `srcset`, `action`, every `on…`, `name`, and the rest | Not at all |

What is taken of the CSS:

| Of `page.css` | Taken |
| --- | --- |
| A rule for elements, classes and ids, also inside `@media`, `@supports` and `@layer`; `@keyframes` | As it is |
| A rule for `:root`, `html` or `body` | Its custom properties and what text inherits (font, colour, line height, letter spacing, alignment), given to the box of each section |
| `@import`, `@font-face`, `@namespace` | Not at all: nothing is loaded |
| A declaration whose value holds `url(`, `image-set(`, `image(`, `src(`, `element(` or `cross-fade(` | Not at all |
| A rule whose selector names `:host` | Not at all |

A program **MUST NOT** run a script of a page, send a form of it, follow a link of it, or load anything it names, from the network or from the computer. The box of a section is the containing block of everything in it and clips it, so that nothing of a page covers anything of the IDE.

A selector that names two sections at once, as `section + section`, matches nothing: each section is in a tree of its own.

Of a section that a line of `sections` names, the Properties show its name, where its component is from (the item `component` names, or else `from`), its place among the sections, its binding and its refresh. Where `component` names an item that is not in the project, they say that the component is not found. Of a section no line names, they show its `id`, or else its element as `<section>`, as its name, and its place.

## 6. One page, in the showcase and in a real workspace

The page tool is handed one document, whoever holds the files:

| Member | From |
| --- | --- |
| `sections`, each with `id`, `html` (its element as `page.html` has it), and `name`, `type`, `component`, `binding`, `refresh`, `unbound` | `page.html` for the first two, the line of `sections` with that `id` for the rest |
| `components`, `from` | The `.adp` |
| `css` | `page.css` |

The storage of the showcase holds that document and writes the three files from it. The program of a real workspace reads the three files into it. A page of the examples is the same three files in both.

## 7. Errors

Each is an error as spec 096 has it (its FR-024 to FR-026): in the error panel with what is wrong, no page drawn from a part of it, the file opened as text from its row there, and gone when the file is repaired.

| When | Message |
| --- | --- |
| `page.html` or `page.css` is not there | `"<name>" is a web page and its file, <path>, is not there.` |
| `page.html` or `page.css` is empty: no bytes, or white space alone | `<path> cannot be read. It is empty.` |
| `page.html` or `page.css` is no text, or is larger than what is opened | As for every file |
| `page.html` ends inside a tag, a comment or a section that is not closed | `<path> cannot be read. It ends inside <what> that starts on line <n>.` |
| Two sections of `page.html` have one `id` | `<path> cannot be read. The id "<id>" is on two sections, on lines <a> and <b>.` |
| A line of `sections` names an `id` no section of `page.html` has | `<folder>/.adp names the section "<id>", which <folder>/page.html does not hold.` |
| The `.adp` holds a key the form does not know, or two different lines of `sections` with one `id` | As for every `.adp` |
| A file holds git's conflict markers, or git lists it as unmerged | As for every file |

## 8. A real workspace shows a page, and does not change it

- The page tool writes none of the three files: the storage answers the document of a web page as one that is not written, with the reason "A web page is shown here, and not changed.", and refuses a write of it with that reason.
- The Toolbox offers nothing for it, and the Properties of a section show its values without a way to change them.
- Renaming, moving and deleting a page and giving it an icon are commands of the hierarchy, as for every folder element: they write the `.adp` of the page and of its level, and keep the lines of `from`, `components` and `sections` as they are.
- A new page is written in the form of this contract: its `.adp`, a `page.html` with no section, and its `page.css`.
- `page.html` and `page.css` are files of the folder: they show in the File System view, and each opens as its text.
