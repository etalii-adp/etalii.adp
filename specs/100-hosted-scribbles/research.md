# Research: Scribbles, a Drawing Canvas of the Solution IDE Concept, Kept in Its `.adp` File

What had to be found out before the plan could be written, each with what was decided, why, and what was weighed against it. The paths are in `hosts/_experiments/hosted/` unless they say otherwise. The form of the file, key by key, is in [contracts/scribbles-file.md](contracts/scribbles-file.md); what the things are is in [data-model.md](data-model.md).

## R1. A second kind that is an `.adp` of its own

- **Found**: "a document that is an `.adp` of its own" means a knowledge table everywhere it is read. `readTable`, `writeTable` and `stampTable` of `src/storage/disk/table.ts` are called for every such file in `src/storage/stores/content.ts`, `src/storage/disk/project.ts`, `src/storage/backends/common/server/{project,starters,solution,files}.ts`, `workspace/hierarchy.ts` and `workspace/project.ts`. What identifies a document (`TableIdentity`: the header, id, name, kind, icon and colour) is read and stamped by the table's reader.
- **Decision**: `src/storage/disk/document.ts` reads and stamps what identifies a document that is an `.adp`, for every kind that is kept that way, and hands the rest of the file to the reader the kind names: `table.ts` for `adp/knowledge-designer`, `scribbles.ts` for `adp/knowledge-scribbles`. A kind says it is kept that way as it does today (`stored: '.adp'`); which reader is its, is a table of two rows in `document.ts`, by the name of the kind. The places above call `document.ts`. The table's reader keeps everything of the table and gives up the identity.
- **Why**: FR-002. The identity is the same for every such document, and a rename, an icon and a colour are commands of the hierarchy that must not know what the document holds.
- **Held**: no byte of a table's file changes. The unit tests that hold each example table to its contract byte for byte, and the walk of the showcase, are run before and after the move, and the move is a commit of its own.
- **Weighed**: a copy of the table's identity code in `scribbles.ts`. Two copies of what a rename stamps is where the two kinds would come apart.

## R2. What the file holds

- **Decision**: one YAML document in the rules of `project-format.md`, section 3. The keys that identify it first (`id`, `name`, `kind`, `icon`, `colour`), then `objects:`, a list in block style whose every entry is one line in flow style: one object, with everything of it. An object says `id`, `type` (`stroke`, `shape`, `line` or `text`) and `order`, then where it is, then how it is drawn, then what only its type has. A key that has its default is not written.
- **Why**: FR-003, FR-004 and FR-006. A line an object is what a union merge keeps whole, and what makes a change to one object one changed line.
- **Ids of objects**: ten characters of `0-9a-z`, made as the ids of elements are and cut to ten. They are their own within one document, where a document holds thousands of them in lines a person reads; ten characters of thirty-six are enough for two people who draw apart never to make the same one.
- **Numbers**: a place, a size and a point are written with at most one decimal, in their shortest form (`12`, `12.5`, `-3`), in the units of the drawing: one unit is one pixel at a zoom of 100%.
- **Weighed**: an SVG file. It is what a browser draws, and it is not a line an object, has no place for an attachment of a line to an anchor point, and a merge of it is a conflict. A stream as a text of its own (`"0,12.5 4.2,11"`): shorter by the spaces, and no longer YAML's own list of numbers, which FR-005 and the wish for typed objects ask for.

## R3. Which object lies over which

- **Decision**: every object has a whole number `order`; an object with a higher one lies over one with a lower one, and the id decides between two that have the same. A new object gets the highest there is and one; a highlighter stroke the lowest and one less. To the front and to the back give the selection numbers above the highest or under the lowest, keeping the order among themselves. One step forward or backward swaps numbers with the nearest object that lies over or under the selection, so the lines of the selection and of what it passed change, and no other.
- **Why**: FR-043 and FR-006. The order of the lines in the file cannot be it: a union merge puts the lines of two people in an order neither chose, and bringing an object to the front would move its line past all others, which reads as a deletion and an addition.
- **After a merge**: two people who each added an object have both given it the same number. The id decides, the same for everybody, and nothing is renumbered when the file is read.
- **Weighed**: numbers with decimals, so that a step forward changes one line. They grow a digit with every step between the same two objects, and a file a person reads should not hold `order: 12.0625`.

## R4. The box of an object, and its points

- **Decision**: a stroke, a shape and a memo have a box (`x`, `y`, `width`, `height`: the top left corner and the size before turning) and a `rotation` in degrees about the middle of the box, written when it is not 0. A stroke's points are in the units of the drawing, counted from the top left corner of its box. Moving a stroke changes `x` and `y`; turning it changes `rotation`; scaling it changes the box and writes the points anew, scaled. A label has `x`, `y` and a rotation and no size: its size is what its text measures where it is drawn. A connection line has no box: it is where its ends are.
- **Why**: FR-029: one way to move, scale and turn every type, alone and together. With points counted from the box a move leaves the stream as it is, which keeps the diff of a move short.
- **A turn of several objects** about the middle of their frame turns each about its own middle and moves each middle around the frame's. A scaling of several scales each box about the frame's middle; a turned object in a scaling that is not the same in both directions is scaled in its own directions by what the frame's scaling gives along them, so it stays a turned box and does not shear.
- **Weighed**: a matrix an object. It can shear, and no person repairs a matrix as text.

## R5. A stream of a stroke

- **Decision**: `points: [x, y, x, y, …]`, the places the pen was at, in the order they were drawn, each with at most one decimal. A brush has `widths: [w, w, …]` beside it, one number a point between 0.2 and 2 with one decimal: the width at that point as a part of the stroke's `size`. A stroke of one point is a dot.
- **Simplifying**: when the pointer is let go, the points the pointer gave are simplified with the algorithm of Ramer, Douglas and Peucker, with a tolerance of half a pixel at the zoom the stroke was drawn at, so a stroke drawn zoomed in keeps what was drawn there. Then they are rounded to a tenth. The stroke is drawn as a smooth curve through its points (quadratic curves through the middles between them), so what stays looks as it was drawn.
- **Why**: FR-005: no more points than the shape needs, no finer than a tenth. A pointer gives a point every few milliseconds; a stroke of a second is some hundred of them, of which a tenth to a third stay.
- **Weighed**: fitting Bézier curves through the points and keeping the curves. Fewer numbers, and no longer the places the pen was at, which is what Peter asks to be kept.

## R6. Reading and writing a large document

- **Found**: the content store holds a document as its whole text: a write sends the whole text, and `hold()` reads the whole text again after every write, in the showcase and in a real workspace. The program keeps fifty commands of history. A document of five thousand objects with two hundred thousand points is a text of about one and a half megabytes.
- **Decision**: the reader takes the file line by line. The identity lines are read as those of every `.adp`. A line of `objects:` in the form the writer writes is read by the reader itself: the streams (`points`, `widths`) are taken out as text and read as numbers without the `yaml` package, and what is left of the line, a short flow mapping, is read with it. The reader keeps the lines it read with what they read as, by the text of the line, for the documents that are open: a line that did not change is not read again, and gives the same object, by which the page knows it need not draw it again. A file in another layout of YAML, as one written by hand in block style, is read whole with the `yaml` package and is written in the contract's form at its next change.
- **Writing** is the same the other way: the line of an object that did not change is the line it was read from.
- **Measured in step 1**, on a generated document of five thousand objects with two hundred thousand points, and written into the record: how long the first read takes and how long a read after one changed line takes; and how long one stroke takes from the pointer being let go until the file holds it, through the program, with what fifty steps of history of that document keep in memory. The limits the tests hold are set from what is measured, with room for the machine of the Build workflow.
- **If the second measurement does not stay within the second of FR-038**: the document is too large to be sent whole on every stroke, and the storage would have to take the lines that changed. That is a change of the storage's contract, and is put to Peter as a choice before anything of it is built.
- **Why**: SC-005 and FR-038. The `yaml` package reads a megabyte of flow lists in the order of a second; the numbers of a stream need no YAML.

## R7. Drawing

- **Decision**: SVG, drawn through Preact templates as every tool of the concept is. The surface is one `<svg>` with one `<g>` that carries the zoom and the place, so a zoom or a pan changes one attribute. Each object is a template of its own that is drawn again only when its object is another one (R6 gives the same object for an unchanged line). The stroke that is being drawn is one `<path>` the gesture writes to directly, and a selection that is being moved, scaled or turned is drawn through one transform on a layer of its own; the document is drawn again once, when the pointer is let go and the gesture has become a command.
- **Sharpness**: a line width is in the units of the drawing and scales with the zoom, as on paper. The forms of a primitive are scaled to the box of the shape with their line kept at the shape's width (`vector-effect: non-scaling-stroke` within the shape), so a shape that is stretched keeps an even line (FR-017).
- **Pens**: a look is data: `pen` draws an even line with round ends; `pencil` a line of 0.6 of the size at 70% opacity; `brush` a filled outline whose width follows `widths`; `marker` a line of 2.5 times the size with round ends; `highlighter` a line of 4 times the size at 35% opacity with flat ends, behind what is there (R3). The sizes are 1, 2, 3, 4, 6, 8, 12, 16 and 24.
- **Stroke types**: `solid`, `dashed`, `dotted` and `dash-dot`, as dash patterns that are multiples of the width drawn, so a dotted wide line has round dots.
- **Weighed**: a `<canvas>` element. Faster for very many points, and it gives up what SVG gives for nothing: sharpness at every zoom, hit testing by the browser where it helps, a text that is a text, and tests that read what is drawn as elements.

## R8. The zoom and the pan

- **Found**: `src/ide/canvas.ts` holds the zoom around the pointer, the pace of the wheel, the pan by dragging and the controls (−, the percentage, +, Fit) inside the canvas of a level.
- **Decision**: what zooms and pans is moved out of the canvas of a level into functions both use: the zoom around a point, the limits, the wheel's pace and the template of the controls. The canvas of a level is unchanged by it, which the walk of the showcase holds. Scribbles adds what a surface one draws on needs: Space held while dragging, the middle button, and two fingers pan and zoom whatever is chosen (FR-008).
- **The view of a person** (the zoom and the place a document was left at) is kept with the window's own state, by the document's id, as it is for the levels a person gave a view of their own. It is not in the document's file (FR-007). A document that is opened for the first time shows everything in sight, as Fit does; an empty one shows at 100%.

## R9. A way to work, in the Toolbox and the Properties

- **Found**: an entry of the Toolbox is something that is added: by a double click, by Enter or by dragging it onto the document area. Nothing in it can be chosen and stay chosen.
- **Decision**: what the document area offers (`Offer`) can name a group of ways to work beside its groups of what is added: Select, the five pens, the two erasers, the four routes of a connection line, the label and the memo. A way is chosen by a click or Enter, is marked while it is chosen (`aria-pressed`), and is not dragged. The offer says which is chosen and is told when another is. The Toolbox of every other tool is as it was: it names no ways.
- **The Properties** show, with nothing selected, the sheet of the way that is chosen: for a pen its stroke type, size and colour; for the area eraser its size; for a line its route, ends, thickness, stroke type and colour; for a text its font, size, weight, italic, alignment and colour; for Select the document. With a selection they show what the selected objects have in common (FR-030).
- **The pointer** shows the way: a cross for a pen, a line and a shape; the circle of its size for the area eraser; a text caret for a text; the arrow for Select.
- **Keys**: `V` Select, `P` pen, `E` the stroke eraser, `L` a line, `T` a label, `[` and `]` the size of what is chosen, while the surface has the focus and nothing is typed.
- **Why**: FR-009: no bar of its own. Peter's rule for every tool of the concept.
- **Weighed**: a small bar on the surface, as most drawing programs have. It is what the rule forbids.

## R10. Primitives as descriptions

- **Decision**: a primitive is plain data: its `id`, `name`, `group`, the size it is dropped at, its `forms` (SVG forms in a box of 100 by 100: `path`, `rect`, `ellipse`, `line`, `polygon`, each saying whether it takes the shape's fill, its line, or neither), its `anchors` (each an `id`, a place as parts of the box, and the direction a line leaves it in) and the part of the box a text of the shape is written in. One file a group, `tools-primitives-<group>.ts`, each a list; `tools-primitives.ts` joins them and is what the tool reads. A shape names its primitive as `<group>/<id>`.
- **The six groups**, with at least forty-eight between them: basic shapes (rectangle, rounded rectangle, ellipse, triangle, diamond, pentagon, hexagon, star, parallelogram, trapezoid), arrows (right, left, up, down, both ways, chevron, bent, turning back), flowchart shapes (process, decision, terminator, data, document, database, manual input, predefined process, connector), callouts (speech, rounded speech, thought, cloud, banner, bracket), people and devices (person, group, laptop, phone, server, meter) and symbols (check, cross, plus, warning, light bulb, heart, lightning, gear, lock).
- **Why**: FR-019 and SC-006: adding a primitive is adding its description. A unit test adds one that no file names, in the test itself, and drops, colours, connects, writes and reads it.
- **Weighed**: one `.svg` file a primitive. A drawing program can make it; anchors and which form takes the fill then need a second file or attributes of our own in the SVG, and the build has to read them.

## R11. Connection lines

- **Decision**: a line has a `route`: `straight`, `curve` (one cubic Bézier curve whose handles leave each end in the direction of its anchor), `angled` (right angles) or `rounded` (right angles with rounded corners). An end is `{ object, anchor, x, y }` when it is attached and `{ x, y }` when it is loose. `begin` and `end` are each `none`, `arrow`, `open-arrow`, `triangle`, `dot`, `diamond` or `bar`, drawn as paths that scale with the thickness. A curve whose handle was dragged has `bend: [x, y]`, the place of the handle counted from the middle between its ends.
- **The place of an attached end** is worked out from its shape whenever the line is drawn. Its `x` and `y` are where it was when the line was last written, and are what the end is left at when the shape or the anchor is gone, as after a merge in which one person deleted the shape (the edge case of the specification). Moving a shape therefore changes the shape's line of the file alone.
- **Routing at right angles** leaves each end in the direction of its anchor for a short stretch and joins the two with at most three segments, with the middle one halfway. It does not route around other shapes.
- **Why**: FR-020 to FR-024, and FR-006: a shape that is moved by one person and a line to it that is recoloured by another merge without an error.
- **Weighed**: routing around shapes. It makes a line move when a shape that is not its own is moved, which a person does not expect on a whiteboard.

## R12. The erasers

- **Decision**: both work on the geometry of strokes, in Node as in the browser. The stroke eraser removes every stroke whose path, at its width, comes under the pointer during one drag. The area eraser is a circle of its size (8, 16, 24, 40, 64 or 96 pixels on the screen, so the same under the hand at every zoom); each stroke is cut where its path enters and leaves the circle along the drag. Of the parts that are left the first keeps the id of the stroke and the others get new ones; each keeps the look, the turn and the order of the stroke, and its own box. One drag is one command.
- **Why**: FR-025 to FR-027, and FR-006: a stroke of which the end is rubbed out is one changed line.
- **Weighed**: an eraser that draws in the colour of the surface. It erases nothing: the stroke is still there, in the file and under a selection.

## R13. Hits, the frame and its handles

- **Decision**: what is under the pointer is worked out from the geometry, the object that lies highest first: a stroke by the distance to its path, a shape by its box turned, with its forms where it has no fill, a line by the distance to its route, a text by its box. A selection shows one frame: for one object its box turned as the object is, for several the box around them all. It has eight handles for scaling (a corner keeps the proportions; Shift lets them go), one above it for turning (in steps of fifteen degrees with Shift), and for a line one at each end and one on a curve. A scaling stops at eight units a side and never turns an object inside out. The arrow keys move a selection by one unit, by ten with Shift.
- **Why**: FR-028 and FR-029, and tests in Node for what is under a point.

## R14. Texts

- **Decision**: a text object is a `label` or a `memo`. Both hold `text` (a line end as `\n`), `font`, `textSize`, `weight`, `italic`, `align` and `colour`; a memo has a box and a `fill`. The fonts are five names that each stand for a list of fonts of the person's system ending in a generic family: `sans`, `serif`, `mono`, `hand` and `rounded`. The sizes are 10, 12, 14, 16, 20, 24, 32, 48 and 64; the weights `light`, `normal`, `semibold` and `bold`. A shape and a line carry a text in the same keys.
- **Editing** is in place, in an element the browser edits (`contenteditable`, plain text only) that lies where the text is drawn, at the zoom and the turn of the object. While it is edited nothing is written; leaving it is one command.
- **A label's size** is measured where it is drawn and is not in the file: a font of the system differs between two computers, and a size in the file would differ with it. The operations take what measures a text from who calls them, so they are tested in Node with a fixed measure.
- **Why**: FR-032 to FR-035. FR-033 forbids a font from another site; the concept ships no font files, so a font is what the system has under a generic family.
- **Weighed**: shipping five font files with the concept. The same letters everywhere, at the price of some hundred kilobytes a font and a licence a font to vendor.

## R15. Copying and pasting

- **Decision**: Copy and Cut keep the lines of the selected objects, as the file would hold them, in the memory of the window and in the local storage of the browser, so a paste works in another tab of the same browser. Paste reads them as the reader reads a file, gives every object a new id, keeps the attachment of a line to a shape that was copied with it and makes an end loose whose shape was not, and puts the copies sixteen units right of and under what they are copies of, a step further with every paste, or about the middle of what is in sight in another document. Duplicate is a copy and a paste that leaves what was copied before as it was. The Edit menu gets Cut, Copy, Paste, Duplicate and Select All, each offered where what shows takes it, with Ctrl+X, Ctrl+C, Ctrl+V, Ctrl+D and Ctrl+A.
- **Why**: FR-042. The clipboard of the system asks the person for a permission in some browsers and is not there in a test's browser without one; what is copied here is read by Scribbles alone (pasting from outside is out of scope).
- **Weighed**: the clipboard of the system with a format of our own. It would let a paste reach another browser, which nobody asked for.

## R16. One gesture, one command

- **Decision**: every gesture is one function of `tools-operations.ts`, from a drawing to a drawing, with nothing of the page in it; the view calls it and writes the document once through the content store with the label the Edit menu shows ("Draw stroke", "Erase", "Move 3 objects"). Undo and Redo are the concept's: the showcase's history and the program's. A gesture that changes nothing (a click that selects, a move of no distance, to the front of what is at the front) writes nothing and is no step. A gesture that is refused, as on a read-only document, changes nothing and says why in the status bar, as every tool does.
- **Why**: FR-036 and the concept's rule that a template holds no state and a tool writes its document through the storage.

## R17. Colours

- **Found**: the concept draws eight colours as tokens that differ between the light and the dark theme (blue, green, red, yellow, purple, orange, teal, muted).
- **Decision**: the palette is twelve names: `ink` (the colour of text in the theme that shows), `grey`, `red`, `orange`, `yellow`, `lime`, `green`, `teal`, `blue`, `purple`, `pink` and `brown`. Eight are the tokens there are (`grey` is the muted one, `ink` the text's); `lime`, `pink` and `brown` are new tokens in `src/common/css/tokens.css`, each with a value for the dark and for the light theme. A colour is one of these names or a value `"#rrggbb"`, which is drawn as chosen in both themes. A fill can be `none`. A new document starts with `ink`.
- **Why**: FR-013 and SC-008. A test reads the tokens of both themes and holds that no palette colour is the colour of the surface in either.

## R18. The pointer

- **Decision**: Pointer Events for a mouse, a finger and a pen alike. The surface takes the pointer while a gesture lasts (`setPointerCapture`), so a stroke goes on when the pointer leaves the surface and ends where it was when the pointer is let go or lost. A stroke takes every place the browser has for the pointer between two frames (`getCoalescedEvents`), so a fast line is not a polygon. With two pointers down the surface zooms and pans and a stroke that had begun is given up. `touch-action: none` on the surface keeps the browser from scrolling it.
- **Why**: FR-010 and the edge cases of the pointer and of the touch screen.

## R19. The examples, and the showcase as it was

- **Decision**: three documents, written in step 8, when the tool is whole: "Platform sketch" in the Documentation of Atlas Platform (shapes of every group joined by lines of every route and end), "Smart meter data flow" in its Ingestion, where the meter readings come in (strokes of every pen and stroke type, memos, labels in every font, scribbles by hand), and "Charging day" in the Smart Charging Strategy example (a hand-drawn load curve with markers, highlights and callouts). The strokes are drawn by hand in the tool and kept as the file holds them. A unit test lists what the tool offers against what the three hold (SC-007).
- **Where one can be added**: a level says what it accepts. From step 1 the levels "Documentation" and "Ingestion" of Atlas Platform and "Explore" of Smart Charging Strategy accept a Scribbles document, so that the showcase and a clone have a level to add one to.
- **The showcase** gets three rows in the Explorer and three cards on the canvases of their levels. The walk's record differs there and nowhere else; each meant difference is a line of `test/golden/allowed.json` that says why. Until step 8 the walk is unchanged but for "Scribbles" among what can be added.
- **Why**: FR-037 and FR-041, and Peter's rule that the Atlas example stays the project the showcase opens with and looks the same.

## R20. The schema

- **Decision**: `tools-settings-schema.json` of the tool says what the file holds, object by object, as the knowledge table's does; the generated `tools-settings-all-schemas.json` takes it in. The reader is what refuses a file; the schema is what an editor of text checks it with, and a unit test holds the two to the same examples and the same refused files.
- **Why**: FR-007.

## R21. The row of views

- **Decision**: a Scribbles document offers Text and Diagram, in that order, Diagram being the one it opens in, as the documents of the concept that are kept as text have it and as Peter ordered the row for every document (the right-most is the most useful). Text shows the `.adp` file as it is; a change typed there is read when it is saved, and a file that cannot be read stays in Text with its error in the error panel.
- **Why**: FR-040 and FR-039.

## R22. How it is tested

- **Decision**: tests first, each seen failing before what it tests is built, and a test written for a bug seen failing against that bug. In Node: the file against its contract (byte for byte, every refused file with its error, what a merge leaves), the geometry, the routes, the operations and the primitives. In a browser: one walk of gestures, `test/e2e/scribbles-walk.mjs`, that the showcase's test and the clone's test both run, so that every function is made in both (SC-004) by the same steps; after each gesture on a clone the file is read and git is asked. The merge test of spec 096 gets a drawing that two clones each add to, ten times.
- **A new person** (SC-001): the walk begins as one would: the Toolbox, "Scribbles", a double click that opens it, a drag. It counts the actions and holds that no error, question or setting is met on the way.
- **On Windows**: the quickstart's commands are run once on Peter's computer in step 8 and written into the record (SC-009).
