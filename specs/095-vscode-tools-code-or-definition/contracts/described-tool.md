# Contract: A Described Tool for a Host That Draws

What `desktop/crates/adp-atd-host` answers and `vscode/src/core/described/` asks (research R2, R3). Every call takes and gives JSON text, is synchronous, and never throws: a failure is a result with `error`, a sentence for a person.

## Loading

`load(files) → { tool } | { error }`

- `files`: the description's files by name, as text: the root `.atd`, its parts, the grammar files it names.
- `tool`: a handle, with `origin`, `kind` (`diagram` or `designer`), `page`, `displayName` and `missing`, the capabilities the description requires that this build does not provide. A tool with any `missing` is not offered (FR-005).

## A document

Every call below names the tool and a `source`: `fileName`, `text`, and where there are any `registration`, `related`, `folder`, `links` and `linkPath`, as the frame's `Source` has them. A reading is kept by the source's texts; a caller manages nothing.

| Call | Gives |
|---|---|
| `findings(source)` | the frame's `Finding[]` |
| `view(source, options)` | the frame's `Scene` for a canvas; for a designer's page, what research T030 settles |
| `toolbox(source)` | `ToolboxEntry[]` |
| `fields(source, selection)` | `Field[]` |
| `actions(source, selection, options)` | `Action[]` |
| `edit(source, request, options, confirmed)` | `EditOutcome` |
| `fittedScales(source, today)` | `ViewOptions.scales`, or nothing |

## Edits

- A request is the frame's `EditRequest`. The outcome's `splices` are FBL's, as ranges of UTF-8 bytes of `source.text`; a changed registration is its whole new text.
- `refused`, `confirm`, `ask`, `editInPlace`, `open`, `openLinked`, `backlinks`, `lookup` and `pickPath` are answered as the Code version answers them; the same request is made again with `confirmed`, `params` or `picked`.
- A request answers from the source it is given. Nothing of an earlier request is remembered, so the text document and its undo history are the only state (vscode principle I).

## Not in this contract

What says which files are the tool's and what the host reads of one from outside (`claims`, `suggests`, new documents, exports, the links index, related files) stays with the tool type's Code version (research R5).
