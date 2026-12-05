# Contract: the `.adp` file of a Scribbles document

What the file of a Scribbles document holds in the solution IDE concept (`hosts/_experiments/hosted/`), how a level names it, how it is written, how it is read after a merge, and which errors it gives. The key words **MUST**, **MUST NOT**, **SHOULD** and **MAY** are those of RFC 2119 and RFC 8174. `project-format.md` of the concept gets this as a section of its own, and is the one place it is said once the feature is built. The decisions behind it are in [research.md](../research.md).

## 1. The file, and how a level names it

- A Scribbles document is one file, `<name>.adp`, in the folder of its level, beside the other documents. `<name>` is made of the document's name as every file name of an element is (`project-format.md`, section 4), and **MUST NOT** be empty: a file named `.adp` is the settings of a folder.
- The `.adp` of the level enters the document as one line of `children` with its id and its file and nothing else, as it enters a knowledge table (`project-format.md`, section 11):

```yaml
children:
  - { id: 5v0e2a6k1m9q3s7u4w8y0b2d4, file: platform-sketch.adp }
```

- The document's name, kind, icon and the colour of its icon are in its own file. The `id` of the file **MUST** be the `id` of the entry.
- A file `<name>.adp` in the folder of a level that no entry names, that reads as a Scribbles document, and whose kind the level takes is an element of the level, after the entered ones.
- The root folder's `.gitattributes` **MUST** hold the line `*.adp text eol=lf merge=union`, as for every document that is an `.adp` of its own.
- Which reader reads a document that is an `.adp` of its own is said by the `kind` its file names. A file whose `kind` is not one that is kept that way is the error of section 8.

## 2. The document

A YAML 1.2 document, in UTF-8 without a byte order mark, with LF line endings, ending in one newline, as every `.adp`. Its keys, in the order they are written:

| Key | Holds | Written |
| --- | --- | --- |
| `id` | The document's id: a ShortGuid, 25 characters of `0-9a-z` | Always |
| `name` | The document's name, as the person gave it | Always |
| `kind` | `adp/knowledge-scribbles` with its version, as `adp/knowledge-scribbles@0.0.1` | Always |
| `icon` | An icon chosen in place of the icon of its kind | When chosen |
| `colour` | A colour chosen for its icon in place of the colour of its kind | When chosen |
| `objects` | The objects on the surface (sections 3 to 7), each one line | When it has any |

Every line of the file is whole by itself: a key with its value, the key `objects:`, or one object between braces, with everything of that object on its line. A text is written between double quotes, with a line end in it as `\n`. Lines of comment before the first key are kept when a program writes the file; a comment anywhere else is not.

```yaml
id: 5v0e2a6k1m9q3s7u4w8y0b2d4
name: "Platform sketch"
kind: adp/knowledge-scribbles@0.0.1
objects:
  - { id: k3x9p2aq7m, type: shape, order: 1, x: 80, y: 60, width: 160, height: 80, primitive: basic/rounded-rectangle, fill: blue, text: "Ingest" }
  - { id: 8hd2nq0c5t, type: shape, order: 2, x: 360, y: 52, width: 96, height: 112, primitive: flowchart/database, size: 3, dash: dashed, colour: teal }
  - { id: w4r7j1zb9e, type: line, order: 3, route: rounded, from: { object: k3x9p2aq7m, anchor: right, x: 240, y: 100 }, to: { object: 8hd2nq0c5t, anchor: left, x: 360, y: 108 }, begin: dot, end: arrow, colour: green }
  - { id: p0f6y3ua2s, type: stroke, order: 4, x: 92, y: 150, width: 131.5, height: 9.2, pen: marker, colour: yellow, points: [0, 4.1, 22.5, 0, 61, 9.2, 98.4, 2, 131.5, 5.5] }
  - { id: c5m8v1xk4g, type: text, order: 5, x: 300, y: 190, form: label, text: "every 15 minutes", font: hand, textSize: 20 }
```

## 3. What every object has

One line of `objects`. Its keys, in the order they are written; the keys of its type (sections 4 to 7) follow them.

| Key | Holds | Written |
| --- | --- | --- |
| `id` | The object's id: ten characters of `0-9a-z`, its own within the document | Always |
| `type` | `stroke`, `shape`, `line` or `text` | Always |
| `order` | A whole number, which may be negative. An object with a higher one lies over an object with a lower one; of two with the same number the one whose id sorts later lies over the other | Always |
| `x`, `y` | The top left corner of its box before turning, in the units of the drawing | For a stroke, a shape and a text |
| `width`, `height` | The size of its box, each 0 or more | For a stroke, a shape and a memo |
| `rotation` | How far it is turned about the middle of its box, in degrees clockwise, more than -180 and at most 180 | When it is not 0, for a stroke, a shape and a text |

- One unit of the drawing is one pixel at a zoom of 100%. A place, a size, a point and a rotation **MUST** be written with at most one decimal, in their shortest form: `12`, `12.5`, `-3`, never `12.0` or `1e2`.
- The order of the lines in the file says nothing: a reader **MUST** take which object lies over which from `order` and `id` alone.
- A **colour** is one of `ink`, `grey`, `red`, `orange`, `yellow`, `lime`, `green`, `teal`, `blue`, `purple`, `pink` and `brown`, or a value `"#rrggbb"` in lower case between double quotes. `ink` is the colour of text in the theme that shows. Where a key holds a fill it **MAY** also be `none`.
- A **stroke type** (`dash`) is `solid`, `dashed`, `dotted` or `dash-dot`.
- A **size** (`size`) is the width of a line in the units of the drawing: a number of at least 0.5 and at most 64.

## 4. A stroke

| Key | Holds | Default, not written |
| --- | --- | --- |
| `pen` | `pen`, `pencil`, `brush`, `marker` or `highlighter` | `pen` |
| `dash` | A stroke type | `solid` |
| `size` | A size | `2` |
| `colour` | A colour | `ink` |
| `points` | The places the pen was at, in the order they were drawn: a list of numbers `[x, y, x, y, …]`, counted from the top left corner of the box, each at least 0 and at most the box's width or height. An even count of at least two numbers | Always written |
| `widths` | For a brush: the width at each point as a part of `size`, a list of as many numbers as there are points, each at least 0.2 and at most 2 | A brush without it is drawn at `size` throughout; **MUST NOT** be written for another pen |

- `points` and `widths` are the streams of a stroke. A stream **MUST** be a list of numbers in flow style on the object's line and nothing else.
- A stroke of one point is a dot; its box has no width and no height.
- The box of a stroke is the smallest that holds its points.

## 5. A shape

| Key | Holds | Default, not written |
| --- | --- | --- |
| `primitive` | The primitive it is made of, as `<group>/<id>` (`basic/rounded-rectangle`) | Always written |
| `fill` | A colour, or `none` | `none` |
| `size` | The width of its line | `2` |
| `dash` | The stroke type of its line | `solid` |
| `colour` | The colour of its line | `ink` |
| The keys of a text of its own (section 7.1) | The text typed into it | No text |

- A primitive that the reader does not know is the error of section 8. What a primitive is, is not in the file: its forms and its anchor points are the tool's ([data-model.md](../data-model.md)).

## 6. A connection line

A line has no box: it is where its ends are.

| Key | Holds | Default, not written |
| --- | --- | --- |
| `route` | `straight`, `curve`, `angled` or `rounded` | `straight` |
| `from`, `to` | Its two ends. An end that is attached is `{ object: <id of a shape>, anchor: <id of an anchor point of its primitive>, x, y }`; an end that is loose is `{ x, y }` | Always written |
| `begin`, `end` | What is drawn at `from` and at `to`: `none`, `arrow`, `open-arrow`, `triangle`, `dot`, `diamond` or `bar` | `none` |
| `bend` | For a curve whose handle was moved: `[x, y]`, the place of the handle counted from the middle between the two ends | A curve without it leaves each end in the direction of its anchor |
| `size` | Its thickness | `2` |
| `dash` | Its stroke type | `solid` |
| `colour` | Its colour | `ink` |
| The keys of a text of its own (section 7.1) | The text typed onto it, drawn at the middle of its route | No text |

- The place of an attached end is worked out from its shape and its anchor point wherever the line is drawn. Its `x` and `y` are where the end was when the line was last written; a writer **MUST NOT** write a line anew because a shape it is attached to was moved, turned or scaled.
- An end that names an object that is not in the document, an object that is not a shape, or an anchor point its primitive does not have is read as loose at its `x` and `y`. It is no error, and the line is written with a loose end at its next change.
- A line **MUST NOT** be attached to itself or to another line.

## 7. A text

| Key | Holds | Default, not written |
| --- | --- | --- |
| `form` | `label`, which grows with what it says and has no `width` and `height`, or `memo`, which wraps what it says inside its box | `label` |
| `fill` | For a memo: the colour of its background, or `none` | `none`; **MUST NOT** be written for a label |
| The keys of section 7.1 | What it says and how | `text` is always written |

### 7.1 The keys of a text, also of a shape's and a line's own

| Key | Holds | Default, not written |
| --- | --- | --- |
| `text` | What it says, between double quotes, with a line end as `\n`. Never empty: an object without a text has no `text` | |
| `font` | `sans`, `serif`, `mono`, `hand` or `rounded` | `sans` |
| `textSize` | The height of its letters in the units of the drawing: a number of at least 4 and at most 256 | `16` |
| `weight` | `light`, `normal`, `semibold` or `bold` | `normal` |
| `italic` | `true` | Not italic |
| `align` | `left`, `centre` or `right` | `left` for a label and a memo, `centre` for a shape's and a line's own |
| `textColour` | For a shape's and a line's own text: its colour | `ink` |
| `colour` | For a label and a memo: the colour of the text | `ink` |

- For a shape and a line `font`, `textSize`, `weight`, `italic`, `align` and `textColour` **MUST NOT** be written without `text`.

## 8. Reading

- A reader **MUST** read the file whole or not at all: a document **MUST NOT** be drawn from a file of which a part could not be read.
- Each of these is the error "a document that is an `.adp` of its own that cannot be read" of `project-format.md`, section 9. It disables the file: its tool does not open it and nothing writes it, and it is repaired as text. The message names the line and what is wrong with it:
  - a file that is not YAML, or whose first keys are not those of section 2;
  - a key no table of this contract names, at the top or in an object;
  - an object without an `id`, a `type` or an `order`, or with a `type` that is not one of the four;
  - a key that an object of its type does not have, as `points` of a shape;
  - a value that is not what its key holds: a pen, a stroke type, a route, an end, a font, a weight or a colour that is not of its list, a number where a text belongs, a size outside its range;
  - a stream that is not a list of numbers, that has an odd count, or `widths` with another count than there are points;
  - a shape whose primitive the reader does not know;
  - a `kind` whose version is newer than the reader's.
- What a merge with git can leave, and how it is read:
  - **The same line twice**, as when both sides made the same change: read as one object. The file is written with one at its next change.
  - **Two different lines with one `id`**, as when two people moved the same shape: an error that names the object by its id and both lines. A person repairs it by taking one line out.
  - **Two objects with the same `order`**: no error; the id decides (section 3).
  - **The key `objects:` twice**: read as one list.
  - **A line attached to a shape that the other side deleted**: the end is loose (section 6).
- A file in another layout of YAML that holds what this contract says, as one written by hand in block style, **MUST** be read, and is written in the form of section 9 at its next change.

## 9. Writing

- A writer writes a document in one form, the form of this contract. A file in that form that is read and written again **MUST** be the same text, byte for byte, and a document that was not changed **MUST NOT** be written at all.
- A change differs from the file before in the lines of what changed alone: a changed object is its line written anew in its place, an added object is one line added after the last, a deleted object is its line taken out.
- A key is written only when the tables above say so, in their order: `id`, `type`, `order`, the box, `rotation`, then the keys of the type in the order of its table, with the streams last on a stroke's line.
- In flow style a mapping is `{ key: value, key: value }` and a list `[a, b, c]`, with one space after each comma and inside the braces, and none inside the brackets, as every `.adp` of the concept is written.
- What a person sets for themselves alone **MUST NOT** be written: the zoom and the place the surface was left at, what is selected, and what is chosen for the next object.
- A program that makes a Scribbles document writes the identity lines and no `objects`.
- Renaming a document changes its `name` line, the name of its file and the `file` of its entry in the level. Giving it an icon or a colour changes that line. Moving it moves its file and its entry. Deleting it deletes both.
