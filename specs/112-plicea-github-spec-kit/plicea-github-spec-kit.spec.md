# Feature Specification: GitHub Spec Kit, a Designer in Plicea That Shows a Repository's Spec Kit Features

**Feature Branch**: `features/112-plicea-github-spec-kit` (written on a cloud session's branch, `claude/project-thread-7xt4ie`)

**Created**: 2026-12-08

**Status**: Completed (2026-12-08). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-08 (15:34 Berlin, decision card "Approve spec 112 (GitHub Spec Kit viewer) so I plan and build it?", option "Approve, and tick tasks too": as written, plus ticking and unticking a task in `tasks.md` from the designer, as spec-workflow's Mark complete did). On an earlier card (14:54 Berlin) he chose "Spec first". The ticking is FR-034 to FR-037 and User Story 7; FR-005, FR-021, SC-007 and the Assumptions were changed to match.

**Input**: Peter, 2026-12-08: "add a spec kit viewer, just like spec kit workflow, call it "github-spec-kit". Make it follow the spec kit workflow MCP user interface available in VS Code. Just fyi - This is a designer tool, not a diagram, and not a core 'adp' tool, so it should be added to a tool folder under the 'github' folder."

## Context

The repositories of ADP are specified with GitHub Spec Kit: a feature is a folder `specs/NNN-feature-name/` holding its specification, plan, research, data model, contracts, quickstart, checklists and tasks, and the project's principles are its constitution under `.specify/memory/`. Before Spec Kit, the project used spec-workflow (the Spec Workflow MCP server), whose dashboard and Visual Studio Code extension showed every specification at a glance: a card per specification with its phase and a bar of its progress, its documents in tabs, its tasks as a list with their status and a "Copy prompt" per task, its steering documents, and the finished specifications apart. Spec Kit has no such view. Its files are read one at a time in an editor, and how far a feature has come is found by counting ticks in `tasks.md` by eye.

Plicea opens a repository as a solution, and a repository that is specified with Spec Kit holds all of the above. This feature adds the view that spec-workflow had, for Spec Kit's files: the **GitHub Spec Kit** designer. It is a designer by ADP's terminology (a form-based layout with nothing connected), it reads the files Spec Kit and its users write and changes none of them, and it is not one of ADP's own tools: it belongs to a new set of tools for GitHub's formats, beside the sets `adp` and `admin`.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A viewer of Spec Kit's features, as spec-workflow had | FR-001 to FR-006 |
| C2 | Following the user interface of spec-workflow's dashboard and Visual Studio Code extension | FR-007 to FR-024 |
| C3 | Called "github-spec-kit" | FR-001 |
| C4 | A designer, not a diagram | FR-002 |
| C5 | Not a core ADP tool: in a tool folder under a set "github" | FR-003, FR-031 to FR-033 |
| C6 | Everything else a tool of Plicea does: themes, the showcase and a real workspace, examples, its own folder | FR-025 to FR-030 |
| C7 | Ticking and unticking a task from the designer (added at approval) | FR-034 to FR-037 |
| C8 | A context menu entry on `.speckit.yaml` files (added 2026-12-08, 18:36 Berlin) | FR-004, FR-006, FR-038 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person sees where every feature stands (Priority: P1)

Peter opens etalii.adp in Plicea. Under the solution there is an item **Spec Kit**, and he opens it. Its Overview shows how many features there are, how many are still being worked on, how many tasks are done of how many, and the features that changed last. Below it every feature is a card, newest first: its number and name, its stage (specified, planned, tasks written, being implemented, done), a row of marks for the documents it has (Specification, Plan, Research, Data model, Contracts, Quickstart, Checklists, Tasks), and a bar of its ticked tasks. He types "plicea" in the search field and sees only the features whose name holds it, and hides the done ones with a switch.

**Why this priority**: seeing the state of all features at once is what the tool is for.

**Independent Test**: open the Spec Kit item of a repository with features at every stage (only a specification, a plan, tasks with none ticked, some ticked, all ticked) and compare every card with the files.

**Acceptance Scenarios**:

1. **Given** a solution whose folder holds Spec Kit's `.specify/` folder, **When** it is shown in the hierarchy, **Then** it holds one Spec Kit item, which opens in the GitHub Spec Kit designer.
2. **Given** the open designer, **When** it shows its Overview, **Then** the counts of features, of features in progress, of tasks and of ticked tasks, and the percentage done, are those of the files.
3. **Given** a feature folder, **When** its card is shown, **Then** its stage, its document marks and its progress bar match the files in the folder and the ticks in its `tasks.md`.
4. **Given** many features, **When** the person searches, filters by stage or hides the done features, **Then** only the matching cards show, and the list says how many of how many.

---

### User Story 2 - A person reads one feature's documents (Priority: P1)

Peter clicks the card of spec 111. The feature opens in a detail view with a tab per document it has: Specification, Plan, Research, Data model, Quickstart, Contracts, Checklists and Tasks. Each shows its Markdown rendered, with a table of contents of its headings at the side; a link to another document of the feature opens that tab. The head of the view shows the feature's status line as the specification states it (for example "Approved by Peter on 2026-12-08") and, where the feature has one, the step the Spec Kit Companion recorded last.

**Why this priority**: reading a feature's documents side by side is the second half of what spec-workflow's dashboard did.

**Independent Test**: open features with and without each document, follow every link between their documents, and compare each rendered document with its file.

**Acceptance Scenarios**:

1. **Given** a feature card, **When** the person opens it, **Then** the detail view shows a tab for each document the folder holds and none for a document it does not.
2. **Given** a document tab, **When** it is shown, **Then** its Markdown is rendered, its tables, lists, code blocks and check lists included, with a table of contents of its headings.
3. **Given** a document with a relative link to another document of the feature, **When** the person clicks it, **Then** that document's tab opens; a link that leaves the feature opens as a link does elsewhere in Plicea.
4. **Given** a feature open in the detail view, **When** the person presses Text, **Then** the shown document's Markdown shows as it is kept, and Designer brings the view back.

---

### User Story 3 - A person follows a feature's tasks and hands one to an agent (Priority: P1)

In the Tasks tab Peter sees the tasks of spec 111 grouped by their phase, each phase with its own bar of progress, and every task as a row: its status (open or done), its id, the marks Spec Kit gives it (`[P]` for parallel, the user story it serves), its description, and the files it names. He filters on open tasks of User Story 2, picks the first, and chooses **Copy prompt**: the clipboard holds a prompt that names the feature's folder, the task's id and its text, which he pastes into an agent.

**Why this priority**: spec-workflow's task list and its "Copy prompt" were what was used most when work was handed to an agent.

**Independent Test**: open the tasks of features of every shape (one phase, many phases, tasks with and without marks, nested items), compare every row with `tasks.md`, and paste a copied prompt into a plain text field.

**Acceptance Scenarios**:

1. **Given** a feature with a `tasks.md`, **When** its Tasks tab is shown, **Then** every task of the file is one row in its phase, in the file's order, with its status, id, marks, description and named files.
2. **Given** the tasks, **When** the person filters by status, phase or user story, or searches, **Then** only the matching rows show, and the overall and per-phase counts stay those of the whole file.
3. **Given** a task, **When** the person chooses Copy prompt from its row or its context menu, **Then** the clipboard holds the prompt of FR-018, and the designer says it copied it.
4. **Given** a selection of several tasks, **When** the person chooses Copy prompt, **Then** the clipboard holds one prompt naming every selected task in the file's order.

---

### User Story 4 - A person reads the project's principles (Priority: P2)

Peter opens **Constitution** in the designer's navigation and reads the constitution and, below it in a list, the principles of every repository that `.specify/memory/` holds, each rendered as a document is in User Story 2. This is where spec-workflow showed its steering documents.

**Why this priority**: plans are checked against these documents, and they are read less often than features.

**Independent Test**: open the Constitution view of a repository with a constitution and further documents under `.specify/memory/`, and of one without.

**Acceptance Scenarios**:

1. **Given** a Spec Kit with `.specify/memory/constitution.md`, **When** the person opens Constitution, **Then** it is rendered there, with the other Markdown documents under `.specify/memory/` listed and openable beside it.
2. **Given** a Spec Kit without a constitution, **When** the person opens Constitution, **Then** it says in one line that the project has none yet.

---

### User Story 5 - The view follows the files (Priority: P2)

While an agent implements spec 111 in the same repository and ticks its tasks, the designer is open on its Tasks tab. Each tick shows as the file changes, the bars move, and a feature that gets its last tick moves to the done features.

**Why this priority**: spec-workflow's dashboard was watched while agents worked; a view that has to be reopened to be current is not watched.

**Independent Test**: change a `tasks.md`, add a feature folder and a document, and remove one, while the designer is open, in a real workspace and in the showcase.

**Acceptance Scenarios**:

1. **Given** the open designer, **When** a file it shows changes, is added or is removed, **Then** the view shows the change within a few seconds, keeping the open feature, tab, scroll place and filters where they still apply.

---

### User Story 6 - A person who has never used Spec Kit or Plicea reads a feature (Priority: P2)

A person opens the showcase for the first time, finds the example's Spec Kit item, opens it, and without help finds which feature is furthest along, reads its specification and copies the prompt of its next open task.

**Why this priority**: every host test of this project checks that a new user meets no error or hurdle.

**Independent Test**: a person new to Plicea does the steps above in the showcase, and the time and every hesitation are written down.

**Acceptance Scenarios**:

1. **Given** the showcase, **When** a new person opens the example's Spec Kit item, **Then** it opens on its Overview, and the features, their documents and Copy prompt can be found without help.

### User Story 7 - A person ticks a task that is done (Priority: P2)

Peter merged the pull request of three tasks of spec 111. In its Tasks tab he selects the three rows and chooses **Mark done** from their context menu. Their checkboxes are ticked in `tasks.md`, the bars move, and git shows only those three lines changed. He ticked one too many, and Undo takes that back.

**Why this priority**: ticking a task after its pull request is merged is the one change made to Spec Kit's files by hand most often, and spec-workflow's Mark complete did it from the same view.

**Independent Test**: tick and untick one task and several, by the checkbox and the menu, in a real workspace and in the showcase, compare the file with git before and after, and undo.

**Acceptance Scenarios**:

1. **Given** an open task, **When** the person clicks its checkbox or chooses Mark done, **Then** its line in `tasks.md` is ticked, and no other character of the file changes.
2. **Given** several selected tasks, **When** the person chooses Mark done or Mark open, **Then** every one of them changes, as one step of Undo.
3. **Given** a Spec Kit in a level the person may not change, **When** they look at a task, **Then** its checkbox cannot be changed, and the menu says why.

### Edge Cases

- A Spec Kit with no features shows its Overview with zeros and one line that says features appear here once Spec Kit has specified one.
- A feature folder whose specification is named `<name>.spec.md` rather than `spec.md`, as etalii.adp names them, shows that file as its Specification.
- Features kept one level deeper, as etalii.adp keeps those of other repositories under `specs/<repository>/NNN-name/`, show as features, grouped under that folder's name.
- A folder under `specs/` that is not a feature (no number, no documents) is left out; a file directly under `specs/` (a `README.md`) is reachable from the Overview but is not a feature.
- A `tasks.md` whose lines do not follow Spec Kit's task form shows the lines it can read as tasks and the rest as text in its place; it never fails to open.
- A task line marked done in another way than `[x]` (`[X]`) counts as done.
- A malformed or missing `.spec-context.json` leaves the stage to the documents and ticks alone.
- A repository with hundreds of features (etalii.adp has more than 120) opens its Overview without the page stalling (SC-003).
- A level the person may not change shows the designer as anywhere else, since the designer changes nothing.
- A document that is not Markdown under a feature folder (a JSON contract, a YAML file) shows in the Contracts or an Other tab as text, highlighted as Plicea's code editor does.

## Requirements *(mandatory)*

### Functional Requirements

#### The tool and where it is found

- **FR-001**: There **MUST** be a new tool, **GitHub Spec Kit**, called `github-spec-kit`, and a kind of item it opens, shown as **Spec Kit**.
- **FR-002**: GitHub Spec Kit **MUST** be a designer by ADP's terminology (a form-based layout with nothing connected); its view buttons **MUST** be Text and Designer, with Designer at the right, where it opens.
- **FR-003**: The tool **MUST** belong to a new set of tools, **GitHub**, for formats of GitHub's ecosystem, beside ADP's own set and the administration portal's; it **MUST NOT** be listed as one of ADP's own kinds, and the set **MUST** be able to take further tools of GitHub's formats later.
- **FR-004**: A Spec Kit item **MUST** stand for the Spec Kit project of one folder: a folder that holds Spec Kit's `.specify/` folder, with its features under `specs/` beside it. Where the folder of a solution, area or group holds `.specify/`, a Spec Kit item is kept as a small file ending in `.speckit.yaml` that names that folder (research R1). A level that takes Spec Kit items shows such a file as one by itself; a Spec Kit item is added from the Toolbox (FR-006) or made of an existing file from its context menu (FR-038). *(Rewritten 2026-12-08 to Peter's answer: in the thread at 18:36 Berlin he proposed a context menu entry active only on `.speckit.yaml` files, and on the card "Build the context menu entry for .speckit.yaml files?" he chose "Yes, beside the Toolbox".)*
- **FR-005**: The designer **MUST** read the files Spec Kit and its users write, as they are, and **MUST NOT** change, add or remove any file, with the one exception of ticking and unticking tasks (FR-034 to FR-037). Making a Spec Kit project, a feature or a document stays the work of Spec Kit's own commands.
- **FR-006**: The Toolbox and the New menu **MUST** offer a Spec Kit item where a level takes one: its new file names the level's own folder as the Spec Kit project.

#### Overview and the list of features (spec-workflow's home view and Spec Explorer)

- **FR-007**: The designer **MUST** have a navigation with **Overview**, **Features**, **Tasks** and **Constitution**, as spec-workflow's dashboard has its home, specification, task and steering views.
- **FR-008**: The Overview **MUST** show the number of features, of features in progress and of done features, the number of tasks and of ticked tasks with the percentage done, and the features whose files changed last.
- **FR-009**: Every feature **MUST** be shown as a card with its number, its name (from its folder, or its specification's title where it has one), its stage (FR-010), a mark for each document it has, a bar of its ticked tasks of all its tasks, and the date its files last changed.
- **FR-010**: A feature's stage **MUST** be one of Specified, Planned, Tasks written, Implementing and Done, read from the documents the folder holds and the ticks of its `tasks.md`: Specified with only a specification, Planned with a plan, Tasks written with a `tasks.md` in which nothing is ticked, Implementing while some but not all tasks are ticked, and Done when all are. Where the feature has a `.spec-context.json` of the Spec Kit Companion, its current step and status **MUST** be shown beside the stage.
- **FR-011**: The list of features **MUST** be searchable by number and name, filterable by stage, and sortable by number and by last change (newest first by default); a switch **MUST** hide the done features, which otherwise **MUST** show apart, below the others, as spec-workflow's archive did.
- **FR-012**: Features kept under a folder of `specs/` (`specs/<group>/NNN-name/`) **MUST** be shown grouped under that folder's name.

#### A feature's documents (spec-workflow's specification view and document viewer)

- **FR-013**: Opening a feature **MUST** show a detail view with a tab for each of its documents that exists, in this order: Specification (`spec.md`, or the folder's one `*.spec.md`), Plan, Research, Data model, Quickstart, Contracts, Checklists, Tasks, and Other for anything else in the folder.
- **FR-014**: A Markdown document **MUST** be rendered (headings, tables, lists, check lists, code blocks with highlighting, links) with a table of contents of its headings; a document that is not Markdown **MUST** be shown as highlighted text.
- **FR-015**: The head of the detail view **MUST** show the feature's number, name, stage, the Status line of its specification as it is written, and its branch where the specification names one.
- **FR-016**: A link between documents of the same feature **MUST** open the linked tab; a link to another feature **MUST** open that feature; any other link **MUST** behave as links do elsewhere in Plicea.

#### Tasks (spec-workflow's task view)

- **FR-017**: The Tasks tab **MUST** show the tasks of `tasks.md` grouped by its phases, each phase with its title and a bar of its ticked tasks, and each task as a row with its status (open or done, by icon and colour, with the status's name as its tooltip and accessible name), its id, its parallel mark, its user story, its description, and the files it names. Lines of `tasks.md` that are not tasks **MUST** show as text in their place.
- **FR-018**: Every task **MUST** offer **Copy prompt**, which puts plain text on the clipboard that an agent can act on: the feature's folder, then the task's id and description as written, and the instruction to implement that task of the feature. For several selected tasks it **MUST** name each of them, in the file's order. The designer **MUST** say briefly that it copied.
- **FR-019**: Tasks **MUST** be selectable as a list is everywhere in Plicea (click, Ctrl- or Cmd-click, Shift-click, Ctrl+A, Escape), and filterable by status, phase and user story and searchable by text, with the counts of what shows of how many.
- **FR-020**: The navigation's **Tasks** **MUST** show the open tasks of every feature in progress, grouped by feature, with the same rows, filters and Copy prompt, as the Visual Studio Code extension's Task List did.
- **FR-021**: A task's context menu **MUST** offer Copy prompt, Copy id, Mark done, Mark open, and Open in tasks.md, which opens the file as text at that task's line.

#### Constitution (spec-workflow's steering view)

- **FR-022**: **Constitution** **MUST** show `.specify/memory/constitution.md` rendered as FR-014 says, and list every other Markdown document under `.specify/memory/` (as etalii.adp's principles per repository), each openable there.

#### Keeping up with the files

- **FR-023**: The designer **MUST** show a change to a file it reads (changed, added, removed) within a few seconds, in a real workspace and in the showcase, keeping the open view, feature, tab, scroll place, selection and filters where they still apply.
- **FR-024**: The designer **MUST** remember for each Spec Kit item, in the person's browser, its last view, its filters and the done-features switch, and show them again when it opens.

#### What every tool of Plicea does

- **FR-025**: The tool **MUST** work the same in the showcase and in a real workspace, including on a level the person may not change (it changes nothing there either).
- **FR-026**: The tool **MUST** follow Plicea's themes, light and dark, and Plicea's look of designers (as the knowledge designer and the prompt queue), so it reads as part of Plicea, while its layout follows spec-workflow's views (FR-007 to FR-022).
- **FR-027**: The tool **MUST** declare everything of itself in its own folder under the GitHub set, with nothing shared by every tool naming it, and **MUST** be removable by deleting that folder, as the checks of the repository hold for every tool.
- **FR-028**: Whatever the designer needs that other tools could use as well (rendering Markdown with a table of contents, a list with selection and filters, a progress bar) **MUST** come from, or be moved into, Plicea's shared parts rather than be copied into the tool's folder.
- **FR-029**: The Atlas Platform example **MUST** gain a small Spec Kit project, a constitution and at least four features, one at each of the stages Specified, Planned, Implementing and Done, with research, a contract, a checklist and tasks in several phases, so the showcase shows every view; the walk of the stable state **MUST** differ only where `allowed.json` names the meant differences of this feature.
- **FR-030**: Plicea's catalogue of kinds and its documentation of its tools **MUST** name GitHub Spec Kit as a tool of the GitHub set, with a description of why it is useful.

#### The rest of the ecosystem

- **FR-031**: No other host of ADP (standalone, desktop, IntelliJ, Visual Studio Code, Eclipse, ThinkRail, Notion, Claude) **MUST** be changed by this feature.
- **FR-032**: Since the tool reads a format of GitHub's and not one of ADP's, no DESL definition, FBL binding or ATD description **MUST** be written for it in etalii.adp by this feature.
- **FR-033**: The tool **MUST NOT** be added to Akmeon's catalogue or the Notion "Tools" database by this feature, which list ADP's own tools.

#### Ticking tasks (added at approval)

- **FR-034**: Every task row **MUST** have a checkbox that shows its status; a click on it, and **Mark done** and **Mark open** in the context menu of a selection, **MUST** tick or untick the task's line in `tasks.md`.
- **FR-035**: Ticking or unticking **MUST** change only the character between the brackets of each task acted on (` ` to `x`, `x` or `X` to ` `); every other character of the file **MUST** stay as it was.
- **FR-036**: Every tick or untick of one gesture **MUST** be one step of Plicea's Undo and Redo, and **MUST** be in the file within a second in a real workspace, as a person's write that git shows.
- **FR-037**: In a level the person may not change, the checkboxes **MUST** show but not change, and Mark done and Mark open **MUST** be offered disabled with the reason.
- **FR-038**: A file whose name ends in `.speckit.yaml`, shown as a plain file of a level (a level that does not take Spec Kit items), **MUST** offer "Add as Spec Kit" in its context menu, and no other file may offer it. It **MUST** make the file a Spec Kit item of that level, named as the file without its ending, and **MUST NOT** change the file. A file that is an item already, or whose name has another ending, is refused with its reason.

### Key Entities

- **Spec Kit project**: the folder that holds `.specify/` and `specs/`; one Spec Kit item in Plicea.
- **Feature**: one folder `specs/NNN-name/` (or `specs/<group>/NNN-name/`): its number, name, documents, stage and tasks.
- **Document**: one file of a feature: Specification, Plan, Research, Data model, Quickstart, a Contract, a Checklist, Tasks, or Other.
- **Stage**: Specified, Planned, Tasks written, Implementing or Done, read from the documents and ticks (FR-010).
- **Phase**: a section of `tasks.md` that groups tasks, with its own progress.
- **Task**: one line of `tasks.md` in Spec Kit's form: its status, id, parallel mark, user story, description and named files.
- **Constitution**: `.specify/memory/constitution.md` and the other documents under `.specify/memory/`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For every feature of etalii.adp, the stage, document marks and task counts the designer shows equal those counted from its files, in 100% of the features.
- **SC-002**: For every `tasks.md` of etalii.adp, every task line is one row with its id, status, marks and description as written, and no line of the file is lost from the view.
- **SC-003**: The Spec Kit item of etalii.adp (more than 120 features) opens its Overview in under two seconds, and a feature's Tasks tab of 100 tasks in under one second, on the computers the Build workflow runs on.
- **SC-004**: A tick written into a `tasks.md` by another program shows in the open designer within five seconds.
- **SC-005**: A copied prompt, pasted into a plain text field, holds the feature's folder and every selected task's id and description exactly as written.
- **SC-006**: A person new to Plicea finds the feature furthest along, opens its specification and copies the prompt of its next open task in under two minutes, without help and without meeting an error.
- **SC-007**: Nothing done in the designer changes a file of a Spec Kit project, except a tick or untick, which changes exactly the one character of each task acted on.
- **SC-008**: The checks of Plicea pass, including that no shared part names a tool, that the tool is removable by its folder, and that the stable walk differs only where `allowed.json` says.

## Assumptions

- "Spec kit workflow" is read as spec-workflow, the Spec Workflow MCP server whose dashboard and Visual Studio Code extension the project used until 2026-10-31. Its views map onto Spec Kit as follows: specifications to features, the Requirements, Design and Tasks documents to Spec Kit's specification, plan and tasks with its further documents, steering documents to the constitution, the archive to the done features, and the task list with Copy prompt to the tasks of `tasks.md`.
- The tool is a viewer, as "viewer" in the ask says, that changes no file but the ticks of tasks (FR-005, FR-034), which Peter added at approval. spec-workflow's approval buttons (approve, request changes, reject) are left out, since Spec Kit keeps no approval files and a feature's approval is a line its owner writes.
- The set's folder is `github` and the tool's folder `github-spec-kit`, as Peter named them; the kind's label is "Spec Kit".
- A Spec Kit item is a small `.speckit.yaml` file that names the folder of the Spec Kit project (FR-004); it is added from the Toolbox or made of an existing file from its context menu (FR-006, FR-038). Making the Spec Kit project itself stays Spec Kit's own work.
- The stage is read from files alone (FR-010) so that it is right for any repository that uses Spec Kit, with or without the Companion extension.
- Opening a repository as a solution in Plicea is the way a person reaches a real repository's Spec Kit, as etalii.adp is opened in Plicea; this feature does not change how a repository is opened.
- Full test runs go on the Mac mini, as the project's long runs do; the pull request's checks are the gate.
