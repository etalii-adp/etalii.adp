# Feature Specification: The Causal Loop Diagram Run from Its Description in the Desktop Host

**Feature Branch**: `claude/project-thread-sf0ube-094-spec` (a cloud session's branch, in place of `features/094-desktop-cld-from-description`)

**Created**: 2026-11-29

**Status**: Approved by Peter on 2026-11-29 (decision card "Approve as written"); see [plan.md](plan.md) and [tasks.md](tasks.md)

**Input**: Peter, 2026-11-29, on the decision card "Pilot: a tool run from its description in the app": "Causal loop diagram. But keep the original version intact somehow." The card followed his question of 2026-11-28: "What would now be the next step with the adp tool definition language in place. Can a runtime already be implemented and one of the tools already be ran on it?"

## Context

Spec 035 gave every tool type one tool description, written in ATD, and the desktop host a runtime that reads a description and does what it says: it reads and writes the tool's file through the description's binding, runs its operations, hooks and constraints, lays the diagram out and draws it. That runtime is used for one thing today, validation: a description is replayed against cases recorded from the tool as it exists, and what differs is reported. The causal loop diagram's description (`definitions/diagrams/causal-loop-diagram.atd`) passes all four of its cases with nothing listed.

A person who opens a `.cld` file in the desktop host, though, never meets the description. The host opens the file with the tool as it was built before the description existed, which this specification calls **the original tool**. So the runtime is proven on recorded steps and unproven in a person's hands: nobody has yet opened a diagram, dragged a variable, edited a label in place, used a menu or filled in a property with the description doing the work.

This feature is the pilot that closes that distance for one tool type. It lets a person open a causal loop diagram with **the described tool**, the same tool type run from its description, while the original tool stays exactly as it is and stays what a person gets unless they ask otherwise. What the pilot finds that the cases could not, it records, so that the next tool type starts from a list rather than from a guess.

| Id | What is missing | Requirement |
| --- | --- | --- |
| A1 | No way to open a tool's file in the desktop host with the tool run from its description | FR-001, FR-002 |
| A2 | The parts of a tool a person uses that no recorded case exercises have never been run from a description | FR-006 to FR-010 |
| A3 | No assurance that trying the described tool leaves a person's files and the original tool as they were | FR-003 to FR-005, FR-011 |
| A4 | No record of where a description run in the host falls short of the original | FR-012, FR-013 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Open a causal loop diagram with the described tool (Priority: P1)

A person who has causal loop diagrams turns on the described tool for that tool type and opens one of their diagrams. They see the same diagram they know: the same variables in the same places, the same links with their polarities and delay marks, the same loop identifiers, the same findings. They can tell at a glance which of the two tools has the diagram open.

**Why this priority**: it is the pilot itself. Until a diagram opens and looks right, nothing else about the described tool can be tried.

**Independent Test**: with the described tool turned on, open each of the tool type's example diagrams and compare what is shown, element by element and finding by finding, with the same file opened by the original tool.

**Acceptance Scenarios**:

1. **Given** the described tool is turned on for the causal loop diagram, **When** the person opens a `.cld` file, **Then** it opens with the described tool and shows every variable, link, loop identifier and finding the original tool shows for that file, in the same places.
2. **Given** a diagram is open, **When** the person looks at its tab or title, **Then** they can tell whether the described tool or the original tool has it open.
3. **Given** the described tool has never been turned on, **When** the person opens a `.cld` file, **Then** it opens with the original tool, and nothing they see or can do differs from before this feature.
4. **Given** a diagram was opened with the described tool and only looked at, **When** the person closes it, **Then** its file and every file beside it are byte for byte what they were.

---

### User Story 2 - Work on the diagram with the described tool (Priority: P1)

The person edits the diagram as they would with the original tool: adds a variable from the toolbox, draws a link between two variables and sets its polarity, renames a variable in place, changes a property in the property panel, moves a variable, lets the diagram arrange itself, removes an element, and undoes and redoes each of these.

**Why this priority**: a tool a person can only look at proves little. The edits are where the description does most of its work, and the pilot's worth is in finding what the recorded cases did not exercise.

**Independent Test**: with the described tool, carry out a scripted session of every kind of edit the original tool offers, and after each edit compare the file with the one the original tool writes for the same edit from the same starting file.

**Acceptance Scenarios**:

1. **Given** a diagram open with the described tool, **When** the person makes any edit the original tool offers, **Then** the file is written with the same bytes the original tool writes for that edit.
2. **Given** an edit was made, **When** the person undoes it, **Then** the file is byte for byte what it was before the edit, and a redo makes it what it was after.
3. **Given** the original tool refuses an edit with a sentence, **When** the person attempts the same edit with the described tool, **Then** it is refused with the same sentence and nothing is written.
4. **Given** the diagram, **When** the person opens a context menu, the toolbox or the property panel, **Then** it offers the same entries, rows and choices as the original tool, with the same labels.
5. **Given** an edit that makes or resolves a finding, such as a link that closes an unnamed loop, **When** it is made, **Then** the findings change as they do with the original tool.

---

### User Story 3 - Go back and forth without harm (Priority: P1)

The person can turn the described tool off again at any time, and a diagram that was edited with one tool opens and can be edited with the other. Nothing about a file says which tool last wrote it.

**Why this priority**: it is Peter's condition. A pilot that could strand a person's diagrams, or that changed the tool they rely on, would not be tried at all.

**Independent Test**: edit a diagram with the described tool, turn the described tool off, open and edit the same file with the original tool, turn it on again and continue; at no point is anything refused, repaired or reported that would not have been with one tool alone.

**Acceptance Scenarios**:

1. **Given** a diagram edited with the described tool, **When** the described tool is turned off and the file is opened, **Then** the original tool opens it and shows the edits, with no finding or repair that the edits themselves do not call for.
2. **Given** the described tool is turned off, **When** the person uses the host, **Then** the original tool behaves exactly as it did before this feature was added.
3. **Given** the described tool is turned on, **When** the person opens a file of any other tool type, **Then** it opens as it does today.
4. **Given** a diagram open with one of the two tools, **When** the person changes which tool the tool type opens with, **Then** the open diagram is not disturbed and no unsaved state is lost; the choice applies from the next time a diagram is opened.

---

### User Story 4 - Know where the described tool falls short (Priority: P2)

The tool engineer who maintains the description sees, after the pilot, a list of every place where the described tool did not match the original in the host, each with what was expected, what happened and where in the description or the runtime it comes from.

**Why this priority**: the pilot is a means. Its lasting result is the list, which says what a second tool type will need and what the language or the runtime still lacks.

**Independent Test**: read the pilot's record and find, for each kind of thing a person can do with the tool, either that it matched or an entry that says how it did not and why.

**Acceptance Scenarios**:

1. **Given** the pilot has been carried out, **When** the tool engineer reads its record, **Then** every part of the tool a person uses is accounted for as matching or as differing, with the difference described.
2. **Given** a difference in the record, **When** the tool engineer reads its entry, **Then** it says whether the description, the runtime or the language is where it would be closed.

### Edge Cases

- A `.cld` file that the original tool reports as unreadable opens with the described tool with the same report and is not written.
- A file that changes on disk while it is open with the described tool is followed as it is with the original tool.
- The same file open twice, once with each tool, is not something the host offers: a file is open with one tool at a time.
- A description that fails to load, or that needs something the host does not provide, does not leave the person without their diagram: the file opens with the original tool and the host says why the described tool was not used.
- A diagram large enough to be slow with the original tool is not made unusable by the described tool; where the described tool is slower, the pilot records by how much.
- The described tool is turned on while diagrams are open with the original tool: they stay open with the original tool.
- An export or another feature that reads a causal loop diagram, such as the flow page export, gives the same result whichever tool has the diagram open.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** (A1): The desktop host **MUST** let a person choose that causal loop diagrams open with the described tool, and choose back. The choice **MUST** be the person's own, kept between sessions, and off until they turn it on.
- **FR-002** (A1): With the choice on, opening a `.cld` file **MUST** open it with the tool run from the causal loop diagram's description, the one the host is delivered with, and with no code written for the causal loop diagram taking part in reading, editing, laying out or drawing it, beyond what the description itself names as provided by the host.
- **FR-003** (A3): With the choice off, the host **MUST** behave as it did before this feature for every tool type, the causal loop diagram included. The original tool's behaviour, its files and its tests **MUST NOT** change because of this feature.
- **FR-004** (A3): The choice **MUST** apply to the causal loop diagram only. Every other tool type **MUST** open as it does today whatever the choice is.
- **FR-005** (A3): A file **MUST NOT** record which tool wrote it, and nothing beside it may either. A file written by one tool **MUST** open with the other with no repair, conversion or finding of its own.
- **FR-006** (A2): The described tool **MUST** show a diagram as the original tool does: every element in the same place and at the same size, with the same labels, marks and colours in each of the host's themes, and the same findings in the same words.
- **FR-007** (A2): Every edit the original tool offers **MUST** be offered by the described tool, in the same place (toolbox, context menu, property panel, in-place editing, drag, keyboard shortcut) and under the same label, and **MUST** write the same bytes. An edit the original tool refuses **MUST** be refused with the same sentence.
- **FR-008** (A2): Undo and redo **MUST** restore a file byte for byte, one step per edit, as with the original tool.
- **FR-009** (A2): What the original tool does while a person works, and not only once they finish, **MUST** be matched: the diagram arranging itself as elements are added or moved, feedback during a drag, and in-place editing of a label.
- **FR-010** (A2): Features of the host that work on a causal loop diagram from outside the tool, such as links to and from its elements, search, the hierarchy and exports that read it, **MUST** work the same with either tool.
- **FR-011** (A3): Where the described tool cannot be used for a file, the host **MUST** open the file with the original tool and tell the person why, rather than fail to open it.
- **FR-012** (A4): A person **MUST** be able to see which of the two tools has a diagram open, without opening a settings page.
- **FR-013** (A4): The pilot **MUST** end with a record that accounts for every part of the tool a person uses, as matching or as differing, and for each difference says what was expected, what happened, and whether the description, the runtime or the language is where it would be closed. A difference that is left open **MUST** be in that record; none may be left unrecorded.

### Key Entities

- **The original tool**: the causal loop diagram as the desktop host runs it today. Unchanged by this feature.
- **The described tool**: the same tool type run from its tool description by the host's runtime.
- **The choice**: the person's setting that says which of the two opens causal loop diagrams. Off by default.
- **The pilot's record**: the account of where the described tool matched the original and where it did not.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person can turn the described tool on, open one of their causal loop diagrams and recognise it as the same diagram, in under a minute and without instructions beyond where the choice is.
- **SC-002**: For every example diagram of the tool type and every kind of edit the original tool offers, the file the described tool writes equals the file the original tool writes, byte for byte.
- **SC-003**: With the choice off, every existing check of the desktop host passes unchanged, and nothing a person sees or does with any tool type differs from before.
- **SC-004**: A diagram edited alternately with the two tools, over at least twenty edits, is at every point a file both tools open without a finding the edits do not call for.
- **SC-005**: The pilot's record accounts for every entry of the tool's toolbox, context menus and property panel, every gesture and every finding, and classifies every difference it lists.
- **SC-006**: Opening an example diagram with the described tool takes no more than twice as long as with the original tool, and an edit shows its result without a delay a person would notice; where either does not hold, the record says by how much.

## Assumptions

- The pilot is for the desktop host only. The other hosts keep running the tool as they do.
- "Keep the original version intact" is read as: the original tool's behaviour, code and tests are untouched, it remains the default, and a person can always return to it. The described tool is an addition beside it, not a replacement.
- The choice is one setting for the tool type, not a choice made per file or per opening. A per-file choice was considered and left out as more than a pilot needs; it can be added if the pilot shows a need.
- The causal loop diagram's description and its four recorded cases, which pass in full, are the starting point. Where the description must change for the described tool to match the original in the host, it changes in etalii.adp as every description does, and the recorded cases stay as they are.
- A difference the pilot finds does not have to be closed for the pilot to succeed. It has to be recorded and classified; closing it is decided difference by difference, and a change to a language goes to Peter as every such change does.
- The described tool being as fast as the original is not required of a pilot; being usable is, and how far apart the two are is one of the things the pilot measures.
