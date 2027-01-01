# Feature Specification: A New Project Wizard for Every Field of Work in Plicea

**Feature Branch**: `features/127-plicea-wizard-every-field` (written on a cloud session's branch, `claude/project-thread-2g8zx0`)

**Created**: 2026-12-25

**Status**: Approved by Peter on a card (2026-12-25, 20:07 UTC, "Approve, make the plan"); on a second card he chose "The tools' own words" for how a description is understood. The [plan](plan.md) was approved on a card the same day (21:36 UTC). Built and merged on 2026-12-26, see [record.md](record.md)

**Input**: Peter, 2026-12-25 18:51 UTC: "Change the new project wizard so that it does not have a primary focus on software/IT development. Make it more intelligent so that it guides also users from other domains to the right selection of tools."

## Context

Plicea's New Project wizard was made quicker by [spec 125](../125-plicea-new-project-wizard/plicea-new-project-wizard.spec.md): a project is made from its first step with a kind and a name, and the other steps are the detailed way. What it asks did not change, and what it asks is about software.

What the wizard of 25 December 2026 shows a person who does not make software:

| What | Today |
| --- | --- |
| The first question, "What are you building?" | Six answers, all of them software: a console application, a web application, a mobile app, a backend service, a distributed system, a platform solution |
| The questions of the detailed way | Languages and runtimes, web front end, mobile, data, messaging, hosting, AI, delivery and quality. One question of nine, the last on its step, is not about software: the tools to think with |
| The tools a person is led to | The tools software is made with, and the eleven tools to think with (mind map, causal loop diagram, timeline, Wardley map and the like) as an extra beside the software |
| The tools the wizard never mentions | Everything else Plicea has: sheet music, structural formulas, mathematics, notebooks, maps and geographic data, ontologies, flows, pictures and drawings, PDF documents, bookmarks. A person finds them only afterwards, in the Explorer's New menu |
| A person who cannot name a tool | Gets no help. The search of the detailed way finds a choice by a word of its name or description, inside the kind of software chosen first |
| The way round | An example that happens to fit (a strategy, a score), or Empty project and then knowing what to add |

Settings > Tools already groups the tools "by what you want to do" (think and decide, specify and plan, write and read, data and knowledge, maps and places, code, apps and websites, AI and agents, services and releases, science and music), and every tool says in a sentence and a few words what a person may look for it by. The wizard uses none of it.

**What this specification aims at**, in order:

1. **Software is one field among others.** The first thing the wizard asks is what the project is for, in words of the work and not of a technology, and making software is one of the answers.
2. **The wizard leads to tools.** A person who says what they want to do, by choosing or in their own words, is shown the tools that fit and why each fits, and starts with the ones they keep.
3. **Every tool can be reached.** A tool is led to by what it says of itself, so a tool that is added later joins without a change to the wizard.
4. **Nothing spec 125 brought is lost.** The short way, the search, what is remembered and the summary stay, and a person who makes software needs no more than one press more than today.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person from any field sees their own work on the first step (Priority: P1)

A composer, a chemist, a policy analyst or a teacher chooses New Project. The first step asks what the project is for and offers fields of work, each with a sentence in plain words and the tools it leads to. Software is one of them, and stands neither first by itself nor larger than the others.

**Why this priority**: the first step decides whether a person thinks Plicea is for them. Today it says it is for programmers.

**Independent Test**: open the wizard and read the first step: no field's name or sentence needs knowledge of software to understand, except the field of software itself; each field can be chosen and leads to a project.

**Acceptance Scenarios**:

1. **Given** the wizard is opened, **When** the first step shows, **Then** it asks what the project is for and offers the fields of work, of which software is one.
2. **Given** a field other than software, **When** a person chooses it, names the project and presses Create Project, **Then** the project is made with what is usual for that field and opens in the IDE.
3. **Given** the field of software, **When** a person chooses it, **Then** the six kinds of solution of today are offered, and a project of each is made of the same parts as today.
4. **Given** a person works in more than one field, **When** they choose a second field beside the first, **Then** the project starts with what both bring.

---

### User Story 2 - A person says what they want to do and is led to the tools (Priority: P1)

A person who does not know what Plicea has types what they want to do, such as "compare suppliers for our new warehouse and decide" or "write the score for a string quartet". The wizard proposes the field and the tools that fit, and says for each why it was proposed. The person keeps, drops or adds tools, and creates the project.

**Why this priority**: this is the guidance Peter asks for. A list of fields helps a person who recognizes their field; it does not help one whose work has no field of its own in the list.

**Independent Test**: type each of a set of descriptions from different fields; each leads to a proposal whose tools a person of that field would call right, with a reason beside every tool.

**Acceptance Scenarios**:

1. **Given** the first step, **When** a person types what they want to do, **Then** the wizard proposes tools that fit, each with the reason it was proposed, without the person having pressed anything else.
2. **Given** a proposal, **When** a person drops a tool or adds another, **Then** the project that is made holds what they kept, and nothing they dropped.
3. **Given** a description nothing fits, **When** it is typed, **Then** the wizard says so in a sentence and offers the fields to choose from; it never proposes tools at random.
4. **Given** a description that fits software and another field, **When** it is typed, **Then** both are proposed, and neither hides the other.
5. **Given** a computer with no network and no agent set up, **When** a person types a description, **Then** tools are proposed all the same.

---

### User Story 3 - A person who is unsure is asked a few plain questions (Priority: P2)

A person who neither recognizes a field nor wants to describe their work chooses to be helped. The wizard asks a few questions in plain words, such as whether they want to think something through, write something, work with data or make something that runs, and proposes tools from the answers.

**Why this priority**: it serves the person the first two stories leave out, and it uses the same proposals.

**Independent Test**: answer the questions as a person of a given field would; in at most four answers the wizard proposes tools, and the proposal can be created from.

**Acceptance Scenarios**:

1. **Given** the first step, **When** a person asks to be helped, **Then** at most four questions are asked, each with answers in plain words and one press to answer.
2. **Given** the answers, **When** the last is given, **Then** tools are proposed with the reason for each, as for a description.
3. **Given** a question, **When** a person does not know, **Then** they can pass it, and the proposal is made of what they did answer.

---

### User Story 4 - A person sees what a tool is before they keep it (Priority: P2)

A proposal or a field lists tools a person may never have heard of. Each tool shows what it is for in a sentence, what it looks like, and what the project starts with if it is kept.

**Why this priority**: a name such as "Wardley map" or "OpenMath" guides nobody who does not know it already.

**Independent Test**: for every tool the wizard can lead to, its sentence, its picture and what it starts the project with are shown where it is offered.

**Acceptance Scenarios**:

1. **Given** a tool in a field or a proposal, **When** it is shown, **Then** it says what it is for in one sentence in words of the work.
2. **Given** a tool, **When** a person points at it or focuses it, **Then** a picture of it is shown, where the tool has one.
3. **Given** the tools a person kept, **When** the summary shows, **Then** it says what the project starts with for each of them.

---

### User Story 5 - A new tool joins without a change to the wizard (Priority: P2)

A tool engineer adds a tool, such as the tools for 3D scenes that are being made. The tool says what field it is of, what it is for and what a project starts with; the wizard offers it in its field, proposes it for a description that fits, and makes its first item.

**Why this priority**: Plicea's tools grow by the week. A wizard that names its tools itself is out of date with every one of them.

**Independent Test**: a tool made for the test, of a field of its own, appears in the wizard with its field, is proposed for a description of its words, and its first item is in the project that is made, with no line of the wizard changed.

**Acceptance Scenarios**:

1. **Given** a tool that says what it is for, **When** the wizard is opened, **Then** the tool is offered in its field and can be proposed.
2. **Given** a tool whose field no other tool has, **When** the wizard is opened, **Then** that field is offered.
3. **Given** a tool that is switched off or not in the build, **When** the wizard is opened, **Then** it is not offered, and a field left with no tool is not offered either.

---

### Edge Cases

- A description in which a word fits many tools ("map" fits a mind map, a Wardley map and a map of places): all are proposed, each with its reason, and the most likely first.
- A description that names a technology ("a React app with a Postgres database"): the field of software is proposed with those choices made, as the search of spec 125 finds them.
- A description that holds something private, such as a name or a password typed by mistake: it is not kept and not sent anywhere (FR-016).
- A description of one word, or of several hundred: both lead to a proposal or to the sentence that nothing fits.
- A person chooses a field, then types a description of another: the proposal is added to what they chose, and they are told so.
- A tool that runs only in the program on a person's own computer, in the online version: it is shown as not available here, and not kept.
- A wizard that was left before this feature, with a kind of software chosen: it is offered to go on with, as the field of software with that kind.
- Every tool of a field is switched off: the field is not offered.
- A window of 1280 by 800: the first step shows the fields, the description field and the examples with nothing to scroll.

## Requirements *(mandatory)*

### Functional Requirements

**The first step**

- **FR-001**: The first step **MUST** ask what the project is for and offer fields of work to choose from, of which making software is one.
- **FR-002**: A field's name and sentence **MUST** be in words of the work, understandable without knowing software; the field of software alone may use software's words.
- **FR-003**: The field of software **MUST NOT** stand apart from the other fields by its place, its size or its emphasis.
- **FR-004**: The fields **MUST** be the same grouping, under the same names, as Settings > Tools shows "by what you want to do", so a person meets one set of words in both places; its three groups about software are one field here (Assumptions).
- **FR-005**: A person **MUST** be able to choose more than one field for one project.
- **FR-006**: Choosing the field of software **MUST** offer the six kinds of solution of today, and a project of each **MUST** be made of the same parts as today when nothing else is changed.
- **FR-007**: The examples **MUST** each say the field they are of, and stay on the first step.

**Guidance**

- **FR-008**: The first step **MUST** have a field in which a person types what they want to do, and the wizard **MUST** propose tools that fit while they type.
- **FR-009**: Every proposed tool **MUST** show why it was proposed, naming the words of the description it fits.
- **FR-010**: A proposal **MUST** be made from what the tools say of themselves, on the person's own device, with no network, no account and no agent needed.
- **FR-011**: Where nothing fits a description, the wizard **MUST** say so and offer the fields; it **MUST NOT** propose a tool it has no reason for.
- **FR-012**: A person **MUST** be able to ask to be helped and be asked at most four questions in plain words, each answered with one press and each passable, from which tools are proposed as for a description.
- **FR-013**: A proposal **MUST** never be applied by itself: the person keeps it, changes it or leaves it, and what they chose before it stays.
- **FR-014**: A description that names choices of the detailed way, such as a language or a database, **MUST** lead to those choices being made in the field of software.
- **FR-015**: Proposals **MUST** be ordered by how well they fit, and the same description **MUST** always give the same proposal in the same build.
- **FR-016**: What a person typed as a description **MUST NOT** be kept after the wizard is left or the project made, **MUST NOT** be part of what the wizard remembers (spec 125, FR-014 to FR-020), and **MUST NOT** be sent to the storage or anywhere else.

**The tools**

- **FR-017**: Every tool of a build that a person can add to a project **MUST** be reachable from the wizard: offered in its field and open to being proposed.
- **FR-018**: A tool **MUST** be offered with a sentence of what it is for, a picture where it has one, and what a project starts with when it is kept.
- **FR-019**: A tool that is kept **MUST** bring a first item to the project, in a place of the hierarchy that fits its field, so the project opens with something to work in.
- **FR-020**: What a tool is offered by (its field, its sentence, the words it is found by, what a project starts with) **MUST** be said by the tool itself; the wizard **MUST NOT** name a tool.
- **FR-021**: A tool that is added to a build **MUST** appear in the wizard without a change to the wizard, and a field **MUST** appear when the first tool of it does.
- **FR-022**: A tool that is not in the build, is switched off, or cannot run where the wizard runs **MUST NOT** be kept in a project; one that cannot run here **MUST** say so where it is shown.

**What stays**

- **FR-023**: Create Project **MUST** stay on every step, and a project of a field other than software **MUST** be made with the field, a name and Create Project.
- **FR-024**: A project of a kind of software **MUST** take at most one press more than today (the field, the kind, Create Project), and none more where the wizard remembers the field from the last project.
- **FR-025**: The detailed way **MUST** show only the steps and questions that the chosen fields have: a person who chose no software is asked nothing about languages, hosting or delivery.
- **FR-026**: The summary, the search of choices and recipes, the empty project, what is remembered and forgotten, and what is said before a project cannot be made **MUST** work as spec 125 specifies, for every field.
- **FR-027**: The fields a person chose **MUST** be remembered with the rest of what the wizard remembers, and a wizard left before this feature **MUST** still be offered to go on with.
- **FR-028**: The wizard **MUST** work in both backends, both themes and a window of 1280 by 800, as today.
- **FR-029**: Plicea's documentation and plicea.net **MUST** describe starting a project of any field, with software as one example among others.

### Key Entities

- **Field of work**: what a project is for, in words of the work; has a name, a sentence and the tools that are of it. Software is one. Shared with Settings > Tools.
- **What a tool says of itself**: its field, a sentence of what it is for, the words a person may describe its work by, its picture, and what a project starts with when it is kept.
- **Description**: what a person typed about what they want to do. Lives only while the wizard is open.
- **Proposal**: the tools that fit a description or a set of answers, each with its reason and in order of fit. A suggestion, never applied by itself.
- **Guiding question**: a question in plain words with a few answers, from which a proposal is made.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On the first step, at most one of the choices a person is first offered is about software, where all six are today.
- **SC-002**: Every tool of the build that a person can add to a project can be reached from the wizard, where today about one in three can.
- **SC-003**: For a set of twenty descriptions written beforehand, two from each of ten kinds of work (among them music, chemistry, mathematics, mapping, strategy, research, writing, planning, data and software), the tool a person of that work would choose is among the first three proposed in at least eighteen.
- **SC-004**: A person makes a project of a field other than software with two presses beside typing its name.
- **SC-005**: A project of a kind of software is made with at most three presses beside its name, and with two where the field is remembered.
- **SC-006**: A tool added to the build shows in the wizard, is proposed for its own words and starts a project, with no change to the wizard.
- **SC-007**: A person who has not used Plicea and does not make software gets from New Project to a project with a tool that fits their work in under a minute, without help.
- **SC-008**: A proposal shows within a moment of the last key, with no wait a person notices, and the wizard is ready as soon after New Project as it is today.
- **SC-009**: No description a person typed is found in the browser's storage, in the project that was made or in anything sent, after the wizard is closed.

## Assumptions

- "Not a primary focus on software" means software stays fully served, as one field among the others; nothing that can be made today is taken away.
- "More intelligent" is read as guidance that works for everybody: proposals made from what the tools say of themselves, on the person's own device. Asking the agent (an LLM a person has set up) to propose tools as well was put to Peter on a card; he chose the tools' own words alone (2026-12-25).
- The fields are the grouping Peter chose for Settings > Tools on 2026-12-22 ("by what you want to do"). Code, apps and websites, and services and releases together are the field of software; libraries and working together are not fields of a project.
- The wizard and the tools' words are in English, as Plicea is.
- What is usual for a field other than software is the tools of it that a person most often starts with, which each tool says of itself.
- The six steps of spec 125 stay as the detailed way; a field brings its own questions to them or none.

## Out of scope

- New tools, and new examples for fields that have none.
- Translating Plicea, or understanding descriptions in other languages than English.
- Guidance after the project is made (what to add next in the Explorer).
- Changing Settings > Tools, beyond sharing its fields.
