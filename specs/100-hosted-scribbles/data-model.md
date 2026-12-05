# Data Model: Scribbles, a Drawing Canvas of the Solution IDE Concept, Kept in Its `.adp` File

What this feature keeps, where, and what holds it together. The form of the file, key by key, is in [contracts/scribbles-file.md](contracts/scribbles-file.md); this page says what the things are and how they relate.

## What is kept, and where

| Thing | Where it is kept | Who writes it |
| --- | --- | --- |
| The entry of a document: its id and the name of its file | One line of the `.adp` of its level, `{ id, file: <name>.adp }` | The commands of the hierarchy: add, move, delete, and rename for the file's name |
| What identifies a document: its id, name, kind, icon and the colour of its icon | The first lines of its own file | The commands of the hierarchy: add, rename, icon, colour |
| Every object on the surface | One line each of its own file, under `objects:` | The Scribbles tool, one write a gesture |
| What a primitive is: its name, group, forms and anchor points | The tool's code, `src/tools/adp/knowledge-scribbles/tools-primitives-<group>.ts`. A shape names its primitive | Whoever adds a primitive |
| The zoom and the place the surface was left at | The window's own state, by the document's id | The view |
| What is selected, which way to work is chosen, and the pen type, stroke type, size and colour for what is drawn next | Nowhere beyond the window (FR-007) | Nobody |
| What was copied | The window's memory and the browser's local storage | Copy and Cut |

Nothing of a document is kept in a second file, in a `.user.adp` or in the folders the system has for a person's own (FR-002).

## The things

- **Scribbles document**: an element of a level of the kind `adp/knowledge-scribbles`. It has an id that no other element of the project has, a name, optionally an icon and a colour of its own, and any number of objects, none included.
- **Object**: one thing on the surface. It has an id that is its own within the document, a type, and a place in the order in which the objects lie over each other. It is a stroke, a shape, a connection line or a text.
- **Stroke**: an object drawn by hand. It has a box, a rotation, a pen type, a stroke type, a size, a colour, and its path: the places the pen was at, in the order they were drawn, counted from its box. A brush also has the width at each of them.
- **Shape**: an object made of one primitive. It has a box, a rotation, a fill, which can be none, the size, stroke type and colour of its line, and, where the person typed one, a text of its own.
- **Primitive**: a described drawing a shape is made of. It has an id, a name, a group, the size a shape of it is dropped at, forms, anchor points, and the part of its box a text is written in. It is not in the file.
- **Form**: one SVG form of a primitive, in a box of 100 by 100: a path, a rectangle, an ellipse, a line or a polygon. It says whether it takes the shape's fill, the shape's line as its fill, or no fill.
- **Anchor point**: a named place on a primitive, as parts of its box, with the direction a line leaves it in. Every primitive has at least one on each of its four sides (`top`, `right`, `bottom`, `left`), and may have more.
- **Connection line**: an object with a route, two ends, what is drawn at its begin and at its end, a thickness, a stroke type, a colour and, where the person typed one, a text of its own. A curve can have a bend.
- **End**: one of the two ends of a line: attached to an anchor point of a shape, with the place it last had, or loose at a place.
- **Text**: a label, which has a place and grows with what it says, or a memo, which has a box that what it says wraps in and a background that can be none. Both have a rotation, a font, a size, a weight, italic or not, an alignment and a colour.

## What an object has, by its type

| | Stroke | Shape | Line | Label | Memo |
| --- | --- | --- | --- | --- | --- |
| `id`, `type`, `order` | Yes | Yes | Yes | Yes | Yes |
| `x`, `y` | Yes | Yes | No: its ends | Yes | Yes |
| `width`, `height` | Yes: around its points | Yes | No | No: measured | Yes |
| `rotation` | Yes | Yes | No | Yes | Yes |
| Line: `size`, `dash`, `colour` | Yes | Yes | Yes | `colour` alone | `colour` alone |
| `fill` | No | Yes | No | No | Yes |
| Its own | `pen`, `points`, `widths` | `primitive` | `route`, `from`, `to`, `begin`, `end`, `bend` | `form`, `text` | `form`, `text` |
| Text keys | No | Its own text | Its own text | Yes | Yes |

## The lists a value comes from

| What | Values | Default |
| --- | --- | --- |
| Pen type | `pen`, `pencil`, `brush`, `marker`, `highlighter` | `pen` |
| Stroke type | `solid`, `dashed`, `dotted`, `dash-dot` | `solid` |
| Size offered | 1, 2, 3, 4, 6, 8, 12, 16, 24; any number from 0.5 to 64 is read | 2 |
| Colour | `ink`, `grey`, `red`, `orange`, `yellow`, `lime`, `green`, `teal`, `blue`, `purple`, `pink`, `brown`, or `"#rrggbb"` | `ink` |
| Route | `straight`, `curve`, `angled`, `rounded` | `straight` |
| Begin and end | `none`, `arrow`, `open-arrow`, `triangle`, `dot`, `diamond`, `bar` | `none` |
| Font | `sans`, `serif`, `mono`, `hand`, `rounded` | `sans` |
| Text size offered | 10, 12, 14, 16, 20, 24, 32, 48, 64; any number from 4 to 256 is read | 16 |
| Weight | `light`, `normal`, `semibold`, `bold` | `normal` |
| Alignment | `left`, `centre`, `right` | `left`; `centre` for a shape's and a line's own text |
| Size of the area eraser, on the screen | 8, 16, 24, 40, 64, 96 pixels | 24 |
| Group of primitives | `basic`, `arrows`, `flowchart`, `callouts`, `people`, `symbols` | |

The last two rows are the tool's and not in the file, beyond the group in a shape's `primitive`.

## How they relate

```text
level .adp ──{ id, file }──▶ document file (<name>.adp)
                              ├─ id, name, kind, icon, colour
                              └─ objects
                                   ├─ stroke ── points, widths
                                   ├─ shape ──── primitive ──▶ the tool's description: forms, anchor points
                                   ├─ line ───── from, to ──▶ a shape of this document, by id, and an anchor point of its primitive, by id
                                   └─ text
```

- A line names a shape by its id and an anchor point by its id. Nothing else in a document names another object.
- A shape names its primitive by `<group>/<id>`. Renaming a primitive's `name` changes no file; changing its `id` or its group would, and is not done.
- An object's place in the order is a number of its own. No object names the one under or over it.

## Rules that hold a document together

| Rule | Where it is held |
| --- | --- |
| The ids of the objects of a document differ | The operations make them; the reader gives two different lines with one id as an error that names the object |
| A stroke has at least one point, and its box is the smallest around its points | The operations; the reader refuses a stream that is none |
| A brush has as many widths as points | The operations; the reader refuses another count |
| A shape's primitive is one the tool has | The reader refuses another |
| An attached end names a shape of the document and an anchor point of its primitive | The reader reads another as loose where the end last was; the operations loosen the ends of a shape that is deleted, in the same step |
| A label or a memo says something | The operations remove one that is left empty |
| A box is never turned inside out, and never smaller than eight units a side after a scaling | The operations stop the scaling there |
| A new object lies over all others; a highlighter stroke under them | The operations give it its `order` |
| A gesture is one command | The view writes the document once a gesture |
| Nothing of one person is in the file | The writer writes the objects and nothing of the view |

## What changes in a file, by gesture

| Gesture | Lines of the document's file that differ |
| --- | --- |
| A stroke, a dropped primitive, a drawn line, a typed label or memo | One added |
| A move, a turn, a scaling, a change of look, an edited text | One changed for each selected object |
| A shape with attached lines is moved, turned or scaled | The shape's alone |
| A shape with attached lines is deleted | The shape's taken out; each attached line's changed, its end loose |
| The stroke eraser | One taken out for each stroke touched |
| The area eraser | For each stroke cut: its line changed, and one added for each further part; taken out where nothing is left |
| Paste, duplicate | One added for each copy |
| Cut, delete | One taken out for each object, and the lines whose ends come loose changed |
| To the front, to the back | One changed for each selected object |
| One step forward or backward | The selected objects' and those they passed |
| Rename, icon, colour of the document | The `name`, `icon` or `colour` line |
