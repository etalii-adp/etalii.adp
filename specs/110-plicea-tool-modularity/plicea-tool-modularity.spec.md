# Feature Specification: Tools That Are Added and Removed by Their Folder Alone in Plicea

**Feature Branch**: `claude/project-thread-dyedtf` (a cloud session's branch; the feature's name is `110-plicea-tool-modularity`)

**Created**: 2026-12-08

**Status**: Approved by Peter on 2026-12-08 (13:31 Berlin), on a decision card asking "Approve spec 110 so its plan and tasks can be made?", where he chose "Approve, plan only after 109": the plan and tasks are made once spec 109 (`specs/109-plicea-one-git-one-server`) is finished, from the code as it leaves it.

**Input**: Peter, 2026-12-08, on the analysis "Plicea tool modularity analysis" (https://claude.ai/artifact/GhzTymKConhdEjrV7zDAsA): "In terms of R3: add a field/property somewhere that identifies a tool to be 'system' i.e. system=true. This means they are non-removable. R4 is not ideal, as sometimes the need can be to have a variant of documents under one container. Better would be that there are common defaults for specific containers when they get added, and then the accepted tools are changed using a context menu popup. For now therefore implement R3, R2, R1, R5, R6, R7, R8, R9, R10 (consider moving the tests into the tool folder), R11, but not R4 but rather the above proposed alternative. But also move tool specific data from the src/service/backends/_example into a subfolder of the tool folder, and the rest into /examples/source. Create a specification for the above but wait for spec 109 to finish before starting with it."

## Context

A tool of Plicea lives in one folder (`src/tools/<set>/<tool>/` of etalii.adp.ide.plicea), reaches the page only through the contract between the page and the tools, and is found by generated gatherers. At the level of imports this holds: the build refuses a tool that imports past the contract, and a test takes each tool away and type-checks what is left.

The analysis of 8 December 2026 found that the coupling which remains does not run through imports, so neither check sees it:

- The shared code names about thirty kinds of tool by their name in text: the New Project wizard's areas and recipes, the example data's content per kind, the ontology lookup the page does for the entity tool, the types of the structure tools, and the code editor as a special case. A tool that is taken away leaves these names behind, and the system then leaves things out without saying so (findings F1, F5).
- The structure tools (solution, area, group, file, link) are the hierarchy itself, yet they are counted as removable (F2).
- What can be placed in what is said by each tool naming the tools it may be placed in, and the generator writes the result into the committed files of those other tools and into a combined schema of the set. Adding one tool changes files outside its folder (F3).
- Fourteen files of the shared code import the gatherers of a named set themselves, and the admin set is put together in another way than the ADP set (F4); what a tool offers is found by matching the text of its files (F11).
- The generic designers (form, flow, check, code) belong to the page, and their content per kind lives in the example data (F5); the contract carries a member that serves one tool (F6).
- Tools import each other's inner files, and one tool serves as a library for three others (F7).
- The shared tests use real tools as their subjects, which is why eleven tools cannot be taken away yet (F8).
- The page holds one host and much state per module, and the form of a project on disk lives under the service folder although the page, the program and the tools all read it (F9, F10).

This feature makes the rule that the code states true for data as well: a tool is added by adding its folder and taken away by removing it, except the tools that are part of the system, which say so.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | System tools say that they are, and cannot be taken away (R3) | FR-001 to FR-004 |
| C2 | What the shared code knows of a tool, the tool says itself; the example data's per-kind part moves into the tools' folders (R2) | FR-005 to FR-009 |
| C3 | The checks refuse a tool's name in shared code, and taking a tool away is tried in a running system (R1) | FR-010 to FR-012 |
| C4 | A container starts with the tools it accepts by default and a person changes them from its context menu (in place of R4) | FR-013 to FR-019 |
| C5 | The tool sets are handed to the shared code where it is put together, and each tool states what it offers in one typed place (R5, R6) | FR-020 to FR-023 |
| C6 | The generic designers are building blocks tools use, and the contract serves every tool alike (R7, R8) | FR-024 to FR-026 |
| C7 | A tool says which of its files other tools may use, and shared code of several tools is a library (R9) | FR-027 to FR-028 |
| C8 | A tool's tests are in its folder, and the shared tests use no real tool (R10) | FR-029 to FR-031 |
| C9 | A tool is given its host, keeps its state per view, and the form on disk sits where all its readers can reach it (R11) | FR-032 to FR-034 |
| C10 | The example data's folder in the service is gone: per-kind data in the tools, the rest in `/examples/source` | FR-035 to FR-037 |
| C11 | Nothing a person sees changes except the new context menu, and the work waits for spec 109 | FR-038 to FR-041 |

## User Scenarios & Testing *(mandatory)*

The people this feature serves are those who make and change tools of Plicea, a person or an agent, and through them everyone who uses Plicea: a tool that can be added, changed or taken away without touching the rest is one that cannot break the rest.

### User Story 1 - a tool is taken away and nothing else changes (Priority: P1)

Someone takes a tool out of Plicea, for example the ontology tool. Today the build and the type check pass, but the New Project wizard silently stops creating the domain model it named, and the entity tool's lookup of a model finds nothing. After this feature, removing the tool's folder leaves a system that builds, passes its tests, and runs the wizard and the showcase without the tool and without errors; and anything that still named the tool is refused by the checks before that.

**Why this priority**: It is the property the architecture claims and the one its checks currently certify wrongly; every other story is easier to verify once this one holds.

**Independent Test**: For every tool that is not a system tool, a copy of the sources without the tool's folder passes the checks, the type check, the unit tests, and a run of the showcase and the New Project wizard in which no error is reported; the list of tools that cannot be taken away is empty.

**Acceptance Scenarios**:

1. **Given** any tool that is not a system tool, **When** its folder is removed and the gatherers are written again, **Then** the checks, the type check and the tests pass, and the showcase and the wizard run without an error and without the tool.
2. **Given** a file outside the tools' folders, **When** it names a tool that is not a system tool by its kind or its type, **Then** the checks refuse it and name the file and the tool.
3. **Given** a system tool, **When** someone removes its folder, **Then** the checks refuse it and say that the tool is part of the system.
4. **Given** a recipe of the wizard or an example that asks for a tool that is not there, **When** the wizard or the showcase runs, **Then** it leaves the part out and says so in the log, rather than failing or silently skipping.

---

### User Story 2 - a tool is added by adding its folder (Priority: P1)

Someone adds a new tool. Today, beyond its folder, the change reaches the committed schemas of the tools it may be placed in, the combined schema of the set, the wizard's areas and recipes, and the example data's YAML. After this feature everything the tool brings is in its folder: its kind, whether it is a system tool, what a container of it accepts by default, its part of the wizard, its example content and its tests.

**Why this priority**: Adding tools is the most frequent change to Plicea, and every file outside the folder is a place where two tools added at once collide.

**Independent Test**: A test adds a sample tool's folder to a copy of the sources, writes the gatherers again, and finds that no committed file outside that folder differs, while the tool appears in the catalogue, the wizard where it says so, the showcase where its example says so, and the context menu of the containers that accept it.

**Acceptance Scenarios**:

1. **Given** a new tool's folder, **When** the gatherers are written, **Then** no committed file outside the folder changes.
2. **Given** a tool that contributes to the wizard (an area it belongs to, an item a recipe starts with), **When** the wizard runs, **Then** the contribution is there, and it comes from the tool's folder.
3. **Given** a tool whose items start with content in the showcase, **When** the showcase creates or shows such an item, **Then** the content comes from the tool's folder.

---

### User Story 3 - a person decides what a container accepts (Priority: P2)

A person adds a group (or an area, or another container) to a project. It starts by accepting the tools a group usually holds. The person wants a second kind of document under it, for example a scribble beside the requirements, and changes the accepted tools from the container's context menu, without editing a file by hand.

**Why this priority**: It replaces the relations that every tool now says by name, which is what forces files outside a tool's folder to change, and it lets one container hold variants of documents, which the fixed relations cannot.

**Independent Test**: In the showcase and the program, a newly added container accepts its defaults; the context menu's popup lists the tools of the catalogue with those accepted marked; a change there is written to the container's settings in the project, is one step of undo, and the Toolbox and the Explorer's "New" offer exactly the accepted tools at once.

**Acceptance Scenarios**:

1. **Given** a container tool that says which tools its items accept by default, **When** a person adds an item of it, **Then** the item accepts those tools.
2. **Given** an item that is a container, **When** a person opens its context menu, **Then** an entry opens a popup listing the tools that may be placed in a container, each with whether this container accepts it.
3. **Given** the popup, **When** the person marks or unmarks a tool, **Then** the container's accepted tools change, are kept in the project as its settings are today, can be undone as one step, and are shown to collaborators as any other change.
4. **Given** a container that holds items of a tool, **When** the person unmarks that tool, **Then** the items stay where they are and the person is told that new ones can no longer be added there.
5. **Given** a container whose defaults name a tool that is not there, **When** it is added, **Then** that tool is left out without an error.
6. **Given** a container that cannot be changed (read-only, locked, or read through a link), **When** its context menu opens, **Then** the entry is shown disabled with the reason, as other entries are.

---

### User Story 4 - the shared code is put together from the sets it is given (Priority: P2)

Someone builds a host of Plicea with fewer tools, or adds a third set of tools. Today the shared code imports the ADP and admin sets by their paths in fourteen places. After this feature the sets are handed to the shared code where a page or the program is put together, all sets have one shape, and what a tool offers is stated once in a typed place the type check verifies.

**Why this priority**: It is what lets the shared code be built and tested on its own, and it removes the regular-expression discovery that loses a capability silently.

**Independent Test**: Outside the places where a page, the worker and the program are put together, no file of the shared code imports a set's gatherers; the shared code's own tests run with a set of one neutral test tool; misspelling what a tool offers is a type error.

**Acceptance Scenarios**:

1. **Given** the shared code, **When** its imports are listed, **Then** only the entry points import the gatherers of a set.
2. **Given** a tool whose statement of what it offers is wrong in shape, **When** the type check runs, **Then** it fails and names the tool.
3. **Given** the admin set and the ADP set, **When** their gatherers are made, **Then** both are made the same way, and neither is written by hand.

---

### User Story 5 - tools build on shared parts, not on each other's insides (Priority: P3)

Someone changes the inside of the knowledge graph tool or the form designer. Today that is a change to three other tools, or to twenty-two tools and the page at once. After this feature the generic designers are building blocks with their own contract, the code several tools share is a library, a tool offers others only what it marks as public, and the contract between the page and the tools has no member that serves one tool.

**Why this priority**: It reduces the reach of a change but removes no defect a person sees, so it follows the stories that make removal and addition correct.

**Independent Test**: The checks refuse an import of another tool's file that the tool does not mark as public; every member of the contract can be described without naming a tool; each tool that today shows a generic designer shows the same, with its per-kind configuration in its own folder.

**Acceptance Scenarios**:

1. **Given** a tool that imports a file of another tool, **When** that file is not the other tool's public face, **Then** the checks refuse it.
2. **Given** each generic designer (form, flow, check and code), **When** a tool shows one, **Then** it does so through the designer's contract with its own configuration, and the page's contract does not list them by name.
3. **Given** the contract between the page and the tools, **When** each member is read, **Then** none is meaningful only for one tool.

---

### User Story 6 - the tests of a tool travel with it (Priority: P3)

Someone removes a tool, or changes its document format. Today eleven tools cannot be removed because shared tests use them, and a change to the Scribbles format can fail the shared tests of collaboration. After this feature a tool's tests are in its folder, including those that now sit among the shared tests but are of one tool, and the shared tests use a neutral test tool that exists only for tests.

**Why this priority**: It is needed for story 1 to hold for every tool, and it is mechanical once the neutral test tool exists.

**Independent Test**: The list of tools that cannot be taken away is empty; no shared test names a tool that is not a system tool; each tool's folder holds the tests of that tool.

**Acceptance Scenarios**:

1. **Given** the shared tests, **When** they are searched for a tool's kind or type, **Then** only system tools and the neutral test tool are found.
2. **Given** a test that is of one tool, **When** this feature is done, **Then** it is in that tool's folder.
3. **Given** the helpers that tools' tests need, **When** a tool's test uses one, **Then** it comes from a test-support module meant for tools, not from the folder of the shared tests.

---

### Edge Cases

- A system tool is listed in another tool's `needs`: allowed, since it cannot be taken away.
- A tool that other tools need is taken away: the tools that need it are taken away with it, as today, and the checks name them.
- A project on disk names a tool that this build does not have: it is shown as today for an unknown kind (as text), and nothing is lost when it is saved.
- A container's accepted tools in a project name a tool that is gone: the popup does not list it, and the setting is kept unchanged on disk.
- Two collaborators change the accepted tools of one container at once: the change is merged as other settings of a level are.
- A container that accepts nothing: nothing can be added to it from the Toolbox or "New", and the popup is how a person changes that.
- The example data names a tool that is not in the build: the example leaves the item out and says so in the log (User Story 1).
- `/examples/source` is not a project: neither the wizard nor the showcase lists it among the example projects.

## Requirements *(mandatory)*

### Functional Requirements

**System tools (C1)**

- **FR-001**: A tool MUST be able to say in its own folder that it is a system tool. The structure tools (solution, area, group, file, link) MUST say so; the plan names any other tool that has to.
- **FR-002**: A system tool MUST NOT be removable: the checks MUST refuse a build in which a system tool's folder is missing, and the test that takes tools away MUST skip system tools.
- **FR-003**: Shared code MAY name a system tool, and MUST do so through one place that holds the names of the system tools, so that every such use is found there.
- **FR-004**: The catalogue and the documentation of the tools (`docs/` of etalii.adp.ide.plicea) MUST say which tools are system tools.

**What a tool says of itself (C2)**

- **FR-005**: What the New Project wizard makes for a tool that is not a system tool (the areas it belongs to, the items a recipe starts with, the group it is put in) MUST come from that tool's folder; the wizard's shared code MUST keep only what is no tool's: the sizes, the steps, the order of the areas and the system tools' part.
- **FR-006**: What an item of a kind starts with in the example data (the sections and fields of a form, the rows of a check, the steps of a flow, the starting text of code) MUST come from that tool's folder, in a subfolder of it for the example data.
- **FR-007**: Where shared code behaves differently for a kind (as for the code editor today, or for the source files that start empty), it MUST do so because of a property the kind declares, not because of the kind's name.
- **FR-008**: The lookup the entity tool needs of an ontology model MUST be made by the entity tool from what the contract offers every tool, or offered by the ontology tool itself, not by the page naming the ontology tool.
- **FR-009**: A recipe, an example or a default that asks for a tool that is not in the build MUST leave that part out and say so in the log.

**The checks (C3)**

- **FR-010**: The checks MUST refuse, in any file outside the tools' folders, the kind or the type of a tool that is not a system tool, as text as well as in an import, and name the file and the tool. Generated files and the neutral test tool are excepted; any other exception MUST be listed with its reason in the one place the check reads.
- **FR-011**: The test that takes each tool away MUST, besides the type check, run the unit tests and start the showcase and the New Project wizard without the tool, and fail on any error they report.
- **FR-012**: The list of tools that cannot yet be taken away MUST be empty when this feature is done.

**What a container accepts (C4)**

- **FR-013**: A container tool MUST be able to say in its own folder which tools an item of it accepts when it is added (its defaults). These defaults are the only place a tool names other tools for placement.
- **FR-014**: The relations each tool now states as the tools it may be placed in MUST be replaced by the defaults of FR-013 and the person's choice of FR-015; nothing MUST be written into another tool's folder because of a tool's folder, and no combined file of a set that changes when a tool is added MUST be committed.
- **FR-015**: The context menu of an item that is a container MUST offer an entry that opens a popup listing the tools that may be placed in a container, each marked when the container accepts it, and let the person change which are accepted.
- **FR-016**: A change made in that popup MUST be kept in the project in the container's settings as accepted tools are kept today, MUST be one step of undo, MUST be shared with collaborators as any change of a level is, and MUST take effect at once in the Toolbox and the Explorer's "New".
- **FR-017**: Unmarking a tool MUST NOT move or remove items of it that the container holds; the person MUST be told that new ones can no longer be added there.
- **FR-018**: The entry MUST be disabled, with the reason, where the container cannot be changed (read-only, locked, read through a link), as other entries are.
- **FR-019**: Rules that belong to the system tools (such as a file holding no items, or a solution being the root) MUST stay rules of the system and MUST NOT be offered in the popup.

**How the shared code gets its tools (C5)**

- **FR-020**: The shared code MUST be given the tool sets it works with where a page, the worker or the program is put together; no other file of the shared code MUST import a set's gatherers.
- **FR-021**: Every set (the ADP set and the admin set, and any later set) MUST have its gatherers made the same way, and none MUST be written by hand.
- **FR-022**: What a tool offers to the page and to the service MUST be stated in one typed place in its folder, so that a mistake in its shape is a type error, and MUST NOT be found by matching the text of its files.
- **FR-023**: A fresh checkout MUST type-check after the dependencies are installed, without a further manual step.

**Designers and the contract (C6)**

- **FR-024**: The form, flow, check and code designers MUST be building blocks with a contract of their own that tools use with their own configuration; the contract between the page and the tools MUST NOT list them by name.
- **FR-025**: The shapes of each generic designer's documents MUST belong to that designer, not to the page's storage.
- **FR-026**: No member of the contract between the page and the tools MUST be meaningful only for one tool; the rule MUST be written in the contract and held by a test or a check where it can be.

**Public faces and libraries (C7)**

- **FR-027**: A tool MUST be able to mark which of its files other tools may import, and the checks MUST refuse an import of any other file of another tool.
- **FR-028**: Code that several tools share and that is no tool of its own (such as the querying of a knowledge graph or the drawing of geographic data) MUST be a library of its set, which tools import and which can be taken away with the last tool that uses it.

**Tests (C8)**

- **FR-029**: The tests of one tool MUST be in that tool's folder, including those that now sit among the shared tests but are of one tool.
- **FR-030**: The shared tests MUST use a neutral tool that exists only for tests where they need a document, a collaboration or a folder document, and MUST NOT name a tool that is not a system tool.
- **FR-031**: The helpers tools' tests need MUST be offered by a test-support module for tools, and no tool's test MUST import from the folder of the shared tests.

**Host, state and the form on disk (C9)**

- **FR-032**: A tool MUST be given its host when it is asked to show an item, and MUST NOT reach the page through a value of a module.
- **FR-033**: What a tool remembers while it shows an item MUST be kept per view of the item, so that two views of the same tool in one page do not share it.
- **FR-034**: The form of a project on disk, which the page, the program and the tools read, MUST live in a folder that is neither the page's nor the service's, and the checks MUST say who may import it.

**The example data's folder (C10)**

- **FR-035**: What of `src/service/backends/_example/` of etalii.adp.ide.plicea is specific to one tool, as it stands once spec 109 is finished, MUST move into a subfolder of that tool's folder.
- **FR-036**: The rest of it (what the showcase shows around the example projects, such as the workspace, the window, the agent's conversations, the runs and the administration's seed) MUST move into `/examples/source` of etalii.adp.ide.plicea, and the code that reads it MUST live with the service it serves.
- **FR-037**: `/examples/source` MUST NOT be taken for an example project by the wizard, the showcase or the program, and `src/service/backends/_example/` MUST NOT exist when this feature is done.

**For everything (C11)**

- **FR-038**: Nothing a person sees, keeps in a project or keeps in a browser MUST change, apart from the context menu entry and popup of C4 and the log lines of FR-009.
- **FR-039**: The work MUST NOT start before spec 109 is finished (every task of it ticked and its pull requests merged), and it MUST be planned against the code as spec 109 leaves it.
- **FR-040**: Each part MUST be delivered in pull requests of its own that each leave `develop` working; the plan sets their order, with C1 and C3 first.
- **FR-041**: The documentation of Plicea (`architecture.md`, `docs/where-things-are.md`, the page that says how a tool is made) MUST say what is there after each part.

### Key Entities

- **Tool**: a folder under `src/tools/<set>/`, with its kind, its statement of what it offers, its example data, its tests and, where it is one, its public face.
- **System tool**: a tool that says it is part of the system; it cannot be taken away and shared code may name it.
- **Container default**: the tools an item of a container tool accepts when it is added, as the container tool says in its folder.
- **Accepted tools**: what one container in a project accepts, kept in its settings and changed by a person in the popup.
- **Tool set**: the tools of one folder under `src/tools/` with their gatherers, handed to the shared code where it is put together.
- **Designer building block**: a generic designer (form, flow, check, code) with its own contract, used by tools with their own configuration.
- **Library of a set**: code several tools of a set share that is no tool of its own.
- **Neutral test tool**: a tool that exists only for the shared tests.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Outside the tools' folders, no file names a tool that is not a system tool, down from about thirty names in at least twelve files.
- **SC-002**: Every tool that is not a system tool can be taken away with the checks, the type check, the unit tests, the showcase and the wizard passing; the list of tools that cannot be taken away goes from eleven to none.
- **SC-003**: Adding a sample tool changes no committed file outside its folder, down from at least three.
- **SC-004**: The gatherers of a set are imported by the entry points only, down from fourteen files of the shared code.
- **SC-005**: No member of the contract between the page and the tools serves one tool, and no tool imports a file of another tool that is not that tool's public face.
- **SC-006**: In the showcase, a person changes what a container accepts from its context menu in at most three clicks, and the change shows in the Toolbox at once.
- **SC-007**: `src/service/backends/_example/` does not exist, and every piece of what it held is either in a tool's folder or in `/examples/source`.
- **SC-008**: The build, the unit tests and the tests in a browser each take at most 10% longer than before this feature, measured on the same machine.

## Assumptions

- The structure tools are the system tools; whether another tool (for example a tool of the admin set that the administration portal cannot do without) is one too is decided in the plan, by the rule that a system tool is one without which Plicea does not work.
- Where a tool's defaults name another tool, that naming is accepted: it is the one place a tool names others for placement, it lives in the container's own folder, and a named tool that is missing is left out (FR-009, FR-013).
- The settings of a level already keep what it accepts; the popup changes that setting and no new form on disk is needed. The plan confirms this against the form of projects (spec 096).
- Which tools the popup lists is every tool that is not a system tool with rules of its own (FR-019); the plan may narrow this where a tool cannot be held by a container at all.
- The neutral test tool is in the folder of the shared tests or of the tests' support, never in a set that is built into a page.
- The code that remains in `src/service/backends/_example/` after spec 109 is what spec 109's plan says (the example agent's and environment's YAML and what reads it); the split of C10 is made from what is actually there then.
- How the shared code is given its sets, how a tool's public face is marked, and how the host is handed to a tool are for the plan.

## Dependencies

- Spec 109 (`specs/109-plicea-one-git-one-server`) must be finished first; it changes the example data, the server and the window state this feature builds on.
- Spec 096 (the form of a project on disk, and the settings of a level), spec 101 (the administration portal and its tool set), spec 102 (collaboration, which shares a container's settings).
- The analysis of 8 December 2026, whose findings and recommendations this feature takes up, R4 excepted.

## Out of Scope

- Recommendation R4 of the analysis (roles that a container accepts and a tool fills); C4 takes its place.
- New tools, and changes to what an existing tool shows or keeps.
- The hosted service and its backends.
- A change of the storage contract, apart from one call, `SetAccepts`, with which the popup of C4 changes a container's accepted tools (amended on 9 December 2026 by the owner's ruling on the plan's decision card, "Approve, allow SetAccepts").
