# Feature Specification: The Claude Project Viewer, a Designer That Shows a Claude Project's Threads and Conversations

**Feature Branch**: `features/119-plicea-claude-project-viewer` (written on a cloud session's branch, `claude/project-thread-3efa24`)

**Created**: 2026-12-15

**Status**: Approved by Peter on a card (2026-12-15, 13:55 UTC, "Approve as written"). On a card (2026-12-15, 13:28 UTC, "Spec first") he chose to have this spec written before the plan and the build. On another card at the same time he chose to show plan usage and limits through Claude Code's undocumented usage endpoint (FR-030 to FR-033). On 2026-12-15 at 13:47 UTC he answered the question of the source in words: the person chooses it in the tool's settings, among the Claude Compliance API, Managed Agents sessions and local Claude Code projects, each with the settings it needs (FR-010 to FR-010d); at 13:54 UTC he made local Claude Code projects the default.

**Input**: Peter, 2026-12-15: "Build a new tool called "Claude Project Viewer" with id "ai-anthropic-project". It's a designer tool. In its settings panel the user needs to provide the API key to access the API with, if possible create a "Connect" button that authenticates the user and then returns the API key, i.e. how other systems also work. If this is not possible ignore it. When a document is added it shows nothing, until a project is selected in the property grid. This project is stored in the corresponding file. When open, the document shows the different threads and conversations in the project. The data from the different threads is cached, so that it does not need to be retrieved constantly, however it is not stored in a way that it becomes part of the git filesystem. The different threads are also monitored, so that if response updates happen these are also reflected in the document view. Also make sure links can be followed, and that layouting aspects are handled adequately. If possible also introduce a prompt panel with which a message can be send. Also make sure that the correct model is visualized / selectable and that the plan usage and limits are visible, just like how it is now in Claude code."

## Context

People who work with Claude keep their work in Claude projects: a classic project holds chats, and a project of the new projects experience holds one ongoing conversation with a thread for each task. What happens in them, which thread answered what and which is still working, is seen only in the Claude apps. A Plicea project that is about the same work has no window onto it.

This feature is that window: the **Claude Project Viewer**, a designer by ADP's terminology (a form-based layout with nothing connected). Its document is one small file in the Plicea project that names the Claude project it shows. Everything it shows of that Claude project is read from Anthropic, kept beside the project and never in it, and kept up to date while it is open.

### What Anthropic offers, and what is out

Research on 2026-12-15 (thread "Build the Claude Project Viewer tool") found:

- No sign-in that hands an app a key: the only OAuth Anthropic offers to other apps bills a business customer's organization and needs the app's own identity provider. The **Connect** button Peter asked for "if possible" is therefore out of scope; the key is typed into the settings panel.
- Claude projects, their chats and the sessions of their threads can be read through Anthropic's Compliance API, read-only, by polling, for Claude Enterprise organizations, with a key the organization's owner creates. Other sources are Managed Agents sessions (any API key, not claude.ai's projects) and the Claude Code sessions on the person's own computer. The person chooses which one in the tool's settings (FR-010).
- Plan usage and limits (the five-hour and weekly limits Claude Code shows) are reached only through an endpoint Anthropic does not document, with a claude.ai sign-in token. Peter chose to use it (card, 2026-12-15 13:28 UTC), knowing it can change or stop without notice.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A new designer, id `ai-anthropic-project` | FR-001 to FR-004 |
| C2 | The API key in its settings panel; a Connect button if possible | FR-005 to FR-008 |
| C3 | A new document shows nothing until a project is chosen in the Properties; the choice is in its file | FR-009 to FR-013 |
| C4 | The project's threads and conversations shown | FR-014 to FR-018 |
| C5 | Their data cached, never in the project's git | FR-019 to FR-021 |
| C6 | Threads monitored, updates shown | FR-022 to FR-024 |
| C7 | Links that can be followed, a proper layout | FR-025 to FR-027 |
| C8 | A prompt panel, the model shown and chosen | FR-028, FR-029, FR-034 |
| C9 | Plan usage and limits as in Claude Code | FR-030 to FR-033 |
| C10 | Everything a tool of Plicea does | FR-035 to FR-041 |
| C11 | The source chosen in the tool settings (Compliance API, Managed Agents sessions or local Claude Code projects, the local one by default), with the settings each needs (Peter, 13:47 and 13:54 UTC) | FR-010 to FR-010d |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person chooses the Claude project a document shows (Priority: P1)

A person adds a Claude Project Viewer to the Documentation area of their Plicea project. It opens empty, with one line that says to choose a project in the Properties. They set the viewer's key once in Settings, under Tools, Claude Project Viewer. In the Properties a dropdown now lists the Claude projects the key can read; they choose "Release planning". The viewer shows that project, and the file in the Plicea project now names it.

**Why this priority**: nothing else can be shown until a project is chosen.

**Independent Test**: add a viewer, see it empty, set a key, choose a project from the list, read the file as text, close and reopen the viewer, and see the same project.

**Acceptance Scenarios**:

1. **Given** a level that takes documents, **When** a person adds a Claude Project Viewer, **Then** it is made as one file and shows nothing but a line that says where a project is chosen.
2. **Given** no key is set, **When** the person opens the Properties of a viewer, **Then** the project field says that a key is needed and where it is set, and lists nothing.
3. **Given** a key is set, **When** the person opens the project field, **Then** it lists the projects the key can read, by name, searchable, in the shared dropdown of Plicea.
4. **Given** a project is chosen, **When** the person opens the file as text, **Then** it names that project by its id and its name, and nothing of the project's content.
5. **Given** a chosen project, **When** the person clears the project field, **Then** the viewer is empty again, and one Undo brings the project back.

---

### User Story 2 - A person reads a project's threads and conversations (Priority: P1)

The viewer of "Release planning" shows the project's threads in a list at its side, the most recently active first, each with its title, its state (working, waiting, done) and when it last changed. Choosing a thread shows its conversation: the person's messages and Claude's answers in turn, with Claude's tool calls folded to one line that can be opened. A long conversation scrolls; code is shown as code and tables as tables.

**Why this priority**: seeing the threads is what the viewer is for.

**Independent Test**: open a viewer on a project with threads of every state, choose each, and compare what is shown with the same thread in the Claude app.

**Acceptance Scenarios**:

1. **Given** a chosen project, **When** the viewer opens, **Then** it lists every thread or conversation of the project the source returns, most recently active first, with title, state and last change.
2. **Given** a thread, **When** the person chooses it, **Then** its messages show in order, each marked as the person's or Claude's, with Markdown drawn as it reads.
3. **Given** a message with tool calls, **When** it shows, **Then** each call is one folded line with the tool's name, which opens to its input and result.
4. **Given** a project of hundreds of threads and a thread of thousands of messages, **When** the person scrolls, **Then** the view keeps up without a pause a person notices.
5. **Given** a project the key can no longer read, **When** the viewer opens, **Then** it shows what it last read, marked as not current, and says why in the Problems.

---

### User Story 3 - A person watches a thread answer (Priority: P2)

The person keeps the viewer open while a thread works. New messages appear in the conversation as the source reports them, a thread that starts or finishes changes its state in the list, and a thread that changed while it was not chosen is marked until it is looked at. Closing Plicea and opening it again shows the threads at once, from what was kept, and then brings them up to date.

**Why this priority**: the view is only trusted if it stays current; reading it again by hand defeats the point.

**Independent Test**: keep a viewer open while a thread is given a new message in the Claude app, and measure how long the answer takes to appear; restart Plicea without a network and see the kept threads.

**Acceptance Scenarios**:

1. **Given** an open viewer, **When** a thread of its project gets a new message, **Then** the message shows in the viewer within the time SC-003 says, without the person doing anything.
2. **Given** an open viewer, **When** a thread changes state, **Then** the list shows the new state, and a thread that changed while another was chosen is marked as changed.
3. **Given** a project that was read before, **When** the viewer opens again, even with no network, **Then** it shows what was kept at once and brings it up to date once it can.
4. **Given** several viewers of the same project, **When** they are open, **Then** the source is asked once for all of them, not once for each.

---

### User Story 4 - A person sends a message and keeps an eye on their limits (Priority: P2)

Under the conversation is a prompt panel, as in Claude Code: a box to type in, a dropdown with the model, and a line with the plan's usage, the five-hour and weekly limits with how much of each is used and when each resets. The person types a question, keeps the model, and sends it; their message and then Claude's answer appear as the source allows (FR-028).

**Why this priority**: Peter asked for it "if possible"; it adds acting to viewing, and the usage line helps a person decide when to send.

**Independent Test**: send a message from the panel, choose another model and send again, and compare the usage line with Claude Code's own `/usage`.

**Acceptance Scenarios**:

1. **Given** a chosen thread, **When** the person sends a message from the panel, **Then** it is sent with the model the dropdown shows, and the answer appears in the viewer.
2. **Given** the model dropdown, **When** the person opens it, **Then** it lists the models the key can use, by their names, and shows which is chosen.
3. **Given** a sign-in token is set, **When** the panel shows, **Then** it shows each plan limit with the share that is used and when it resets, as Claude Code does, and refreshes it after each message and at least every few minutes.
4. **Given** no sign-in token is set, or the usage cannot be read, **When** the panel shows, **Then** the usage line says so in one line, and nothing else of the viewer is affected.

---

### User Story 5 - A person follows a link (Priority: P3)

A message names a web page, a file of the Plicea project, and another thread. Clicking the web page opens it in the browser; clicking the file opens it in Plicea; clicking the thread chooses it in the viewer. Every thread also has a link that opens it in the Claude app.

**Independent Test**: click each kind of link in a message and the Claude app link of a thread.

**Acceptance Scenarios**:

1. **Given** a message with an https address, **When** the person clicks it, **Then** it opens outside Plicea, never inside the viewer.
2. **Given** a message that names a path that is a file of the Plicea project, **When** the person clicks it, **Then** that file opens in Plicea.
3. **Given** a thread, **When** the person chooses "Open in Claude" from its context menu, **Then** the thread opens in the Claude app or claude.ai.

### Edge Cases

- A file names a project the key cannot read, or that was deleted: the viewer says so in the Problems, shows what was kept (marked as not current), and offers to choose another project.
- The file is changed by hand to a project id that does not exist, or is not valid YAML: the backend checks list it in the Problems, and the viewer shows nothing but that line.
- The key is removed or rejected while a viewer is open: it stops asking the source, keeps showing what it has, and says why in the Problems, once.
- The source limits how often it may be asked: the viewer asks less often until it may again, and the state line says it is waiting.
- Two people share the viewer in a collaboration: both see the same project; each reads the threads with their own key, and a guest without a key sees the project's name and a line that says a key is needed.
- The online version of Plicea keeps no secrets: there the settings panel says that a key cannot be kept, and the viewer shows nothing but that line.
- The usage endpoint changes or stops answering: the usage line says it cannot be read; nothing else breaks.

## Requirements *(mandatory)*

### Functional Requirements

**The tool**

- **FR-001**: Plicea MUST offer a designer, the Claude Project Viewer, of the kind `adp/ai-anthropic-project`, in the set of ADP's own tools, with its own icon in the AI family.
- **FR-002**: An item of it MUST be kept as one YAML file ending in `.claude-project.yaml` that holds the chosen project's id and name and nothing else.
- **FR-003**: It MUST be offered wherever documents are offered (Toolbox, New menu), and a file with its ending MUST open in it.
- **FR-004**: Its file MUST be shown as text, in the row of views, beside the designer.

**Keys and secrets**

- **FR-005**: The tool's settings panel (Settings, Tools, its row) MUST hold the key the chosen source is read with, where it needs one (FR-010a to FR-010c).
- **FR-006**: The panel MUST hold, whatever the source, a claude.ai sign-in token, used for the plan usage alone (FR-030).
- **FR-007**: Every key and token of the panel MUST be kept by the Plicea program, for the person or for the host instance, as the agent's key is: never in a project, a workspace, a browser or a log, never shown again once set, and never sent anywhere but to Anthropic.
- **FR-008**: There MUST be no Connect button: Anthropic offers no sign-in that hands such an app a key (Context).

**Choosing a project**

- **FR-009**: A new item MUST show nothing but one line that says a project is chosen in the Properties.
- **FR-010**: The tool's settings panel MUST have a Source dropdown with three choices, and the projects and threads MUST be read from the one chosen: **Claude Compliance API** (claude.ai's projects, classic and new, their chats and the transcripts of their threads), **Managed Agents sessions** (a project is an agent of the Claude Platform, its threads are its sessions) and **Local Claude Code projects** (a project is a folder Claude Code worked in on the person's computer, its threads are its sessions). Local Claude Code projects is chosen until the person chooses otherwise (Peter, 2026-12-15 13:54 UTC). It MUST be offered only in the Plicea program on a person's own computer, never in the online version; where it cannot be offered on a host instance that serves Plicea to browsers, the Claude Compliance API is chosen until the person chooses otherwise, and a Local Claude Code projects that a setting names there MUST be read as the Claude Compliance API, with a warning in the Problems that says why. The online version keeps no key and reads no source at all (FR-041). The panel MUST show only the settings of the chosen source, below the dropdown. The source and its settings are layered as every tool setting is; its keys are secrets as FR-007 says.
- **FR-010a**: With the **Claude Compliance API** the panel MUST hold: a Compliance access key (a secret, made in claude.ai by the organization's primary owner or an owner, with the scope that reads user data); an Organization, optional, for a key that covers several organizations, read from the key and chosen in a dropdown; and Check every, the minutes between two readings of an open project, 2 by default, at least 1. This source is read-only: the prompt panel says so and sends nothing (FR-028). Its documentation MUST say that the key reads the data of every member of the organization.
- **FR-010b**: With **Managed Agents sessions** the panel MUST hold: a Claude API key (a secret, the key of the workspace whose agents are shown); and Show archived sessions, off by default. Changes MUST be followed as they happen. The prompt panel sends the message into the chosen session, and the model dropdown shows the model of the session's agent, which it does not change.
- **FR-010c**: With **Local Claude Code projects** the panel MUST hold: Claude Code folder, the folder Claude Code keeps its sessions in, the person's own by default; and Claude Code command, the command that runs Claude Code, `claude` by default. No key is needed to read. Changes MUST be followed as the folder changes. The prompt panel sends the message by running that command to continue the chosen session in its own folder, with the model chosen in the dropdown; a session that Claude Code is running at that moment MUST NOT be sent to, and the panel says why.
- **FR-010d**: An item's file MUST keep only the project, never the source; a project the chosen source does not know MUST show one line that says so, with the source's name, and a warning in the Problems.
- **FR-011**: The Properties of an item MUST have a Project field: a searchable dropdown of the projects the chosen source offers, by name, with the id shown beside it; it MUST say where the source and its key are set while the source cannot be read.
- **FR-012**: Choosing or clearing a project MUST write the file as one change, which one Undo takes back.
- **FR-013**: The file MUST be checked by the program whenever it changes (not YAML, a key it does not read, a project that is no text), each finding a warning of the item in the Problems.

**Showing the threads**

- **FR-014**: The viewer MUST list the threads or conversations of the chosen project, most recently active first, each with its title, its state and when it last changed.
- **FR-015**: Choosing one MUST show its messages in order, the person's and Claude's apart, Markdown drawn as Plicea draws Markdown.
- **FR-016**: Tool calls and their results MUST show folded to one line each, which opens.
- **FR-017**: The list and the conversation MUST be drawn in parts as they scroll, so that a project of 500 threads and a thread of 5,000 messages stay smooth.
- **FR-018**: The list MUST be filterable by text and by state with the shared filter bar of Plicea.

**The cache**

- **FR-019**: What is read of a project MUST be kept in the program's data folder, by project, as the item index is, and never in the Plicea project, its git or its workspace.
- **FR-020**: An open viewer MUST show what was kept at once, and bring it up to date from the source after.
- **FR-021**: The kept data of a project MUST be removable from the viewer's context menu (Forget Kept Data), and MUST be forgotten when the key that read it is removed.

**Watching**

- **FR-022**: While a viewer is open, the program MUST watch its project for new threads, new messages and changes of state, and the viewer MUST show them without being asked.
- **FR-023**: All viewers of one project, in every window, MUST share one watch.
- **FR-024**: A thread that changed while it was not chosen MUST be marked until it is chosen.

**Links and layout**

- **FR-025**: An https address in a message MUST open outside Plicea; a path of a file of the Plicea project MUST open that file in Plicea; a reference to a thread of the project MUST choose it.
- **FR-026**: Every thread MUST offer "Open in Claude" in its context menu, which opens it in the Claude app or claude.ai.
- **FR-027**: The viewer MUST lay out as a list beside a conversation, the list's width dragged and kept per person, the conversation filling the rest; in a narrow document area the list MUST fold above the conversation.

**The prompt panel**

- **FR-028**: Under the conversation a prompt panel MUST send a message where the source lets a message be sent; where it does not (as with a read-only source), the panel MUST say so in one line and send nothing.
- **FR-029**: The panel MUST have a model dropdown, the shared dropdown of Plicea, listing the models the key can use and showing the one a message is sent with; the choice MUST be kept per person and never in the file.
- **FR-030**: The panel MUST show the plan's usage and limits (the five-hour and the weekly limit, with the share used and when each resets) read with the sign-in token of FR-006 through Claude Code's usage endpoint, as Peter chose.
- **FR-031**: The usage MUST be read again after each message the panel sends and at least every five minutes while a viewer shows it, and not more than once a minute.
- **FR-032**: Where the usage cannot be read, the line MUST say so; no part of the viewer may depend on it.
- **FR-033**: The tool's documentation MUST say that the usage is read through an endpoint Anthropic does not document and can stop working.
- **FR-034**: Sending MUST be refused with a reason in the Problems, never a notification, when no key is set, no thread is chosen, or the message is empty.

**Plicea's rules**

- **FR-035**: The agent a person set MUST be able to read which project an item shows and the list of its threads, choose and clear the project, and read a thread's messages, through functions with titles, effects and typed parameters.
- **FR-036**: In a collaboration the item MUST be shared as its file; each participant reads threads with their own key.
- **FR-037**: Every error and warning MUST go to the Problems panel and nowhere else.
- **FR-038**: Tabs, dropdowns and menus MUST be Plicea's shared ones; no menu item ends in an ellipsis.
- **FR-039**: All of the tool's code MUST be in its tool folder; what it uses of other code MUST come from tools it declares as dependencies.
- **FR-040**: The tool MUST be listed in the ADP catalogue on akmeon.net with a screenshot, and in Plicea's documentation.
- **FR-041**: The online version of Plicea MUST offer the tool, and say there that it needs the program to keep a key.

### Key Entities

- **Viewer item**: one file in a Plicea project that names one Claude project (id and name).
- **Claude project**: a project of the source, with a name, an id and a link to it in the Claude app.
- **Thread**: a conversation of a project, with a title, a state, a last change and a link; its **messages** are the person's and Claude's, with tool calls and results.
- **Kept project**: what was last read of a project, in the program's data folder, with when it was read.
- **Plan usage**: each limit of the person's plan, with the share used and when it resets.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person who has a key goes from adding a viewer to reading a thread in under one minute, with no step outside Plicea but creating the key.
- **SC-002**: A viewer that was open before shows its threads in under one second after it opens, from what was kept, with or without a network.
- **SC-003**: A new message in a watched thread shows in the viewer within the time the source allows: within 10 seconds where the source reports changes as they happen, and within 2 minutes where it must be polled.
- **SC-004**: No key, token or project content is in any file of the Plicea project, its git history or the browser's storage, checked by a search of all of them after a session of use.
- **SC-005**: The plan usage the panel shows matches Claude Code's `/usage` to the percent, read at the same time.
- **SC-006**: A project of 500 threads and a thread of 5,000 messages scroll without a pause a person notices.

## Assumptions

- A person uses the Claude Compliance API only where their organization meets what it requires (Claude Enterprise and a Compliance access key made by its owner); otherwise they choose another source.
- A Compliance key reads every member's projects in the organization; the viewer shows only the project its file names, and the documentation says how wide the key is.
- The sign-in token of FR-006 is taken by the person from their own Claude Code sign-in; how is said in the tool's documentation.
- "Threads and conversations" means a project's chats for a classic project and its threads for a project of the new projects experience; both are shown alike.
- Sending messages into a thread of claude.ai is not possible through any documented API; FR-028 and FR-010a to FR-010c cover what each source allows.
