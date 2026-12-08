# Data Model: The Prompt Queue

What the designer reads from a queue's file and writes back, as [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md) has it. The document of the tool is the text of the file (the kind is `text: true`); the model below is worked out from it, and every change is a splice of that text.

## Queue

| Field | Type | From the file |
| --- | --- | --- |
| `title` | string | The first `# ` heading of the header |
| `fields` | Field[] | The items of the header's list |
| `notes` | Note[] | Lines of the header that are neither title, legend nor field (kept, not shown) |
| `listAt` | line number or none | The line `## Prompts` |
| `rows` | (Entry or Note)[] | The list, in order |

## Field

| Field | Type | Notes |
| --- | --- | --- |
| `name` | `description`, `target`, `preamble` or another name | Another name is shown as a read-only note |
| `value` | string | Several lines for the preamble |
| `lines` | [from, to) | The lines of the file it is written on |

## Entry

| Field | Type | Rules |
| --- | --- | --- |
| `state` | `prepared`, `processing` or `processed` | FR-012; a new entry is `prepared` |
| `type` | string, one line | FR-013; escaped as the contract's section 3.3 says |
| `prompt` | string, any number of lines | FR-014; kept as typed |
| `extra` | string | What follows the type on the first line other than `(processing)`, kept |
| `lines` | [from, to) | The lines of the file it is written on, trailing blank lines included |
| `key` | string | Within a page only: the entry's place and its text, to keep a selection when the file changes (Edge Cases) |

## Note

A line or lines of the list that are no entry: `text` and `lines`. Shown in its place, read-only, never selected.

## State transitions

```text
prepared ──Copy + Set state to Processing──▶ processing ──Set state▶ processed
   ▲                                              │
   └──────────────── Set state (any to any) ──────┘
```

Every state can be set from every other by Set state or the status icon; Copy alone changes no state.

## Selection (page only, never written)

An ordered set of entry keys, with the row last clicked as its anchor for Shift-click. It is not part of the file and not shared.

## Filter (page only, never written; FR-035 to FR-037)

| Field | Type | Rules |
| --- | --- | --- |
| `match` | `all` or `any` | How the conditions combine; `all` when not set |
| `conditions` | Condition[] | Each `{ on: 'type' \| 'status', operator, values }` |
| `search` | string | Rows whose type or prompt holds it, ignoring case |
| `kept` | entry keys | Entries added while the filter is on, shown until it changes |

Operators: for `type`, `is`, `is-not`, `contains`, `is-empty`, `is-not-empty`; for `status`, `is` and `is-not` with one or more of `prepared`, `processing`, `processed`. Kept in the browser's storage by the queue's item id.
