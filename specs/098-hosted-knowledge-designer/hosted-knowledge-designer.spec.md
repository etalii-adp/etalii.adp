# Feature Specification: The Knowledge Designer of the Solution IDE Concept, Kept in Its `.adp` File

**Feature Branch**: `features/098-hosted-knowledge-designer`

**Created**: 2026-12-04

**Status**: Implemented on 2026-12-04, in etalii.adp #978, #979 and #987 to #990, and the pull request that brings [record.md](record.md), which has what was run on Linux and on Windows, how a person who is new starts with a table, and what shows each requirement: on Windows every scenario of the table passed, and `npm test` as a whole ran into waits of the unit tests on a busy computer. Approved by Peter on 2026-12-04 (decision card "Approve spec 098 for the knowledge designer kept in its .adp file?", option "One file <name>.adp per table"), and amended by him the same day: showing a relation on the other table is put off (see [Amendments](#amendments)); see [plan.md](plan.md) and [tasks.md](tasks.md)

**Input**: Peter, 2026-12-04: "work on the mindmap and knowledge designer instead. For the last one store the data in the document .adp file, in yaml format, and take the functionalities from the VS Code host but keep the styling as is from the experimental hosting."

## Context

The solution IDE concept (`hosts/_experiments/hosted/`) has a knowledge table, its kind `adp/knowledge-designer`: rows with a value for each property, properties of a type, and views that each show the table in their own way. Spec 096 calls the concept on the example data in the page **the showcase**, and the concept on a project in a repository on the person's computer **a real workspace**. Two things hold for the knowledge table today:

- In a real workspace it opens as text, as every document does until its tool is enabled for real files (spec 096, FR-010). In the showcase its content is a file of its own, `<name>.knowledge.yaml`, which the `.adp` of its level names.
- It does a small part of what ADP's Knowledge designer does. A row, a property and a view are added from the Toolbox and changed in the Properties; a view has one sort and one filter.

The Visual Studio Code host has the Knowledge designer as [its definition](../../definitions/designers/knowledge.md) gives it, with the table surface of [spec 079](../079-vscode-knowledge-table-parity/) and the relations between tables of [spec 080](../080-vscode-knowledge-cross-file-relations/): view tabs, a search, editors for the filter, the sorts, the grouping and the visible properties, a menu on every column, options as coloured tags, rows that are selected and moved, a line of calculations, and cells that are edited in place.

Peter asks three things of the concept's knowledge table, and this feature is those three:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The table's data is in the document's own `.adp` file, in YAML | FR-001 to FR-006 |
| C2 | In a real workspace it opens as the table, and what is changed is kept | FR-007 to FR-011 |
| C3 | It does what the Knowledge designer of the VS Code host does | FR-012 to FR-027 |
| C4 | It keeps the look of the concept | FR-028, FR-029 |
| C5 | Everything else stays as it is | FR-030 to FR-032 |

The mind map of the same message is not part of this feature: it is built by [spec 097](../097-hosted-map-documents/), in its own `.mm` file, with what the showcase does today.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A knowledge table is one `.adp` file, and what is changed is kept in it (Priority: P1)

A person has a clone with the examples open in a real workspace. They open the knowledge table "Risks". It opens as the table, with its properties, rows and views, and not as text. They add a row, type its name and choose its severity. Git shows that one file changed, the `.adp` of the table, by one line: the line of that row. They close the program and start it again, and the row is there. A colleague added another row to the same table on a branch; merging the branch with git itself gives a table with both rows, without a conflict.

**Why this priority**: it is what Peter asked first, and without it a knowledge table of a real project is a page of text.

**Independent Test**: open each knowledge table of the examples in a real workspace on a clone, change it, restart the program, and ask git what changed; then merge two clones that each added a row.

**Acceptance Scenarios**:

1. **Given** a real workspace on a clone, **When** the person opens a knowledge table, **Then** it opens with the table tool and shows the properties, rows and views its `.adp` file holds.
2. **Given** an open table, **When** the person changes one row, one property or one view, **Then** the change is in the table's `.adp` file within a second, git names that file alone, and only the line of what was changed differs.
3. **Given** a table that was changed, **When** the program is restarted, **Then** the table shows every change.
4. **Given** two clones in which two people each added a row or a property to the same table, **When** one merges the other with git itself, **Then** the merge ends without a conflict and the table holds what both added.
5. **Given** a level, **When** the person adds a new knowledge table to it, **Then** its `.adp` file is made with what a new table starts with, and no second file is made for it.

---

### User Story 2 - The views of a table work as in the VS Code host (Priority: P1)

The person sees the views of the table as tabs, with a `+` after the last. They add a view "Open risks", open its settings, add two conditions to its filter, sort by severity and then by chance, group by the property "Handled" and hide a column. Each sort and each filter shows in the bar in words, with an × that removes it. They type in the search and see only the rows that hold the text. They drag the view's tab before the first and rename it in its tab.

**Why this priority**: views are what makes a table of knowledge more than a list, and the concept's views have one sort and one filter today.

**Independent Test**: make each gesture of the view tabs, the bar and its four editors on an example table, in the showcase and in a real workspace, and compare the table with what the definition says the gesture does.

**Acceptance Scenarios**:

1. **Given** a table, **When** the person presses the `+` after the tabs, **Then** a view is added and shown; pressing the tab of the view that shows opens its menu with Rename, Duplicate and Delete, and Delete is not offered on the only view.
2. **Given** a view, **When** the person opens the settings control, **Then** it lists Property visibility, Filter, Sort and Group, and each opens its editor under the bar, one at a time.
3. **Given** the filter editor, **When** the person adds conditions and a group of conditions that match all or any, **Then** the view shows the rows the filter keeps, to the depth the definition allows.
4. **Given** several sorts, **When** the person reorders them by dragging, **Then** the rows are in the order the sorts give, the first sort first.
5. **Given** a view grouped by a property, **When** the person folds a group, moves it up or hides it, **Then** the view shows that, and it is kept with the view.
6. **Given** a search typed in the bar, **When** the person leaves the table and comes back, **Then** the search is gone and nothing of it was written.

---

### User Story 3 - Columns and properties are worked with on the table itself (Priority: P1)

The person presses a column's header and gets its menu: rename, change type, edit options, filter, sort ascending and descending, group, hide in view, wrap text, freeze up to this column, insert left and right, duplicate and delete. They drag a header to move the property and drag its right border to make the column wider. They press the `+` after the last header, name a new property and choose its type. They change a text property to a selection, and every text becomes an option of that name. In the options panel they rename an option, give it another colour and drag it above another.

**Why this priority**: today a property of the concept's table is changed in the Properties only; the VS Code host does it where the person looks.

**Independent Test**: make each entry of the column menu, each drag and the options panel on an example table and compare the table with what the definition says.

**Acceptance Scenarios**:

1. **Given** a column, **When** the person presses its header, **Then** its menu opens with the entries above, and an entry that does not apply to the column is not offered.
2. **Given** a property, **When** its type is changed, **Then** every value that has a meaning in the new type is converted in the same step, as the definition's table of conversions says, and no value is thrown away.
3. **Given** the title property, **When** the person opens its menu, **Then** deleting it, hiding it and changing its type are not offered.
4. **Given** a column, **When** its right border is dragged, **Then** the column follows the pointer and one width is written when it is let go, never below the smallest width.
5. **Given** a selection, **When** an option that rows use is deleted in the options panel, **Then** the person is asked first, and the rows lose that value in the same step.

---

### User Story 4 - Rows and cells (Priority: P2)

The person clicks a cell and types in it, over the cell. A date cell offers a date, a checkbox is ticked in place, and a selection opens a list of its options with a search that has the focus: typing a name that is no option and confirming makes the option and chooses it. They move through the cells with the arrow keys, add a row with `+ New` under the rows or under a group, in which case the row gets the value that puts it in that group, tick three rows by their checkboxes and set one property for all three, and drag a row to another place. Under the rows a line shows, per column, a calculation they choose: a count, a sum, an average, the earliest date.

**Why this priority**: it is the daily use of a table; the first three stories make it worth using, this one makes it quick.

**Independent Test**: edit a cell of every type, select and move rows, and choose a calculation for a column of every type that has one.

**Acceptance Scenarios**:

1. **Given** a cell of any type, **When** the person edits it, **Then** the editor of that type opens over the cell, Enter keeps the value and Escape leaves it as it was.
2. **Given** rows selected by their checkboxes, **When** the person sets a property or deletes them from the bar that shows how many are selected, **Then** it is done for all of them as one step that one Undo takes back.
3. **Given** a view with a sort, **When** the person drags a row, **Then** the row does not move, since the sort gives the order.
4. **Given** a column, **When** the person chooses a calculation under it, **Then** the line shows its value for the rows in sight, and for each group where the view is grouped.

---

### User Story 5 - Relations between tables (Priority: P2)

The person adds a relation to the table "Risks": they choose the table it names rows of, this table first among the knowledge tables of the project, and whether a cell holds one row or any number. In a cell of the relation they search the other table's rows by their title, pick two, and make a third by typing a name that is no row. Each related row shows by its title; pressing it opens its table with that row selected. Grouped by a relation to the table itself that is its parent relation, the rows nest under their parents.

**Why this priority**: the four tables of the Smart Charging Strategy example relate to each other, and that is what they are for; it comes after the table surface because it builds on it.

**Independent Test**: make a relation between two example tables, fill it, and delete rows the other table relates to.

**Acceptance Scenarios**:

1. **Given** a new relation, **When** the person confirms its table and its limit, **Then** the property is added, and nothing was written before it was confirmed.
2. Put off by the amendment of 2026-12-04: a relation that the other table shows too.
3. **Given** a relation cell, **When** the person types a title that is no row of the other table and confirms, **Then** the row is made there and related here, in one step.
4. **Given** rows that rows of another table relate to, **When** the person deletes them, **Then** they are told first how many relate to them.
5. **Given** a related row that is gone, **When** the cell is shown, **Then** it shows what it names with a mark that it is not found, and the value is not removed.

---

### Edge Cases

- A table's `.adp` file that is not YAML, holds a key it does not know or a row that is not the form of a row: the error spec 096 gives an `.adp` that cannot be read. The table is not drawn from a part of it, is not written, and is repaired as text.
- A merge with git that left the same row, property or view twice: read as one. Two different lines for one row, as when two people changed the same row: an error that names the row, which a person repairs by taking one line out.
- A cell that names a property that is gone, a value that names an option that is gone, a sort, a condition or a grouping that names a property that is gone: the table opens without it, shows it where the definition says, and removes nothing by itself.
- The last view cannot be deleted. The title property cannot be deleted, hidden or given another type.
- A table that is read-only, as under a link or while an error disables its file: it shows, with the search, and offers none of the controls that change it.
- A table of two thousand rows: opening, scrolling and changing a cell must not stop the IDE from answering.
- A file `<name>.knowledge.yaml` that a real project still holds: text, as any YAML file.
- Two windows with the same table open: a change in one shows in the other, as spec 096 holds for every file.

## Requirements *(mandatory)*

### Functional Requirements

**The table in its `.adp` file**

- **FR-001** (C1): A knowledge table **MUST** be kept whole in one file of its own, named for the table and ending in `.adp` (`risks.adp`), beside the other documents of its level: what identifies it (its id, name, kind and icon) and its content (its properties with their options, its views and its rows with their values). No second file **MUST** hold any of it, in the showcase and in a real workspace alike.
- **FR-002** (C1): That file **MUST** be YAML as `project-format.md` has every `.adp`: readable and repairable as text, with every property, every view and every row on a line of its own.
- **FR-003** (C1): A change to one property, view or row **MUST** change only its line, an added one **MUST** be one added line, and a table that was not changed **MUST** leave its file as it is.
- **FR-004** (C1): Two people who each add to or change different lines of one table **MUST** be able to merge with git itself without a conflict, as spec 096 holds for every `.adp` (its FR-021).
- **FR-005** (C1): What the file holds **MUST** be named and mean what the Knowledge designer's definition says of a table, its values and its views (`definitions/designers/knowledge.md`), wherever the definition has it, so that a table means the same in the concept as in the other hosts. What the concept has beside the definition, a property that links to an item of the project and a relation that names its table by the id of that item, is kept.
- **FR-006** (C1): The knowledge tables of the examples **MUST** be kept in this form, with the rows, properties and views they have today, and the form of a project on disk (`project-format.md`) **MUST** say that a document can be a file `<name>.adp`, how a level names it, and what a table's `.adp` holds.

**In a real workspace**

- **FR-007** (C2): In a real workspace a knowledge table **MUST** open with the table tool. For this kind this amends spec 096's FR-010.
- **FR-008** (C2): A change **MUST** be in the file within a second of being made, and **MUST NOT** be lost when the person leaves the table, closes the tab or the window, or stops the program.
- **FR-009** (C2): Adding, renaming, moving and deleting a table (spec 096 FR-019), a save over a file that changed meanwhile (FR-020), Undo (FR-022) and a change made outside the IDE, which shows within two seconds (FR-016), **MUST** work for a table as spec 096 holds for every file.
- **FR-010** (C2): A table's `.adp` that cannot be read as a table **MUST** be an error as spec 096 FR-024 to FR-026 hold: in the error panel with what is wrong, the table disabled and not written, repaired as text, and the error gone when it is repaired. A table **MUST NOT** be drawn from a file that could only partly be read.
- **FR-011** (C2): What a person sets for themselves alone and the definition does not store, such as a search that is typed, the cell that is edited and where the table is scrolled to, **MUST NOT** be written to the table's file.

**The functions of the VS Code host's Knowledge designer**

- **FR-012** (C3): The views **MUST** be tabs that end in a `+` that adds a view. Pressing the tab of the view that shows **MUST** open its menu (Rename, Duplicate, Delete, with Delete not offered on the only view), pressing another tab **MUST** show that view, a name **MUST** be edited in its tab, and a tab **MUST** be movable among the tabs by dragging.
- **FR-013** (C3): The bar **MUST** have a search behind a magnifier, which shows only the rows with a value that holds the typed text, stays available on a table that is read-only, and is cleared by Escape.
- **FR-014** (C3): The bar **MUST** have one settings control that lists Property visibility, Filter, Sort and Group, each opening its editor under the bar, one at a time. The bar **MUST** show each sort and each filter of the view as an item in words, with an × that removes it, and pressing an item **MUST** open its editor.
- **FR-015** (C3): The filter editor **MUST** show and change the view's conditions and its groups of conditions that match all or any, to the depth the definition allows, each condition with its property, its comparison and its value; the comparisons of a property **MUST** be the ones the definition gives its type.
- **FR-016** (C3): The sort editor **MUST** list the view's sorts in their order, each with its direction, reordered by dragging, with a way to add one. The group editor **MUST** offer the property to group by, hiding empty groups, the order of the groups, showing and hiding each group, and showing every hidden group again. The property-visibility editor **MUST** list every property with a tick that shows or hides it in the view, and the title property's tick **MUST** stay set.
- **FR-017** (C3): Pressing a column's header **MUST** open its menu: Rename, Change type, Edit options and Edit relation where the type has them; Filter, Sort ascending, Sort descending, Group, Nest rows by this; Hide in view, Wrap text, Freeze up to column; Insert left, Insert right, Duplicate, Delete. An entry that does not apply **MUST NOT** be offered.
- **FR-018** (C3): A column **MUST** be movable by dragging its header and resizable by dragging its header's right border, which writes one width when it is let go and never one below the smallest width. The columns up to a frozen one **MUST** stay in sight when the table scrolls sideways.
- **FR-019** (C3): A `+` after the last header and the menu's Insert left and Insert right **MUST** ask a new property's name and then its type, and add it there. The types **MUST** be the nine of the definition (text, number, checkbox, date, date and time, time, selection, multiple selection and relation) and the concept's link to an item.
- **FR-020** (C3): A change of a property's type **MUST** convert, in the same step, every value that has a meaning in the new type, as the definition's table of conversions says, and **MUST NOT** discard a value that has none.
- **FR-021** (C3): Edit options **MUST** open a panel of the column's options in which each is renamed in place, given another colour, reordered by dragging and deleted, with a question before an option that rows use is deleted. An option's value **MUST** be drawn as a rounded tag in its option's colour, in the light and in the dark theme.
- **FR-022** (C3): A cell **MUST** be edited in place, over the cell, by the editor of its type. A selection and a multiple selection **MUST** open a list of the options with a search that has the focus, and typing a name that is no option and confirming **MUST** make that option and choose it, in one step.
- **FR-023** (C3): A `+ New` line **MUST** end the table and every group, and a row added from a group's line **MUST** get the value that puts it in that group. The table **MUST NOT** have a column of row numbers: its first column carries each row's handle and checkbox, and its header a checkbox that selects every row. While rows are selected a bar **MUST** say how many and offer to set one property for all of them, to delete them and to clear the selection. A row **MUST** be movable by dragging its handle, except in a view with a sort.
- **FR-024** (C3): A group's heading **MUST** carry a fold, its label, as a tag where the group is an option, its count, and controls that move it up, move it down and hide it. A view grouped by the parent relation **MUST** nest the rows under their parents to any depth, each parent with a fold in its title cell. What is folded and hidden **MUST** be kept with the view.
- **FR-025** (C3): Under the rows, and under every group, a line **MUST** show for each column its calculation and value, or offer to choose one from the calculations the definition gives its type.
- **FR-026** (C3): The keyboard **MUST** work as the definition says: the arrow keys move between cells, Enter starts and keeps an edit, Escape leaves it, Tab moves to the next cell, Shift+Enter adds a row under the cell's row, and Delete deletes the selected rows. Every drag **MUST** have a menu or a keyboard way to the same change.
- **FR-027** (C3): A relation **MUST** be made by choosing the knowledge table of the project whose rows it names, this table first, and whether a cell holds one row or any number, with nothing written before it is confirmed. Its cells **MUST** show each related row by its title, open that row's table with the row selected when it is pressed, and be edited in a list of the other table's rows that is searched by title and makes a row of a title that is not there. Making a row from a cell **MUST** be one step over both tables that one Undo takes back. Showing a relation on the other table, and the name it has there, are put off by the amendment of 2026-12-04; a file that holds that name (`backlinkName`) **MUST** keep it as written. Deleting rows that rows of other tables relate to **MUST** first say how many do.

**The look, and the rest**

- **FR-028** (C4): The table **MUST** keep the look the concept gives it today: its fonts, colours, spacing, icons, tags and tabs, in the light and in the dark theme. Every control this feature adds **MUST** be made of the parts the concept already draws its menus, panels, lists and chips with, and **MUST NOT** take a colour, a font or an icon from the VS Code host.
- **FR-029** (C4): The Toolbox and the Properties **MUST** stay as ways to add a row, a property and a view and to change what is selected, as every tool of the concept has them.
- **FR-030** (C5): Every gesture above **MUST** be one command and one step of Undo, as every change in the concept is, and a gesture that is refused **MUST** change nothing and say why. A table that is read-only **MUST** offer none of the controls that change it.
- **FR-031** (C5): The showcase **MUST** have the same table with the same functions, on its example data. Beside the knowledge table itself, the showcase **MUST** look and work as it does before this feature (spec 096 FR-002), and every existing check of it **MUST** keep passing or be changed for the table alone.
- **FR-032** (C5): Every other kind **MUST** stay as it is: a document whose tool is not enabled for real files opens as text.

### Key Entities

- **Knowledge table**: a document of the kind `adp/knowledge-designer`. An element of a level that is one file, `<name>.adp`, which holds what identifies it and its whole content.
- **Property**: a column of a table, with an id, a name and a type; a selection has options, each with an id, a name and a colour; a relation names a table and a limit. One property is the title.
- **Row**: an id and a value for each property that has one. A row is named, wherever it shows outside its table, by its value for the title property.
- **View**: a way of showing the table that is kept with it: which columns show, how wide, wrapped and in which order, the sorts, the filter, the grouping with what is folded and hidden, the frozen column and the calculations.
- **Relation**: a property whose values are rows of a knowledge table of the project, the same one or another.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Each of the four knowledge tables of the examples opens with the table tool in a real workspace, from its `.adp` file, and shows the rows, properties and views it shows in the showcase.
- **SC-002**: A change to one row, property or view is in the table's file within one second, differs from the file before in the line of that row, property or view alone, is still there after a restart, and git names only that file.
- **SC-003**: Two clones that each add a row and a property to one table merge with git itself without a conflict, and the table holds both, in ten of ten tries.
- **SC-004**: Every function of FR-012 to FR-027 is made by a test in a browser, in the showcase and in a real workspace, and after each the table holds what the Knowledge designer's definition says the gesture does.
- **SC-005**: A comparison of the table before and after this feature, on the same data and view, finds its fonts, colours, spacing, tags and tabs unchanged, and no style of the feature names a colour or a font the concept did not have.
- **SC-006**: A table of two thousand rows opens, scrolls and takes a change of a cell while the IDE goes on answering.
- **SC-007**: Every existing check of the showcase and of a real workspace passes after this feature, on Linux and on Windows.

## Out of Scope

- The JSON and XML forms of a knowledge file, DED's envelope, the registration FBL calls an `.adp`, and opening the same file in the VS Code host and in the concept. FR-005 keeps the names and their meaning the same so that a later feature can.
- Showing a relation on the other table: the choice in a new relation whether the other table shows it too and under which name, and the column the other table then shows. Put off by the amendment of 2026-12-04. A relation shows in its own table, to the same table or to another.
- Relations to a diagram, the "Linked from" list of a row and the links of spec 089 and spec 092. A link to an item of the project stays what the concept has today.
- The conversion of a file made before links, and the findings that only that form has.
- Any other tool of the concept. The mind map is spec 097.

## Assumptions

- "The document .adp file" is one file named for the table, `<name>.adp`, beside the other documents of its level, where a file `<name>.knowledge.yaml` is today. Peter chose this on the approval card, over a folder of the table's name with an `.adp` in it. The form of a project on disk then has two kinds of `.adp`: the settings of a folder (`.adp`), and a document that is an `.adp` file of its own name. FR-002 and FR-004 ask of the second what holds for the first: YAML, a line a thing, and merged by git line by line.
- "In yaml format" is read as the YAML every `.adp` of the concept is written in, one line a thing, which is what lets git merge it.
- "The functionalities from the VS Code host" are what its Knowledge designer does at version 0.2.5 of the extension: the definition, and specs 079 and 080. What that host has of the links of specs 089 and 092 is left out, as said above.
- "Keep the styling as is from the experimental hosting" is read as: the look stays the concept's and only the functions are taken. Where a function needs a control the concept does not have, it is drawn in the concept's look.
- The one-second and two-second numbers follow spec 096's; nothing has been measured for a table yet.
- The sentence about the VS Code host's functions is read as said of the knowledge designer alone, "the last one", and not of the mind map.

## Amendments

- **2026-12-04, Peter, in the project thread**, in answer to the card that asked "Show a relation on the other knowledge table the way the VS Code host does?" (he chose "Other"): "skip that for now." For this feature that is read as: a relation is built in its own table, to the same table or to another, with its cells, its picker, a row made from a cell and the parent relation; that the other table shows the relation too, and the name it has there, is put off until he asks for it. Changed by it: user story 5 and its independent test no longer name the other side, its acceptance scenario 2 is put off and scenario 1 confirms a table and a limit, FR-027 asks the choice of a table and a limit and one step over both tables for a row made from a cell alone, the key entity Property names a table and a limit, and Out of Scope names what is put off. No requirement is added or removed. A table's file that holds `backlinkName` keeps it as written, so that nothing is lost when the other side is built.
