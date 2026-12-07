# Data Model: Markdown and HTML Documents in Plicea

## Kinds

| Kind | Type | Name | Label | Kept as | Tool | Word | Shows | Declares |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Markdown document | `adp/document-markdown@0.0.1` (unchanged) | `doc` (unchanged) | "Markdown document" | `<name>.md` | `markdown` | Editor | `text`, `rich` | `files`, `text`, `everywhere`, `brief`, `areas: [Knowledge management, Documentation]` |
| HTML document | `adp/document-html@0.0.1` (new) | `htmldoc` | "HTML document" | `<name>.html` | `html` | Editor | `text`, `designer` | `files`, `text`, `areas: [Documentation]` |

`text: true`, `everywhere: true` and `brief: true` are new members of `ToolKind` (research R11). The name `doc` stays so that what the storage keeps of open windows and the `.adp` files of every project stay as they are; the tool changes its name from `doc` to `markdown`, which nothing outside the tool folders names.

## Where a document is kept (FR-033)

The entry of the document among `children` of its folder's `.adp`, as for every file element (`project-format.md`, section 4):

```yaml
children:
  - { id: 54zrw7zqtjdmt4wlb2bouksn3, file: onboarding-guide.md, name: "Onboarding guide", kind: adp/document-markdown@0.0.1 }
  - { id: 0f3k9q2m7x1c5v8b4n6z0s2d4, file: release-notes.html, name: "Release notes", kind: adp/document-html@0.0.1 }
```

The file holds the document's text and nothing Plicea adds. A web page's `page.html` is never an HTML document (the web page's kind has its folder's files for itself, `project-format.md` section 4).

## The document a tool reads

The text of the file as it is (`text: true`): no JSON around it, no line end added or taken. The storage hands it to the tool and writes back what the tool hands it.

## Block

A stretch of the document's text, with:

| Field | Meaning |
| --- | --- |
| `from`, `to` | Offsets in the text. The blocks of a document cover it without a gap or an overlap, in order. |
| `type` | Markdown: `heading`, `paragraph`, `list`, `quote`, `code`, `table`, `rule`, `html`, `other`. HTML: `head` (everything up to and with `<body>`'s start tag), `element`, `text`, `tail` (from `</body>` on). |
| `editable` | Whether the rich view can write it back (research R4). `head`, `tail`, `html` and `other` never are; an HTML `element` is where its whole content is shown or its editable units are. |

The blocks are worked out from the text each time it changes, and are not kept.

## Shared block (Collaborate)

A block as a collaboration holds it, written as one line of JSON:

| Field | Meaning |
| --- | --- |
| `id` | Made when the document is first shared (`b1`, `b2`, … at the host; `<participant>.<n>` for a block a participant adds). Never written to the file. |
| `after` | The id of the block it follows; empty for the first. |
| `text` | The block's text. |
| `was` | Only in a change a participant sends: the text the participant changed. The host merges with it (research R6) and sends the block without it. |

`settled` orders the blocks by `after`, blocks that follow the same block in the order they reached the host, and puts a block whose `after` is gone after that block's own `after`. The document is the texts of the blocks in that order.

## Caret (presence `live`)

`{"block": "<id>", "from": <offset>, "to": <offset>}`: where a participant's caret is, or what they selected, in the text of a block.

## State transitions of a change in a rich view

```text
idle ──key in a block──▶ typing ──700 ms quiet / leave block / Enter / bar──▶ written (one edit, one Undo step) ──▶ idle
idle ──button or key of the bar──▶ written ──▶ idle
```
