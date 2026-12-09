# Feature Specification: A Conversation With the Person's Own Agent in Plicea

**Feature Branch**: `features/115-plicea-agent-chat` (written on a cloud session's branch, `claude/project-thread-o2vm4a`)

**Created**: 2026-12-09

**Status**: Approved to build (2026-12-09). Peter asked for the work to be done at once (18:03 Berlin), so the plan and the tasks follow in the same pull request, as for spec 114.

**Input**: Peter, 2026-12-09: "Wire the settings and the chat dialog together so that a chat dialog can happen. Do not wire any tools in it yet."

"The settings" are the agent settings of spec 114 (`specs/114-plicea-agent-settings`). "The chat dialog" is Plicea's Agent tool window, whose conversations the Agent store keeps. Today the Plicea program answers there that no agent is connected, and the showcase answers from the example agent.

## Context

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The Agent tool window talks with the agent the settings name | FR-001 to FR-006 |
| C2 | Option A: a model through its API | FR-007 to FR-011 |
| C3 | Option B: a coding agent through ACP | FR-012 to FR-016 |
| C4 | No tools yet | FR-017 to FR-019 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person talks with a model they set (Priority: P1)

A person set, in Settings › Agent, a model through its API: the API, its address, the model and their key. They open the Agent tool window, type a question and send it. A moment later the model's answer shows in the conversation. They ask a follow-up, and the model answers knowing what was said before.

**Independent Test**: With a model server that answers in the API's form, a question sent through the Agent store gets the server's answer in the conversation, and the second question is sent with the first one and its answer.

**Acceptance Scenarios**:

1. **Given** the connection is a model and every setting it needs is set, **When** a person asks a question, **Then** the conversation shows the question at once and the model's answer when it arrives.
2. **Given** a setting the model needs is not set, **When** a person asks, **Then** they are told which one, in words, and where to set it.
3. **Given** the model's server answers with an error or not at all, **When** a person asks, **Then** the conversation says so as the agent's answer, and the next question can be asked.

### User Story 2 - A person talks with a coding agent on their computer (Priority: P1)

A person set a coding agent through ACP: its command and arguments. They ask in the Agent tool window; Plicea starts the agent, opens a session in the project's folder, sends the question, and shows what the agent answers. A follow-up in the same conversation goes to the same session.

**Acceptance Scenarios**:

1. **Given** the connection is ACP and its command is set, **When** a person asks, **Then** the agent's answer shows in the conversation, and what it did is listed as its steps.
2. **Given** the command cannot be started, **When** a person asks, **Then** the conversation says so.
3. **Given** the agent asks permission to do something, **Then** Plicea refuses it, since no tools are offered yet.

### User Story 3 - Nothing is set (Priority: P2)

Where no connection is set, the program says that no agent is connected and that one is set in Settings › Agent; the showcase answers from its example agent, as it does today.

### Edge Cases

- A question while the agent still answers is refused, as today.
- A conversation is kept with its messages in the data folder of the program, as the example agent keeps them, so that it is there after a restart.
- A key never appears in a conversation, a log line or a message told to a page.

## Requirements *(mandatory)*

- **FR-001**: The Agent store's calls (Read, ReadConversation, Ask, Rename, Delete) **MUST** be answered by the program for every project, with the conversations kept per project in the program's data folder.
- **FR-002**: An answer **MUST** come from the agent that holds by the settings of spec 114 for the person who asks and the project asked in, read when the question is asked.
- **FR-003**: Where no connection holds, Ask **MUST** be refused as "not connected", in words that name Settings › Agent; where the workspace has an example agent, that agent **MUST** answer instead.
- **FR-004**: The question **MUST** show in the conversation at once, and the answer **MUST** follow as a change, as the example agent's does.
- **FR-005**: A failure of the agent **MUST** be said as the agent's answer, never left as a conversation that answers for ever.
- **FR-006**: The showcase in a browser **MUST NOT** reach a model or start a program; it keeps its example agent.
- **FR-007**: Option A **MUST** support the four APIs of spec 114: Anthropic Messages, OpenAI, Google Gemini and OpenAI-compatible.
- **FR-008**: The address of the API **MUST** be the one set; no address is assumed.
- **FR-009**: The key **MUST** be sent only to the address set, in the way that API takes it; OpenAI-compatible **MAY** be used without a key.
- **FR-010**: The whole conversation **MUST** be sent with each question, so that the model answers with what was said before.
- **FR-011**: A request **MUST** end after a bounded time.
- **FR-012**: Option B **MUST** start the command with its arguments, and speak ACP with it over its standard input and output.
- **FR-013**: One conversation **MUST** be one ACP session, opened in the project's folder, and kept while the program runs.
- **FR-014**: What the agent says **MUST** become the answer, and the tool calls it reports **MUST** become the answer's steps.
- **FR-015**: A program that ends, or a session that does not answer in a bounded time, **MUST** end the answer with a message saying so.
- **FR-016**: The programs started **MUST** be ended when the program of Plicea ends.
- **FR-017**: Plicea **MUST NOT** offer the agent an MCP server, a function or a tool of its own.
- **FR-018**: Plicea **MUST NOT** offer an ACP agent a file system or a terminal.
- **FR-019**: Plicea **MUST** refuse every permission an ACP agent asks for.

## Success Criteria *(mandatory)*

- **SC-001**: With a model server that answers in each API's form, a question gets its answer in the conversation, for each of the four APIs.
- **SC-002**: With an ACP agent that answers in ACP, a question and a follow-up get their answers in one session.
- **SC-003**: A key set for the person reaches the model server and appears nowhere a page can read it.

## Out of Scope

- Plicea's tools, MCP and ACP functions for the agent (the analysis' next steps).
- Streaming an answer as it is written.
- Choosing a model per conversation.
