# Prompt queue designer

The companion of [prompt-queue.des](prompt-queue.des): what the designer type is for, the file in full, what Copy writes, and what DESL and FBL cannot say. Origin `etalii/prompt-queue`, kind Designer. Specified by etalii.adp spec [111-plicea-prompt-queue](../../specs/111-plicea-prompt-queue/plicea-prompt-queue.spec.md).

## Why it is useful

Prompt queue keeps the prompts you still have to give an AI in one place, in the order you mean to send them, each with the state it is in: prepared, being processed, or processed. You write the next prompts while the agent works on the last one, so no thought is lost while you wait, and you never wonder whether a prompt was already sent. Select one or several prompts and copy them in one gesture, in a form an AI reads as separate requests, and mark them as being processed in the same gesture. Because the queue is a plain Markdown file in your project, it is versioned with your work, readable in any editor, and as easy for an agent to read and update as it is for you.

## The file

A queue is one Markdown file whose name ends in `.prompts.md`: one file is one queue. Its form is the contract of spec 111, [contracts/prompt-queue-file.md](../../specs/111-plicea-prompt-queue/contracts/prompt-queue-file.md), which this section summarises; the binding [prompt-queue.fbl](prompt-queue.fbl) reads it. [examples/next-for-the-agent.prompts.md](examples/next-for-the-agent.prompts.md) is a queue with every state.

~~~~markdown
<!-- ded: 0.2 designer: etalii/prompt-queue -->
# Next for the agent

<!-- Each item under Prompts is one prompt to give an AI: ... Leave line 1 as it is. -->

- Description: What we ask the coding agent next.
- Target: Claude Code in the Atlas Platform repository
- Preamble: Work on these one after another.

## Prompts

- [x] **Fix**
  Correct the spelling of "outage" on the start page.
- [ ] **Docs** (processing)
  Describe the new outage map in the README.
- [ ]
  A prompt without a type.
~~~~

### The header

- **Line 1** is DED's envelope, `<!-- ded: 0.2 designer: etalii/prompt-queue -->`, also the binding's marker. The ending `.prompts.md` tells a queue from a single prompt (`.prompt.md`) and any other Markdown file (`.md`) by its name alone.
- The first heading of level 1 is the queue's **title**; a host shows it as the queue's name.
- An HTML comment under the title is the **legend**, for agents and people who read the file elsewhere. It shows in no viewer and is kept as written.
- The **fields** are the items `Description:`, `Target:` and `Preamble:` under the title, each given or not. A preamble of several lines continues on lines indented under its item.

### The entries

Each item under the heading `Prompts` that starts with a task list box is one **entry**:

| Written | State |
|---|---|
| `- [ ] **Type**` | Prepared |
| `- [ ] **Type** (processing)` | Processing |
| `- [x] **Type**` (or `[X]`) | Processed |

- The **type** is the bold text after the box, free text of one line, with `*`, `\` and `_` written as `\*`, `\\` and `\_`; an entry without a type has only its box.
- The **prompt** is every line under the item, each indented by two spaces, an empty line kept empty. It is written as typed, its own Markdown included: a list, a heading, a block of code.
- Any other line under Prompts is kept as written, as a note in its place.

A viewer that shows task lists shows Prepared and Processing as an unticked box, with "(processing)" after the type, and Processed as a ticked one.

## The JSON form

[prompt-queue.schema.json](prompt-queue.schema.json) describes what a queue means: `ded` and `designer` from line 1, `title`, `description`, `target` and `preamble`, and `entries`, each with `state` (`prepared`, `processing` or `processed`), `type` and `prompt`. `validate-examples.py` reads every example into it (`queues_from_markdown`).

## The designer

- **Rows.** The entries are rows in the order of the file, each with a status icon, the type and the prompt, under a header row that names the columns, with a line between every two rows. A prompt shows whole, the row as high as it needs. The fields of the header are above the rows.
- **Adding and changing.** An entry is added at the end, or above or below a row; it starts as Prepared, with the caret in its prompt. Every entry's type and prompt are changed in place, whatever its state. Entries are moved, deleted and pasted in as new Prepared entries.
- **Selection.** A click selects a row, Ctrl-click (Cmd-click on a Mac) adds or takes one out, Shift-click selects a range, Ctrl+A selects all.
- **Filter.** A bar above the rows has Search and Filter, as the knowledge designer's table has: conditions on the type (is, is not, contains, is empty, is not empty) and the status (is, is not), combined by all or any, each shown as an item removed with its cross. Rows left out are hidden, and the menu acts only on rows that show. The filter is kept by the host, never in the file.
- **The context menu** of a row acts on the selection: Copy, Copy + Set state to "Processing", Set state (Prepared, Processing, Processed), Add entry above, Add entry below, Move up, Move down and Delete.
- **Every change** writes only the lines of the entries or fields it touches; every other byte of the file stays as it was.

## What Copy writes

Copy puts plain text on the clipboard that pastes into an AI's prompt as it was meant, with nothing of the file's markup in it:

- for one entry, its prompt as written;
- for several, the preamble (when the header has one) and a blank line, then each entry in the order of the queue as a line `## <n>. <type>` (or `## <n>.`), a blank line and its prompt, the entries apart by a blank line. An entry whose prompt is empty is left out.

Copy + Set state to "Processing" copies and then sets every entry it copied to Processing, in one step of undo; when the clipboard cannot be written, it sets no state.

## What FBL reads of a prompt

- FBL 0.7's `bullets` family reads a prompt as its entry's continuation, up to its first nested item (FBL section 4.8); a prompt's own list is kept unbound, byte for byte, and a nested item with a box reads as one more entry. A host that reads the file by spec 111's contract, as Plicea does, reads the whole prompt. Until FBL can read every line of an item as its text, a host **SHOULD** read the queue by the contract.

## What stays with the host

- The icons and colours of the states, the selection, the menu's keys, the clipboard, the count shown after Copy, and how a typing run becomes one step of undo.
