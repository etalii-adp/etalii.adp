# Feature Specification: A Code or Definition Choice per Tool in the Visual Studio Code Host

**Feature Branch**: `claude/project-thread-sf0ube-095-spec` (a cloud session's branch, in place of `features/095-vscode-tools-code-or-definition`)

**Created**: 2026-11-29

**Status**: Approved by Peter on 2026-11-29 (decision card "Approve as written"); see [plan.md](plan.md) and [tasks.md](tasks.md)

**Input**: Peter, 2026-11-29: "in the VSCode host. add a "Adp" settings page with a "Tools" subsection using the usual VS Code mechanism. on it, make a 'Code' or 'Definition' toggle per tool, and then add the definition based versions for all tools that have a definition. Keep the toggle read only for the ones that do not have it yet."

## Context

Spec 035 gave every tool type one tool description, written in ATD. Spec 094 ran one of them, the causal loop diagram, in the desktop host beside the tool as it was built before, behind a choice a person makes, and found that the description ran the whole tool with one line added to it.

The Visual Studio Code host runs twelve tool types today. Each is run as the host has run it since spec 027: from the specification and binding files it is delivered with, together with the code the host carries for that tool type. This specification calls that **the Code version** of a tool, in Peter's word. All twelve also have a tool description in etalii.adp, and the host does nothing with any of them. **The Definition version** of a tool is that tool run from its tool description.

This feature gives a person the choice, tool by tool, in the editor's own settings, and makes the Definition version exist in this host for every tool that has a description. The Code version stays what a person gets until they choose otherwise.

| Id | What is missing | Requirement |
| --- | --- | --- |
| A1 | The host has no settings of its own in the editor's Settings | FR-001, FR-002 |
| A2 | No way to choose, per tool, between the Code and the Definition version | FR-003 to FR-007 |
| A3 | No tool can be run from its tool description in this host | FR-008 to FR-012 |
| A4 | No assurance that trying a Definition version leaves a person's files and the Code version as they were | FR-013 to FR-016 |
| A5 | No account of where a Definition version falls short of its Code version | FR-017, FR-018 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Find the tools in the editor's settings (Priority: P1)

A person opens the editor's Settings and finds a page for ADP with a section named Tools. The section lists every tool the host offers, each with one setting that says which version opens its files: Code or Definition. Every setting says Code until the person changes it.

**Why this priority**: it is where the choice lives. Without it nothing else of the feature can be reached.

**Independent Test**: open the editor's Settings in a fresh profile, go to ADP, Tools, and count one setting per tool of the host, each set to Code, each findable by the tool's name through the Settings search.

**Acceptance Scenarios**:

1. **Given** the extension is installed, **When** the person opens the editor's Settings, **Then** there is an ADP page with a Tools section, reached as every extension's settings are and found by the Settings search.
2. **Given** the Tools section, **When** the person reads it, **Then** it has one setting per tool the host offers, under the tool's own name, with what Code and Definition mean said in a sentence.
3. **Given** a tool whose Definition version this host cannot offer, **When** the person looks at its setting, **Then** it shows Code, cannot be changed, and says why.
4. **Given** the person sets a tool to Definition in their user settings or for one workspace, **When** they return later, **Then** the choice is as they left it, in the scope they made it in.

---

### User Story 2 - Open a tool's file with its Definition version (Priority: P1)

The person sets a tool to Definition and opens one of its files. It opens in the same editor as before and shows the same diagram or designer they know, with the same findings in the Problems panel. They can tell which version has the file open.

**Why this priority**: it is what the choice is for.

**Independent Test**: for each tool, set it to Definition, open each of its example files, and compare what is shown and reported with the same file opened by the Code version.

**Acceptance Scenarios**:

1. **Given** a tool set to Definition, **When** the person opens one of its files, **Then** it opens with the Definition version and shows every element and finding the Code version shows for that file.
2. **Given** a file is open, **When** the person looks at its editor, **Then** they can tell whether the Code or the Definition version has it open, without opening the Settings.
3. **Given** a tool set to Code, **When** the person opens one of its files, **Then** nothing they see or can do differs from before this feature.
4. **Given** a file was opened with the Definition version and only looked at, **When** the person closes it, **Then** it is byte for byte what it was and is not marked as changed.

---

### User Story 3 - Work with the Definition version (Priority: P1)

The person edits with the Definition version as they would with the Code version: from the toolbox, the context menus and the property panel, by dragging, by renaming in place, with the tool's commands and shortcuts, and undoes and redoes with the editor's own Undo and Redo.

**Why this priority**: a version that can only be looked at proves little, and an edit is where a description does most of its work.

**Independent Test**: for each tool, carry out every kind of edit its Code version offers with the Definition version, and after each compare the file's text with what the Code version writes for the same edit from the same file.

**Acceptance Scenarios**:

1. **Given** a file open with the Definition version, **When** the person makes an edit the Code version offers, **Then** the file's text changes as it does with the Code version, unless the feature's record lists the difference.
2. **Given** an edit was made, **When** the person uses the editor's Undo, **Then** the text is what it was before the edit, in one step, and Redo makes it what it was after.
3. **Given** an edit the Code version refuses with a sentence, **When** the person attempts it with the Definition version, **Then** it is refused and nothing is written.
4. **Given** the file, **When** the person opens the toolbox, a context menu or the property panel, **Then** it offers the entries, rows and choices the Code version offers, under the same labels, unless the record lists the difference.

---

### User Story 4 - Go back and forth without harm (Priority: P1)

The person can set a tool back to Code at any time. A file edited with one version opens and can be edited with the other, and nothing about a file says which version last wrote it.

**Why this priority**: a person tries a new version only if they cannot lose anything by it.

**Independent Test**: edit a file with the Definition version, set the tool to Code, open and edit the same file, set it to Definition again and continue; at no point is anything refused, repaired or reported that would not have been with one version alone.

**Acceptance Scenarios**:

1. **Given** a file edited with the Definition version, **When** the tool is set to Code and the file is opened, **Then** the Code version opens it and shows the edits, with no finding the edits themselves do not call for.
2. **Given** a file open with one version, **When** the person changes the tool's setting, **Then** the open editor is not disturbed and nothing unsaved is lost; the setting applies from the next time a file of that tool is opened.
3. **Given** one tool set to Definition, **When** the person opens a file of another tool, **Then** it opens with the version that other tool's setting says.
4. **Given** a tool set to Definition whose Definition version cannot open a file, **When** the person opens it, **Then** it opens with the Code version and the person is told why.

---

### User Story 5 - Know where a Definition version falls short (Priority: P2)

The tool engineer who maintains the descriptions reads, per tool, where its Definition version in this host does not match its Code version, with what was expected, what happened and where it would be closed.

**Why this priority**: the choice is a way to get the descriptions used. What makes them the only version one day is the list of what still differs.

**Independent Test**: read the record and find, for each tool and each kind of thing a person can do with it, that it matched or an entry that says how it did not and why.

**Acceptance Scenarios**:

1. **Given** the feature is delivered, **When** the tool engineer reads its record, **Then** every tool of the host is in it, and every part of each tool a person uses is accounted for as matching or as differing.
2. **Given** a difference in the record, **When** the tool engineer reads its entry, **Then** it says whether the description, this host or a language is where it would be closed.

### Edge Cases

- A tool added to the host later without a tool description shows its setting as Code, unchangeable, until a description for it is delivered.
- A setting changed in the settings file by hand to a value other than Code or Definition, or to Definition for a tool that cannot offer it, is read as Code, and the editor's Settings say what is wrong as they do for any setting.
- A workspace sets a tool to Definition and the person's user settings say Code: the editor's own order of scopes decides, as for every setting.
- The same file open in two editors, one opened before the setting changed and one after, is one text document: both show the same text, and an edit in either is one edit of it.
- A file that changes on disk while open with a Definition version is followed as with the Code version.
- A file the Code version reports as unreadable opens with the Definition version with a report and is not written.
- An untrusted workspace, a virtual workspace and the web version of the editor offer the Definition version wherever they offer the Code version, or say that they do not.
- A feature that reads a tool's file from outside the tool, such as an export or a link between tools, gives the same result whichever version has the file open.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** (A1): The host **MUST** have a page named ADP in the editor's Settings, contributed through the editor's own settings mechanism, so that the Settings editor, the settings files, the Settings search, the scopes and settings sync treat it as they treat every extension's settings.
- **FR-002** (A1): The ADP page **MUST** have a section named Tools. Other sections may be added by later features; this feature adds no setting outside Tools.
- **FR-003** (A2): The Tools section **MUST** hold one setting per tool the host offers, named by the tool's name as a person knows it, with exactly two values, Code and Definition, and Code as its default.
- **FR-004** (A2): Each setting **MUST** say, in the Settings, what the two values mean: Code is the tool as the host has run it so far, Definition is the tool run from its tool description.
- **FR-005** (A2): The setting of a tool whose Definition version the host cannot offer **MUST** show Code, **MUST NOT** be changeable to Definition, and **MUST** say why. Which tools those are **MUST** follow from which tool descriptions the host is delivered with, not from a list kept by hand.
- **FR-006** (A2): A tool's setting **MUST** decide which version opens a file of that tool from the next time one is opened. It **MUST NOT** close, reload or change an editor that is open.
- **FR-007** (A2): A person **MUST** be able to see which version has a file open, in or at its editor, without opening the Settings.
- **FR-008** (A3): For every tool the host offers that has a tool description in etalii.adp, the host **MUST** be able to run its Definition version: read and write its files, show it, offer its edits and report its findings from the description.
- **FR-009** (A3): The descriptions the host runs **MUST** be the ones etalii.adp holds, delivered with the host unchanged. A correction to a description **MUST** be made in etalii.adp and arrive with a newer copy.
- **FR-010** (A3): What a description needs that it does not state itself **MUST** be something the description names and the host provides for every tool, never something the host does because of which tool it is.
- **FR-011** (A3): A Definition version **MUST** live in the same editor of the platform as its Code version and use the platform's mechanisms as the Code version does: every change an edit of the text document, findings as diagnostics, commands in the Command Palette, colours from the colour theme.
- **FR-012** (A3): A Definition version **MUST** show a file as the Code version does and offer the edits the Code version offers, in the same places under the same labels, writing the same text. Where it does not, the difference **MUST** be in the record (FR-017).
- **FR-013** (A4): With every tool set to Code, the host **MUST** behave as it did before this feature. The Code versions, their files and their tests **MUST NOT** change because of this feature.
- **FR-014** (A4): A file **MUST NOT** record which version wrote it, and nothing beside it may either. A file written by one version **MUST** open with the other with no repair or conversion.
- **FR-015** (A4): Opening and closing a file with a Definition version without an edit **MUST** leave it byte for byte and unmodified.
- **FR-016** (A4): Where a Definition version cannot be used for a file, the host **MUST** open the file with the Code version and tell the person why, rather than fail to open it.
- **FR-017** (A5): The feature **MUST** end with a record, per tool, that accounts for every part of the tool a person uses as matching or as differing between the two versions, and for each difference says what was expected, what happened, and whether the description, this host or a language is where it would be closed.
- **FR-018** (A5): A tool's Definition version **MUST** be held to its Code version by checks that run with the host's other checks, over the tool's example files, with every difference left open listed by name. A difference that is not listed, and a listed one that no longer occurs, **MUST** fail them.

### Key Entities

- **A tool**: one of the tool types the host offers, as a person knows it by name.
- **The Code version**: the tool as the host runs it today. Unchanged by this feature, and the default.
- **The Definition version**: the same tool run from its tool description.
- **A tool's setting**: the person's choice of version for that tool, in the editor's Settings under ADP, Tools.
- **The record**: per tool, where its Definition version matches its Code version and where it does not.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person finds the choice for a tool they name, in the editor's Settings, in under thirty seconds and without instructions.
- **SC-002**: Every tool of the host has a setting, and every tool with a tool description can be set to Definition: twelve of twelve at the time of writing.
- **SC-003**: With every setting at Code, every existing check of the host passes unchanged.
- **SC-004**: For every tool and every example file of it, opening and closing with the Definition version leaves the file byte for byte.
- **SC-005**: For every tool, every kind of edit its Code version offers either writes the same text with the Definition version or is a named entry of the record.
- **SC-006**: A file edited alternately with the two versions, over at least twenty edits, is at every point a file both versions open without a finding the edits do not call for.
- **SC-007**: The record accounts for every tool, and classifies every difference it lists.
- **SC-008**: Opening an example file with a Definition version takes no more than twice as long as with its Code version; where it does not hold, the record says by how much.

## Assumptions

- "Code" is read as the tool as this host runs it today. In this host that is already a tool read from its specification and binding files, with code only where those cannot state something; Peter's word is kept for it because it is the version that exists and is trusted. "Definition" is read as the tool run from its ATD tool description.
- "The usual VS Code mechanism" is read as the editor's own Settings, to which an extension contributes its settings, and not a page the host draws itself.
- "All tools that have a definition" is read as every tool of this host with a tool description in etalii.adp. That is all twelve today, so no setting is unchangeable on delivery; the unchangeable state is for a tool that arrives later without a description, and it is built and checked now.
- The choice is one setting per tool, not per file or per opening, as in spec 094.
- A Definition version does not have to match its Code version in everything to be offered: it is the person's own choice, off by default, and what differs is recorded and held by checks. Closing a difference is decided difference by difference, and a change to a language goes to Peter as every such change does.
- The tool descriptions and their recorded cases are the starting point. Where a description must change for its Definition version to match in this host, it changes in etalii.adp.
- The feature is for the Visual Studio Code host only. The desktop host's choice (spec 094) and the other hosts are not changed by it.
- The feature is large: twelve tools, each to be run from its description in a host that runs none today. The plan may deliver it tool by tool, with the settings page and the first tool first; a tool whose Definition version is not delivered yet shows its setting as unchangeable until it is.
