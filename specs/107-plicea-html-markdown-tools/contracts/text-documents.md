# Contract: Markdown and HTML Documents

What a program that shows and changes a Markdown or HTML document of a Plicea project **MUST** do. The key words are those of RFC 2119 and RFC 8174.

## 1. The files

A Markdown document is one file `<name>.md`, an HTML document one file `<name>.html`, in the folder of its level, entered among `children` of that folder's `.adp` with `id`, `file`, `name`, `kind` and, where chosen, `icon` and `colour`. A program **MUST NOT** write anything into the file that the person did not write: no front matter, no comment, no attribute, no id. A program **MUST** keep a file's line ends, its encoding as it was read, and whether it ends in a line end.

## 2. What is shown

- Markdown **MUST** be read as CommonMark 0.31 with GFM's tables, task list items, strikethrough and autolinks. A construct outside them **MUST** show as its text.
- HTML, as a document and within Markdown, **MUST** be shown as section 5 of [spec 099's contract](../../099-hosted-web-page-viewer/contracts/web-page-files.md) says for `page.html`, with the document's `<style>` elements taken as that section takes `page.css`, and a picture shown also where its address is a relative path to a file of the project whose bytes are a PNG, JPEG, GIF or WebP picture of at most 5 MB.
- A program **MUST NOT** run a script, send a form, follow a link, or load anything a document names, but a picture as above.

## 3. What a change writes

A change in a rich view **MUST** change only the text of the blocks it touches (data-model, Block). Within a changed block, an inline node or element the person did not change **MUST** be written as the text it had. What a program writes for what the person changed:

| Change | Markdown | HTML |
| --- | --- | --- |
| Bold, italic, code, struck | `**…**`, `*…*`, `` `…` ``, `~~…~~` | `<strong>`, `<em>`, `<code>`, `<s>` |
| Link | `[text](address)` | `<a href="address">` |
| Heading 1 to 3, paragraph | `# ` to `### `, plain lines | `<h1>` to `<h3>`, `<p>` |
| Bulleted, numbered, check list | `- `, `1. `, `- [ ] ` / `- [x] `, indented by the marker's width | `<ul>`, `<ol>`, `<ul>` of `<li><input type="checkbox">` |
| Quote, code block, rule | `> `, a fence of three backticks (or the fence the block had) with its language, `---` | `<blockquote>`, `<pre><code>`, `<hr>` |
| Text | escaped where it would read as Markdown | escaped as HTML text |

A changed HTML element keeps its start tag and end tag as they were written.

## 4. Collaborate

A shared Markdown or HTML document is shared as spec 102 shares a document, with these objects and this merge:

- Its objects are its blocks (data-model, Shared block), each one line; the file is the texts of the blocks in their order. The `SharedForm`'s `kind` is the kind's name, `fileKind` its type.
- A change of a block that a participant sends **MUST** carry `was`. The host **MUST** merge a block whose text is not `was` any more: the stretch the participant changed and the stretch changed since are both applied where they do not overlap; where they do, the text the participant inserted **MUST** follow the text inserted before it reached the host, and no character inserted by either **MUST** be lost. The host **MUST** send the block it holds afterwards, without `was`.
- A participant's caret travels as `live` of `presence`: `{"block", "from", "to"}`.
- The host **MUST** check a block a guest sends as the document's kind reads it, and for HTML **MUST NOT** let a guest's page show anything section 2 forbids.

This is an amendment of spec 102's data model: a kind **MAY** say how an object it receives is merged with the one the host holds (`merged`); without it, an object is set whole, as before.
