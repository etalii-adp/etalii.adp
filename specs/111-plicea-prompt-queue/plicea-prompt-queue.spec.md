# Feature Specification: The Prompt Queue, a Designer for the Prompts Still to Be Sent to an AI, Kept as One Markdown File

**Feature Branch**: `features/111-plicea-prompt-queue` (written on a cloud session's branch, `claude/project-thread-40lavs`)

**Created**: 2026-12-08

**Status**: Completed (2026-12-08). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-08 (13:54 Berlin, decision card "Approve spec 111 (Prompt queue) so I plan and build it?", option "Approve as written"). On an earlier card (13:51 Berlin) he chose "Spec first"; see [plan.md](plan.md). Amended on 2026-12-08 at his words: "The idea is that one .md file maps onto one queue" (13:58 Berlin), and on a card (14:13 Berlin, "Keep .prompts.md") that the file keeps its `.prompts.md` ending (FR-001, FR-004); "also make it possible to filter for prompt types and status" and "for that use the same concepts already available, for example in the knowledge designer" (14:13 Berlin), User Story 2 scenario 8 and FR-035 to FR-037.

**Input**: Peter, 2026-12-08: "Add a new tool that stores information in a markdown but is optimized to maintain a list of prompts that still need to be send to an AI. The tool should be a designer, not a diagram. In markdown it should be stored as a big list with a header, where the header has the meta-data. In the designer, the list is clearly separated in terms of entries (i.e. there are lines between the text). The user can add new entries and modify the previous ones. Each entry also has columns: a type column (free text, single line), and a prompt (free text, multi line). Also there is a status icon at the start: "Prepared", "Processing", "Processed". using row selection (single row and multi-row), and then using the context menu the user can also very quickly copy and paste all texts in a format on the clipboard that can be pasted into an AI prompt. In the same context menu, the user can also change the state of one or more rows, and has the option to "Copy + Set state to "Processing". This tool should also be added to other places in the ADP ecosystem + a description on why it is so useful."

## Context

People who work with AI agents (Claude Code, a chat assistant, an agent of a pipeline) think of the next things to ask faster than an agent finishes the last one. The prompts pile up in a scratch file, a chat draft or a note: some are written and waiting, one is with the agent now, some are done. Nothing tells which is which, a long prompt is hard to tell from the next one in a plain text file, and sending three of them at once means selecting, copying and gluing text by hand. A prompt that was sent is easily sent again, and one that was written is easily forgotten.

Plicea has a kind for one prompt (`adp/ai-prompt`, kept as `.prompt.md` and opened in the code editor). It has nothing for the queue of prompts that a person keeps beside an agent. This feature is that tool: the **Prompt queue**, a designer by ADP's terminology (a form-based layout with nothing connected), whose document is one Markdown file that reads well in any other program.

### Why it is useful

This paragraph is the description that goes with the tool everywhere it is listed (FR-030 to FR-033).

> **Prompt queue** keeps the prompts you still have to give an AI in one place, in the order you mean to send them, each with the state it is in: prepared, being processed, or processed. You write the next prompts while the agent works on the last one, so no thought is lost while you wait, and you never wonder whether a prompt was already sent. Select one or several prompts and copy them in one gesture, in a form an AI reads as separate requests, and mark them as being processed in the same gesture. Because the queue is a plain Markdown file in your project, it is versioned with your work, readable in any editor, and as easy for an agent to read and update as it is for you.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A new tool, a designer, whose document is Markdown | FR-001 to FR-004 |
| C2 | Stored as one big list with a header that holds the metadata | FR-005 to FR-009 |
| C3 | The entries clearly separated, with lines between them | FR-010, FR-011 |
| C4 | Columns: a status icon (Prepared, Processing, Processed), a type (one line) and a prompt (several lines) | FR-012 to FR-014 |
| C5 | Adding entries and changing earlier ones | FR-015 to FR-019 |
| C6 | Selecting one and several rows | FR-020, FR-021 |
| C7 | A context menu that copies the selected prompts in a form an AI prompt takes | FR-022 to FR-024 |
| C8 | ... that sets the state of one or more rows, and "Copy + Set state to Processing" | FR-025, FR-026 |
| C9 | Everything else a tool of Plicea does: undo, read-only levels, themes, a real workspace, examples | FR-027 to FR-029 |
| C10 | The tool in the other places of the ADP ecosystem, with the description of why it is useful | FR-030 to FR-034 |
| C11 | Filtering by type and status, with the knowledge designer's concepts (added with the amendment) | FR-035 to FR-037 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person keeps the prompts they still have to send (Priority: P1)

A person works with an agent on the Atlas Platform. While it builds the first change, they open the prompt queue "Next for the agent" in the project's Documentation area and add three entries: the type "Fix" with a prompt of one line, the type "Feature" with a prompt of twelve lines that holds a list and a block of code, and the type "Docs" with a prompt of two lines. Each shows as a row of its own, with a line between it and the next, a status icon at its start that says "Prepared", its type, and its prompt as it was written, every line of it. They notice a mistake in the second prompt, click in it and correct it. They drag the "Docs" entry above the "Feature" entry, since it should go first.

**Why this priority**: keeping and reading the queue is what every other story works on.

**Independent Test**: make a new prompt queue in the showcase and in a real workspace, add the three entries above, change one, move one, and read the file afterwards in a plain text editor and in a common Markdown viewer.

**Acceptance Scenarios**:

1. **Given** a level that takes documents, **When** a person adds a Prompt queue from the Toolbox or the New menu, **Then** it is made as one Markdown file and opens with its header and an empty list, ready for its first entry.
2. **Given** an open prompt queue, **When** the person adds an entry, **Then** a new row appears with the status Prepared, its type and prompt empty and the caret in its prompt, and it is in the file within a second.
3. **Given** a row, **When** the person changes its type or its prompt, **Then** the row shows the change and the file holds it; the type stays one line, and the prompt keeps every line break, list, and block of code typed into it.
4. **Given** several rows, **When** the person looks at them, **Then** each row is clearly apart from the next, with a line between them, and a long prompt shows whole, not cut off.
5. **Given** a row, **When** the person moves it up or down, **Then** the order of the rows and of the entries in the file changes to match.

---

### User Story 2 - A person sends several prompts to an AI in one gesture (Priority: P1)

The agent has finished. The person clicks the "Fix" row, Shift-clicks the "Docs" row, so that both and nothing else are selected, right-clicks one of them and chooses **Copy + Set state to Processing**. They paste into the agent's prompt: the two prompts arrive as two numbered requests, each under its type, with nothing of the queue's markup in them. In the queue both rows now show the icon of Processing. When the agent is done, they select both again and choose **Set state › Processed** from the same menu.

**Why this priority**: copying the prompts out, and knowing which went out, is what the tool is for.

**Independent Test**: select one row, then several rows that are not next to each other, use every item of the context menu, paste the clipboard into a plain text field and compare it with FR-023, and read the file's states afterwards.

**Acceptance Scenarios**:

1. **Given** a queue, **When** the person clicks a row, **Then** only that row is selected; Ctrl-click (Cmd-click on a Mac) adds a row to the selection or takes it out, Shift-click selects every row from the last one clicked, and Ctrl+A selects them all.
2. **Given** a selection, **When** the person opens the context menu on a selected row, **Then** it offers Copy, Copy + Set state to Processing, Set state (Prepared, Processing, Processed), Add entry above, Add entry below and Delete, and acts on every selected row.
3. **Given** a selection of one row, **When** the person chooses Copy, **Then** the clipboard holds that row's prompt as it was written, and nothing else.
4. **Given** a selection of several rows, **When** the person chooses Copy, **Then** the clipboard holds their prompts in the order of the queue, as FR-023 says.
5. **Given** a selection, **When** the person chooses Copy + Set state to Processing, **Then** the clipboard holds what Copy would put there, and every selected row shows Processing, as one step of Undo.
6. **Given** a selection, **When** the person chooses a state under Set state, **Then** every selected row has that state, in the designer and in the file, as one step of Undo.
7. **Given** a selection and no text being typed, **When** the person presses Ctrl+C, **Then** it does what Copy does.
8. **Given** a queue of many entries, **When** the person adds a filter "Status is Prepared" and "Type is Fix or Docs" in the bar, or chooses Filter in the Type column's menu, **Then** only those rows show, the bar says how many of how many, and Ctrl+A then Copy + Set state to Processing acts on those rows alone.

---

### User Story 3 - The queue reads as Markdown everywhere else (Priority: P2)

The person opens the queue's file in another editor, and on GitHub. It reads as a document: a title, a few lines of metadata, and one list in which every entry shows its state, its type and its prompt, the prompted text written as it was typed. An agent that is told to "take the next prepared prompt from the queue" reads the file, finds the first entry in the state Prepared, and after doing it marks it Processed in the same file; the designer shows that change when the file changes.

**Why this priority**: a queue that only Plicea can read would be a step back from the scratch file it replaces.

**Independent Test**: read the example queue as text, in a common Markdown viewer, and through the definition's binding; change an entry's state and prompt in a text editor and open the queue in Plicea.

**Acceptance Scenarios**:

1. **Given** a prompt queue's file, **When** it is read in a common Markdown viewer, **Then** it shows a title, its metadata and one list, and every entry's state, type and prompt can be read in it.
2. **Given** a prompt queue's file changed in a text editor, an entry added, a state or a prompt changed, **When** the queue is opened or is open in Plicea, **Then** the designer shows the change.
3. **Given** a change made in the designer, **When** the file is compared with git before and after it, **Then** only the lines of the entries changed differ, and the header and every other entry are as they were, to the character.
4. **Given** a prompt queue open in its Designer view, **When** the person presses Text, **Then** its Markdown shows as it is kept and can be changed there, and Designer brings the rows back.

---

### User Story 4 - A person who has never used Plicea starts a queue (Priority: P2)

A person opens the showcase for the first time and finds the example prompt queue. Without help they add an entry, give it a type and a prompt, copy it with its state set to Processing, and see where it went.

**Why this priority**: every host test of this project checks that a new user meets no error or hurdle, and a tool this small should need no explanation.

**Independent Test**: a person new to Plicea does the steps above in the showcase, and the time and every hesitation are written down.

**Acceptance Scenarios**:

1. **Given** the showcase, **When** a new person opens the example prompt queue, **Then** it opens in its Designer view, and its rows, their states and their menu can be found without help.
2. **Given** an empty queue, **When** it opens, **Then** it says in one line how to add the first entry.

### Edge Cases

- A queue with no entries shows its header and one line that says how to add an entry.
- A prompt that holds Markdown of its own (a list, a heading, a block of code, a line that starts with `-`) is kept and copied as it was typed, and is never read as a new entry or as part of the header.
- A prompt that is empty is kept; Copy leaves it out of what it copies, and says so when every selected prompt is empty.
- A type that is empty is kept; Copy then gives the entry only its number (FR-023).
- A type into which several lines are pasted keeps them as one line, the breaks turned into spaces.
- An entry in the file whose state the designer does not know shows the state as unknown, is kept as it is, and gets a known state only when a person sets one.
- Text in the file between entries or after the list that is not an entry is kept as it is and shown as a note in its place.
- A queue of 1,000 entries opens, scrolls and is selected in without the page stalling (SC-004).
- A queue in a level the person may not change shows its rows and lets them be selected and copied, but not changed; Copy + Set state to Processing copies and says that the state could not be set, and why.
- Another program changes the file while the queue is open: the designer shows the new content, and a selection keeps the entries that are still there.

## Requirements *(mandatory)*

### Functional Requirements

#### The tool and its document

- **FR-001**: There **MUST** be a new kind, the **Prompt queue**, an item of which is kept as one Markdown file whose name ends in `.prompts.md`: one file is one queue, and one queue is one file. It opens in the Prompt queue designer.
- **FR-002**: The Prompt queue **MUST** be a designer by ADP's terminology (a form-based layout with nothing connected); its view buttons **MUST** be Text and Designer, with Designer at the right, where a queue opens.
- **FR-003**: The kind **MUST** be in the set of the AI's kinds beside the Prompt (`adp/ai-prompt`), and the Prompt **MUST** stay as it is.
- **FR-004**: A Prompt queue **MUST** be made from the Toolbox and the New menu on every level that takes documents, and a `.prompts.md` file that nobody entered **MUST** show in the hierarchy as a Prompt queue where its level takes it.

#### How it is kept in Markdown

- **FR-005**: The file **MUST** be one header followed by one list, and nothing else that Plicea adds.
- **FR-006**: The header **MUST** hold the queue's metadata: the DED envelope that marks the file as a document of this designer type, as the documents of the other designer types are marked; the queue's title, as the file's heading; and, each where it is given, a description, the AI or agent the prompts are meant for, and the text that Copy puts before what it copies (FR-023). The header **MUST** show those as fields in the Designer view, above the list, where they can be changed.
- **FR-007**: Each entry **MUST** be one item of the list, holding its state, its type and its prompt in that order; a prompt of several lines **MUST** be kept under its item so that every line of it, its own Markdown included, belongs to that item and to no other.
- **FR-008**: An entry's state **MUST** be written so that a common Markdown viewer shows it: Prepared and Processed as an unticked and a ticked item of a check list, and Processing so that it reads as that word.
- **FR-009**: A change made in the designer **MUST** change only the lines of the entries or header fields it touches; every other line of the file **MUST** stay as it was, to the character.

#### The designer

- **FR-010**: The Designer view **MUST** show the entries as rows in the order of the file, each row with three columns: the status icon, the type and the prompt, under a header row that names the columns.
- **FR-011**: Rows **MUST** be clearly separated: a line between every two rows, and a prompt of several lines shown whole in its row, the row as high as it needs.
- **FR-012**: The status icon **MUST** be at the start of each row and **MUST** show one of three states, Prepared, Processing and Processed, each by an icon of its own and a colour, with the state's name as its tooltip and as its accessible name. A click on the icon **MUST** offer the three states.
- **FR-013**: The type **MUST** be free text of one line.
- **FR-014**: The prompt **MUST** be free text of several lines, typed and shown in a fixed-width or plain font that keeps its line breaks and indentation as typed.
- **FR-015**: A person **MUST** be able to add an entry at the end of the list (a button under the last row, and a key), and above or below a row (its context menu). A new entry **MUST** be Prepared, with its type empty, or the type of the row it was added beside, and the caret in its prompt.
- **FR-016**: A person **MUST** be able to change the type and the prompt of every entry in place, whatever its state.
- **FR-017**: A person **MUST** be able to move one or several selected entries up and down, by dragging and by keys.
- **FR-018**: A person **MUST** be able to delete one or several selected entries, from the context menu and with the Delete key while no text is being typed.
- **FR-019**: Pasting text into the list while no text is being typed **MUST** add it as one new Prepared entry under the selection (or at the end), with that text as its prompt.

#### Selection and the context menu

- **FR-020**: Rows **MUST** be selected as a list is everywhere: a click selects one row, Ctrl-click (Cmd-click on a Mac) adds or takes out one row, Shift-click selects a range, Ctrl+A selects all, Escape clears the selection. The selected rows **MUST** be clearly marked.
- **FR-021**: The context menu of a row **MUST** act on the selection when the row is selected, and on that row alone, which it selects, when it is not.
- **FR-022**: The context menu **MUST** offer, in this order: **Copy**, **Copy + Set state to "Processing"**, **Set state** with Prepared, Processing and Processed, **Add entry above**, **Add entry below**, **Move up**, **Move down** and **Delete**, each with its key where it has one.
- **FR-023**: **Copy** **MUST** put plain text on the clipboard that pastes into an AI prompt as it was meant: for one entry, its prompt as written; for several, the header's copy preamble where it has one, then each entry in the order of the queue, numbered, its type beside its number where it has one, then its prompt as written, the entries separated by a blank line. Nothing of the file's markup (states, list markers, indentation of the list) **MUST** be in it.
- **FR-024**: Copy **MUST** say, briefly and where the person is looking, how many prompts it copied.
- **FR-025**: **Set state** **MUST** give every entry acted on the chosen state, as one step of Undo.
- **FR-026**: **Copy + Set state to "Processing"** **MUST** do what Copy does and give every entry acted on the state Processing, as one step of Undo; if the clipboard cannot be written, it **MUST** change no state and say why.

#### What every tool of Plicea does

- **FR-027**: Every change (an entry added, changed, moved, deleted or given a state, a header field changed) **MUST** be one step of Plicea's Undo and Redo, as a gesture is in every other tool, and **MUST** be in the file within a second in a real workspace, as a person's write that git shows.
- **FR-028**: The tool **MUST** work the same in the showcase and in a real workspace; **MUST** show, select and copy, but not change, a queue in a level the person may not change, and say why; **MUST** follow Plicea's themes, light and dark; and **MUST** declare everything of itself in its own folders, with nothing shared by every tool naming it, as the checks of the repository hold for every tool.
- **FR-029**: The Atlas Platform example **MUST** gain at least one prompt queue that shows every state, a multi-line prompt with Markdown in it, an entry without a type and the metadata of the header; the walk of the stable state **MUST** differ only where `allowed.json` names the meant differences of this feature.

#### The tool in the ADP ecosystem

- **FR-030**: The designer type **MUST** be defined in etalii.adp beside the other designers (`definitions/designers/`): its specification in DESL, its binding in FBL to the Markdown form of FR-005 to FR-008, its file schema, its definition page, which **MUST** open with the description of [Why it is useful](#why-it-is-useful), and an example queue that `validate-examples.py` validates, as the post-incident review designer is defined. Its ATD tool description **MUST** be written where the other designers have one.
- **FR-031**: The Notion "Tools" database **MUST** gain a row for the Prompt queue, of kind Designer, with the description of [Why it is useful](#why-it-is-useful), its Plicea column set to what Plicea offers once it is merged, and every other host's column saying it is not offered.
- **FR-032**: Akmeon (akmeon.net) **MUST** list the Prompt queue in its tool catalogue, with that description and Plicea as its host, through the refresh procedures that fill the catalogue; nothing of the catalogue is written by hand.
- **FR-033**: Plicea's own catalogue of kinds, and its documentation of the tools where it lists them, **MUST** name the Prompt queue with the same description.
- **FR-034**: No other host (standalone, desktop, IntelliJ, VS Code, Eclipse, ThinkRail, Notion, Claude) **MUST** be changed by this feature; each can take the designer type later from its definition.

#### Filtering (added with the amendment)

- **FR-035**: The Designer view **MUST** offer a filter by type and by status, with the concepts of the knowledge designer's table: a bar above the rows with **Search** and **Filter**; each condition shown in the bar as an item that is removed with its cross and opened for editing with a click; **Filter** offered as well in the menu of the Type and Status column headers; conditions combined by **all** or **any**. A type condition **MUST** offer *is*, *is not*, *contains*, *is empty* and *is not empty*, its value chosen from the types the queue holds or typed; a status condition **MUST** offer *is* and *is not* with one or more of the three states. Search **MUST** show only the rows whose type or prompt holds the typed text.
- **FR-036**: Rows the filter or search leaves out **MUST** be hidden, and the bar **MUST** say how many rows show of how many. Selection, Ctrl+A, Copy, Copy + Set state and Set state **MUST** act only on rows that show. An entry added while a filter is on **MUST** stay in sight until the filter changes, even where the filter would hide it, as a new row does in the knowledge designer.
- **FR-037**: The filter **MUST NOT** be written into the queue's file, so that the file stays one header and one list (FR-005); Plicea **MUST** remember it for that queue in the person's browser and show it again when the queue opens.

### Key Entities

- **Prompt queue**: an item of the new kind, kept as one `<name>.prompts.md` file: a header and a list of entries.
- **Header**: the metadata of a queue: the DED envelope, its title, and its description, target and copy preamble where given.
- **Entry**: one prompt to be sent: its state, its type and its prompt, at a place in the order of the queue.
- **State**: one of Prepared (written, not yet sent), Processing (sent, the AI is working on it) and Processed (done).
- **Selection**: the entries a person has selected, which the context menu and the keys act on.
- **Filter**: the conditions on type and status and the searched text a person has set for a queue, kept in their browser.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A selection of 1, 2 and 10 entries, copied and pasted into a plain text field, gives exactly the text of FR-023: no character of the file's markup, every character of every prompt, in the order of the queue, in 100% of the tries.
- **SC-002**: Copying several prompts and setting them to Processing takes one gesture of the context menu, where a plain text file takes a selection, a copy and an edit per prompt.
- **SC-003**: For every kind of change of FR-015 to FR-019, FR-025 and FR-026, a file compared with git before and after the change differs only in the lines of the entries or fields changed: zero other lines differ.
- **SC-004**: A queue of 1,000 entries opens in under two seconds, and a key typed in it shows in under 100 ms, on the computers the Build workflow runs on.
- **SC-005**: A person new to Plicea adds an entry, copies it with its state set to Processing and finds it marked, in under one minute, without help and without meeting an error.
- **SC-006**: The example queue reads in a common Markdown viewer with every entry's state, type and prompt legible, and validates in etalii.adp's checks.
- **SC-008**: With a filter on type and status, the rows that show are exactly those its conditions keep, in 100% of a test corpus of 50 queues and filters, and Copy copies only them.
- **SC-007**: The checks of every repository changed pass, including Plicea's checks that no shared part names a tool and that the stable walk differs only where `allowed.json` says.

## Assumptions

- Plicea is where the designer is built first, as its other new tools were; the definition in etalii.adp makes it available to the other hosts later (FR-034).
- The kind sits beside the Prompt (`adp/ai-prompt`) in the AI's set, and its files end in `.prompts.md`, so that a queue, a single prompt (`.prompt.md`) and a Markdown document (`.md`) are told apart by their names (Peter's card of 2026-12-08); one file is one queue; the exact form of the list item and of the Processing state is settled by the plan's contract, within FR-005 to FR-008.
- "Copy and paste ... in a format that can be pasted into an AI prompt" is read as FR-023: plain text, one entry's prompt as it is, several as numbered requests under their types. The copy preamble of the header is optional, and empty in a new queue.
- Paste into the list (FR-019) and moving entries (FR-017) are added because a queue is reordered and filled from elsewhere; they are small, and can be dropped at approval.
- The filter is kept in the browser and not in the file (FR-037), since the knowledge designer keeps its views in its own `.adp` document and a queue is a plain Markdown file; a sort and a grouping, which the knowledge designer has too, were not asked for.
- Sending prompts to an AI from Plicea, timestamps per entry, and Collaborate are not part of this feature.
- Full test runs go on the Mac mini, as the project's long runs do; the pull request's checks are the gate.
