# Contract: The Prompt Queue's File

This is the form of a prompt queue on disk (FR-005 to FR-009), which Plicea's designer, the binding `definitions/designers/prompt-queue.fbl` and the reader of `validate-examples.py` all hold to. Normative words are RFC 2119's.

## 1. The file

A prompt queue is one UTF-8 file whose name ends in `.prompts.md` (one file is one queue), with LF line endings and a final newline. It is Markdown (CommonMark with GitHub's task lists), in two parts: the **header** and the **list**.

~~~~markdown
<!-- ded: 0.2 designer: etalii/prompt-queue -->
# Next for the agent

<!-- Each item under Prompts is one prompt to give an AI: [ ] prepared, [ ] … (processing) being processed, [x] processed. Its type is the bold text after the box, its prompt the lines indented under it. Leave line 1 as it is. -->

- Description: What we ask the agent next on the Atlas Platform.
- Target: Claude Code in etalii.adp.ide.plicea
- Preamble: Work on these one after another; open one pull request for each.

## Prompts

- [x] **Fix**
  Correct the typo on the start page.
- [ ] **Docs** (processing)
  Describe the new outage map in the README.
- [ ] **Feature**
  Add a filter to the outage map:

  - by region
  - by severity

  ```ts
  filter({ region: 'North' })
  ```
- [ ]
  A prompt without a type.
~~~~

## 2. The header

Everything before the line `## Prompts` is the header.

1. Line 1 **MUST** be the DED envelope `<!-- ded: 0.2 designer: etalii/prompt-queue -->` (DED section 2), which is also the binding's marker.
2. The first heading of level 1 is the queue's **title**. A new queue's title is its name.
3. An HTML comment between the title and the fields is the **legend** for agents and people who read the file elsewhere. A new queue gets the legend above; the designer shows it nowhere and keeps it as it is.
4. The **fields** are the items of the one list of the header, each `- <Name>: <value>`, where `<Name>` is `Description`, `Target` or `Preamble`, in any case. A value of several lines (only the preamble needs it) continues on lines indented by two spaces. A field that is not given is not written. An item of another name is kept as it is and shown under the fields, read-only, as a note.
5. Any other line of the header is kept as it is.

## 3. The list

The list is every line after `## Prompts` to the end of the file.

1. Each **entry** is one item of the list that starts at the start of a line with `- [ ]`, `- [x]` or `- [X]`, followed by the rest of its **first line**: nothing, or a space and the type in bold, `**<type>**`, then, for an entry that is processing, a space and `(processing)`.
2. Its **state** is Processed for `[x]` and `[X]`, Processing for `[ ]` with `(processing)`, and Prepared for `[ ]` without it.
3. Its **type** is the text between `**` and `**`, with `\*`, `\\` and `\_` read as `*`, `\` and `_`; the designer writes a type with `*`, `\` and `_` escaped so, and with every line break turned into a space (FR-013).
4. Its **prompt** is the lines after its first line up to the next entry or the end of the file, each with its first two spaces taken away; a line that is empty stays empty. Trailing empty lines of an entry are not part of its prompt. The designer writes each line of a prompt with two spaces before it, and an empty line as an empty line, so that every line of the prompt, its own Markdown included, belongs to the entry (FR-007).
5. A line under `## Prompts` that is neither part of an entry nor empty (one that does not start with two spaces before any entry, or a top-level item that is not one of the three boxes) is a **note**: it is kept as it is and shown in its place, read-only. An entry whose first line has more after the type than `(processing)` keeps that text as a note of its own; its state is read from its box (Edge Cases: an unknown state).
6. A queue with no entry has `## Prompts` and nothing, or only notes, after it.

## 4. What the designer writes

1. A change of an entry (its state, type or prompt) **MUST** write only that entry's lines; a change of a field only that field's lines. Every other byte of the file **MUST** stay as it was (FR-009).
2. Adding an entry writes its lines at the place it is added; deleting one takes its lines out; moving one takes its lines out and writes them again, unchanged, at its new place.
3. A file whose last entry has no final newline gets one only when that entry is written.
4. A file without `## Prompts` gets it, after a blank line at the end of the header, when its first entry is added.

## 5. What Copy puts on the clipboard (FR-023)

For one entry, its prompt as it is, and nothing else.

For several entries, plain text in this order:

1. the preamble, when the header has one, then a blank line;
2. for each entry, in the order of the queue: a line `## <n>. <type>` (or `## <n>.` without a type), where `<n>` counts from 1 among the entries copied; a blank line; its prompt as it is; and a blank line between it and the next entry.

Entries whose prompt is empty are left out and do not take a number. The text ends with one newline. No state, box, list marker or indentation of the file is in it.

Example, for the Docs and Feature entries above with the preamble:

~~~~text
Work on these one after another; open one pull request for each.

## 1. Docs

Describe the new outage map in the README.

## 2. Feature

Add a filter to the outage map:

- by region
- by severity

```ts
filter({ region: 'North' })
```
~~~~

## 6. What is not in the file

The filter and the search of the Designer view (FR-035 to FR-037) are a person's view of the queue, kept in their browser, and never written into the file.
