# Quickstart: checking Scribbles on its `.adp` file

How to see that the feature works, end to end, once its tasks are done. Each scenario names the success criteria it shows. The commands are for PowerShell on Windows, in a clone of etalii.adp at `C:\git\adp\etalii.adp`; on macOS and Linux only the paths differ. The form of the file and its errors are in [contracts/scribbles-file.md](contracts/scribbles-file.md).

## What is needed

- Node.js 22 or newer, and git 2.38 or newer, on the `PATH`.
- A clone of etalii.adp.

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm ci
npm run check
```

## 1. A new person draws a first stroke (SC-001)

```powershell
node test/e2e/run.mjs "scribbles: first stroke"
node test/e2e/scribbles.mjs "first stroke"
```

- Each opens a level, adds "Scribbles" from the Toolbox, gives it a name and drags once over the surface: three actions, counted by the test, with no error in the page, no question and no setting on the way. The first does it in the showcase, the second in a real workspace on a clone.

By hand: `npm run workspace -- examples/atlas-platform`, sign in as the readme's "Login" row says, open the Toolbox on a level, double-click "Scribbles", type a name and drag over the surface.

## 2. A gesture is one line of one file (SC-002)

```powershell
node test/e2e/scribbles.mjs "one line"
```

- It draws a stroke, drops a shape, draws a line and types a label, and after each reads the file and asks git: the change is there within a second, `git status` names the document's file alone, and `git diff` shows one added line.
- It stops the program, starts it again, and finds every object. Undo takes each back, and the clone is as it was.

By hand, in the clone the program runs on, after a stroke:

```powershell
git status --short
git diff
```

`git status` names the document's `.adp` alone, and `git diff` shows one added line that begins with `- { id:` and ends with the stroke's `points`.

## 3. Two people merge without a conflict (SC-003)

```powershell
npm run test:merge
```

- Beside the levels and the table of the specs before it, it makes two clones that each add a stroke and a shape to one Scribbles document, merges one into the other with git itself ten times, and reads the document: no conflict, and all four objects are there. Two clones that each move the same object give the error that names the object and both lines.

## 4. Every function, in the showcase and on a clone (SC-004)

```powershell
node test/unit/run.mjs scribbles-file
node test/unit/run.mjs scribbles-geometry
node test/unit/run.mjs scribbles-routes
node test/unit/run.mjs scribbles-operations
node test/e2e/run.mjs "scribbles"
node test/e2e/scribbles.mjs
```

- The unit files hold the file to its contract (every example byte for byte, every refused file with its error, what a merge leaves), and the geometry, the routes and each gesture as a function from a drawing to a drawing.
- The two browser files run the same walk of gestures, one in the showcase and one on a clone: the zoom and the pan; the five pens, four stroke types, sizes and colours; select, move, scale and turn; the Properties of a selection; copy, cut, paste and duplicate; to the front and to the back; primitives by drag and by double click; lines of the four routes, attached and loose, with their ends; both erasers; labels, memos and the text of a shape and of a line; Undo and Redo of each. On the clone the file is read after each gesture.

One user story at a time:

```powershell
node test/e2e/scribbles.mjs "draw"
node test/e2e/scribbles.mjs "select"
node test/e2e/scribbles.mjs "primitive"
node test/e2e/scribbles.mjs "line"
node test/e2e/scribbles.mjs "eraser"
node test/e2e/scribbles.mjs "text"
```

## 5. A large document (SC-005)

```powershell
node test/unit/run.mjs scribbles-large
node test/unit/run.mjs real-scribbles
node test/e2e/scribbles.mjs "large"
```

- The first makes a document of five thousand objects with two hundred thousand points, reads it, changes one object, reads it again and writes it, and holds each to its limit; it prints the times.
- The second does the same through the program on a real folder: one added stroke is in the file within a second.
- The third opens that document on a clone, draws a stroke and moves a selection of a hundred objects, and holds that the stroke follows the pointer, that the page goes on answering while it does, and that the stroke is in the file within a second.

## 6. A primitive by its description alone (SC-006)

```powershell
node test/unit/run.mjs scribbles-primitives
```

- It adds a primitive that no file of the tool names, in the test itself, and offers, drops, colours, connects at its anchor points, writes and reads a shape of it. It also holds every primitive the tool has to the rules: at least forty in six groups, an anchor point on each side, a name that no other has.

## 7. The examples show everything (SC-007)

```powershell
node test/unit/run.mjs scribbles-examples
node test/e2e/run.mjs "scribbles: examples"
```

- The first lists what the tool offers (every pen type, stroke type, group of primitives, route, type of end, kind of text and font) and finds each in the three example documents.
- The second opens each of the three in the showcase without an error.

By hand: open <https://etalii.net/adp/experiment/hosting/>, and in the Atlas Platform project open "Platform sketch" and "Smart meter data flow"; in a new project made of the Smart Charging Strategy example open "Charging day".

## 8. Light and dark (SC-008)

```powershell
node test/unit/run.mjs scribbles-colours
node test/e2e/run.mjs "scribbles: themes"
```

- The first reads the colour tokens of both themes and holds that no colour of the palette is the colour of the surface in either. The second draws in the light theme, changes to the dark one and reads what each object is drawn in.

## 9. Everything else as it was (SC-009)

```powershell
npm run check
npm test
npm run test:workspace
node test/e2e/record.mjs dist test/out/after.json
node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json 20
```

- Every check passes. The last two walk the showcase and compare it with the record: the only differences are the three example documents and "Scribbles" among what can be added, each a line of `test/golden/allowed.json` that says why.
- On Windows the same commands are run once on Peter's computer, and the result is written into the feature's record.
