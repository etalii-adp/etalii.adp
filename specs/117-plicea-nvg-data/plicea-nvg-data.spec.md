# Feature Specification: NATO Vector Graphics Data, a Designer in Plicea for NVG Overlays Drawn with MIL-STD Symbols

**Feature Branch**: `features/117-plicea-nvg-data` (written on a cloud session's branch, `claude/project-thread-4gjn10`)

**Created**: 2026-12-14

**Status**: Approved by Peter on 2026-12-14 (18:04 UTC, decision card "Approve spec 117 (NATO Vector Graphics data) so I plan it?", option "Approve, plus NVG in map views": as written, plus NVG items as layers of map views, which is User Story 9 and FR-049 to FR-054). On an earlier card (18:03 UTC, "Which NVG versions should the version choice offer?") he chose "2.0.2 only, add more later". Built on 2026-12-14 (plicea pull requests 242 to 256, plicea.net 28; see [record.md](record.md)); the new-user pass (T043) and the measurements on the Mac mini (T048) are open.

**Input**: Peter, 2026-12-14: "Implement a new tool called "NATO Vector Graphics data" with as tool id "data-gis-nvg" using a spec kit specification. On disk it is a XML that adheres to the NVG specification. Find the XSD to validate it - validate on changes and show errors in the problems view. Make the NVG schema version selectable in the property grid - store the version in the .adp file. Make the library mil-sym-ts (from https://github.com/missioncommand/mil-sym-ts) available as a tool and use it to visualize the NVG data. Make it possible to select a base layer. Make collaboration and AI interactions possible. Add an example to the atlas showcase. Rename the "data-geojson" tool to "data-gis-geojson"."

## Context

NATO Vector Graphics (NVG) is NATO's XML format for overlays on a map: points, lines, areas, circles, arcs, corridors, orbits, text and groups of them, each of which may carry a military symbol by its code in a symbology standard (MIL-STD-2525, APP-6) and the modifiers that go with it. It is how command and control systems exchange a situation picture. Plicea already has a designer for geographic data, GeoJSON data, whose map, base layers and drawing come from the library tool `library-geo`. NVG adds what GeoJSON has no words for: symbols drawn as the standards draw them, and shapes (arc bands, corridors, orbits) that are not plain lines and areas.

mil-sym-ts is the TypeScript renderer of MIL-STD-2525 and APP-6 symbols maintained by the US Army's C5ISR Center, published on npm as `@armyc2.c5isr.renderer/mil-sym-ts` (Node) and `@armyc2.c5isr.renderer/mil-sym-ts-web` (browser). Its licence is Apache-2.0 from version 2.1.3 on (2.11.1 of 2026-11-30 is the latest); version 2.1.2 was published under GPL-3.0 and is never used. It draws single symbols as pictures and multipoint tactical graphics as geometry, for MIL-STD-2525D change 1, 2525E change 1 and APP-6D, and the icons of APP-6E; it does not draw the letter codes of 2525B, 2525C or APP-6A/B.

The XSD of NVG 2.0 (version 2.0.2, namespace `https://tide.act.nato.int/schemas/2012/10/nvg`, files `nvg.2.0.xsd`, `nvg.data.2.0.xsd`, `nvg.types.2.0.xsd`, `nvg.filter.2.0.xsd`, `nvg.capabilities.2.0.xsd` and the STANAG 4774/4778 schemas they import) is published by the NATO Communications and Information Agency under the MIT licence in its ANET repository (`NCI-Agency/anet`, `src/main/resources/nato/common/nvg20/`). The schemas of NVG 1.4 (`http://tide.act.nato.int/schemas/2008/10/nvg`) and 1.5 (`http://tide.act.nato.int/schemas/2009/10/nvg`) are on NATO's TIDE wiki behind a sign-in, and no openly licensed copy was found (research for this spec, 2026-12-14).

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A tool "NATO Vector Graphics data", id `data-gis-nvg` | FR-001 to FR-004 |
| C2 | Kept on disk as XML that follows the NVG specification | FR-005 to FR-008 |
| C3 | Validated against NVG's XSD on every change, errors in Problems | FR-009 to FR-014 |
| C4 | The NVG schema version chosen in the Properties and kept in the `.adp` file | FR-015 to FR-019 |
| C5 | mil-sym-ts made available as a tool, and used to draw the data | FR-020 to FR-026 |
| C6 | A base layer that can be chosen | FR-027 to FR-029 |
| C7 | Collaboration and the agent | FR-030 to FR-036 |
| C8 | An example in the Atlas Platform example | FR-037 to FR-038 |
| C9 | `data-geojson` renamed `data-gis-geojson` | FR-039 to FR-042 |
| C10 | What every tool of Plicea does | FR-043 to FR-048 |
| C11 | NVG items as layers of map views (added at approval) | FR-049 to FR-054 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person opens an NVG overlay and sees it on a map with its symbols (Priority: P1)

Peter adds a file `outage-response.nvg` that another system exported to the Atlas Platform project. Plicea shows it in the hierarchy as NATO Vector Graphics data, and it opens on a map: the incident points carry their MIL-STD-2525D symbols as the standard draws them, the repair crews' route is a line, the area cut off is a shaded polygon, and the labels stand where the file puts them. Fit brings it all into sight.

**Why this priority**: seeing what an NVG file holds, drawn as the standards draw it, is what the tool is for.

**Independent Test**: open NVG files holding every element type of NVG 2.0 and symbols of each standard mil-sym-ts draws, and compare the map with the same files in a reference viewer.

**Acceptance Scenarios**:

1. **Given** a project holding a `.nvg` file, **When** it is shown in the hierarchy, **Then** it is an item of NATO Vector Graphics data, which opens on its Map.
2. **Given** a point with a symbol code of 2525D, 2525E or APP-6D and modifiers, **When** the map draws it, **Then** the symbol and its modifiers show as mil-sym-ts draws them, at the point's place, the same size at every zoom.
3. **Given** a multipoint element whose symbol is a tactical graphic (a boundary, an axis of advance), **When** the map draws it, **Then** it shows as the standard's graphic along its points, not as a plain line.
4. **Given** shapes without a symbol (polyline, polygon, circle, ellipse, rectangle, arc, arc band, corridor, orbit, text), **When** the map draws them, **Then** each shows with the style the file gives it, and the shapes of a group or composite show together.

---

### User Story 2 - A person sees what is wrong with a file in Problems (Priority: P1)

Peter edits `outage-response.nvg` by hand in the Text view and types an attribute NVG does not have. Within a second Problems shows an error naming the file, the line and column, and what the schema expects there; clicking it puts the cursor on that line. When he fixes it the error goes. A colleague changes the file outside Plicea with a script, and Problems follows that change too.

**Why this priority**: an NVG file another system cannot read is worse than none, and Peter asked for validation on every change.

**Independent Test**: break a valid file in each way below, in Plicea and outside it, and compare Problems with the findings of a standard XSD validator for the same file and schema.

**Acceptance Scenarios**:

1. **Given** a file that breaks the schema of its version, **When** it is saved or changed in any way (in the designer, the Text view, the agent, a collaborator, or outside Plicea), **Then** Problems shows every finding of the schema as an error with its line and column, and nothing else is reported for it.
2. **Given** a file that is not well-formed XML, **When** it changes, **Then** Problems shows one error at the place the XML breaks, and the map keeps showing the last content that could be read, marked as out of date.
3. **Given** a finding in Problems, **When** the person clicks it, **Then** the Text view opens at that line and column.
4. **Given** a symbol code mil-sym-ts cannot draw (an older standard's letter code, an unknown code), **When** the map draws it, **Then** a plain marker stands in its place and Problems shows a warning that names the code and why it is not drawn.

---

### User Story 3 - A person chooses the NVG version a file is checked against (Priority: P1)

Peter selects the item and the Properties show **NVG version** with the versions Plicea can check. He keeps 2.0.2. The choice is written into the `.adp` file beside the item, so his colleague who clones the project gets the same. A file that declares another version than the chosen one gets a warning in Problems with an action that sets the file's declaration to the chosen version.

**Why this priority**: the version decides which schema a file is held to, and Peter asked for it to be chosen in the Properties and kept in the project.

**Independent Test**: change the version in the Properties, read the `.adp` file, and reopen the project elsewhere; open files declaring each version, none, and one Plicea has no schema for.

**Acceptance Scenarios**:

1. **Given** an NVG item, **When** the person selects it, **Then** the Properties show its NVG version as a choice among the versions whose schema Plicea holds.
2. **Given** a chosen version, **When** the person changes it, **Then** the item's entry in the `.adp` file holds the new version, the file is checked again against that version's schema at once, and the change is one step of Undo.
3. **Given** an item whose entry holds no version (a file added outside Plicea), **When** it is opened, **Then** it is checked against the version the file declares where Plicea holds that schema, else the newest Plicea holds, and the Properties say which and why, without writing the `.adp` file until a version is chosen.
4. **Given** a file whose declared version or namespace differs from the chosen version, **When** it is checked, **Then** Problems shows a warning naming both, whose action sets the file's declaration to the chosen version as one step of Undo.

---

### User Story 4 - A person draws and changes an overlay (Priority: P2)

Peter adds a new incident: he chooses Point in the Toolbox, clicks the map, and picks the symbol from a searchable list of the standard's symbols, or types its code. He drags it to its place, gives it a label and a modifier in the Properties, draws a line and an area, and deletes what he does not need. Every gesture is one step of Undo, and the file keeps everything else exactly as it was, comments and other systems' extensions included.

**Why this priority**: viewing comes first; editing makes the tool more than a viewer, and the agent and collaboration build on the same edits.

**Independent Test**: make each edit below on a file with comments and extension attributes, then compare the file before and after: only the changed element's text differs.

**Acceptance Scenarios**:

1. **Given** the Map, **When** the person draws a point, a line or an area with the Toolbox, **Then** a matching NVG element is added to the file, with a symbol where one was chosen.
2. **Given** a selected element, **When** the person drags it or one of its points, or changes its label, symbol, modifiers or style in the Properties, **Then** only that element's text in the file changes, and the change is one step of Undo.
3. **Given** elements the Toolbox does not draw (arc, arc band, corridor, orbit, ellipse), **When** they are selected, **Then** they can be moved, deleted and changed in the Properties.
4. **Given** a file with comments, unknown attributes in other namespaces and `extension` content, **When** any edit is made, **Then** all of it is kept as it was, as NVG asks of systems that change NVG content.

---

### User Story 5 - A person chooses the base layer (Priority: P2)

Peter switches the map under the overlay from the grey OpenStreetMap layer to OpenTopoMap with the button beside the zoom, or in the Properties; the choice is kept with the item, so everyone who opens it sees the same base. "As the Settings say" brings back what Settings > Maps say.

**Why this priority**: overlays are read against terrain or streets; the choice works as it does for GeoJSON data and map views.

**Independent Test**: choose each base layer, reopen the item and the project elsewhere, and choose one the map cannot show.

**Acceptance Scenarios**:

1. **Given** the Map, **When** the person opens the base layer menu, **Then** it offers the same layers, the same "As the Settings say" and the same own tiles as GeoJSON data and map views.
2. **Given** a chosen base layer, **When** the item is opened again, in this browser or another clone of the project, **Then** the same base layer shows.
3. **Given** a choice the map cannot show, **When** the map is drawn, **Then** it shows what the Settings say and Problems has a warning, as for GeoJSON data.

---

### User Story 6 - The agent and collaborators work on the same overlay (Priority: P2)

Peter asks the agent: "mark the substation Lage Weide as an incident with a 2525D emergency symbol, and draw the cordon 500 m around it". The agent adds the point and the circle; Peter sees them appear and undoes one. His colleague, in the same shared session, moves the cordon at the same time, and both see each other's change.

**Why this priority**: every tool of Plicea is worked on by people and agents together; Peter asked for both.

**Independent Test**: drive every agent function with valid and invalid arguments; edit one file in two shared sessions at once.

**Acceptance Scenarios**:

1. **Given** the agent, **When** it reads an NVG item, **Then** it can list the elements with their ids, types, symbols, labels and places, the chosen version, the base layer and the item's problems.
2. **Given** the agent, **When** it adds, moves, changes or deletes an element, sets a symbol or modifier, chooses the version or the base layer, **Then** the change is made as the person's same gesture would make it, one step of Undo each, and shows to everyone who has the item open.
3. **Given** an agent call with an argument of the wrong type or out of range (a symbol code that is not one, a latitude past 90), **When** it is made, **Then** it is refused with a message that says which argument and why, and nothing changes.
4. **Given** two people in one shared session, **When** both change the overlay at once, **Then** both changes are kept where they touch different elements, and each sees the other's within a moment.

---

### User Story 7 - A new person finds the example in the online version (Priority: P3)

A person opens the online version of Plicea for the first time, opens the Atlas Platform example, finds the NVG overlay under the data analysis, and without help sees the symbols, reads what one stands for, and changes the base layer.

**Why this priority**: every host test of this project checks that a new user meets no error or hurdle.

**Independent Test**: a person new to Plicea does the steps above in the online version, and every hesitation is written down.

**Acceptance Scenarios**:

1. **Given** the Atlas Platform example, **When** it is opened, **Then** it holds an NVG item that opens on its Map without a problem in Problems.
2. **Given** a symbol on the map, **When** the person points at or selects it, **Then** its name in the standard, its code and its modifiers are shown in words.

---

### User Story 8 - GeoJSON data is called data-gis-geojson (Priority: P3)

Peter's projects that hold GeoJSON data still open after the rename. Their items are GeoJSON data as before, the tool is `data-gis-geojson` everywhere it is named, and the next time Plicea writes the `.adp` file the item's kind carries the new name.

**Why this priority**: the two GIS tools are named alike; nothing a person made may be lost by it.

**Independent Test**: open a project whose `.adp` files name `adp/data-geojson`, change one item, and read the `.adp` file; search the repository for the old name.

**Acceptance Scenarios**:

1. **Given** a project whose `.adp` files name the kind `adp/data-geojson`, **When** it is opened, **Then** its items open as GeoJSON data, with no problem reported for the old name.
2. **Given** such an item, **When** Plicea writes its `.adp` entry, **Then** the kind is written as `adp/data-gis-geojson`.
3. **Given** the repository after the rename, **When** it is searched, **Then** the old name is found only where older files are read.

### User Story 9 - A person shows an NVG overlay over the grid in a map view (Priority: P2)

Peter opens the map view "Outages" of the Atlas Platform example and adds the NVG overlay as a layer beside the GeoJSON layers of substations and outages. Its symbols show over the grid, in the layer order of the box at the right of the map; he hides it, shows it again, moves it above the outages, and types a filter that keeps only the incidents. He draws a new point with a symbol into the NVG layer, and it lands in the NVG file.

**Why this priority**: an overlay is read against the data it is about; Peter asked for it at approval.

**Independent Test**: add an NVG item as a layer to a map view with GeoJSON layers, change its order, visibility, names and filter, draw into it, reopen the view, and compare the NVG file before and after.

**Acceptance Scenarios**:

1. **Given** a map view, **When** the person adds a layer, **Then** the NVG items of the project are offered beside the GeoJSON items, and a chosen one shows as a layer drawn as the NVG designer draws it, symbols included.
2. **Given** an NVG layer, **When** the person shows or hides it, shows or hides its names, or moves it in the order, **Then** the map follows as for a GeoJSON layer, and the map view keeps it in its document.
3. **Given** an NVG layer, **When** the person types a filter, **Then** only the elements whose attributes (type, label, symbol code, identifier, the names of its symbol) match it show, with the filter language map views already have.
4. **Given** an NVG layer that is marked, **When** the person draws, moves or deletes with the map view's Toolbox, **Then** the change is made in the NVG file as the NVG designer would make it, one step of that file's history.
5. **Given** a map view with an NVG layer, **When** the agent or a collaborator works on it, **Then** they can do with the NVG layer what they can do with a GeoJSON layer.

### Edge Cases

- A `.nvg` file that is empty, or holds only `<nvg/>` without a version, opens on an empty map with the schema's findings in Problems.
- A file of many thousand elements opens and pans without the page stalling (SC-004); symbols are drawn only where the map shows them.
- Coordinates past the range of latitude and longitude are a finding of the schema where the schema says so, and otherwise an error in Problems that names the element; such an element is not drawn.
- An element with neither a symbol nor a style is drawn in the tool's default style.
- A symbol code of a standard mil-sym-ts draws but with modifiers it does not know shows the symbol, and the unknown modifiers are a warning.
- A file whose root is not NVG's `nvg` element, or is in no namespace NVG has, is an error, and the Text view still opens.
- A file Plicea has no schema for at all (an NVG 1.4 file, while no 1.4 schema is held) opens and draws what it can, and Problems says in one warning that it cannot be checked and which versions can.
- A level the person may not change shows the map, the Properties and Problems, and offers no change.
- A map view whose NVG layer's item is removed or renamed reports it as it reports a missing GeoJSON layer.
- An NVG element without its own style in a map view takes the layer's colour; a symbol keeps the colours its standard gives it.
- The symbol library is large: it is loaded only when an NVG item or another tool that needs it is opened, never with Plicea's first page.

## Requirements *(mandatory)*

### Functional Requirements

#### The tool

- **FR-001**: There **MUST** be a new tool **NATO Vector Graphics data**, with the tool id `data-gis-nvg`, of ADP's own users' set, and a kind of item it opens, shown as NATO Vector Graphics data.
- **FR-002**: It **MUST** be a designer by ADP's terminology, with the view buttons Text, Elements and Map, Map at the right, where it opens.
- **FR-003**: Text **MUST** show the file's XML as it is kept, highlighted as Plicea's code editor highlights XML, and editable where the level may be changed; Elements **MUST** list the elements as a table that is searched and sorted (type, id, label, symbol and its name, standard), a row of which selects the element on the Map.
- **FR-004**: The tool **MUST** declare everything of itself in its own folder, name the tools it needs with their versions (FR-020, FR-030), and be removable by deleting that folder, as the checks of the repository hold for every tool.

#### The file on disk

- **FR-005**: An item **MUST** be kept as one file ending in `.nvg`, holding an NVG document as the NVG specification of its version has it; a new item **MUST** start as a valid, empty NVG document of the newest version Plicea holds.
- **FR-006**: The tool **MUST** read every element of NVG 2.0 (point, multipoint, polyline, polygon, circle, ellipse, rectangle, arc, arc band, corridor, orbit, text, group and composite, with their symbols, modifiers, labels, styles and times).
- **FR-007**: Every change the tool makes **MUST** touch only the text of the elements it changes, adds or removes, and **MUST** keep comments, white space elsewhere, attributes and elements in other namespaces, `extension` and `ExtendedData` content and metadata exactly as they were.
- **FR-008**: Every change, by a person, the agent or a collaborator, **MUST** be one step of the item's Undo.

#### Validation

- **FR-009**: Plicea **MUST** hold the XSD of every NVG version it offers, with the schemas they import, as copies of their published source with that source, its version and its licence recorded beside them. NVG 2.0.2 **MUST** be held, from NCIA's MIT-licensed copy.
- **FR-010**: The backend **MUST** check an NVG file against the schema of its chosen version (FR-016) whenever the file changes, whatever changed it, including a change outside Plicea in a real workspace.
- **FR-011**: Every finding **MUST** be shown in Problems through Plicea's one mechanism for problems, as an error with the file, line, column and the schema's message in words, and never as a notification or in any other way.
- **FR-012**: XML that is not well-formed **MUST** be one error at the place it breaks, and the Map and Elements **MUST** keep the last content that could be read, marked as out of date.
- **FR-013**: Choosing a finding in Problems **MUST** open the Text view at its line and column.
- **FR-014**: Findings of the drawing (FR-024) and of the version (FR-019) **MUST** go to Problems as warnings by the same mechanism.

#### The version

- **FR-015**: The Properties of an NVG item **MUST** show **NVG version**, a choice among the versions whose schema Plicea holds (FR-009).
- **FR-016**: The chosen version **MUST** be kept in the item's entry of the `.adp` file of its level, so that it is shared with the project, and its change **MUST** be one step of Undo.
- **FR-017**: Changing the version **MUST** check the file again against the new version's schema at once.
- **FR-018**: An item whose entry names no version **MUST** be checked against the version its file declares where Plicea holds it, else the newest Plicea holds; the Properties **MUST** say which and why, and the `.adp` file **MUST NOT** be written until a version is chosen.
- **FR-019**: A file that declares another version or namespace than the chosen version **MUST** get a warning in Problems naming both, with an action that sets the file's declaration to the chosen version.

#### mil-sym-ts as a tool

- **FR-020**: mil-sym-ts **MUST** be made available as a library tool, as `library-geo` and `library-graph-query` are: a tool without a kind of item, which other tools name in their needs with a range of its versions and whose public code they borrow from its package. NATO Vector Graphics data **MUST** need it.
- **FR-021**: The library tool **MUST** take mil-sym-ts from its published npm package at a version under Apache-2.0 (2.1.3 or later; 2.1.2, published under GPL-3.0, **MUST NOT** be accepted by its range), and **MUST** record the package, its version and its licence where Plicea records the licences of what it ships.
- **FR-022**: Its public code **MUST** offer what a tool needs to draw symbols without knowing mil-sym-ts: the picture of a single symbol of a code with its modifiers, the geometry of a multipoint tactical graphic along given points, and a symbol's name, standard, the points it takes and the modifiers it allows; and a searchable list of the symbols of a standard for a picker.
- **FR-023**: The NVG designer **MUST** draw every symbol through that library tool, on the Map, in Elements and in the symbol picker.
- **FR-024**: A symbol code the library cannot draw **MUST** be drawn as a plain marker, with a warning in Problems that names the code and the reason (standard not drawn, code unknown, modifier unknown).
- **FR-025**: The library **MUST** be loaded only when a tool that needs it draws, never with Plicea's first page (SC-005).
- **FR-026**: The library's licence and that of the XSDs **MUST** be compatible with Apache-2.0, as Plicea's principles ask.

#### Base layer

- **FR-027**: The Map **MUST** offer the base layers GeoJSON data and map views offer, through the same menu beside the zoom and a row of the Properties, taken from the public code that already offers them, with "As the Settings say" as the default.
- **FR-028**: The chosen base layer **MUST** be kept in the item's entry of the `.adp` file beside its version, so that it is the same in every clone, and its change **MUST** be one step of Undo.
- **FR-029**: A choice the map cannot show **MUST** show what the Settings say, with a warning in Problems, as for GeoJSON data.

#### Collaboration, the agent and links

- **FR-030**: An NVG item **MUST** be shared in a collaboration session as other documents are, each person's change showing to the others within a moment, and changes to different elements made at the same time **MUST** both be kept.
- **FR-031**: The tool **MUST** offer agent functions that read the elements, the version, the base layer and the problems of an item, and that add, move, change and delete elements, set symbols, modifiers, labels and styles, and choose the version and the base layer.
- **FR-032**: Every agent function **MUST** have a title and an effect in the tool's agent metadata, and parameters that are typed and asserted one by one (numbers as numbers, codes as strings checked as codes), never a structure written as a JSON string.
- **FR-033**: A call with a wrong argument **MUST** be refused with a message naming the argument and the reason, and **MUST** change nothing.
- **FR-034**: Whatever a person can do in the designer **MUST** be possible for the agent and in a shared session, and a later change of the tool **MUST** keep the three in step.
- **FR-035**: Elements that carry an identifier **MUST** be registered as items others can link to, as other tools register theirs, and a link to one **MUST** open the item with that element selected on the Map.
- **FR-036**: The Toolbox **MUST** offer Select, Point, Line and Area, which add a point, a polyline and a polygon; a symbol is chosen for a point or line from the picker of FR-022 or by typing its code.

#### The example

- **FR-037**: The Atlas Platform example **MUST** hold an NVG item in its data analysis, an overlay of an outage response on the grid around Utrecht that the example already has: incidents and units as 2525D symbols, a cordon as a circle, a route as a line, an area cut off as a polygon and labels, in NVG 2.0.2 with no problem in Problems.
- **FR-038**: The example's data **MUST** be data, as Plicea's principles ask: its names, places and codes in the example's files, not in the tool's code.

#### Renaming GeoJSON data

- **FR-039**: The tool GeoJSON data **MUST** be renamed from `data-geojson` to `data-gis-geojson`: its folder, its id, its kind (`adp/data-gis-geojson`), its settings schema, its mentions in other tools, tests, examples and documentation.
- **FR-040**: A `.adp` file that names the kind `adp/data-geojson` (with any version, and in `accepts`) **MUST** still be read as GeoJSON data, with no problem reported for it, and **MUST** be written with the new name when Plicea next writes it.
- **FR-041**: The address of the former settings schema **SHOULD** keep answering for the published version, so that files that name it stay valid.
- **FR-042**: The person **MUST** see no difference in GeoJSON data other than its id: its items, map views over them and their base layers work as before.

#### NVG items in map views

- **FR-049**: A map view **MUST** take NVG items as layers beside GeoJSON items, chosen in the same way, and draw them as the NVG designer draws them (FR-023), through the same public code.
- **FR-050**: An NVG layer **MUST** have what a GeoJSON layer has: shown or hidden, names shown or hidden, a place in the order, a colour (for elements without a style of their own), kept in the map view's document.
- **FR-051**: The filter of an NVG layer **MUST** use the filter language map views already have, over the attributes of NVG elements (type, identifier, label, symbol code, the name of the symbol), and `within` and `near` **MUST** work against NVG elements and GeoJSON features alike.
- **FR-052**: The map view's Toolbox **MUST** draw, move, reshape and delete in a marked NVG layer as it does in a GeoJSON layer, each change made in the NVG file as FR-007 and FR-008 ask.
- **FR-053**: The map view's agent functions and its collaboration **MUST** cover NVG layers as they cover GeoJSON layers (FR-034).
- **FR-054**: The map view's table, where it shows what a layer keeps, **MUST** show an NVG layer's elements as Elements does (FR-003).

#### What every tool of Plicea does

- **FR-043**: The tool **MUST** work the same in the online version and in a real workspace, the program included.
- **FR-044**: The tool **MUST** follow Plicea's themes, light and dark, and the look of its other designers; every row of tabs is the shared one, and no menu item ends in "...".
- **FR-045**: The Map **MUST** use Plicea's one mouse map of a canvas (left drag frames a selection, right drag moves the map, as Settings > Canvas say).
- **FR-046**: Selection in the Map and in Elements **MUST** work as everywhere in Plicea (click, Ctrl- or Cmd-click, Shift-click, Ctrl+A, Escape) and **MUST** be the same selection in both.
- **FR-047**: A level the person may not change **MUST** show the item and its problems and offer no change.
- **FR-048**: The plicea.net and akmeon.net documentation **MUST** describe the tool from the point of view of a person using it, and name GeoJSON data by its new id.

### Key Entities

- **NVG item**: a `.nvg` file, and its entry in the `.adp` file of its level with its id, name, kind `adp/data-gis-nvg`, chosen NVG version and chosen base layer.
- **NVG element**: one of NVG's shapes, with an optional identifier, label, symbol code with modifiers, style, time and the places that make its shape; groups and composites hold others.
- **NVG version**: a version of NVG whose schema Plicea holds, with its namespace and schema files.
- **Symbol**: a code of a symbology standard (2525D, 2525E, APP-6D and others), drawn by the library tool where it can be.
- **Library tool mil-sym**: the tool that lends mil-sym-ts's drawing to other tools.
- **Problem**: a finding of the schema, the drawing or the version, shown in Problems.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For a set of at least 20 valid and invalid NVG 2.0.2 files, Problems shows exactly the findings a standard XSD validator gives for the same file and schema, each at the same line.
- **SC-002**: After any change to a file, its problems are up to date in Problems within 1 second for a file of up to 1,000 elements.
- **SC-003**: Every symbol of the Atlas Platform example, and of a test set of at least 50 codes of 2525D, 2525E and APP-6D, shows on the Map as mil-sym-ts draws it.
- **SC-004**: A file of 5,000 elements opens on its Map within 3 seconds and pans and zooms without a visible stall.
- **SC-005**: Plicea's first page loads no byte of the symbol library, and its time to first draw does not grow by this feature by more than 2 percent.
- **SC-006**: An edit through the designer, the agent or a collaborator changes no byte of the file outside the elements it changes, across a test set with comments and extensions.
- **SC-007**: A person new to Plicea opens the example's NVG item in the online version, reads what a symbol stands for and changes the base layer, without help and without meeting an error.
- **SC-008**: Every project of the examples that names `adp/data-geojson` opens after the rename with no problem, and the repository names `data-geojson` only where older files are read.
- **SC-009**: A map view with the example's NVG overlay and its GeoJSON layers opens within 3 seconds and draws every symbol of the overlay, and an element drawn into the NVG layer changes only its own text in the NVG file.

## Assumptions

- Version 2.0.2 is the one NVG version offered (Peter, 2026-12-14 18:03 UTC, card "Which NVG versions should the version choice offer?", option "2.0.2 only, add more later"); other versions are added once their schema is held under a compatible licence.
- NVG 2.0.0 and 2.0.2 share one namespace; a file that declares 2.0 or 2.0.0 is checked against the 2.0.2 schema, with the version warning of FR-019 only where the declared version is not one of the 2.0 family Plicea treats as one.
- mil-sym-ts's browser package is the one that draws on the pages and its Node package (which needs a native canvas) is not used on the service; the service checks files and needs no drawing.
- Symbols of 2525B, 2525C and APP-6A/B are not converted to the newer standards in this feature; they show as markers with a warning (FR-024).
- The Map is the same map as GeoJSON data's, from `library-geo`; NVG's shapes are turned into what that map draws.
- The `.adp` entry of an item can hold further properties beside its id, name, file and kind, as the project format allows.

## Dependencies

- Plicea's library tools and borrowing of public code from a tool's package (plicea PR 237, open in the merge queue on 2026-12-14), which `library-geo` and FR-020 build on.
- Tool needs with npm semver ranges (plicea PR 222), linked items (`ide-links`), the one mouse map of a canvas, the shared tabs, and Problems' one mechanism.
- The XSDs of NVG 2.0.2 from `NCI-Agency/anet` (MIT) and mil-sym-ts from npm (Apache-2.0).
