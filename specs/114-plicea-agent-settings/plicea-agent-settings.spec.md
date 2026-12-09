# Feature Specification: Agent Settings in Plicea, Layered and Without Defaults

**Feature Branch**: `features/114-plicea-agent-settings` (written on a cloud session's branch, `claude/project-thread-o2vm4a`)

**Created**: 2026-12-09

**Status**: Approved to build (2026-12-09). Peter asked for the specification and for work on it to start at once (13:50 Berlin), so the plan and the tasks follow in the same pull request.

**Input**: Peter, 2026-12-09: "Based on this, can you first implement the settings UI and backing storage so that option A and B can be supported. Make it again layered, but do not provide any defaults. Create a specification but immediately start working on it."

"This" is the analysis [Bring-your-own LLM agent in Plicea](https://claude.ai/artifact/Jg5rMenoHWCUJPHEXNXHAn), in which a person connects an agent of their own while the conversation stays in Plicea. Option A: Plicea runs the agent loop against a model the person names, through that model's API. Option B: Plicea hosts a coding agent that runs on the person's computer, through the Agent Client Protocol (ACP). Option C, an outside chat client, is not to be built (Peter, 2026-12-09, comment on the analysis): where the conversation lives is a knock-out criterion.

## Context

Plicea's Settings dialog sets each setting at a level: the host instance, the user, the workspace or the project, and the most specific level that sets it holds. This feature adds what a person, a workspace, a project or an administrator says about the agent Plicea is to use, and keeps it, so that a later feature can run options A and B from it. It runs no agent and calls no model.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | Settings for option A: a model through its API | FR-001 to FR-005 |
| C2 | Settings for option B: a coding agent through ACP | FR-006 to FR-008 |
| C3 | A settings user interface | FR-009 to FR-014 |
| C4 | The backing storage | FR-015 to FR-022 |
| C5 | Layered, as the other settings are | FR-023 to FR-026 |
| C6 | No defaults | FR-027 to FR-029 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person connects a model they pay for (Priority: P1)

A person opens Settings, Agent. Nothing is set, and the page says so. At the User level they choose "A model, through its API", choose the API "OpenAI-compatible", type the address of their local model server and the name of a model, and press OK. Next time they open the page, each row says it holds at the User level.

**Independent Test**: set every option A setting at the User level, reload, and read them back as the dialog shows them and as the program reads them for that person.

**Acceptance Scenarios**:

1. **Given** no level sets anything about the agent, **When** the Agent page opens, **Then** every row says "Not set", and no row shows a value that nobody chose.
2. **Given** the person sets the connection, the API, the address and the model at the User level, **When** OK is pressed and the page opens again, **Then** each row shows its value and says it holds at User.
3. **Given** an address that is not an `https://` address, nor an `http://` address of this computer, **When** it is kept, **Then** it is refused with the reason, and nothing is kept for it.

---

### User Story 2 - A person keeps an API key that never leaves the program (Priority: P1)

The person types the API key of their model and presses OK. The page now says the key is set at User, and shows no part of it. They can replace it, or remove it.

**Independent Test**: keep a key, then look for its text in every answer the page receives, in every file of the project and the data folder, and in the browser's storage; it is in one file of the program's settings folder only, readable by the person's own system account alone.

**Acceptance Scenarios**:

1. **Given** a key is typed at the User level, **When** OK is pressed, **Then** the row says the key is set at User, and no answer to the page holds the key.
2. **Given** a key that is set, **When** the person removes it, **Then** the row says "Not set" again and the key is gone from where it was kept.
3. **Given** the Workspace or the Project level is chosen, **When** the key's row shows, **Then** it cannot be set there, and says why: a secret is never kept in a file that is shared or committed.

---

### User Story 3 - A person hosts the coding agent they already use (Priority: P1)

The person chooses "A coding agent, through ACP", types the command that starts it and its arguments, and presses OK.

**Independent Test**: set the command and arguments at the User and the Workspace level, and read what holds.

**Acceptance Scenarios**:

1. **Given** the connection is ACP, **When** the page shows, **Then** it shows the command and its arguments, and the model's rows show they are not used by this connection.
2. **Given** the Project level is chosen, **When** the command's row shows, **Then** it cannot be set there, and says why: a command that runs on a person's computer is never taken from a project's files.

---

### User Story 4 - A project names its model, and a cloned project cannot redirect a key (Priority: P2)

A project's team agrees on a model and sets the connection, the API and the model's name at the Project level, which is committed with the project. Someone clones a project whose settings file was edited by hand to name an address and a command.

**Independent Test**: write an address, a command and a key into a project's settings file by hand, open the project, and read what holds.

**Acceptance Scenarios**:

1. **Given** the Project level sets the connection, the API and the model's name, **When** a person opens the project, **Then** those hold over the person's own, and the person's address and key are used with them.
2. **Given** a project's settings file names an address, arguments, a command or a key, **When** the project is open, **Then** none of them holds, and the page says that the project's file sets it and that it is not used.

---

### User Story 5 - An administrator sets the agent for everyone (Priority: P2)

At the administration portal, the administrator opens Settings, Agent, at the Host instance level, and sets the connection, an address and a key for every person of the user portal. A person who sets nothing of their own uses those; a person who sets their own uses theirs.

**Acceptance Scenarios**:

1. **Given** the host instance sets the agent and a person sets nothing, **When** the person's page shows, **Then** each row shows the host instance's value and says it holds at Host instance; the key row says set at Host instance, without its value.
2. **Given** the person sets their own key, **When** the program reads what holds for them, **Then** it is the person's key.

### Edge Cases

- In the showcase, where the storage is in the page, no level keeps a secret: the key row says so, and the other rows are kept as the showcase keeps settings.
- A level's file that names a key of the agent with a value of the wrong type sets nothing for it.
- Choosing ACP leaves the model's settings where they were, and choosing a model leaves the command; switching back finds them as they were.

## Requirements *(mandatory)*

### Functional Requirements

Option A, a model through its API:

- **FR-001**: The connection setting **MUST** offer exactly "A model, through its API" (option A) and "A coding agent, through ACP" (option B).
- **FR-002**: Option A **MUST** have a setting for the API the model is reached through, offering Anthropic Messages, OpenAI, Google Gemini and OpenAI-compatible.
- **FR-003**: Option A **MUST** have a setting for the address of the API and one for the name of the model, both typed by the person.
- **FR-004**: An address **MUST** be an `https://` address, or an `http://` address whose host is this computer (`localhost`, `127.0.0.1`, `[::1]`); any other is refused with the reason.
- **FR-005**: Option A **MUST** have a secret setting for the API key.

Option B, a coding agent through ACP:

- **FR-006**: Option B **MUST** have a setting for the command that starts the agent and one for its arguments.
- **FR-007**: A command **MUST** be one line of text; arguments **MUST** be kept as written, one per line.
- **FR-008**: This feature **MUST NOT** start, run or look for the program of option B.

The user interface:

- **FR-009**: The Settings dialog **MUST** have a page "Agent" that shows every setting of FR-001 to FR-007, in the dialog of the user portal and in that of the administration portal.
- **FR-010**: Each row **MUST** say what holds and which level it holds at, as the other pages' rows do, or "Not set".
- **FR-011**: A row **MUST** show, at a level its setting cannot be set at, why it cannot.
- **FR-012**: The rows of the connection that is not chosen **MUST** say that they are not used while it is not chosen, and keep their values.
- **FR-013**: A secret's row **MUST** show whether it is set and at which level, never its value or a part of it; it **MUST** offer to set a new value and to remove it.
- **FR-014**: The dialog's search **MUST** find the Agent page's rows by their labels.

The backing storage:

- **FR-015**: The settings of FR-001 to FR-004, FR-006 and FR-007 **MUST** be kept where the other settings of their level are kept.
- **FR-016**: A secret **MUST** be kept only at the host instance and at the user level, in the program's settings folder, in a file only the system account the program runs as can read, and nowhere else.
- **FR-017**: A secret **MUST NOT** be sent to a page, written to a log, kept in the browser or written into a project, a workspace, the data folder or any repository.
- **FR-018**: A person's secrets **MUST** be kept apart per account; no call of one account reads or changes another's.
- **FR-019**: The host instance's secrets **MUST** be set at the administration portal alone, as its other settings are.
- **FR-020**: Each level's answer to a page **MUST** say which secrets it sets, by name, without their values.
- **FR-021**: The program **MUST** offer the later feature one way to read, for an account and a project, what holds of every agent setting with the level it holds at, including the secret's value.
- **FR-022**: A storage that keeps no secrets (the showcase) **MUST** say so on the secret's row.

Layered:

- **FR-023**: Every agent setting **MUST** be set at each level it allows, the most specific level that sets it holding: project, then workspace, then user, then host instance.
- **FR-024**: The address, the command, the arguments and the secret **MUST NOT** be settable at the Project level; a value a project's file names for them **MUST NOT** hold, and the storage **MUST** refuse to write one there.
- **FR-025**: A secret **MUST NOT** be settable at the Workspace level.
- **FR-026**: The page and the program **MUST** follow one written rule for which level each agent setting may be set at.

No defaults:

- **FR-027**: An agent setting **MUST NOT** have a value where no level sets it: what holds is "Not set".
- **FR-028**: The page **MUST NOT** show an example value in an empty field that could be read as a value: no provider, address, model, command or argument is suggested.
- **FR-029**: The program's reading of FR-021 **MUST** return "not set" for a setting no level sets.

### Key Entities

- **Agent setting**: a key, the levels it may be set at, whether it is a secret, and how a value is checked.
- **Level**: host instance, user, workspace or project, as the Settings dialog has them.
- **Secret**: a value kept by the program at one level for one account (user) or for the host instance, of which a page learns only that it is set.

## Success Criteria *(mandatory)*

- **SC-001**: All settings of options A and B can be set, read back and removed at every level they allow, in the user portal and the administration portal.
- **SC-002**: After a key is kept, its text is found in exactly one file, in the program's settings folder, and in no answer to a page.
- **SC-003**: A project file that names an address, a command or a key changes nothing that holds.
- **SC-004**: With nothing set, the program's reading returns not set for every agent setting, and the page shows "Not set" on every row.

## Assumptions

- The names of the settings, the order of the rows and the words on the page are the plan's to choose.
- The person's own level for the non-secret settings is kept as the person's other settings are (in the browser and in the account).
- Which providers, addresses or agents an administrator allows, the agent runtime, the MCP server and the ACP client are later features.
