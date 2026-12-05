# Feature Specification: Map Documents in a Real Workspace of the Solution IDE Concept

**Feature Branch**: `features/097-hosted-map-documents`

**Created**: 2026-12-04

**Status**: Implemented on 2026-12-05, in etalii.adp #973, #976 and #1005. [record.md](record.md) has what was measured and what the tests found, how a person who is new starts, what shows each requirement, and what was run on Linux and on Windows: on Linux every scenario of the quickstart and `npm test` passed; on Windows every scenario passed by its own command, and `npm test` as one command stopped in unit tests that start git, of every tool alike (section 7 of the record). Approved by Peter on 2026-12-04 (decision card "Approve as written"), and amended by him the same day: the Wardley map is taken out (see [Amendments](#amendments)); see [plan.md](plan.md) and [tasks.md](tasks.md)

**Input**: Peter, 2026-12-04: "After this could you start making the map content documents work realistically? I.e. that the local hosted pages look like the posted ones, but with real data persisted in the document .adp file? No need to make it more realistic, just the minimum needed to facilitate the current map functionalities from the hosted instance."

## Context

Spec 096 made the solution IDE concept (`hosts/_experiments/hosted/`) work on real files in real git repositories, and kept the online showcase as it was. It calls the concept on the example data in the page **the showcase**, and the concept on a project in a repository on the person's computer **a real workspace**. Its FR-010 holds Peter's ruling that a real workspace shows every document as text, and that the tools for other formats are enabled later, format by format.

This feature is the first of those later features. It enables the map documents: a person who opens a mind map or a map view in a real workspace sees and uses it as the showcase shows it, and what they change is kept in the project's files. A map view draws its layers from GeoJSON documents of the project, so those are enabled with it. The Wardley map was part of this feature as it was approved, and was taken out by the amendment of 2026-12-04: it stays text in a real workspace until a feature of its own.

Nothing new is added to what a map can do. What the showcase offers today for these documents is the whole scope.

| Id | What is missing | Requirement |
| --- | --- | --- |
| B1 | A map opens with its tool in a real workspace | FR-001 to FR-003 |
| B2 | What a person changes in a map is kept in its file | FR-004 to FR-008 |
| B3 | A map view finds its data | FR-009 |
| B4 | A map follows its file, and a file a map cannot read is an error | FR-010 to FR-012 |
| B5 | Everything else stays as it is | FR-013 to FR-015 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A map looks as it does in the showcase (Priority: P1)

A person has a clone with the examples open in a real workspace. They open the mind map "Charging options" and the map view "Grid map". Each opens with its own tool and shows what the showcase shows for the same document: the branches of the mind map, and the layers of the map view on the map.

**Why this priority**: today each of these opens as a page of text in a real workspace, which is the gap Peter named.

**Independent Test**: open each map document of the examples in the showcase and in a real workspace on a clone, and compare what is drawn.

**Acceptance Scenarios**:

1. **Given** a real workspace on a clone of the repository, **When** the person opens a mind map or a map view, **Then** it opens with the tool the showcase opens it with, and not as text.
2. **Given** the same document open in the showcase and in a real workspace, **When** both are compared, **Then** they show the same elements in the same places, with the same names, colours and toolbars.
3. **Given** a map document, **When** the person opens it as text from its context menu, if the showcase offers that, **Then** they see the file as it is on disk.

---

### User Story 2 - What is changed in a map is kept in its file (Priority: P1)

The person adds a branch to the mind map and renames another, and adds a layer to the map view and hides another. They close the program and start it again. The map shows every change. Git shows that only the map documents' files changed, and the difference is in the lines of what was changed.

**Why this priority**: a map that forgets what was done to it is not real. Peter asked for "real data persisted".

**Independent Test**: make each kind of change the showcase offers on each map, restart the program, and compare the map and the file.

**Acceptance Scenarios**:

1. **Given** an open map, **When** the person makes a change the showcase offers for it, **Then** that change is in the map's file within a second, and it shows when the map is opened again, also after the program was restarted.
2. **Given** a change to one element of a map, **When** git is asked what changed, **Then** only the map's file is named, and only the lines of that element differ.
3. **Given** a map that was changed, **When** the person chooses Undo, **Then** the change is taken back in the file, as for any other change in a real workspace.
4. **Given** a level, **When** the person adds a new mind map or map view to it, **Then** its file is made with what the showcase gives a new one, and the level's settings file names it.
5. **Given** a map that was changed in a second window or by a second person, **When** the first saves a change over it, **Then** the save is refused with a reason and neither version is lost.

---

### User Story 3 - A map view finds its data (Priority: P1)

The map view "Grid map" draws feeders, substations and outages. Each layer reads a GeoJSON document of the project. In a real workspace the layers find those documents and draw them, and the person can choose another GeoJSON document for a layer as in the showcase.

**Why this priority**: a map view without its data shows an empty map.

**Independent Test**: open each map view of the examples in a real workspace and see that every layer the showcase draws is drawn.

**Acceptance Scenarios**:

1. **Given** a map view whose layers name GeoJSON documents of the project, **When** it opens in a real workspace, **Then** every layer is drawn from its document.
2. **Given** a layer, **When** the person picks the data of a layer, **Then** the GeoJSON documents of the project are offered, as in the showcase.
3. **Given** a GeoJSON document, **When** the person opens it, **Then** it opens with the tool the showcase opens it with.

---

### User Story 4 - A map follows its file, and a file it cannot read is an error (Priority: P2)

Someone changes a map's file in a terminal, with git or with another editor. The open map shows the change. When the file is broken, for instance by a merge that left conflict markers in it, the map is not drawn from a guess: the error panel names the file and what is wrong, and the map is not written until the file is repaired.

**Why this priority**: it is what spec 096 holds for every file of a real workspace; maps must not be an exception.

**Independent Test**: change a map's file on disk while the map is open, then break it, then repair it.

**Acceptance Scenarios**:

1. **Given** an open map, **When** its file is changed outside the IDE, **Then** the map shows the change within two seconds.
2. **Given** a map file that is not in the shape its tool reads, **When** the project is open, **Then** the error panel names the file and what is wrong, and the map cannot be changed.
3. **Given** such an error, **When** the file is repaired, **Then** the error leaves the panel and the map shows the file, without a reload.

---

### Edge Cases

- A map whose file is missing, while the level's settings file names it: the error spec 096 gives a missing file.
- A map view layer that names a GeoJSON document that is gone, or a GeoJSON file that cannot be read: the layer is drawn as the showcase draws a layer without data, and the GeoJSON file is an error in the panel.
- An empty map file: an error, not an empty map.
- A map file that is read-only on disk: the map shows, and cannot be changed, with the reason.
- A map that is large (a mind map of a few thousand branches): opening and saving it may take longer, but it must not stop the IDE from answering.
- Two windows with the same map open: a change in one shows in the other, as spec 096 holds for every file.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** (B1): In a real workspace, a mind map (`.mm`), a map view (`.gmap`) and a GeoJSON document (`.geojson`) **MUST** open with the tool the showcase opens them with. For these three formats this amends spec 096's FR-010.
- **FR-002** (B1): For the same data, such a document **MUST** look in a real workspace as it looks in the showcase: the same elements, places, names, colours, toolbars and panels.
- **FR-003** (B1): Every gesture and command the showcase offers on these documents today **MUST** be offered in a real workspace and do the same. No gesture or command is added.
- **FR-004** (B2): What a person changes in such a document **MUST** be kept in the document's own file, the file the level's settings file names for it. Nothing of the document may be kept anywhere else.
- **FR-005** (B2): A document's file **MUST** hold the document in the shape the examples keep it in today, which is the shape the showcase reads. No new format is introduced, and an existing file of the examples **MUST** open unchanged.
- **FR-006** (B2): A file **MUST** be written in the layout the examples keep it in, so that a change to one element changes only the lines of that element, and saving a document that was not changed leaves its file as it is.
- **FR-007** (B2): A change **MUST** be in the file within a second of being made, and **MUST NOT** be lost when the person leaves the document, closes the tab or the window, or stops the program.
- **FR-008** (B2): For these documents, adding, renaming, moving and deleting (spec 096 FR-019), a save over a file that changed meanwhile (FR-020) and Undo (FR-022) **MUST** work as spec 096 holds for every file. A new document's file **MUST** hold what the showcase gives a new document of its kind.
- **FR-009** (B3): A map view's layers **MUST** read the GeoJSON documents of the project they name, and the documents a layer can be given **MUST** be the GeoJSON documents of the project, as in the showcase.
- **FR-010** (B4): A change made outside the IDE to the file of an open document **MUST** show in it within two seconds (spec 096 FR-016).
- **FR-011** (B4): A file of these formats that its tool cannot read (not in the shape of FR-005, empty, or with conflict markers) **MUST** be an error as spec 096 FR-024 to FR-026 hold: shown in the error panel with what is wrong, the document disabled and not written, and the error gone when the file is repaired.
- **FR-012** (B4): A document **MUST NOT** be drawn from a file that could only partly be read.
- **FR-013** (B5): The showcase **MUST** look and work as it does before this feature (spec 096 FR-002), and every existing check of it **MUST** keep passing.
- **FR-014** (B5): Every other format **MUST** stay as spec 096 holds: text opens as text.
- **FR-015** (B5): The level's settings files **MUST** keep the entry of a map as they do today: its identity, file, name and kind. This feature adds nothing to them.

### Key Entities

- **Map document**: a mind map or a map view. An item of a level, named by an entry in the level's settings file, whose content is its own file.
- **GeoJSON document**: an item whose file holds geographic data that a map view's layers draw.
- **Layer**: a part of a map view that draws one GeoJSON document, with its name, colour, filter and whether it shows.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Each of the ten map and GeoJSON documents of the examples (one in Smart Charging Strategy, nine in Atlas Platform) opens with its tool in a real workspace, and a comparison of what is drawn with the showcase finds no difference.
- **SC-002**: Each kind of change the showcase offers on the mind map, the map view and the GeoJSON data, made in a real workspace, is in the file within one second, is still there after a restart, and git names only that file.
- **SC-003**: A change to one element of a map changes no more lines of its file than that element takes.
- **SC-004**: A change to a map's file made outside the IDE shows in the open map within two seconds in 9 of 10 tries, and always within five.
- **SC-005**: A map file broken on disk is in the error panel within two seconds, and is not written until it is repaired.
- **SC-006**: Every existing check of the showcase and of a real workspace passes after this feature, on Linux and on Windows.

## Assumptions

- "Persisted in the document .adp file" is read as: in the document's own file, which the level's `.adp` names. The showcase keeps each map in its own file (`.mm`, `.gmap`), the level's `.adp` keeps only its entry, and keeping it so is the minimum Peter asked for. Keeping a map's data inside the level's `.adp` would be a new format; if that is what Peter meant, this is changed by an amendment.
- "No need to make it more realistic" is read as: the files keep the shape the showcase reads today (spec 096's assumption on the examples), and not the formats their endings name elsewhere (FreeMind's XML for `.mm`). Reading and writing that is a later feature.
- "The map content documents" were read as the three kinds whose name says map: mind map, Wardley map and map view. Since the amendment of 2026-12-04 they are the mind map and the map view. GeoJSON is included only because a map view cannot be shown without it. The Wardley map and the other diagrams and designers stay as text until a feature of their own; the knowledge designer is [spec 098](../098-hosted-knowledge-designer/).
- "The current map functionalities from the hosted instance" are what the showcase offers today on these documents; nothing is added to them.
- "Local hosted pages" are the pages of a real workspace as spec 096 made it, on the person's own computer.
- The one-second and two-second numbers follow spec 096's; nothing has been measured for maps yet.

## Amendments

- **2026-12-04, Peter, in the project thread**, in answer to the card that asked his approval of the plan and the tasks: "work on the mindmap and knowledge designer instead. For the last one store the data in the document .adp file, in yaml format, and take the functionalities from the VS Code host but keep the styling as is from the experimental hosting." For this feature that is read as: the mind map is built as specified here, and the Wardley map is taken out of the feature and stays text in a real workspace. The map view and the GeoJSON data were merged before (etalii.adp #973) and stay. No requirement is added or removed: FR-001, the user stories, the key entities, SC-001 and SC-002 name one kind fewer, and SC-001 counts ten documents in place of eleven. The mind map keeps what the showcase does today and its `.mm` file; the functions of the VS Code host and the data in an `.adp` file are asked of the knowledge designer, which is a feature of its own, [spec 098](../098-hosted-knowledge-designer/).
