# Feature Specification: Scribbles, a Drawing Canvas of the Solution IDE Concept, Kept in Its `.adp` File

**Feature Branch**: `features/100-hosted-scribbles`

**Created**: 2026-12-04

**Status**: Implemented on 2026-12-05, in etalii.adp #995 to #998 and #1000 to #1003. [record.md](record.md) has, phase by phase, what the tests found and how a person who is new starts, what shows each requirement, and what was run on Linux and on Windows: on both every scenario of the quickstart passed, and on Windows `npm test` passed as a whole at its first run. Approved by Peter on 2026-12-05 (decision card "Approve the Scribbles specification, so that I plan and build it?", option "Approve, plus copy, paste and order"), and amended by that choice: copying, pasting and duplicating objects and which object lies over which are part of it (see [Amendments](#amendments)); see [plan.md](plan.md) and [tasks.md](tasks.md)

**Input**: Peter, 2026-12-04: "create a new tool for a new .adp file document. The tool should be technically named "knowledge-scribbles", and mentioned to the user as "Scribbles". It should facilitate the following: It's a canvas, but people can draw on it. Use the default zoom/pan controls. All information is stored in the yaml file. The user should be able to draw with different pen type, stroke types and markers, be able to add a wide range of SVG based, grouped primitives from the toolbox (using drag and drop), be able to change the colors (also afterwards). Implement a wide range and make sure that you can easily extend it in the future. There are also a lot of connection lines like bezier curves, rectangular, rounded. And of course with controllable begin/end types, thickness color etc. Of course the primitives should have anchor points for the connection lines to attach to. The users should also have access to two types of eraser: stroke based and 'area' based (i.e. with an increasing size. Everything is stored as typed objects in in the yaml + as streams of vector coordinates. The user can also select, deselect of one and multiple items, and then move, rotate and/or scale them. Of course undo and redo using the existing patterns are also implemented as how users expect it. People should also be able to add texts in any form: labels, memos, font selection, size, thickness etc. Of course also editable. Create a few example files in the atlas project and atlas/smart meter examples for this that showcase all different tool capabilities, including scribbles."

## Context

The solution IDE concept (`hosts/_experiments/hosted/`) shows a level as a canvas of cards, arrows and notes, and has diagrams whose elements are of fixed types: a mind map has nodes, a Wardley map has components. Nothing in it lets a person simply draw: sketch an idea with a pen, put a few shapes beside it, join them with lines and write a word next to them, as on a whiteboard. Spec 096 calls the concept on the example data in the page **the showcase**, and the concept on a project in a repository on the person's computer **a real workspace**.

Peter asks for a new tool that is such a surface, and this feature is that tool. By ADP's terminology it is a diagram: its shapes are connected by lines that are drawn.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A new kind of document, `knowledge-scribbles` in the files and "Scribbles" to a person, that is one `.adp` file in YAML | FR-001 to FR-007 |
| C2 | A canvas with the zoom and pan every canvas of the concept has | FR-008, FR-009 |
| C3 | Drawing with pen types, stroke types and markers, in colours that can be changed afterwards | FR-010 to FR-014 |
| C4 | A wide range of primitives from the Toolbox by drag and drop, each a group of SVG forms, and easy to add to | FR-015 to FR-019 |
| C5 | Connection lines of several routes, with their begin, end, thickness and colour, attached to anchor points of the primitives | FR-020 to FR-024 |
| C6 | Two erasers: one that takes whole strokes, one that takes what is under it and has a size | FR-025 to FR-027 |
| C7 | Selecting one and several objects, and moving, rotating and scaling them | FR-028 to FR-031 |
| C8 | Texts: labels and memos, with a font, a size and a weight, and edited again | FR-032 to FR-035 |
| C9 | Undo and Redo as the concept has them | FR-036 |
| C10 | Examples in the Atlas Platform and the Smart Charging Strategy projects that show everything the tool can do | FR-037 |
| C11 | It works in the showcase and in a real workspace, and everything else stays as it is | FR-038 to FR-041 |
| C12 | Copying, pasting and duplicating objects, and bringing them to the front or the back (added with the approval) | FR-042, FR-043 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person draws, and what is drawn is kept in one `.adp` file (Priority: P1)

A person opens the Toolbox on a level and adds a Scribbles document. It opens as an empty surface with a pen chosen. They draw a few lines, choose a marker and another colour and underline one of them, then choose a dashed stroke and circle something. They zoom out with the wheel and press Fit, as on every canvas. In a real workspace git shows one new file, `<name>.adp`, and each stroke is one line of it: what it is, how it is drawn, and its points in the order they were drawn. They stop the program and start it again, and the drawing is there. A colleague drew on the same document on a branch; merging the branch with git itself gives a drawing with the strokes of both.

**Why this priority**: it is the tool: a surface a person can draw on, kept so that git can handle it. Everything else builds on it.

**Independent Test**: add a Scribbles document in the showcase and in a real workspace on a clone, draw with each pen type and stroke type, restart the program, and ask git what changed; then merge two clones that each drew a stroke.

**Acceptance Scenarios**:

1. **Given** a level that takes documents, **When** the person adds a Scribbles document from the Toolbox or the New menu, **Then** it is made as one file `<name>.adp`, shows under the name the person gave it with the label "Scribbles", and opens as an empty surface on which the next drag draws.
2. **Given** an open Scribbles document with a pen chosen, **When** the person drags over the surface, **Then** a stroke follows the pointer and stays when the pointer is let go, in the pen type, stroke type, width and colour that were chosen.
3. **Given** a stroke that was drawn in a real workspace, **When** a second passes, **Then** it is one added line in the document's file, git names that file alone, and no other line differs.
4. **Given** a drawing that was changed, **When** the program is restarted, **Then** the document shows every change.
5. **Given** two clones in which two people each drew on the same document, **When** one merges the other with git itself, **Then** the merge ends without a conflict and the document holds what both drew.
6. **Given** an open Scribbles document, **When** the person turns the wheel, presses the zoom controls or Fit, or drags the empty surface with Select chosen, **Then** the surface zooms and pans as a canvas of a level does.

---

### User Story 2 - Shapes from the Toolbox, joined by lines that stay attached (Priority: P1)

The Toolbox of a Scribbles document lists primitives in groups: basic shapes, arrows, flowchart shapes, callouts, people and devices, symbols. The person drags a rounded rectangle, a cylinder and a person onto the surface, each landing where it is dropped. They choose a connection line, press on the cylinder and let go on the rectangle: small points on the sides of both shapes show where a line can attach, and the line snaps to the nearest. They give the line an arrow at its end and a dot at its begin, make it thicker and green, and change its route from a curve to right angles with rounded corners. They move the rectangle, and the line follows.

**Why this priority**: shapes and the lines between them are what turns a sketch into something others can read, and it is the largest part of what Peter lists.

**Independent Test**: drop one primitive of every group, connect them with a line of every route, change every part of a line's look, and move, rotate and scale the shapes the lines are attached to.

**Acceptance Scenarios**:

1. **Given** an open Scribbles document, **When** the person looks at the Toolbox, **Then** it offers the primitives by group, each with its drawing and its name, and a search finds one by its name.
2. **Given** a primitive in the Toolbox, **When** the person drags it onto the surface, **Then** it is added where it is dropped, at the size it has at the zoom that shows, and is selected.
3. **Given** two shapes, **When** the person draws a connection line from one to the other, **Then** the anchor points of a shape show while the pointer is near it, and each end of the line attaches to the anchor point it is let go on.
4. **Given** a line attached to a shape, **When** the shape is moved, rotated or scaled, **Then** the end of the line stays on its anchor point and the line is routed again.
5. **Given** a line, **When** the person changes its route, its begin, its end, its thickness, its stroke type or its colour, **Then** the line shows the change at once and keeps what it is attached to.
6. **Given** a line with a loose end, **When** the person drags that end onto an anchor point, or an attached end away from its shape, **Then** the end attaches or comes loose.

---

### User Story 3 - Select one or several objects, and move, rotate, scale and recolour them (Priority: P1)

The person chooses Select in the Toolbox and clicks a stroke: it shows a frame with handles. They click two shapes with Shift held, and the frame is around all three. They drag the frame to move them, drag a corner to make them larger, and drag the handle above the frame to turn them. In the Properties they give all three another colour. They press Escape and nothing is selected. They select a shape with its text, copy it and paste it twice, and send one of the copies behind a stroke. Holding Shift they drag a frame over half of the drawing, which selects everything it touches, and press Delete.

**Why this priority**: a drawing that cannot be rearranged is thrown away at its first mistake. This is also where colours are changed afterwards.

**Independent Test**: select one object of every type and a mix of them, by click, by Shift and click, by a frame and by Select All, and move, rotate, scale, recolour, copy, paste, duplicate, reorder and delete each selection.

**Acceptance Scenarios**:

1. **Given** Select chosen, **When** the person clicks an object, **Then** it alone is selected and shows a frame with handles; a click with Shift or Ctrl held adds it to what is selected or takes it out.
2. **Given** Select chosen, **When** the person drags over the surface with Shift held, **Then** a frame is drawn and every object it touches is selected when it is let go.
3. **Given** a selection, **When** the person presses Escape or clicks the empty surface, **Then** nothing is selected.
4. **Given** a selection of one or several objects, **When** the person drags it, drags a handle of its frame, or drags its rotation handle, **Then** all of them move, scale or turn together, about the middle of the frame, and stay as they are let go.
5. **Given** a selection, **When** the person changes a colour, a width, a stroke type or a pen type in the Properties, **Then** every selected object that has that property takes it.
6. **Given** a selection, **When** the person presses Delete, **Then** the selected objects are removed, and a line that was attached to a removed shape keeps that end where it was, loose.
7. **Given** a selection, **When** the person copies or cuts it and pastes, in the same document or in another Scribbles document, or duplicates it, **Then** copies of the objects are added a little beside where they were, or in the middle of what is in sight in another document, and the copies are what is selected.
8. **Given** a selection, **When** the person brings it to the front, sends it to the back, or moves it one step forward or backward, **Then** it lies over or under the other objects accordingly, and still does after a restart.

---

### User Story 4 - Two erasers (Priority: P2)

The person chooses the stroke eraser and drags across three strokes: each stroke it touches is gone as a whole. They choose the area eraser, which shows as a circle of its size under the pointer, make it larger, and rub over the end of a long stroke: only what was under the circle is gone, and the rest of the stroke stays. Rubbing through the middle of a stroke leaves two strokes.

**Why this priority**: erasing is how a drawing by hand is corrected; selection and Delete already cover the need in a slower way.

**Independent Test**: erase with each eraser across strokes that cross, overlap and lie under shapes, at the smallest and the largest size, and take each erasing back.

**Acceptance Scenarios**:

1. **Given** the stroke eraser, **When** the person drags it over strokes, **Then** every stroke it touches is removed as a whole, and one Undo brings back all that one drag removed.
2. **Given** the area eraser, **When** the person drags it over strokes, **Then** only the parts under it are removed, what is left of a stroke stays as one or more strokes with the look it had, and one Undo brings back what one drag removed.
3. **Given** the area eraser, **When** the person makes it larger or smaller, in the Properties or with a key while erasing, **Then** the circle under the pointer shows the new size and that is what is erased from then on.
4. **Given** either eraser, **When** it passes over a shape, a connection line or a text, **Then** that object stays.

---

### User Story 5 - Texts: labels and memos (Priority: P2)

The person chooses a label, clicks beside a shape and types two words. They choose another font, make it larger and bold, and give it a colour. They choose a memo, drag a box, and type a few sentences, which wrap inside it. A week later they double-click the memo and change a sentence. They double-click a shape and type a word that stays in its middle, and do the same on a connection line.

**Why this priority**: a drawing explains itself once it carries words; a first version without them is still a drawing tool.

**Independent Test**: add a label and a memo, set every part of their look, edit both again, and give a shape and a line a text of their own.

**Acceptance Scenarios**:

1. **Given** a label chosen, **When** the person clicks the surface and types, **Then** the text shows where it was clicked, grows with what is typed, and stays when the person clicks elsewhere or presses Escape.
2. **Given** a memo chosen, **When** the person drags a box and types, **Then** the text wraps inside the box, and the box can be resized afterwards.
3. **Given** a text, **When** the person chooses a font, a size, a weight, italic, an alignment or a colour, **Then** the whole text shows it, also when it is chosen long after the text was typed.
4. **Given** a text, **When** the person double-clicks it, or presses Enter while it is selected, **Then** it is edited in place, with the caret where it was clicked.
5. **Given** a shape or a connection line, **When** the person double-clicks it and types, **Then** the text is kept with that object and moves with it.
6. **Given** a text that is edited, **When** the person leaves it empty, **Then** a label or a memo is removed, and a shape or a line stays without a text.

---

### User Story 6 - Examples that show what Scribbles can do (Priority: P3)

A person who opens the Atlas Platform example or the Smart Charging Strategy example finds Scribbles documents among the others. Opening them shows, between them, everything the tool can do: strokes of every pen type and stroke type, primitives of every group, lines of every route with different ends, labels and memos in several fonts, and plain scribbles by hand.

**Why this priority**: the examples are how a new person learns what the tool is for, and how the tests have something real to open; they come last because they need the whole tool.

**Independent Test**: open each example document in the showcase and in a real workspace and list what it holds against what the tool offers.

**Acceptance Scenarios**:

1. **Given** the showcase, **When** the person opens the Atlas Platform example, **Then** it holds at least two Scribbles documents, one of them about its smart meter data, and each opens without an error.
2. **Given** the Smart Charging Strategy example, **When** the person opens it, **Then** it holds at least one Scribbles document.
3. **Given** the example documents together, **When** what they hold is listed, **Then** every pen type, every stroke type, every group of primitives, every route and every kind of end of a line, a label, a memo and every font of the list is among it.

---

### Edge Cases

- A document's `.adp` file that is not YAML, holds a key it does not know, an object of a type or a primitive it does not know, or a stream of points that is no stream of numbers: the error spec 096 gives an `.adp` that cannot be read. The document is not drawn from a part of it, is not written, and is repaired as text.
- A merge with git that left the same object twice: read as one. Two different lines for one object, as when two people moved the same shape: an error that names the object, which a person repairs by taking one line out.
- A line whose end names an object or an anchor point that is gone: the end is loose, where the line last had it, and nothing is removed.
- A stroke the area eraser takes whole leaves nothing behind; a stroke it cuts in several places leaves as many strokes as there are parts.
- A click with a pen that does not move leaves a dot.
- The pointer leaves the surface, or the window loses the focus, while a stroke is drawn: the stroke ends where it was and is kept.
- A scale that would turn an object inside out, or make it smaller than can be picked up again, stops at a smallest size.
- A document that is read-only, as under a link or while an error disables its file: it shows, zooms and pans, and offers nothing that changes it.
- A document of five thousand objects with two hundred thousand points between them: drawing, selecting, zooming and panning must go on without the IDE stopping to answer.
- Two windows with the same document open: a change in one shows in the other, as spec 096 holds for every file.
- A touch screen and a pen: one finger or the pen draws while a pen is chosen, and two fingers zoom and pan.
- The light and the dark theme: a colour of the palette reads in both, and a drawing made in one is readable in the other.
- Paste with nothing copied from a Scribbles document does nothing. A connection line that is copied without the shape an end is attached to gets that end loose, where it was; one that is copied with its shapes is attached to the copies.
- An object that is already at the front or at the back: bringing it there again changes nothing and is no step of Undo.

## Requirements *(mandatory)*

### Functional Requirements

**The document and its file**

- **FR-001** (C1): The concept **MUST** have a kind of document that is named `adp/knowledge-scribbles` in the files of a project and "Scribbles" wherever a person reads it: in the Toolbox, the New menu, the Properties, the tab and the Explorer. It is a diagram, and **MUST** be offered wherever a mind map can be added.
- **FR-002** (C1): A Scribbles document **MUST** be kept whole in one file of its own, named for the document and ending in `.adp`, beside the other documents of its level, as a knowledge table is (`project-format.md`, section 11): what identifies it (its id, name, kind, icon and the colour of its icon) and everything that is drawn. No second file **MUST** hold any of it, in the showcase and in a real workspace alike.
- **FR-003** (C1): That file **MUST** be YAML as `project-format.md` has every `.adp`: readable and repairable as text, with every object on a line of its own.
- **FR-004** (C1): Everything on the surface **MUST** be an object of a type: a stroke, a shape, a connection line or a text. Each object **MUST** say its id, its type and what an object of that type has: where it is, how large and how far turned, how it is drawn, and for a shape which primitive it is, for a line what its ends are attached to, for a text what it says.
- **FR-005** (C1): A stroke **MUST** keep its path as a stream of coordinates in the order they were drawn, in that stroke's line. The coordinates **MUST** be in the units of the drawing, the same at every zoom, and **MUST** be kept no finer than a tenth of a unit, and with no more points than the shape of the stroke needs, so that a stroke is a line a person can still read and compare.
- **FR-006** (C1): A change to one object **MUST** change only its line, an added object **MUST** be one added line, and a document that was not changed **MUST** leave its file as it is. Two people who each add or change different objects of one document **MUST** be able to merge with git itself without a conflict, as spec 096 holds for every `.adp` (its FR-021).
- **FR-007** (C1): What a person sets for themselves alone **MUST NOT** be written to the document's file: the zoom and where the surface was left, what is selected, and which pen, eraser, colour and size are chosen for what is drawn next. The form of a project on disk (`project-format.md`) **MUST** say what a Scribbles document's `.adp` holds, and the schemas of the concept **MUST** check it.

**The canvas**

- **FR-008** (C2): A Scribbles document **MUST** show as a surface without an edge, with the zoom and pan a canvas of a level has: the wheel zooms around the pointer, the same controls zoom in and out, say the zoom and bring everything back in sight with Fit, and dragging the empty surface pans while Select is chosen. While a pen, an eraser or a shape is chosen a drag draws, and panning **MUST** stay at hand without leaving it: by holding Space while dragging, with the middle button, and with two fingers on a touch screen.
- **FR-009** (C2): The tool **MUST NOT** have a bar of its own. The ways to work on the surface (Select, the pens, the erasers, the connection lines, the texts and the primitives) **MUST** be offered in the Toolbox, and what is chosen for the next object and what the selected objects have **MUST** show and be changed in the Properties, as every tool of the concept has it. The way that is chosen **MUST** be marked, and the pointer **MUST** show which it is.

**Drawing**

- **FR-010** (C3): The person **MUST** be able to draw strokes by dragging, with a mouse, a finger and a pen. A stroke **MUST** follow the pointer while it is drawn and **MUST** stay as it was drawn.
- **FR-011** (C3): There **MUST** be at least five pen types, each with a look of its own: a pen with an even line, a pencil with a thin and softer line, a brush whose line is wider where it was drawn slower, a marker with a wide line and round ends, and a highlighter with a wide line that is seen through and lies behind what it marks.
- **FR-012** (C3): There **MUST** be at least four stroke types, solid, dashed, dotted and dash-dot, and a width from a range of at least eight steps. Each pen type **MUST** take each stroke type and width.
- **FR-013** (C3): A colour **MUST** be chosen from a palette of at least twelve named colours that read in the light and in the dark theme, among them one that is the colour of text in the theme that shows, or as any other colour by its value, which is drawn as chosen in both themes.
- **FR-014** (C3): The pen type, the stroke type, the width and the colour of a stroke **MUST** be changeable after it was drawn, for one stroke and for several at once.

**Primitives**

- **FR-015** (C4): The Toolbox of a Scribbles document **MUST** offer at least forty primitives in at least six groups: basic shapes, arrows, flowchart shapes, callouts, people and devices, and symbols. Each **MUST** show with its drawing and its name, and the Toolbox's search **MUST** find it by its name.
- **FR-016** (C4): A primitive **MUST** be added by dragging it from the Toolbox to where it is let go on the surface, and by a double click, which puts it in the middle of what is in sight, as the Toolbox of every tool does.
- **FR-017** (C4): A primitive **MUST** be a group of SVG forms that is drawn, moved, turned, scaled and coloured as one. A shape made of it **MUST** have a fill colour, which can be none, a line colour, a line width and a stroke type, each changeable afterwards, and **MUST** keep its sharpness at every zoom and size.
- **FR-018** (C4): Every primitive **MUST** have anchor points, at least one on each of its sides, that turn and scale with the shape.
- **FR-019** (C4): The primitives **MUST** be described in one place, each by its name, its group, its drawing and its anchor points. Adding a primitive, or a group of them, **MUST** need its description and nothing else: no change to how the tool draws, selects, connects or keeps shapes.

**Connection lines**

- **FR-020** (C5): A connection line **MUST** have one of at least four routes: straight, a curve (a Bézier curve), right angles, and right angles with rounded corners. The route **MUST** be changeable afterwards.
- **FR-021** (C5): Each end of a line **MUST** either be attached to an anchor point of a shape or be loose at a place on the surface. While a line is drawn or an end is dragged, the anchor points of the shape under the pointer **MUST** show, and the end **MUST** attach to the one it is let go on or nearest to.
- **FR-022** (C5): An attached end **MUST** stay on its anchor point when the shape is moved, turned or scaled, and the line **MUST** be routed again. The bend of a curve **MUST** be changeable by dragging a handle on the line.
- **FR-023** (C5): The begin and the end of a line **MUST** each have one of at least seven types, chosen apart from each other: none, an arrow, an open arrow, a triangle, a dot, a diamond and a bar. A line **MUST** have a thickness, a stroke type and a colour. All of these **MUST** be changeable afterwards, for one line and for several at once.
- **FR-024** (C5): Deleting a shape **MUST NOT** delete the lines attached to it: their ends become loose where they were.

**Erasers**

- **FR-025** (C6): The stroke eraser **MUST** remove, as a whole, every stroke it touches while it is dragged.
- **FR-026** (C6): The area eraser **MUST** remove only the parts of strokes that are under it while it is dragged, and what is left of a stroke **MUST** stay as one or more strokes with the look it had. It **MUST** have a size from a range of at least six steps, shown as a circle of that size under the pointer, that the person makes larger or smaller in the Properties and with a key while erasing.
- **FR-027** (C6): The erasers **MUST** work on strokes alone: a shape, a connection line and a text stay, and are removed by selecting and deleting them.

**Selecting, moving, rotating and scaling**

- **FR-028** (C7): With Select chosen, a click on an object **MUST** select it alone, a click with Shift or Ctrl held **MUST** add it to the selection or take it out, a drag with Shift held **MUST** draw a frame that selects every object it touches, and Select All **MUST** select every object. Escape and a click on the empty surface **MUST** select nothing.
- **FR-029** (C7): A selection of one or several objects, of any types, **MUST** show one frame with handles, and **MUST** be moved by dragging it and by the arrow keys, scaled by dragging a handle, with its proportions kept from a corner, and turned by dragging a rotation handle, in steps of fifteen degrees while Shift is held. All selected objects **MUST** move, scale and turn together.
- **FR-030** (C7): The Properties **MUST** show what the selected objects have in common and **MUST** change it for all of them: colours, widths, stroke types, pen types, routes, ends, and the font, size and weight of texts.
- **FR-031** (C7): Delete **MUST** remove the selected objects.

**Texts**

- **FR-032** (C8): A label **MUST** be added by clicking the surface and typing, and **MUST** grow with its text, over one or several lines. A memo **MUST** be added by dragging a box, **MUST** wrap its text inside the box, and **MUST** have a background colour that can be none.
- **FR-033** (C8): A text **MUST** have a font from a list of at least five (among them one without serifs, one with serifs, one with letters of one width and one that looks written by hand), a size, a weight from thin to bold in at least four steps, italic, an alignment and a colour. Each **MUST** be changeable afterwards. The fonts **MUST** be part of the concept or of the person's system: no font **MUST** be loaded from another site.
- **FR-034** (C8): A text **MUST** be edited again in place by a double click, or by Enter while it is selected. Escape and a click elsewhere **MUST** end the editing and keep the text. A label or a memo that is left empty **MUST** be removed.
- **FR-035** (C8): A shape and a connection line **MUST** be able to carry a text of their own, typed after a double click, that is kept with the object and moves, turns and scales with it.

**Copying, and the order of objects**

- **FR-042** (C12): A selection **MUST** be copied, cut and pasted by the keys a person knows for it and from the Edit menu, and duplicated in one step. What is pasted **MUST** be copies with ids of their own, of every type of object, with everything the objects have: their look, their texts, and the attachments of lines to shapes that were copied with them. Pasting **MUST** work within one document and from one Scribbles document to another, **MUST** put the copies a little beside what they are copies of, or in the middle of what is in sight where that is another document, and **MUST** leave the copies selected. Pasting again **MUST** add another set of copies, a step further.
- **FR-043** (C12): The objects **MUST** lie over each other in an order that is kept in the file. A new object **MUST** come to the front, except a highlighter stroke, which comes behind what is there. A selection **MUST** be brought to the front, sent to the back, and moved one step forward and one step backward, from the menu of the selection and by keys, and the objects of a selection **MUST** keep their order among themselves.

**Undo and Redo**

- **FR-036** (C9): Every gesture **MUST** be one command and one step of Undo, as every change in the concept is: a stroke, one drag of an eraser, a primitive that is dropped, a line that is drawn, a move, a turn, a scaling, a change of look for everything that is selected, a text that was typed or edited, a paste, a cut, a duplication, a change of order, and a deletion. Undo and Redo **MUST** be the ones the concept has, by their keys and in the Edit menu, in the showcase and in a real workspace, and a gesture that is refused **MUST** change nothing and say why.

**Examples**

- **FR-037** (C10): The Atlas Platform example **MUST** hold at least two Scribbles documents, one of them about its smart meter data, and the Smart Charging Strategy example at least one. Each **MUST** be a drawing that fits its project, and together they **MUST** hold every pen type, every stroke type, a primitive of every group, a line of every route, every type of end, a label, a memo, every font of the list, and strokes drawn by hand.

**In the showcase and in a real workspace, and the rest**

- **FR-038** (C11): The tool **MUST** work the same in the showcase and in a real workspace. In a real workspace a change **MUST** be in the file within a second of being made, and **MUST NOT** be lost when the person leaves the document, closes the tab or the window, or stops the program.
- **FR-039** (C11): Adding, renaming, moving and deleting a Scribbles document, a save over a file that changed meanwhile, a change made outside the IDE, which shows within two seconds, and a file that cannot be read, which is an error in the error panel that disables the document until it is repaired as text, **MUST** work as spec 096 holds for every file (its FR-016, FR-019, FR-020 and FR-024 to FR-026). A document **MUST NOT** be drawn from a file that could only partly be read.
- **FR-040** (C11): The row of views of a Scribbles document **MUST** offer its text, the `.adp` file as it is, beside the diagram, as the documents of the concept that are kept as text have it.
- **FR-041** (C11): Beside the new kind and its example documents, the showcase and a real workspace **MUST** look and work as they do before this feature, and every existing check **MUST** keep passing or be changed for the new documents alone.

### Key Entities

- **Scribbles document**: a document of the kind `adp/knowledge-scribbles`. An element of a level that is one file, `<name>.adp`, which holds what identifies it and every object on its surface.
- **Object**: one thing on the surface, with an id, a type, a place, a size, a rotation and a place in the order in which the objects lie over each other. It is a stroke, a shape, a connection line or a text.
- **Stroke**: an object drawn by hand: a pen type, a stroke type, a width, a colour, and its path as a stream of coordinates.
- **Primitive**: a described drawing a shape is made of: a name, a group, SVG forms and anchor points.
- **Shape**: an object that is one primitive, with a fill, a line and, where the person typed one, a text.
- **Anchor point**: a named place on a primitive that an end of a connection line attaches to.
- **Connection line**: an object with a route, two ends that are each attached to an anchor point of a shape or loose, a type for its begin and for its end, a thickness, a stroke type, a colour and, where the person typed one, a text.
- **Text**: a label, which grows with what it says, or a memo, which wraps what it says in a box: with a font, a size, a weight, an alignment and a colour.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person who is new adds a Scribbles document from the Toolbox and has drawn a first stroke with no more than three actions, without an error, a question or a setting on the way.
- **SC-002**: A stroke, a shape, a line and a text are each in the document's file within one second, as one added line, are still there after a restart, and git names only that file.
- **SC-003**: Two clones that each add a stroke and a shape to one document merge with git itself without a conflict, and the document holds both, in ten of ten tries.
- **SC-004**: Every function of FR-008 to FR-036, FR-042 and FR-043 is made by a test in a browser, in the showcase and in a real workspace, and after each the file holds what the gesture did.
- **SC-005**: In a document of five thousand objects with two hundred thousand points, a stroke follows the pointer, and a selection of a hundred objects moves with it, while the IDE goes on answering.
- **SC-006**: A primitive that is added by its description alone shows in the Toolbox, is dropped, coloured, connected at its anchor points, kept and read back, with no other change.
- **SC-007**: A check that lists what the tool offers (every pen type, stroke type, group of primitives, route, type of end, kind of text and font) finds each in the example documents.
- **SC-008**: A drawing made in the light theme is readable in the dark theme and the other way round: no object of a palette colour has the colour of the surface.
- **SC-009**: Every existing check of the showcase and of a real workspace passes after this feature, on Linux and on Windows.

## Out of Scope

- Pictures on the surface, and saving a drawing as an SVG, PNG or PDF file.
- The pressure and the tilt of a pen. A stroke is the places the pen was at; the brush takes its width from how fast it was drawn.
- Groups a person makes of objects; aligning and spreading objects; a grid and snapping to it; locking an object.
- Pasting what was copied outside a Scribbles document, such as a text or a picture from another program, and pasting objects into another program.
- Different looks inside one text, such as one bold word.
- Turning a stroke drawn by hand into a shape, and reading handwriting.
- Two people drawing in one document at the same moment. Each sees what the other drew once it is saved, as spec 096 holds for every file.
- Links from an object to an item of the project (specs 089 and 092), and Scribbles on the canvas of a level.
- A definition of Scribbles as a tool type of ADP (`definitions/`), and Scribbles in any other host.

## Assumptions

- "A new .adp file document" is one file named for the document, `<name>.adp`, beside the other documents of its level, as Peter chose for the knowledge table (spec 098). "Stored in the yaml file" is that file, in the YAML every `.adp` of the concept is written in, one line a thing, which is what lets git merge it.
- "Technically named knowledge-scribbles" is the kind `adp/knowledge-scribbles`, in the knowledge family with the mind map and the knowledge table.
- "Different pen type, stroke types and markers": pen types are kinds of pen, stroke types are solid, dashed and the like, and markers are marker pens, of which the marker and the highlighter are two. The begin and the end of a connection line are what the sentence about lines calls "begin/end types".
- "'Area' based (i.e. with an increasing size" is read as an eraser that takes what is under it and whose size the person can increase. An eraser that grows by itself the longer it is held is not built.
- "Everything is stored as typed objects in the yaml + as streams of vector coordinates" is read as: every object says its type, and a stroke keeps its points as a stream in its own line.
- "SVG based, grouped primitives" is read as primitives that are each a group of SVG forms, offered in groups. Groups that a person makes of objects are out of scope.
- "Use the default zoom/pan controls" is the zoom and pan of the canvas of a level. Dragging the empty surface therefore pans, and a selection frame is drawn with Shift held, as whiteboards that pan by dragging have it.
- "The existing patterns" for Undo and Redo are the concept's history: one command a gesture, Ctrl+Z, Ctrl+Y and the Edit menu.
- "Labels, memos, font selection, size, thickness": a label is a text that grows with what it says, a memo a text in a box, and thickness the weight of the letters.
- "The atlas project and atlas/smart meter examples" is read as the two example projects of the concept, Atlas Platform and Smart Charging Strategy, with one of the Atlas documents about its smart meter data.
- The numbers in the requirements (five pen types, forty primitives in six groups, twelve colours, seven types of end, five fonts, one second, five thousand objects) are proposals that say what "a wide range" and "a lot" are held to; nothing has been measured yet.

## Amendments

- **2026-12-05, Peter, on the approval card** ("Approve the Scribbles specification, so that I plan and build it?"): he chose "Approve, plus copy, paste and order", whose text was "As written, and also copy, paste, duplicate and bringing objects to the front or back, which I left out because you did not name them." Changed by it: C12 with FR-042 and FR-043 is added; user story 3 copies, pastes, duplicates and reorders, with its acceptance scenarios 7 and 8; two edge cases say what a paste with nothing copied and a line copied without its shape do; FR-036 names a paste, a cut, a duplication and a change of order as steps of Undo; SC-004 covers the two new requirements; an object has a place in the order; and "Out of Scope" no longer lists copying and the order of objects. Cut is read as part of copy and paste, since it is a copy and a deletion. Pasting what was copied outside a Scribbles document stays out of scope, and is said so.
