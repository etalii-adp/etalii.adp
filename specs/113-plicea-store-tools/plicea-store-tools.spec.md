# Feature Specification: Git Storage and Collaboration as Tools Other Tools Depend On in Plicea

**Feature Branch**: `claude/project-thread-d8ee3g` (a cloud session's branch; the feature's name is `113-plicea-store-tools`)

**Created**: 2026-12-09

**Status**: Approved by Peter on 2026-12-09 (13:16 Berlin), on a decision card asking "Approve spec 113 so its plan and tasks can be made?", where he chose "Approve, plan after F1/F2 merge": the plan and tasks are made once the composition root (F1) and the layering check (F2) of the modularity analysis have merged in etalii.adp.ide.plicea, from the code as they leave it.

**Input**: Peter, 2026-12-09, on the analysis "Plicea modularity analysis" (https://claude.ai/artifact/Mph7GkDakoka15SvXZiu4e). On finding F8: "Advise in the document to make collaboration also a tool that other tools can depend upon." On finding F3: "and make git/stores also a tool that other tools can depend upon. git-storage. But it will be a tool that cannot be used in the hierarchy." Then: "correct according to the provided directives", and, on a decision card (11:27 UTC), "Spec F3 and F8, build the rest": these two findings are specified first, the others are built directly.

## Context

Plicea (etalii.adp.ide.plicea) holds its tools in folders (`src/tools/<set>/<tool>/`), each added by adding its folder and taken away by removing it (spec 110). Two parts that tools rely on are not tools. They are woven into the core:

- **Git storage (finding F3).** What answers the Git service of the storage contract (status, commits, history, branches, remotes, shelves, changelists, conflicts) is a folder of the core's git code. That folder reads the inside of the program's service: its workspace, its history, its opened projects, its settings and its watching. More than fifty imports go up a layer, from git to the service. These are most of the upward imports that the layering check of the code lists as exceptions. git's adapter to the computer's own git also reads the program's settings and watching directly. Git code and program code therefore cannot be understood, changed or replaced apart.
- **Collaboration (finding F8, which also settles F6).** Sharing a document with others (spec 102) is threaded through the IDE page. The page's hosted collaboration imports the shell's state, model and storage, and seven modules of the shell import it back. The helpers a tool uses to say how its document is shared (forms, patches, text, the JSON form, the canvas, ordering) live in the storage, beside the transport. Thirteen tools share their documents today: the prompt queue, the analysis map, GeoJSON data, HTML and Markdown documents, the causal loop, the knowledge designer, the mind map, Scribbles, the area, the group, the solution, and the GitHub Spec Kit viewer. No one of them says that it depends on collaboration.

This feature makes both parts tools. Other tools depend on each one by naming it, as they already do for each other (`needs`), and use it only through its public face. The rest of the system reaches each one only through the tool set it is given and the contract between the page and its tools.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | Git storage is a tool, `git-storage`, that other tools depend on | FR-001 to FR-006 |
| C2 | Git storage cannot be used in the hierarchy | FR-007 to FR-009 |
| C3 | The program reaches git storage through the tool set, and git's adapters through the port | FR-010 to FR-013 |
| C4 | Collaboration is a tool, `collaborate`, that the shareable tools depend on | FR-014 to FR-018 |
| C5 | The page reaches collaboration only through the contract | FR-019 to FR-021 |
| C6 | Taking either tool away is proven safe, and nothing a person sees changes | FR-022 to FR-026 |

## User Scenarios & Testing *(mandatory)*

The people served are the engineers who change Plicea and the tool engineers who add tools to it. The people who use Plicea see no change at all, and that is part of what is tested.

### User Story 1 - an engineer changes git storage without touching the program (Priority: P1)

An engineer fixes how a push is reported. Everything that answers the Git service is in one tool folder. The folder names what it needs from the program in a declared interface, and does not reach the program's internals. The engineer reads one folder and its public face, and changes it without opening the program's workspace code.

**Why this priority**: Git storage is the largest source of upward imports in the code, which makes it the main thing that fuses the folders into one cycle. Removing those imports is the main structural gain.

**Independent Test**: The layering check passes with no exception listed for git storage. Every Git test (status, commit, push, update, branches, shelves, conflicts, history, blame) passes as before.

**Acceptance Scenarios**:

1. **Given** the code after this feature, **When** the layering check runs, **Then** it lists no import from git code or from the git-storage tool into the program's service internals.
2. **Given** a person commits, pushes and updates in the IDE, on the program, the showcase in the browser and a hosted service, **When** the Git tool windows show the result, **Then** what they show is the same as before this feature.
3. **Given** the tool folders, **When** an engineer looks for what answers the Git service, **Then** it is in the git-storage tool's folder, and the core's git folder holds only the port, its two adapters and the differences.

---

### User Story 2 - a tool that shows git history says so (Priority: P1)

A tool that shows a file's history or its differences names git storage in its `needs`, as a tool made of another tool does today. It uses git storage only through git storage's public face. Taking git storage away takes those tools away with it, and the removability test shows that nothing else breaks.

**Why this priority**: Declaring the dependency is what turns an invisible coupling into one the build and the removability test can check.

**Independent Test**: The removability test is run with git storage taken away. It reports which tools go with it, and finds nothing else that fails to type-check or run.

**Acceptance Scenarios**:

1. **Given** a tool that reads git history or differences, **When** its declaration is read, **Then** it names git storage among what it needs.
2. **Given** git storage is taken away, **When** the removability test runs, **Then** the tools that need it go with it, the rest of the pages, storage and program type-check, and every recipe and example without those tools runs.

---

### User Story 3 - git storage is never offered as something to add (Priority: P1)

A person opens the New Project wizard, the Toolbox, the New menu or the Accepted Tools popup. Git storage appears in none of them, because it is not a kind of item that can be placed in the hierarchy.

**Why this priority**: Peter's ruling is that git storage "cannot be used in the hierarchy". A tool that showed up as an addable item would be a visible defect.

**Independent Test**: List what each of those places offers, with git storage present, and check that it never appears.

**Acceptance Scenarios**:

1. **Given** git storage is present, **When** a person looks at the wizard, the Toolbox, New and Accepted Tools, **Then** no entry for git storage is offered.
2. **Given** a project file that names git storage as the kind of an item, **When** the project is read, **Then** the item is refused in words, as an item of an unknown kind is refused today.

---

### User Story 4 - a shareable tool depends on collaboration (Priority: P2)

A tool engineer makes a new tool's documents shareable. The tool names collaboration in its `needs`. It describes how its document is shared using only collaboration's public face, and it opens sharing through the capability the page hands it. The engineer touches no file of the IDE shell or the storage.

**Why this priority**: Collaboration is the most cross-cutting feature of the IDE page. Making it pluggable is what keeps the shell and the tools apart.

**Independent Test**: Make a test tool shareable with the public face alone. A collaboration of its document works between a host and a guest.

**Acceptance Scenarios**:

1. **Given** each of the thirteen tools that share today, **When** its declaration is read, **Then** it names collaboration among what it needs, and it imports nothing of collaboration but its public face.
2. **Given** the IDE shell, **When** its imports are read, **Then** it imports nothing of collaboration's folder, and reaches collaboration only through the capability it hands to tools.

---

### User Story 5 - taking collaboration away removes sharing everywhere and nothing else (Priority: P2)

Collaboration is taken away. Collaborate disappears from every menu and window. The tools that need it go with it, or keep working without sharing where they can open without it. The removability test proves that nothing else depends on collaboration.

**Why this priority**: This is the test that the separation is real, and not only moved files.

**Independent Test**: The removability test is run with collaboration taken away.

**Acceptance Scenarios**:

1. **Given** collaboration is taken away, **When** the removability test runs, **Then** the pages, storage and program type-check, and the recipes and examples run.
2. **Given** collaboration is taken away, **When** a person opens the IDE, **Then** no Collaborate entry is shown, and no error is reported.

---

### User Story 6 - nothing a person sees changes (Priority: P1)

A person uses Plicea before and after this feature: commits, pushes, history, blame, branches, shelves, and hosting and joining collaborations on every shareable tool. Every action behaves the same, and the published pages load no more than before.

**Why this priority**: This is a restructuring. Any visible change is a regression.

**Independent Test**: Run the existing test suites (unit, program, pages, collaboration walks) unchanged except for the files they import.

**Acceptance Scenarios**:

1. **Given** the full test suites, **When** they run after this feature, **Then** every test that passed before passes, with no test removed or skipped.

---

### Edge Cases

- A tool needs git storage only for one view, for example the blame of a code document. Such a tool still names git storage, and goes with it when git storage is taken away. Its other views are not offered as a partial tool.
- A tool can open without sharing, as every shareable tool can today. If collaboration is taken away, that tool must keep opening without a Collaborate entry. Whether it must go with collaboration or not is decided per tool by what its folder needs to type-check: a tool that only reaches sharing through the page's capability does not need to name collaboration, and one that imports its public face does.
- The administration portal reads git, for the data folder and for repositories. It reaches git storage through the tool set like the user portal does, and git storage is a tool of the set that both portals are given.
- The showcase in the browser serves the Git service from its worker. Git storage runs there through the browser's adapter, with no Node module, as the Git store does today.
- A guest's page in a collaboration holds the shared document in the page. It reaches collaboration's forms the same way the host does, through the sets it is given.
- A project written before this feature has no item of git storage or collaboration in it, so no project file changes.

## Requirements *(mandatory)*

### Functional Requirements

**Git storage is a tool (C1)**

- **FR-001**: What answers the Git service of the storage contract MUST be one tool, `git-storage`, in one folder of a tool set. Its service side answers the service's calls, and its client side holds what the IDE page draws of git (the Git tool windows, the commit and history views and their dialogs), where that is no other tool's.
- **FR-002**: Git storage MUST offer what other tools may use of it through its public face alone, as every tool does (spec 110).
- **FR-003**: Every tool that shows a file's history, its differences, its blame or anything else it asks of git storage MUST name git storage in its `needs`.
- **FR-004**: The core's git folder MUST hold only the port, its two adapters (the computer's git, and git in the browser) and the differences of texts. It MUST hold nothing that reads the program's service.
- **FR-005**: The Git service's calls, their answers and their errors MUST stay as the storage contract states them today. Git storage implements the contract and does not change it.
- **FR-006**: Git storage MUST be a tool of every set that serves a portal with git (the user portal and the administration portal). Neither portal may reach git storage another way.

**Git storage cannot be used in the hierarchy (C2)**

- **FR-007**: A tool MUST be able to declare that it cannot be placed in the hierarchy. A tool that declares this has no kind a person can add.
- **FR-008**: A tool that cannot be placed MUST NOT be offered by the New Project wizard, the Toolbox, the New menu, the Accepted Tools popup or the starters. An item that names it as its kind MUST be refused in words, as an item of an unknown kind is.
- **FR-009**: Git storage MUST declare that it cannot be placed. The check that names system tools (spec 110) MUST also cover tools that cannot be placed. Where the two meet, a tool that cannot be placed and cannot be taken away MUST say both.

**The program reaches git storage through the tool set (C3)**

- **FR-010**: The program and the worker of the showcase MUST reach git storage only through the tool set they are given, as they reach any other tool's service side. Neither may import git storage's folder.
- **FR-011**: What git storage needs of the program (the workspace a call is for, the history to record a change in, the projects that are open, the status it updates, the settings it reads) MUST be handed to it through a declared interface of the service side. Git storage MUST import none of the program's internals.
- **FR-012**: git's adapter for the computer's git MUST be handed the settings it reads (which git to run, the identity to commit as) and the watching of files through the port. It MUST import nothing of the program.
- **FR-013**: The layering check of the code MUST list no import into the program's service from git storage or from the core's git folder.

**Collaboration is a tool (C4)**

- **FR-014**: Collaboration MUST be one tool, `collaborate`, in one folder of a tool set. It holds what a page does to host and join a collaboration, and the helpers a tool uses to say how its document is shared (forms, patches, texts, the JSON form, the canvas of a level, ordering).
- **FR-015**: The channel between collaborators and its protocol (the wire, the link, the protocol, the host and guest ends of the connection) MUST stay in the storage, which is the only place that reaches a network.
- **FR-016**: Every tool whose documents can be shared, and which uses collaboration's helpers, MUST name collaboration in its `needs`. It MUST import nothing of collaboration but its public face.
- **FR-017**: Collaboration MUST be a tool that cannot be placed in the hierarchy (FR-007).
- **FR-018**: How a collaboration shares a document, what a guest sees and may do, and the protocol between host and guests MUST stay as spec 102 states them.

**The page reaches collaboration only through the contract (C5)**

- **FR-019**: The IDE shell MUST import nothing of collaboration's folder. It MUST reach collaboration only through the capability it hands to tools (`collaborate`) and through what collaboration declares for the page (its menu entries, its panel, its presence on the canvas).
- **FR-020**: The page's state, model and storage MUST be reachable by collaboration only through the contract between the page and its tools. No module of the shell imports collaboration, and collaboration imports no module of the shell.
- **FR-021**: The shared view of a collaboration (the guest's page) MUST be put together from the tool set it is given, collaboration included, as any other page is.

**Taking either away is proven safe, and nothing changes for a person (C6)**

- **FR-022**: The removability test MUST take git storage away and collaboration away, each alone, and MUST pass. Each takes with it the tools that name it in their `needs` and nothing else.
- **FR-023**: With collaboration taken away, no page MUST offer Collaborate, and no page MUST report an error.
- **FR-024**: With git storage taken away, the Git service MUST answer that git is not available, as it answers today where no git can be run, and the Git tool windows MUST say so in words.
- **FR-025**: Every test that passes before this feature MUST pass after it, with no test removed, skipped or loosened. A test that names a moved file is changed to name it where it moved.
- **FR-026**: The pages that open no project (login, projects, wizard) MUST load neither git storage nor collaboration before they ask for more, and the build check that holds this for tools and backends (modularity analysis F1) MUST hold it for these two tools as well.

### Key Entities

- **Tool that cannot be placed**: a tool that offers code to other tools, the page or the service, and no kind of item. Git storage and collaboration are the first two.
- **Git storage (`git-storage`)**: the tool that answers the Git service of the storage contract and draws the IDE's Git windows. It depends on the git port and is handed what it needs of the program.
- **Collaboration (`collaborate`)**: the tool that hosts and joins collaborations and holds the helpers a tool uses to describe sharing. It depends on the channel and protocol of the storage.
- **Service-side interface for store tools**: what the program hands to a tool that answers a storage service: the workspace a call is for, the recording of history, the projects open, and status. Git storage is its first user.
- **`needs`**: the existing declaration by which a tool names the tools and libraries it is made of (spec 110), here extended to name these two tools.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The layering check lists 0 upward imports for git code, down from 55 listed today for the Git store and git's adapters.
- **SC-002**: 0 modules of the IDE shell import collaboration, down from 7 today. Collaboration imports 0 modules of the shell, down from 4 today.
- **SC-003**: The removability test passes with git storage taken away and with collaboration taken away, each in one run, and with every other tool taken away as before.
- **SC-004**: 100% of the tests that pass before this feature pass after it, and the count of tests does not go down.
- **SC-005**: The 13 tools that share today, and every tool that reads git history or differences, declare their dependency, and no tool imports either tool's inner files.
- **SC-006**: The login, projects and wizard pages load no more than they do before this feature.
- **SC-007**: A person can find nothing in the wizard, Toolbox, New or Accepted Tools that names git storage or collaboration.

## Assumptions

- Spec 110's rules hold and are reused: one folder per tool, the public face, `needs`, the system tools, the gatherers written by tools.mjs, and the removability test.
- The layering check and the composition root from the modularity analysis (findings F1 and F2) are merged before this feature is built. This feature's success is measured against the exceptions listed in that check.
- Git storage and collaboration go in the `adp` set, which both portals' sets can draw from. The plan may choose another set if that keeps the administration set free of user-portal tools, as long as FR-006 and FR-021 hold.
- Whether git storage is a system tool (which cannot be taken away) or only a tool that cannot be placed is decided by FR-022. It is taken away in the removability test, so it is not a system tool. If the plan finds that the program cannot run without it, it is marked a system tool instead, and the plan says so.
- The contract between the page and its tools (`ToolHost`, its capabilities and facets) can gain what collaboration declares for the page (menu entries, panel, presence), within the rules of spec 110.

## Dependencies

- Spec 110 (`specs/110-plicea-tool-modularity`), complete.
- Spec 102 (collaboration protocol), whose contract stays as it is.
- Spec 109 (one git, one server), whose port and adapters this feature builds on.
- The modularity analysis's F1 and F2 changes in etalii.adp.ide.plicea (the composition root and the layering check), merged first.

## Out of Scope

- Any change to what git storage or collaboration does for a person, to the storage contract, or to the collaboration protocol.
- The other findings of the analysis (F4 to F7, F9, F10), which are built directly.
- Making any other part of the core (the catalogue, the hierarchy, the history) into a tool.
- Changes to etalii.adp's own files beyond this spec, its plan and its tasks.
