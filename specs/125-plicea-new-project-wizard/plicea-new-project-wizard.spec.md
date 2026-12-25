# Feature Specification: A Quicker New Project Wizard in Plicea

**Feature Branch**: `features/125-plicea-new-project-wizard` (written on a cloud session's branch, `claude/project-thread-2g8zx0`)

**Created**: 2026-12-24

**Status**: Approved by Peter on a card (2026-12-24, 12:50 UTC, "Approve: keep steps, add short way"). Built on 2026-12-24 in Plicea pull requests 469, 473, 477, 478, 479 and 480 and plicea.net pull request 31; [record.md](record.md) says what was measured and what differs

**Input**: Peter, 2026-12-24 12:40 UTC: "optimize the new project wizard. Build me a plan first as a spec."

## Context

Plicea's New Project wizard is a page of its own between the list of projects and the IDE. It asks six things in six steps: what is being built (one of six kinds of solution, or a copy of an example), what it is built with, what it needs beside its code, which recipes it starts from, what it is called and where it is kept, and where its repository goes. The recipes a person keeps become the hierarchy the project opens with.

Peter did not say what "optimize" aims at. This specification reads it as: **a person gets from "New Project" to a project that fits, with less to do, less to read and nothing lost on the way.** It does not aim at making the page load faster or at restructuring its code; neither showed as a problem when the wizard was walked through.

What the walk-through of the wizard as it is today (develop of 24 December 2026, a window of 1280 by 800) showed:

| What | Today |
| --- | --- |
| The shortest way to a project that is not a copy of an example | Seven presses and a name, through all six steps, even when every usual choice is kept |
| A project with nothing in it | Cannot be made; a kind of solution or an example has to be chosen first |
| The step on technology | 19 choices for a console application, 34 for a web application, 42 for a platform solution, in a list up to three times as high as the window shows. The knowledge tools, which every kind is asked about, are always at its end, out of sight |
| The step on recipes | Up to 26 recipes and a hierarchy of 121 lines for a platform solution, in lists four and six times as high as what shows |
| The name | Asked in the fifth step. Until then the hierarchy the wizard shows is headed "New project", and a name that is missing or taken is only said after Next |
| Choosing another kind of solution | Every choice made so far is replaced by what is usual for the new kind |
| Cancel, Escape, a reload or a closed tab | Everything that was answered is gone |
| The next project a person makes | Starts from nothing: the hosting service and its owner, the location and the technology of the last one are asked again |
| The examples | Four cards whose descriptions are cut off after a few words ("A whole solution o...") |

**The aims chosen**, in order:

1. **Fewer acts.** A person who keeps the usual choices makes a project by saying what it is, naming it and creating it.
2. **Less to read.** A step shows what is chosen and what is usual first, and the rest on request or by typing.
3. **Nothing lost.** Answers survive another kind of solution, leaving the wizard, and the next project.
4. **No surprise at the end.** What will be made, and what stops it from being made, is in sight from the first step.

The six steps stay, as the detailed way; what changes is that a person no longer has to walk all of them. Two further-reaching changes, one page in place of steps and a project described in words to the agent, were put to Peter on a card beside this one; he chose this one.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person makes a project that fits in three acts (Priority: P1)

A person chooses New Project, chooses "Web application", types a name and creates it. The project opens in the IDE with the hierarchy that is usual for a web application. They were not led through technology, delivery, recipes and the repository, because they had nothing to change there, and they could see before creating what the project would hold.

**Why this priority**: it is the most common way through the wizard and the one with the most to gain: seven presses become two.

**Independent Test**: from the list of projects, make a project of each kind of solution with only a kind, a name and Create Project, and compare each with the project the six steps make when nothing is changed in them.

**Acceptance Scenarios**:

1. **Given** the first step, **When** a person chooses a kind of solution and types a name, **Then** Create Project is offered at once, beside Next.
2. **Given** a kind of solution and a name, **When** the person creates the project without visiting another step, **Then** it is the same project that walking all the steps and changing nothing makes: the same hierarchy, the same brief, the same location and branch, and no remote.
3. **Given** any step, **When** the person looks at the wizard, **Then** they see what would be made now: the kind, the number of items and recipes, and where it is kept.
4. **Given** a person who wants to change one thing, **When** they go to that step, change it and create the project there, **Then** the steps after it are not asked.
5. **Given** a person who wants every step, **When** they use Next, **Then** the wizard leads them through all of them as it does today.

---

### User Story 2 - A person finds a choice without reading every choice (Priority: P1)

A person building a platform solution wants to add Rust and a mind map and take out Kafka. On the step on technology they see what is chosen already, type "rust" and "mind", and choose each from the few that are left. They did not scroll through 42 choices to find three.

**Why this priority**: the steps on technology and on recipes are where a person who does change something spends their time, and most of both is out of sight today.

**Independent Test**: on a window of 1280 by 800, for each kind of solution, count what has to be scrolled to see every chosen choice, and time finding three named choices by typing.

**Acceptance Scenarios**:

1. **Given** the step on technology or on delivery, **When** it opens, **Then** every question it asks and every choice that is chosen can be seen without scrolling, on a window of 1280 by 800.
2. **Given** a question with more choices than those shown, **When** the person asks for the rest, **Then** all of them show, and a choice they make there stays in sight afterwards.
3. **Given** a step with choices or recipes, **When** the person types part of a name or description, **Then** only what matches is left, across every question or area, and clearing what was typed brings all of it back.
4. **Given** the step on recipes, **When** it opens, **Then** each area shows with how many of its recipes are kept, and its recipes show when the person opens it.
5. **Given** a recipe in the list, **When** the person points at it or gives it the focus, **Then** what it adds is marked in the hierarchy beside it, and the hierarchy shows that part.
6. **Given** a search that matches nothing, **When** the person looks at the step, **Then** it says so in one line and offers to clear the search.

---

### User Story 3 - Nothing a person answered is lost (Priority: P2)

A person chooses "Backend service", adds Python and Redis, and then decides it is a distributed system after all. Python and Redis are still chosen. They press Escape by accident; when they choose New Project again, the wizard offers to go on where they were. A week later they make another project: the hosting service, its owner and the location are filled in as they left them.

**Why this priority**: each of these loses work today, but each is met less often than the first two stories.

**Independent Test**: make choices, change the kind of solution, leave the wizard and come back, make the project, then start a second one, and compare what is filled in at each point with what was chosen.

**Acceptance Scenarios**:

1. **Given** choices a person made themselves, **When** they choose another kind of solution, **Then** every one of those choices that the new kind is asked about is kept, and what is usual for the new kind is added to them.
2. **Given** choices that were only the usual ones of the kind that was left, **When** another kind is chosen, **Then** they are replaced by what is usual for the new kind.
3. **Given** a wizard with answers, **When** the person leaves it by Cancel, Escape, a reload or a closed tab and opens it again on the same computer, **Then** it offers to go on with those answers or to start again, and going on restores every answer and the step they were at.
4. **Given** a project that was made, **When** the wizard is opened again, **Then** it offers nothing to go on with.
5. **Given** a person who made a project before, **When** they reach the repository and the location in a new one, **Then** the hosting service, its owner, the workspace and the branch are those of the last project they made, and each can be changed.
6. **Given** a kind of solution a person made a project of before, **When** they choose it again, **Then** they can start from the choices of that last project in one act, beside what is usual.

---

### User Story 4 - A person starts with nothing, or with an example they can judge (Priority: P2)

A person who knows what they want to compose chooses "Empty project", names it and creates it; the IDE opens with a hierarchy that holds only the project itself. Another person looks at the examples, reads what each one is and holds without the text being cut off, and makes a copy of one.

**Why this priority**: an empty start is asked for by people who know Plicea, and the examples are how a newcomer meets it; neither is the main way.

**Independent Test**: make an empty project and add a first area to it in the Explorer; read each example's description in full on the first step.

**Acceptance Scenarios**:

1. **Given** the first step, **When** a person chooses an empty project and names it, **Then** the project is made with no area and no item, and the steps on technology, delivery and recipes are not asked.
2. **Given** an empty project in the IDE, **When** the person looks at the Explorer, **Then** they can add its first area or item there, as in any project.
3. **Given** the examples on the first step, **When** a person reads one, **Then** its whole description and what it shows can be read without pointing at it, on a window of 1280 by 800 and on a narrow one.
4. **Given** an example that is chosen, **When** the person names the copy, **Then** Create Project is offered on the first step, as for a kind of solution.

---

### User Story 5 - A person is told what is wrong when it goes wrong (Priority: P3)

A person types the name of a project they already have. The wizard says so beside the name as they type, and Create Project waits. They add a word and it is offered again. Later they choose GitHub for the repository and leave the owner empty: the wizard says what is missing on the step they are on, and a way on that does not need it ("Not now").

**Why this priority**: it removes a detour, not a wall: today the same things are said one press later.

**Independent Test**: type a taken name, an empty one and one with a character a name cannot hold; leave the owner of a hosting service empty; in each case read what the wizard says before anything is pressed.

**Acceptance Scenarios**:

1. **Given** the name, **When** what is typed is empty, taken or holds a character a name cannot hold, **Then** the wizard says which, beside the name, while it is typed, and Create Project is not offered.
2. **Given** the location, **When** a project or a repository is at that place already, **Then** the wizard says what will happen there before the project is made.
3. **Given** a project that the storage refuses to make, **When** the refusal arrives, **Then** the wizard goes to the step it is about, says why there, and keeps every answer.
4. **Given** a project that takes long to make, **When** it is being made, **Then** the wizard says so and takes no second Create Project.

### Edge Cases

- **The first step with a name typed before a kind is chosen**: the name is kept; a name the wizard suggested for an example is replaced when another example is chosen, a name a person typed never is.
- **No recipe fits the answers**: the wizard says so where the summary is, on every step, and the project that is made is an empty one.
- **A recipe needs a tool that is not there**: it is left out as today, and the summary counts only what will be made.
- **Answers that were kept from an earlier visit name a choice, recipe, example or workspace that is no longer there**: what is still there is restored, what is not is left out, and the wizard says in one line that something was.
- **Two tabs with the wizard open**: each keeps its own answers while it is open; the one that was left last is the one offered to go on with.
- **Kept answers on a computer more than one person uses**: they are kept for the person who is signed in, and never offered to another.
- **The online version**: everything here works there as on a person's own computer; what is kept between visits is kept where the online version keeps its projects.
- **A narrow window**: the summary, the search and Create Project stay reachable, and nothing is wider than the window.
- **A person who asked for less motion**: nothing here adds motion for them.
- **A person who uses only the keyboard**: every act here can be done with it, and the focus is where the next act is.
- **More than one workspace to make projects in**: the workspace is asked where the name is, with the last one used chosen.
- **A copy of an example**: its steps on technology, delivery and recipes stay skipped, and its branch stays the example's.

## Requirements *(mandatory)*

### Functional Requirements

**Fewer acts**

- **FR-001**: The first step **MUST** ask for the name beside the kind of solution, and the wizard **MUST** show that name wherever it shows the project.
- **FR-002**: Create Project **MUST** be offered on every step as soon as a kind of solution, an example or an empty project is chosen and the name can be used. Next **MUST** stay, and lead through the steps as today.
- **FR-003**: A project created before a step was visited **MUST** get that step's usual answers: the usual choices of its kind, every recipe those bring, the location made from its name, the branch `main` or the one last used (FR-018), and no remote unless one is remembered (FR-018).
- **FR-004**: A project created without visiting a step **MUST** be identical to one made by visiting every step and changing nothing.
- **FR-005**: A person **MUST** be able to make a project with nothing in it from the first step. Such a project is asked no technology, delivery or recipes.
- **FR-006**: The six steps **MUST** stay reachable in their order, and a step that was passed over **MUST** be open to go to at any time before the project is made.

**Less to read**

- **FR-007**: The steps on technology and on delivery **MUST** show, without scrolling on a window of 1280 by 800, every question they ask with the choices that are chosen and those that are usual for the kind; the other choices of a question **MUST** show on request, and a choice made among them **MUST** stay in sight.
- **FR-008**: The steps on technology, delivery and recipes **MUST** offer a search that leaves only the choices or recipes whose name or description matches what is typed, across all questions or areas of the step, and says so when nothing matches.
- **FR-009**: The step on recipes **MUST** show each area with the number of its recipes that are kept and that are offered, **MUST** let an area be opened and closed, and **MUST** let all recipes of one area be kept or put aside in one act, beside the same for all areas.
- **FR-010**: Pointing at a recipe or giving it the focus **MUST** mark what it adds in the hierarchy beside it and bring that part into sight.
- **FR-011**: The examples **MUST** show their whole description and what they show, without pointing at them.
- **FR-012**: Every choice and recipe that the tools of the build bring **MUST** still be offered, and one a new tool brings **MUST** appear without a change to the wizard.

**Nothing lost**

- **FR-013**: Choosing another kind of solution **MUST** keep every choice the person made or changed themselves that the new kind is asked about, and every recipe they put aside that is still offered. Choices that were only usual for the kind that was left **MUST** be replaced by those usual for the new one.
- **FR-014**: The answers of a wizard that is left without making a project **MUST** be kept for the person on that computer, and the wizard **MUST** offer, the next time it is opened, to go on with them or to start again. Going on **MUST** restore every answer and the step.
- **FR-015**: Kept answers **MUST** be discarded when their project is made, when the person chooses to start again, and after 30 days.
- **FR-016**: Kept answers that name something that is no longer there **MUST** be restored without it, and the wizard **MUST** say that something was left out.
- **FR-017**: Kept answers **MUST NOT** hold a password, a token or any other secret, and **MUST NOT** be shown to another person.
- **FR-018**: The wizard **MUST** remember, for the person, the hosting service and its owner, the workspace and the branch of the last project they made, and fill them in for the next; each **MUST** stay changeable, and "Not now" **MUST** stay one press away.
- **FR-019**: Where a person made a project of a kind before, the wizard **MUST** offer to start from that project's choices, beside what is usual for the kind.
- **FR-020**: A person **MUST** be able to make the wizard forget what it remembers of them (FR-014, FR-018, FR-019) in one act.

**No surprise at the end**

- **FR-021**: Every step **MUST** show what would be made now: the name, the kind of solution or example, the number of items and recipes, where it is kept, and where its repository goes.
- **FR-022**: A name that is empty, taken or cannot be used **MUST** be said beside the name while it is typed, in words that say which of the three it is.
- **FR-023**: A location that holds a project or a repository already **MUST** be said before the project is made, with what will happen there.
- **FR-024**: What stops a project from being made **MUST** be said on the step a person is on, with the step it is about one act away; a refusal by the storage **MUST** keep every answer.

**What stays as it is**

- **FR-025**: The wizard **MUST** stay a page of its own between the list of projects and the IDE; Cancel and Escape **MUST** go back to the list, and a project that is made **MUST** open in the IDE.
- **FR-026**: What a project is made of **MUST NOT** change: the same answers make the same hierarchy, brief, files and repository as today.
- **FR-027**: Every act of the wizard **MUST** be possible with the keyboard alone, with a visible focus, and what changes **MUST** be said to a screen reader.
- **FR-028**: The wizard **MUST** work in the online version and on a person's own computer alike, in both themes, and on a narrow window.
- **FR-029**: Plicea's documentation of the wizard **MUST** say how a project is made in the short way and in the detailed way, what is remembered, and how it is forgotten.

### Key Entities

- **Wizard answers**: the name, the kind of solution or example or empty project, the choices, the recipes put aside, the workspace, location and branch, and where the repository goes; and for each choice, whether the person made it or it was usual.
- **Kept answers**: wizard answers of a wizard that was left, with the step it was at and when; one per person and computer.
- **Remembered preferences**: the hosting service and owner, workspace and branch of the last project a person made, and the choices of the last project of each kind.
- **Summary**: what would be made of the answers as they are now, and what stops it.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person who keeps the usual choices makes a project of any kind of solution with at most two presses beside typing its name, where it takes seven today.
- **SC-002**: Someone who has not used Plicea makes their first project that is not a copy of an example in under 30 seconds, without help.
- **SC-003**: On a window of 1280 by 800, the steps on technology and delivery of every kind of solution show all chosen and usual choices without scrolling, where today up to two thirds of the step is out of sight.
- **SC-004**: A person finds and changes three named choices in the step on technology of a platform solution in under 20 seconds.
- **SC-005**: After choosing another kind of solution, leaving and reopening the wizard, or a refusal, none of the choices a person made themselves and that can still be made has to be made again.
- **SC-006**: A second project at the same hosting service is given its repository with no more typing than its name.
- **SC-007**: For every kind of solution and every example, the project made in the short way is identical to the one made by walking every step and changing nothing.
- **SC-008**: A name that cannot be used is said before the person presses anything, in every case that is refused today.
- **SC-009**: The wizard is ready to be used as soon after New Project as it is today, measured on the same computer.

## Assumptions

- "Optimize" means the experience of the person making a project. The speed of the page and the structure of its code are left alone unless a requirement here needs them changed; SC-009 only guards that this feature does not make the page slower.
- The six kinds of solution, the questions, the choices, the recipes and what each makes are not changed. Which choices are usual for a kind stays as it is today.
- The short way gets no remote, as today's default "Not now" gives none, unless a hosting service is remembered from an earlier project.
- What is kept and remembered stays on the person's own computer or, in the online version, in their browser; nothing of it is sent anywhere. Thirty days is long enough to come back to a wizard and short enough not to surprise.
- The agent does not make projects today, since it works within one. Making a project by describing it to the agent is a feature of its own and is not part of this one.
- Clone Repository and Open Folder, the other two ways a project comes to be, are not changed.
- The wizard is not a tool: the rules on agent functions, collaboration and the Problems panel for tools do not apply to it. What it says is wrong, it says on its own page.
- A window of 1280 by 800 is the smallest a person is expected to compose a project on comfortably; on a narrower one the wizard works, and more may scroll.

## Out of scope

- New kinds of solution, questions, choices, recipes or examples.
- A wizard that is one page without steps, and a project described in words to the agent (the alternatives Peter did not choose on his card).
- Creating the repository at a hosting service for the person, and signing in to one.
- Templates a team shares, and making a new project from an existing project of one's own.
