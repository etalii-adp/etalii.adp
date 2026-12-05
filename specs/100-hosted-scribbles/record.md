# Record: what was measured and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `hosts/_experiments/hosted/` unless it starts with `specs/`.

## 1. The two measurements of research R6 (T006, T010)

Both are on one generated document, the same in every run (`test/unit/large-drawing.ts`): five thousand strokes with two hundred thousand points between them. Its file is 2,937 kB, twice what research R6 reckoned. Measured on 5 December 2026 in a cloud container with 4 cores, Node.js 22.23.5 and git 2.43.0. The machine of the Build workflow is about 1.6 times slower: the table of two thousand rows of spec 098 is read there in 217 ms and written in 464 ms, and here in 133 ms and 289 ms.

### 1.1 Through the reader and the writer alone

`node test/unit/run.mjs scribbles-large`

| What | Measured | The limit the test holds |
| --- | --- | --- |
| The document written new | 175 ms | none |
| Read new, every line for the first time | 493 ms | 4,000 ms |
| Read again after one line was added | 12 ms | 400 ms |
| Written after one gesture, the first time after it was read | 77 ms | none |
| Written after one gesture, every time after that | 2.3 ms | 150 ms |
| Read back after that write | 13 ms | 400 ms |
| Read once more, every line read before (the fastest of three) | 9 ms | 40 ms |

An object whose line did not change is the same object after a read, which the test holds for three of them: the page need not draw it again.

### 1.2 Through the program, in a real folder

`node test/unit/run.mjs real-scribbles`, its last test. The document is a file of a project in a repository; a stroke is added fifty times, each as the tool's write of the whole document to the storage, which the program writes as one command.

| What | Measured | The limit the test holds |
| --- | --- | --- |
| The document opened, once its level is read | 47 ms | none |
| One added stroke, from the write of its tool until the file holds it and the page holds the file (the middle of fifty) | 180 ms | 500 ms |
| The slowest of the fifty | 231 ms | 1,000 ms |
| What fifty steps of history keep in memory | 144 MB | the document once a step |
| What their journals keep on disk | 144 MB | the document once a step |

**The write stays within the second of FR-038**, with room for a machine three times slower, so the document is sent whole on every stroke and the storage's contract stays as it is. The choice research R6 names is not needed.

**The history keeps the document once in memory and once on disk for every step**, as it does for every file: 144 MB each for fifty strokes on this document, and in proportion for a smaller one (a drawing of two hundred objects is about 100 kB, and fifty steps of it 5 MB). That is the program's history as spec 096 built it, and nothing of it was changed here.

### 1.3 In a browser, on a clone (T023)

`node test/e2e/scribbles.mjs "large:"`. The same document is a file of a clone that the program has open, and a stroke of sixty places is drawn on it with a mouse in a browser.

| What | Measured | The limit the test holds |
| --- | --- | --- |
| The drawing opened and drawn, from the double click | 750 ms | none |
| A place the pointer came to shows in the line that is being drawn (the slowest of sixty) | 41 ms | 250 ms |
| The longest time the page drew no frame while the stroke was drawn | 17 ms | 400 ms |
| The stroke is one added line of the file, from the moment it was let go | 193 ms | 1,000 ms |
| The document holds the stroke and nothing waits to be written | 330 ms | none |
| The longest time the page drew no frame after the stroke was let go | 100 ms | none |

**A stroke follows the pointer on the large document**, because the line that is being drawn is one path the gesture writes to and nothing else is drawn again meanwhile (research R18); the five thousand strokes are drawn again only where their object is another one.

### 1.4 A selection of a hundred objects, in a browser on a clone (T031)

`node test/e2e/scribbles.mjs "large selection"`. The same document, opened with Select chosen: a frame is drawn with Shift held over the middle of what is in sight, which selects 137 of the five thousand strokes, and the selection is dragged over forty places with a mouse.

| What | Measured | The limit the test holds |
| --- | --- | --- |
| The frame selects what it touches, from the moment it was let go | 99 ms | none |
| The selection shows where the pointer came to (the slowest of forty) | 95 ms | 250 ms |
| The longest time the page drew no frame while the selection moved | 67 ms | 400 ms |
| The move is the changed lines of the file, from the moment it was let go | 200 ms | 2,000 ms |
| The document holds the move and the layer of the selection is gone | 348 ms | none |
| The longest time the page drew no frame after it was let go | 83 ms | none |

**A selection of a hundred objects moves with the pointer on the large document** (SC-005), because what is moved is drawn on a layer of its own that the gesture places with one transform, and nothing else is drawn again meanwhile; when it is let go the 137 objects are drawn anew and no other, and their 137 lines are the lines of the file that changed. Undo makes the file the one it was, byte for byte.

## 2. What the measurements and the tests on disk found

Each was found by a test that was written first and seen failing, and each is held by that test now.

| Found | Where | What was done |
| --- | --- | --- |
| The program opens no file larger than 2 MB as text, and the document of SC-005 is 2.9 MB: in a real workspace it was an error and could not be opened | `workspace/text.ts` | A document that is an `.adp` of its own is read by its tool, and is read up to 16 MB; every other file is text up to 2 MB as before. `test/unit/real-files.test.ts`, and the measurement of 1.2. `project-format.md`, section 11, and `README.md` say it |
| A read of a file whose every line was read before wrote every object out again, to see that none is there twice: 80 ms a read, three reads a stroke, and with them a stroke took 380 ms and the slowest 700 ms | `src/storage/disk/scribbles.ts` | What two lines hold is written out only where an id is there twice. A read of a known file is 9 ms, and a stroke 180 ms. `test/unit/scribbles-large.test.ts` holds the read to 40 ms, which it failed at 59 ms |
| A new Scribbles document could not be added in a real workspace: what starts it was read as JSON, and the program answered with a fault | `src/storage/backends/_example/kept.ts` | The file of a Scribbles document is kept as it is, as that of a knowledge table. `test/unit/kept.test.ts` holds it for every kind that is an `.adp` of its own, and `test/unit/real-scribbles.test.ts` adds one |
| With that wait in place, the step of `test/e2e/tables.mjs` that adds a row to a table right after it was renamed failed four times of six, with the same refusal. The program reads a folder again when what watches it names a path, and when a command changed it. Where the watcher named the path the table had before its rename, the folder was read as it was by then, the table was found at its new path, and nobody was told that its file is another: the command's own reading, which names the new path, found nothing new. The page went on holding the file as it was before the rename | `workspace/project.ts` | An element there was that is found at another path is told as changed whichever of its paths was named. `test/unit/real-scribbles.test.ts` renames a drawing on disk and names the old path first, and failed before; the step of `tables.mjs` passed eight times of eight after |
| The warning of a `.gitattributes` without the line `*.adp text eol=lf merge=union` spoke of "one knowledge table" in a project that holds a drawing | `src/storage/disk/root-files.ts` | It says "one document that is a file of its own". `test/unit/real-scribbles.test.ts`, `test/unit/real-table.test.ts`, `test/unit/disk.test.ts` |
| In a real workspace a change that a tool makes right after an Undo was refused with "changed on disk since it was opened here. Nothing was written.", and was lost: the Undo is answered before the page read the file again, and the tool started from the document as it was before the Undo. It was there for every tool that writes a real file, since before this specification, and a stroke drawn right after an Undo would have been lost the same way. It showed as one failure in six runs of `test/e2e/tables.mjs`, whose step waited for what the page showed and not for what it held | `src/storage/stores/content.ts`, `src/ide/tools/shared.ts` | The storage of the page says when a document is settled (`settled`), which is when it is no longer on its way or being read again, and what changes a document waits for that at its turn. `test/unit/real-scribbles.test.ts` holds it for the storage, and failed with `settled` answering at once; `test/e2e/tables.mjs`, "right after an Undo", holds it in a browser, ten times, and failed three times of three without the wait |

## 3. Two people who draw in one document (SC-003)

`npm run test:merge`, on two clones of one repository, one set up as Git for Windows sets a clone up and one as the other systems do.

| What | Outcome |
| --- | --- |
| Each of the two adds a stroke and a shape to one Scribbles document, and one merges the other with git itself, ten times, each on what the try before left | 10 of 10 without a conflict; the drawing holds all four each time, its level still enters it, and written again it reads as the same |
| The same without the line `*.adp text eol=lf merge=union` of `.gitattributes` (`--without-union`) | 0 of 10: every merge ends in a conflict, which is what the line is for |
| Each of the two moves the same object | git keeps both lines, and the drawing is the error "The object "first00001" is there twice, on lines 5 and 6; take one of them out."; with one of the two lines taken out as text it is a drawing again |

## 4. How a person who is new starts, after phase 1

Walked in a browser, in the showcase and on a clone (`test/e2e/run.mjs`, `test/e2e/scribbles.mjs`).

| Step | What a person meets |
| --- | --- |
| Finding it | "Scribbles" is among what the Toolbox offers on the levels that accept it, with its icon, beside the mind map. Nothing has to be set up |
| Adding one | A double click on it adds "New scribbles" to the level and to the Explorer. No question is asked and no error shows; on a clone it is one new file and one line of the level |
| Opening it | It opens as an empty surface at 100%, with the bar that zooms at the bottom right and Text and Diagram in the row of views. No error, no warning, nothing to dismiss |
| Looking around | The wheel, the bar, a drag and two fingers do what they do on the canvas of a level, and the surface is where it was left when the person comes back |
| A drawing somebody else made | A file of a clone opens as its drawing, with everything in sight. One that cannot be read says why in the Problems, in words, and opens as text from its row |

**One hurdle, which is the plan's and ended with phase 2** (section 7): after phase 1 a person can add a Scribbles document and cannot draw on it yet. A drag on the empty surface moves it, which shows nothing, and no pen is offered. Nothing says so on the page. Phase 2 (pull request B) brings the pens, and with them the first thing a person does on a new document works.

## 5. Where phase 1 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 1; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T002 | `document.ts`, as a commit of its own | `identity.ts` and `document.ts`: the form of each kind imports what identifies a document, and `document.ts` imports the forms, so one file would import itself. It is part of the first commit of the form |
| T003 | The lists as constants the reader, the schema and the tool share | The form on disk imports types alone from a tool (`checks.mjs`), so it has the lists as its own, and a test holds them, the tool's and the schema's to be the same |
| T007 | `tools-reads.ts` names an object the tool does not draw yet | It does, asked by the page and by the program of what the form read, and not by the form itself: the form reads every type from the start |
| T008 | Tests in `stores.test.ts` and `write.test.ts` | `stores.test.ts` and `kept.test.ts`; nothing of `write.test.ts` concerns a document that is a file of its own |
| T009 | No limit on the size of a document | A document that is an `.adp` of its own is read up to 16 MB (section 2) |
| T011 | `zoom.ts` and `zoom.tsx` | `zoom.ts` alone: the template of the controls was `ZoomBar` in `ide/tools/shared.tsx` already, which the canvas of a level and a tool both use |
| T012 | Space held pans | With the pen of T019: only a way that draws needs it, and in phase 1 every drag on the surface pans |
| T013 | "A file written by hand" in the showcase's walk | On a clone. In the showcase the text of a tool's document is not typed in, so a hand-written drawing is seen there with the examples of T056 |
| T013, T017 | `tools-geometry.ts` new in phase 2 | New in phase 1, with what drawing a stroke needs; phase 2 adds to it |

## 6. What the tests of phase 2 found

Each was found by a test that was written first and seen failing, and each is held by that test now.

| Found | Where | What was done |
| --- | --- | --- |
| The curve through the places that Ramer, Douglas and Peucker keep cuts every corner: a stroke that turned sharply was drawn rounder than the pointer went, by more than the tolerance it was simplified with, so it did not stay as it was drawn (FR-011) | `src/tools/adp/knowledge-scribbles/tools-geometry.ts` | `traced` keeps, beside those places, one before and one after each turn the curve would leave by more than the tolerance, near enough to it that the curve passes within the tolerance. A line that turns gently keeps no more places than before. `test/unit/scribbles-geometry.test.ts` holds the curve to twice the tolerance of the pointer's line, and a gentle line to the places it had |
| The box of a brush stroke reckoned with its size, and not with the widest it is drawn: a click on the edge of a wide part of it marked nothing | `src/tools/adp/knowledge-scribbles/tools-geometry.ts` | The reach of a brush is its size times its widest width. `test/unit/scribbles-geometry.test.ts`, the stroke under a place |
| A highlighter drawn after strokes at 1 and 2 was put at -1 and not at 0: the place in the order was reckoned from 0 and not from the lowest there is | `src/tools/adp/knowledge-scribbles/tools-operations.ts` | The lowest there is and one less, the highest and one more, and 1 or -1 in a drawing without objects. `test/unit/scribbles-operations.test.ts` |
| A drawing that was opened brought the Properties up, with the sheet of the pen, in the place of whatever showed there: the Problems went out of sight the moment a drawing that had been repaired from them was a drawing again | `src/ide/open.ts`, `src/tools/adp/knowledge-scribbles/tools-view.ts` | A sheet nobody clicked for leaves the tool windows as they are (`inspect`, `asked`). `test/e2e/scribbles.mjs`, "cannot be read", which failed at its second file |
| A stroke that was let go was drawn twice for a moment: once as it waited to be written and once as the document held it, from the moment the document held it until the list of those that wait was brought up to date after the next frame. A highlighter was twice as dark for as long, and on the slower build machine the walk of a first stroke read the surface in that moment and found two strokes where one was drawn | `src/tools/adp/knowledge-scribbles/tools-view.tsx` | What is drawn leaves out a stroke that waits once the document holds it, in the same drawing of the page. `drawnOnce` in `test/e2e/scribbles-walk.mjs` watches every change of the surface in the walks `first stroke` and `draw`, of the showcase and of a clone, and fails where an object is drawn more than once at any moment; it failed on every run before the change |
| A page that was opened after the program was started again, or as a second window, stood at the sign-in in the tests: the person of a test is signed in for the tab alone | `test/e2e/scribbles.mjs` | The tests that open a second page sign the person in for the browser (`keep`). Nothing of the concept changed |

Seen failing on the change taken out, each for the reason it names: the line that is being drawn not written (`large`), the stroke not written (`first stroke`), the chosen way not marked (`ways`), another name for the command (`draw`, by what the history says), a stroke not ended when the window loses the focus and when the document is left (`unfinished`), and a highlighter put over everything (`real-scribbles.test.ts`).

## 7. How a person who is new starts, after phase 2

Walked in a browser, in the showcase and on a clone (`test/e2e/run.mjs`, `test/e2e/scribbles.mjs`, steps "first stroke", "ways" and "draw").

| Step | What a person meets |
| --- | --- |
| The first stroke | Three actions, which the walk counts: a double click on "Scribbles" in the Toolbox, a double click on the new document, a drag. The document opens with the pen chosen and the pointer as a cross, so the drag draws. No error, no question, no setting; on a clone the stroke is one line of the new file within a second |
| Another pen | The Toolbox names Select and the five pens with their icons, and marks the one that is chosen. A click chooses, as do Enter and Space, and `V` and `P` on the surface |
| What a pen draws with | The Properties show the chosen pen with its stroke type, its size and its colour, the twelve of the palette as swatches and a field for any other colour. A value that is no colour says how one is written |
| Changing a stroke afterwards | With Select a click marks a stroke, and the Properties change its pen type, stroke type, size and colour |
| Moving about while drawing | The wheel and the bar zoom as before; Space held, or the middle button, moves the surface; two fingers zoom and move it and draw nothing |
| A mistake | Undo takes back one stroke or one changed look, and the history says which: "Undid: Draw stroke" |
| A document that cannot be changed | No way to work is offered, the Toolbox says why ("Read-only on disk"), and a drag moves the surface |

**SC-001 is met with three actions**: add, open, drag. The quickstart and the task named "gives it a name" as the second; a new document is not opened by adding it, so the second action is the double click that opens it, and a name is not needed to draw. Both are corrected.

**One hurdle is left, and it is put to Peter as a choice** (5 December 2026): the Toolbox and the Properties are tool windows of one dock, so one of them shows at a time. A person who adds the document from the Toolbox draws at once and sees the pens, and has to bring the Properties up to choose a colour; a person who has the Properties up sees what the pen draws with, and has to bring the Toolbox up to choose a marker. The keys cover Select, the pen and the size. It is the concept's layout and not this tool's, and every tool that uses both tool windows has it.

## 8. Where phase 2 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 2; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T017 | The points simplified, the box, the width of a brush | And `traced`, which keeps a stroke as it was drawn (section 6), and `under`, the stroke that lies under a place, which the click of T020 needs |
| T019 | The gesture in `tools-view.ts`; a read-only document says why in the status bar | The gesture is in `tools-view.tsx`, where the surface is, and `tools-view.ts` writes the document. A read-only document says why in the Toolbox, as every tool does, and offers no way to work there; the status bar says nothing of a tool |
| T020 | The sheet in `hosted/src/ide/properties.ts` | The Properties get one control, a palette of swatches, and the tool says its sheet as every tool does (`tools-view.ts`). The ways and what a window has chosen are `tools-ways.ts`, a file of their own, so that they are tested without a page |
| T020, T022 | The look of a stroke changed afterwards, with selecting in phase 3 | A click with Select marks one stroke, with a frame around it, and its sheet changes its look. Phase 3 adds the frame with handles, several at once, moving and erasing |
| T021 | In `real-scribbles.test.ts` | There for the program's history, a second window and a line a terminal adds; by their keys, in the Edit menu, in the showcase's history and for a stroke that is left while it is drawn, in the walk (`scribbles-walk.mjs`, steps "draw" and "unfinished"), where a browser is |
| T022 | "names it and drags" | "opens it and drags" (section 7) |

## 9. What the tests of phase 3 found

| Found | Where | What was done |
| --- | --- | --- |
| An object that was removed left the ends of connection lines pointing at it: a file with a line to a shape that is not there, which the reader refuses | `src/tools/adp/knowledge-scribbles/tools-operations.ts` | `remove` loosens every end that was attached to what goes, where the end was. `test/unit/scribbles-operations.test.ts`, written for the round trip through the file, which failed first |
| The operations read and wrote the lines of the file themselves, which a page may not (`checks.mjs`): the build failed, and the showcase's tests then passed on the pages of the build before it | `src/tools/adp/knowledge-scribbles/tools-operations.ts`, `src/storage/index.ts` | What copies and pastes is handed the form of a line (`AsLines`), and the tool takes it from the storage's own entry. A build that fails leaves the pages that were there: `npm run check` says so, and a browser run is trusted only after a build that ended well |
| The check of an empty surface counted the frame that is drawn with Shift, which is there with no size until it is drawn | `test/e2e/scribbles-walk.mjs` | The check leaves the frame out and holds that it has no width |
| The second half of SC-005, "a selection of a hundred objects moves with it", was claimed by no task: the tasks that claim SC-005 draw a stroke | `specs/100-hosted-scribbles/tasks.md` | T031 claims it, with the measurement of section 1.4 |

The walk of selecting was written after the code and passed on it, in the showcase and on a clone, once its own places were right: a click it meant for the marker fell on the copy that lay over it, and a click it meant for the empty surface fell beside the surface of the smaller window of a clone. So it was seen failing on each change taken out, for the reason it names: the layer of what is moved not placed; a move not written, in the showcase and on a clone; a frame that replaces what is selected; a turn with Shift that is not in steps; no "Differs"; a second paste on the first; a paste into another document at the place of the original; another key for "to the front"; the commands of a drawing left in the Edit menu of a level; Shift and an arrow moving by one; a cut that does not copy; a paste that is not selected; the right button that does not select; Copy offered with nothing selected; and handles on a document that cannot be changed.

## 10. How a person who is new starts, after phase 3

Walked in a browser, in the showcase and on a clone (`test/e2e/scribbles-select-walk.mjs`, steps "select").

| Step | What a person meets |
| --- | --- |
| Selecting | Select is the first way in the Toolbox, and `V` chooses it. A click on a stroke shows a frame with handles around it, and the Properties show its look; a click beside everything takes the frame away |
| Several | Shift or Ctrl and a click add one or take it out, a drag with Shift held draws a frame, and Select All is in the Edit menu with `Ctrl+A`. The Properties say "2 objects", and "Differs" where they differ |
| Moving, scaling, turning | A drag moves, a handle scales and the round handle over the frame turns; the selection follows the pointer, and the history names each: "Undid: Move 2 objects" |
| Copying | Cut, Copy, Paste and Duplicate are in the Edit menu and in the menu of the right button, with the keys every program has for them. A copy lies a step beside the original, over everything, and is selected, so the next drag moves it |
| The order | The menu of the right button has Bring to Front, Bring Forward, Send to Back and Send Backward, each with its key |
| Deleting | Delete, and Delete in the menu of the right button |
| A document that cannot be changed | Select All and Copy work, the frame has no handles, and nothing changes it |

No error, question or setting is on the way. Three things a person has to know, of which the page says two:

- **A drag on the empty surface moves the surface, and a frame needs Shift**, as the specification has it (a whiteboard that pans by dragging). Nothing on the surface says so, so Select says it where the pointer rests on it in the Toolbox: "Click an object to select it, drag it to move it, and drag with Shift held to select with a frame".
- **The order is in the menu of the right button and by its keys**, and not in the Edit menu: the menu names the keys.
- **Select cannot be chosen on a document that cannot be changed**, because the Toolbox offers no way there. Select All chooses it, and a window that had Select chosen keeps it. Nobody is told so.

The hurdle of section 7 is as it was, and a selection meets it too: while the Toolbox shows, a click on a stroke selects it and the Toolbox stays, so the look of what is selected is in the Properties behind it until they are brought up; and with the Properties up the pens are behind them until the Toolbox is brought up or `P` is pressed. It waits for Peter's choice.

## 11. Where phase 3 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 3; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T026 | `remove` | And it loosens the ends of connection lines that were attached to what is removed (section 9) |
| T027 | `copied` and `paste` read and write the lines as the file holds them | They are handed the form of a line (`AsLines`: the lines of objects, and the objects of lines), so that the operations import nothing of the storage; the tool hands them the storage's own (`scribblesLines`, `scribblesObjects`) |
| T028 | Delete removes it, among the keys of the surface | Delete is a command of the Edit menu's kind (`ide/edits.ts`), answered where its keys are, and it is in the menu of a selection. While a selection is scaled it is drawn through one transform, so an object that is turned and scaled more one way than the other shows sheared until it is let go, when it is scaled in its own directions (research R4) |
| T029 | In `hosted/src/ide/properties.ts` | The Properties get "differs" on a control (`ide/properties.tsx`, `ide/types.ts`); the tool says the sheet of a selection as it says every sheet (`tools-view.ts`), from what the selected objects have in common (`sharedLook` in `tools-operations.ts`) |
| T030 | In `titlebar.ts` and `keys.ts` | And `ide/edits.ts` (new): what the document that shows takes of the commands, which the tool says while it is drawn and the document area clears with every other document. What was copied is `copied` in `src/storage/local.ts`. The keys of the order are `Ctrl+Shift+Up`, `Ctrl+Up`, `Ctrl+Down` and `Ctrl+Shift+Down` |
| T031 | "still so after a restart" | On a clone the program is stopped and started again; in the showcase the page is loaded again. It also moves a selection of a hundred objects on the large drawing (section 1.4, SC-005) and selects in a document that cannot be changed |
| T032 | The README | And the Toolbox says how Select is worked with (section 10) |

## 12. What the tests of phase 4 found

| Found | Where | What was done |
| --- | --- | --- |
| The lines of an arc, which a click on a shape with no fill is measured to, ended at a place with its two numbers taken for each other in a box that is not square | `src/tools/adp/knowledge-scribbles/tools-primitive.ts` | The numbers of an arc are scaled each by its own side. `test/unit/scribbles-primitives.test.ts`, on a box of 60 by 200, which failed first |
| The first object of a document that has none adds two lines to its file: the heading `objects:` and the object | `test/e2e/scribbles-shapes-walk.mjs` | The check of "one added line" on a clone allows the heading with the first object, and holds every later one to one line |
| The test that holds which files a tool's folder has named none of the eight of the primitives | `test/unit/tools.test.ts` | They are named there, with what they are |
| The tests that used a shape as "what the tool does not draw yet" no longer had one | `test/unit/reads.test.ts`, `test/unit/real-scribbles.test.ts`, `test/e2e/scribbles.mjs` | They use a connection line, which waits for phase 5, and a shape of a primitive nobody has is a case of its own |

Every rule was seen failing with its change taken out, for the reason it names. In Node: a shape that is not divided by the zoom; one placed by its corner; a fill that `setLook` does not take, and "none" that it does not; a shape that is not over all others; a shape with no fill that is clicked within its box, and a form filled with its line that is not; a form that takes the fill whatever its primitive says; a line that is scaled with the shape; and a shape of a primitive nobody has that is read. In a browser: a search that finds everything; a shape dropped beside where it was let go, and one that is larger at another zoom; a shape that is not selected afterwards; an entry without its drawing; a click within a shape with no fill that selects it; the row "Fill" and the field "Fill value" that change nothing; and a sheet that does not name the primitive.

## 13. How a person who is new starts, after phase 4

Walked in a browser, in the showcase and on a clone (`test/e2e/scribbles-shapes-walk.mjs`, steps "primitive").

| Step | What a person meets |
| --- | --- |
| Finding a shape | Under the pens the Toolbox shows six groups with 48 primitives, each with a small drawing of itself and its name, and over them a field "Search shapes". Typing "arrow" leaves the arrows; a word nothing is called says so: Nothing here is called "zzz" |
| Adding one | Dragging an entry shows it under the pointer, and the shape is where it is let go; a double click puts it in the middle of what is in sight. It is the same size on the screen at every zoom, so it is never a dot or larger than the window |
| What happens next | The shape is selected and Select is chosen, so a drag within its frame moves it, a handle scales it and the round handle turns it, as section 10 has it |
| Its look | The Properties are titled "Shape" with the name of the primitive, and have the stroke type, the size and the colour of its line, and "Fill": "No fill", the twelve of the palette, and a field for any other colour |
| A mistake | Undo takes back "Add shape", and each change of the shape |
| A document that cannot be changed | The primitives are shown and none can be dragged or added |

No error, question or setting is on the way. Three things a person has to know:

- **A shape with no fill is clicked on its line.** A shape that was just dropped is selected, so its frame is there to drag by; once something else is selected, a click within an unfilled shape reaches what lies in it, or the surface, as the research decided. A person who expects to pick a rectangle up by its middle finds nothing happening. Nothing on the page says so.
- **How an entry is added is said at the end of the list and where the pointer rests on an entry**, and the list of a Scribbles document is long. The drawing and the drag are what a person tries first, and both work.
- **The fill and the line are in the Properties, behind the Toolbox.** It is the hurdle of sections 7 and 10, and with shapes it is met at once: a shape is dropped from the Toolbox and filled in the Properties, and the next shape is in the Toolbox again. Peter answered the choice of 5 December 2026 with "Other" and asked what it is needed for; it is put to him again with that, and nothing of the layout changes until he says which.

## 14. Where phase 4 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 4; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T033 | `tools-primitives.ts` says what a primitive is and joins the groups | What a primitive is, is `tools-primitive.ts` (new): the list imports the file of every group, and the file of a group needs what a primitive is, so the two would import each other. `tools-primitives.ts` joins the groups and gives everything of `tools-primitive.ts` on. A group of its own is its id and name there and one line in the list |
| T034 | "with its line kept at the shape's width at every size" (research R10: `vector-effect: non-scaling-stroke`) | The forms are stretched to the box of the shape by their numbers (`stretched`), and no transform scales them: the line is the width of the shape at every size, and it scales with the zoom as every line of the drawing does, which `non-scaling-stroke` would not. While a selection is scaled it is drawn through one transform (research R4), so the line of a shape shows scaled until it is let go |
| T034 | "a shape is hit by its box, with its forms where it has no fill" | With no fill a shape is under a place where a line of its forms is, as wide as it is drawn, or within a form that is filled with the line colour (`outlined`, `onForms`); curves are measured as short lines |
| T035 | `addShape` adds a shape "and selected" | The operation answers the ids it added (`Added`), and the tool selects them, as it does for what is pasted: what is selected is of the window. A shape that is dropped says nothing of its look, so it is in ink with no fill until it is given one, and the history calls it "Add shape" |
| T036 | "the Toolbox's search finds one by its name" | The Toolbox had no search. Whatever draws the document area asks for one with what it offers (`search` of an offer), and Scribbles does; no other tool does, so the Toolbox of every other document is as it was. An entry brings its drawing the same way (`drawing`) |
| T037 | "connected at its anchor points once phase 5 has them" | The test holds that the primitive has an anchor on each side; that a line attaches to them is held in phase 5 |
| T038 | "a primitive of every group dragged" | And one added while the surface shows at another zoom, a click within and on the line of a shape with no fill, a fill by its value and a value that is no colour, a document that cannot be changed, and on a clone a shape written by hand |

## 15. What the tests of phase 5 found

| Found | Where | What was done |
| --- | --- | --- |
| After a line was drawn the anchor points of the shape it started on stayed shown, with the pointer over the shape it ended on | `src/tools/adp/knowledge-scribbles/tools-view.tsx` | What shows after a line is let go is of the shape the pointer is over. `test/e2e/scribbles-lines-walk.mjs`, which failed first |
| Where a selection was let go, the lines that follow it were drawn where they had been until the document said the change | `src/tools/adp/knowledge-scribbles/tools-view.tsx` | What is lifted keeps the lines that are drawn anew for as long as it is lifted. Found reading the change: the moment is one drawing of the page long, and no walk holds it |
| With the tool windows where pull request 999 put them, the Toolbox over the Properties, a window of 1280 by 800 showed the group Draw and nothing of Connect | `src/ide/css/notes.css` | The ways are two beside each other in a Toolbox that is 240 wide or more, so both groups are in sight together, and one a row in a narrower one |
| The walk pressed on the middle of the upper side of a selected shape to drag it, which is where the handle that scales it is | `test/e2e/scribbles-lines-walk.mjs` | The walk takes a shape beside its handles. The tool is right: a selected shape is moved by anywhere in its frame but its handles |
| An angled line between two anchor points that face each other at one height is one straight segment | `test/e2e/scribbles-lines-walk.mjs` | The route is right: research R11 asks for at most three segments. That an angled line has corners is held between shapes that are not beside each other |
| A line whose end or bend is dragged is not among the objects of the drawing until its file says the change: it shows as it would be, apart from them | `test/e2e/scribbles-lines-walk.mjs` | The walk reads the lines of the drawing by their id, and a line that is being changed where it shows meanwhile |
| The tests that used a connection line as "what the tool does not draw yet" no longer had one | `test/unit/reads.test.ts`, `test/unit/real-scribbles.test.ts`, `test/e2e/scribbles.mjs` | They use a text, which waits for phase 7 |
| The test that holds which files a tool's folder has did not name the routes | `test/unit/tools.test.ts` | `tools-routes.ts` is named there, with what it is |

Every rule was seen failing with its change taken out, for the reason it names. In Node: a shape that lies under another and takes the end; a removed shape that leaves its lines attached, and a loosened end that is where it was written and not where its anchor point was; a bend on a line that is no curve; two ends at one place that are a line; an attached end that is where it was written, which also fails the primitive that no file of the tool names; and a line that is drawn up to its end whatever is at it. In a browser: lines that do not follow a shape while it is dragged; anchor points that stay shown after a line; a bend counted from the first end; ends that are never on a shape; and a line that is selected once it is drawn.

## 16. How a person who is new starts, after phase 5

Walked in a browser, in the showcase and on a clone, the clone in a window of 1280 by 800 (`test/e2e/scribbles-lines-walk.mjs`, steps "line").

| Step | What a person meets |
| --- | --- |
| Finding a line | Under the group Draw the Toolbox has a group Connect with four ways, each with a small drawing of its route: Line, Curved line, Angled line and Rounded line. `L` chooses Line, and resting on it says what a drag does |
| Drawing one | With a line chosen the anchor points of the shape under the pointer show, and the one the end would be on is filled. A drag shows the line as it would be, and letting go anywhere on a shape puts the end on its nearest anchor point; beside every shape the end is loose. Nothing is to be aimed at |
| What happens next | The line stays chosen and nothing is selected, so the next line is drawn at once. Select, or `V`, is what a person chooses to change a line |
| Its look | With a line chosen the Properties are titled with the way, say "Draws next", and have what is at the begin and at the end, the stroke type, the size and the colour. A line that is drawn with a line way has an arrow at its end. A selected line has the same, its route, and whether it is between two anchor points, on a shape at one end or loose at both |
| Changing where it ends | A line that is selected alone has a handle at each end, and a curve one on its line. Dragging an end shows the anchor points again |
| Moving a shape | Its lines follow while it is dragged, turned and scaled |
| A mistake | Undo takes back "Draw line", "Reconnect line", "Bend line" and each change of a look |
| A document that cannot be changed | The Toolbox says why and none of the ways can be chosen, the lines as the pens (section 7); the lines it holds are drawn |

No error, question or setting is on the way. The hurdle of sections 7, 10 and 13, the Properties behind the Toolbox, is gone: Peter chose on 5 December 2026 that both show, laid out as a JetBrains IDE has its tool windows, and since pull request 999 the Toolbox is over the Properties on the right. Three things a person has to know:

- **A line way stays chosen.** After a line a click on a shape starts another line and does not select the shape. The pointer is a cross and the way is marked in the Toolbox, and nothing else says so.
- **An end on a shape is always on an anchor point.** A person who wants a line to end in the middle of a rectangle, or on a corner, gets the nearest of its four sides. A line that ends at any place ends beside every shape.
- **A shape with no fill is clicked on its line**, as section 13 has it, and a connection line as well: on its route, with a little room beside it.

## 17. Where phase 5 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 5; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T037 | "connected at its anchor points once phase 5 has them" | Held now, in the test of the primitive that no file of the tool names: an end let go on it is on its nearest anchor point, a line from there says so, and its route begins there after the shape is moved |
| T041 | The anchor points, `addLine`, `setEnd`, `setRoute`, `setEnds`, `setBend`, `remove` and `paste` | And two plain functions the gesture needed, in `tools-geometry.ts`: the end a place of the surface makes (`endOn`, with `shapeAt`), and the lines that are drawn anew while a selection is moved (`drawnAnew`). The whole box of a shape takes an end, also of a shape with no fill, where a click reaches through it: a line is let go on a shape, not on its outline |
| T042 | A line drawn "from where its ends are now" | The objects an end may be on are handed to what draws (`Among`), so the same code draws a line in the drawing, a line that shows as it would be, and a line that follows a shape that is dragged, each over the objects as they are meanwhile (`overlaid`) |
| T043 | "the four routes as ways of the Toolbox" | In a group of their own, "Connect", under "Draw". A line that is drawn has an arrow at its end, as the look a line way starts with; the default of the file's form stays none, so a line that says nothing of its end has none |
| T043 | "a selected line has a handle at each end" | A line that is selected alone has those, and no handles to scale or turn it: its frame would be two more handles on each end. Several lines, or a line with other objects, are framed, scaled and turned as every selection |
| T043 | Not named | The lines on a shape follow it while it is dragged, scaled or turned, not once it is let go: they are drawn anew over the selection as it is meanwhile. The history calls the gestures "Draw line", "Reconnect line" and "Bend line" |
| T043 | Not named | The ways of the Toolbox are two beside each other (`src/ide/css/notes.css`), for what section 15 found. Only a Scribbles document has ways |
| T044 | "a line of every route between two shapes" | Three shapes, so that an angled and a rounded line have corners; and two lines changed at once, the look a line way draws with next, and on a clone a line written by hand. The walk of the lines is a file of its own, `test/e2e/scribbles-lines-walk.mjs` |
| T044 | "one clone moves a shape and the other recolours a line attached to it, and the merge reads without an error" | And the merged document has both: the shape where it was moved to and the line in its colour, on that shape |

## 18. What the tests of phase 6 found

| Found | Where | What was done |
| --- | --- | --- |
| A path that comes back over what it took gave two stretches of a stroke that lie over each other, and so a part that is none | `src/tools/adp/knowledge-scribbles/tools-geometry.ts` | The stretches under the circle are joined before the stroke is cut. `test/unit/scribbles-geometry.test.ts`, which failed first |
| A circle that only touches a stroke, in its middle, cut it in two parts that meet | `src/tools/adp/knowledge-scribbles/tools-geometry.ts` | A stretch of no length is no stretch: a stroke that is only touched is as it was |
| A drag that is no path, or a circle of no size, was not held for the stroke eraser | `test/unit/scribbles-operations.test.ts` | Held: the drawing is the one it was |
| The walk read which strokes show faint from the text of the rule that makes them so, where an id that starts with a digit is written otherwise | `test/e2e/scribbles-erasers-walk.mjs` | The walk reads how each object shows, which is what a person sees. The page is right |
| The walk expected the further parts of a stroke over everything, and in the order they lie along the stroke | `test/e2e/scribbles-erasers-walk.mjs` | The tool is right: a part has the place in the order of its stroke, so it lies where its stroke lay among the others, and the lines the file gains are in the order the parts were cut off, which is what one drag changes least |
| With the erasers the group Draw is four rows of ways, and in a window of 1280 by 800 with a tool window open at the bottom the Toolbox shows the title of Connect and none of its ways | `README.md`, section 19 | Said, and not changed: the ways keep their names. What section 15 says of both groups in sight together holds for a Toolbox that is higher than 250 pixels |

Every rule was seen failing with its change taken out, for the reason it names. In Node: a stroke that counts as a line of no width, for what the circle touches and for where it is cut; a circle that counts only where a stretch of its way begins and ends, and not between; a stroke that is turned and is measured as if it were not; stretches that are not joined; a leftover shorter than a tenth that is kept; a cut of a brush with the width of the point before it, and a part of a turned stroke that lies where it lay before the turn; the stroke eraser taking a shape; a drag that is no path erasing, and a drag over nothing giving another drawing; every part with a new id, and a new id that another part has; a part without the turn or without the look of its stroke; and further parts that are not after the other objects. In a browser: strokes the eraser came over that do not show faint; what an eraser took so far not shown until it is let go; another size in the middle of a drag that is not written as it was dragged; Escape that does not give a drag up; and a circle that does not follow the pointer.

## 19. How a person who is new starts, after phase 6

Walked in a browser, in the showcase and on a clone, the clone in a window of 1280 by 800 (`test/e2e/scribbles-erasers-walk.mjs`, steps "eraser").

| Step | What a person meets |
| --- | --- |
| Finding an eraser | The group Draw of the Toolbox ends with two ways, each with a drawing of an eraser: Stroke eraser and Area eraser. `E` chooses the stroke eraser, and resting on either says what a drag does, and for the area eraser that `[` and `]` change its circle |
| What it will take | The pointer is a circle, as large as what the eraser reaches. With the stroke eraser every stroke the circle came over shows faint while the button is down; with the area eraser what is under the circle is gone as it is dragged |
| How large | The Properties are titled "Area eraser", say "Erases next" and have one row, Size, from 8 px to 96 px. The stroke eraser has nothing to choose, and the Properties show the document with it |
| What stays | A shape, a connection line and, once there are texts, a text: an eraser goes over them and they are as they were. Select and Delete take them out |
| A mistake | Undo takes back "Erase", one drag at a time, and Escape gives up a drag that is not let go yet |
| A document that cannot be changed | The Toolbox says why and none of the ways can be chosen, the erasers as the pens (section 7) |

No error, question or setting is on the way. Three things a person has to know:

- **An eraser takes strokes alone.** A person who drags the area eraser over a rectangle sees nothing happen, and nothing says why. The names of the ways and what they say where the pointer rests are the only hint.
- **The eraser stays chosen**, as a pen and a line do: after erasing, a drag erases again. The circle in place of the pointer says so.
- **In a low window the ways of Connect are under the fold.** With the erasers the group Draw is four rows, and a Toolbox of about 250 pixels shows it and the title of Connect; the lines are one scroll away, or the key `L`.

## 20. Where phase 6 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 6; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T046 | "whether the path of a stroke, at its width and turned as it is, comes under a circle"; "the parts of a stroke that are left" | `rubbed` and `left` in `tools-geometry.ts`. A stroke counts as wide as it is drawn for both: the circle takes what is within its radius and half the width of the stroke, a brush as wide as at the wider end of a stretch, so that what a person sees under the circle is what goes. Research R12 says "where its path enters and leaves the circle" for the cut, which reads as the line through the points; with a wide marker that would leave a rim of the stroke under the circle. A leftover shorter than a tenth of a unit is no part, and a part of a turned stroke is turned about its own middle, so its box is placed anew |
| T046 | Not named | The cut is measured on the straight line between the points of a stroke, and a part is drawn as the smooth curve through its own points: beside a cut the curve of a part may differ a little from the stroke it was |
| T047 | "the first keeps the id of the stroke and the others get new ones" | And where they are: the first part is the stroke on its line of the file, and each further part is a line added at the end of the file, with the place in the order of its stroke. A stroke that is cut in its middle is so one changed line and one added line, and it lies where it lay among the other objects |
| T048 | "in `scribbles/tools-view.ts`" | The ways and how large the circle is are in `tools-ways.ts`, the gesture and the circle in `tools-view.tsx`, the sheet of the Properties in `tools-view.ts`, and the two drawings of the ways in `src/common/icons.ts` |
| T048 | "the area eraser shows as a circle of its size under the pointer" | Both erasers do: the stroke eraser as the smallest circle, 8 pixels, which is what it reaches. The pointer itself is not shown over the surface with an eraser |
| T048 | "what one drag removed is one command" | A drag is kept as the stretches it was dragged at each size, and the document is written once from them when it is let go; meanwhile the page shows what is left, worked out for the newest stretch alone. A drag that took nothing is no command, and Escape gives a drag up |
| T049 | "both over a shape, a line and a text, which stay" | In a browser over a shape and a line: a text cannot be made in the page before phase 7, and a document with one is not drawn until then. That a label and a memo stay is held in Node (`test/unit/scribbles-operations.test.ts`), and the walk of phase 7 goes over one |
| T049 | "through its middle, which leaves two, at the smallest and the largest size" | And one drag that cuts one stroke in two places with another size in between, which leaves three; a stroke that is wholly under the circle; a click and a drag beside every stroke; and a drag given up with Escape. The walk of the erasers is a file of its own, `test/e2e/scribbles-erasers-walk.mjs` |

## 21. What the tests of phase 7 found

| Found | Where | What was done |
| --- | --- | --- |
| A label has no size in its file, and everything that clicks, frames, scales and turns asks the box of an object: a label was a point | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`, `tools-view.tsx` | The page hands what measures a text (`measure` in `tools-objects.tsx`), and the objects a window works on are the document's with each label at the size it measures (`sizedBy`), in memory alone. `test/unit/scribbles-geometry.test.ts`, which failed first |
| A turned label that says more, or is written larger, grew about the middle of its box, so its first line went elsewhere on the surface | `src/tools/adp/knowledge-scribbles/tools-operations.ts` | A label that is turned keeps the corner its first line starts at (`cornered`). `test/unit/scribbles-operations.test.ts`, which failed first |
| A memo that was written larger, or made narrower, held less than it says: only typing made its box higher | `src/tools/adp/knowledge-scribbles/tools-operations.ts` | A memo is as high as what it says needs after every change of its text, its look and its box, and is not made lower (`holding`). Failed first |
| A double click in the middle of a rectangle with no fill did not type into it: a click reaches through such a shape to what lies in it | `tools-view.tsx`, `tools-geometry.ts` | A double click types into the shape whose box it is in when nothing else is under it, and a shape that says something is clicked anywhere within its box, as its text is. `test/unit/scribbles-geometry.test.ts`, which failed first |
| After a shape was typed into nothing was selected, and the history said "Edit text of shape" for a text that was taken out | `tools-view.tsx`, `tools-view.ts` | The object that is typed into is selected alone, and a shape and a line that are left without a text say "Delete text of shape" and "Delete text of line" |
| The background of a memo was a rectangle as large as the box of the file: while more was typed than the box holds, the text stood beside its background | `tools-objects.tsx`, `tools-view.css` | The background is that of the element that holds what the memo says, which is as high as the box at the least. The walk holds both: a memo of one line has its background under all of its box, and a memo that says more has it under all it says |
| The walk read the colour of a swatch in the moment the Properties were drawn anew after a click on it. A swatch that was taken out of the page has no colour, so about one run in six here expected a text in no colour | `test/e2e/scribbles-texts-walk.mjs` | The walk asks the swatch that shows until it answers. The page is right |
| With the group Write the Toolbox has seven rows of ways. In a window of 1280 by 800 with a tool window open at the bottom, Label and Memo are under the fold | `README.md`, section 22 | Said, and not changed: `T` chooses the label, and the ways are one scroll away |
| While a selection is scaled it is drawn through one transform, so the letters of a label and of a shape's text stretch with it until it is let go; then a label has larger letters and is not stretched, and a shape's text has the letters it had | Section 23 | Said, and not changed: what is written is what the rule says |
| A label that is pasted into another document, about the middle of what is in sight, is placed by the corner of its box, as its size is not among the copied lines | `tools-operations.ts` | Said, and not changed: it lies half its own size right of and under the middle |

Every rule was seen failing with its change taken out, for the reason it names. In Node: a label that says a size in its file; a label that is scaled and keeps its letters, and one whose letters take any size; a side that is dragged alone and does not scale the letters; a label that says nothing and stays; a shape that is left without its text and keeps its font; a label that takes a fill; an alignment from the left that is written; what trails a text kept; a memo that is only as high as it was drawn; a turned memo that grows down the page and not along its own sides; a shape without a text that has how a text is written; a shape's own text written from the left; a label that is turned and scaled as a place; a text of spaces that is a text; a memo without a size that is added; the hand font without the family it ends in; bold as another weight; the tint of a memo as its full colour; a font asked of another site; a background that is not said on the element; and a line of another height. In a browser: a label with no measured size, which is not framed where it is drawn; Escape that does not leave a text; a caret that is always at the end; a memo that does not wrap; a press beside a text that goes on typing; a background as high as its words alone; a memo with no background drawn; and, on a clone, a double click and Enter that type into a document that cannot be changed.

## 22. How a person who is new starts, after phase 7

Walked in a browser, in the showcase and on a clone, the clone in a window of 1280 by 800 (`test/e2e/scribbles-texts-walk.mjs`, steps "text").

| Step | What a person meets |
| --- | --- |
| Finding a text | Under Draw and Connect the Toolbox has a group Write with two ways, each with a small drawing: Label, a letter, and Memo, a sheet with lines. `T` chooses the label, and resting on either says what to do, how a text is ended, and that a double click types into a text, a shape or a line |
| Writing a label | With the label chosen the pointer is the one of a text. A click on the surface puts a caret there, in a small outline, and what is typed shows as it will be drawn. Enter starts a new line; Escape or a click elsewhere ends it |
| Writing a memo | With the memo chosen a drag draws a box, as a frame is drawn, and the caret is in it; a click alone gives a box of a fixed size. What is typed wraps, and the box grows down when it holds no more |
| What happens next | The text is selected and Select is chosen, as after a shape was added: the next drag moves it, and its handles scale and turn it |
| Its look | The Properties are titled "Label" or "Memo", say "Writes next" with the way chosen and "Selected" for a text, and have Font, Text size, Weight, Italic, Alignment and Colour, and for a memo Background. Nothing is to be set before the first text: it is written in the sans font at 16, in ink, a memo on yellow |
| Changing what it says | A double click on it types into it again, with the caret where it was clicked; Enter does so for the object that is selected |
| A shape or a line that says something | The same double click, on a shape or on a line. What a shape says is in the middle of it and wraps in it; what a line says lies on the middle of the line |
| A mistake | Undo takes back "Add label", "Add memo", "Edit label" and each change of a look. A text that is left empty is gone, and Undo brings it back |
| A document that cannot be changed | The Toolbox says why and none of the ways can be chosen (section 7); the texts it holds are drawn, and a double click types into none |

No error, question or setting is on the way. Four things a person has to know:

- **Enter is a new line, not the end.** Escape or a click beside the text ends it. Where the pointer rests on the label says so, and nothing on the surface does.
- **A shape is typed into by a double click, with Select.** Nothing on a shape says so before it is done; the label's own words in the Toolbox are the hint. With a pen or a line chosen a double click draws.
- **Label and Memo are the last ways of the Toolbox.** In a window of 1280 by 800 with a tool window open at the bottom they are under the fold, as section 19 has it for Connect: one scroll away, or the key `T`.
- **A font is what the computer has.** "Handwritten" and "Rounded" are written in the font of that kind the system has, and where it has none in the one the browser takes for the family; a drawing made on one computer may have a label a little wider on another. The file says the name of the font, and no size for a label, so nothing is written for that.

## 23. Where phase 7 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 7; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T051 | "The operations take what measures a text from who calls them" | And so do the objects a window works on: `sizedBy` in `tools-geometry.ts` gives each label of a document the box it measures, in memory alone, so that a click, a frame, a handle and a turn find a label as large as it is drawn. The file never says that size |
| T051 | "a label that is scaled changes its `textSize`, a memo its box" | The letters of a label are scaled by what its height was scaled by, or its width where the height stayed, since a text is not stretched; between 4 and 256, to a tenth. The label lies about the middle the scaling gave it. A memo that is scaled has another box, and is as high as what it says needs in it |
| T051 | Not named | A memo is held as high as what it says needs after its text, its look or its width changed, and is not made lower: the box a person drew is the least. A turned memo grows along its own sides, and a turned label that says more keeps the corner its first line starts at (`cornered`) |
| T051 | Not named | What a shape and a line say keeps the size of its letters when the object is scaled: a shape that is made larger has more room for the same text |
| T052 | "a label over one or several lines; a memo that wraps inside its box" | Written by the browser, in an element of the page that lies in the drawing (`foreignObject`), with a line as high for every font, so that what is measured is what is drawn. The background of a memo is that of this element |
| T052 | "a background that can be none" | A background of the palette is drawn as a tint of its colour on the surface, three parts in ten, so that what the memo says is read on it in both themes whatever colour it is written in; a background by its value is drawn as that value. The file says the colour |
| T052 | "each turning and scaling with its object" | Each turns and moves with its object, and wraps in the part of its box the primitive has for a text at the size the shape has; the letters keep their size |
| T052 | "A test holds that the styles of the tool name no font file and no other site" | `test/unit/scribbles-texts.test.ts`, which also holds that every font is a list that ends in a family every browser has and that no file of the tool loads a font |
| T053 | "Editing in place in `scribbles/tools-view.ts`" | The element that is typed in is in `tools-objects.tsx`, the gesture in `tools-view.tsx`, the ways and what a text is written with next in `tools-ways.ts`, the sheets of the Properties in `tools-view.ts`, and the two drawings of the ways in `src/common/icons.ts` |
| T053 | "the ways "Label" and "Memo" of the Toolbox" | In a group of their own, "Write", under "Connect". A memo that is clicked and not dragged has a box of 200 by 120 pixels on the screen |
| T053 | "a double click on a text, a shape or a line, or Enter while it is selected" | With Select: with a pen, a line or an eraser chosen a double click is two of that way's gestures. With the label or the memo chosen a click on a text types into it. A double click types into a shape with no fill anywhere within its box, and a shape that says something is clicked there too |
| T053 | "Escape and a click elsewhere end the editing and keep the text" | And the focus going elsewhere does. After a text was typed it is selected and Select is chosen, as after a shape was added. An object that is typed into is selected alone |
| T053 | "leaving it is one command" | "Add label", "Add memo", "Edit label", "Edit memo", "Edit text of shape", "Edit text of line", and for a text that is left empty "Delete label", "Delete memo", "Delete text of shape" and "Delete text of line". A text that says what it said is no command |
| T053 | "and the background of a memo" | And for a shape and a line "Text colour", a row of its own beside the colour of the line. The Properties of a text that is selected alone are titled with its way |
| T054 | "a memo whose text wraps and whose box is resized" | And a memo that is clicked; a background that is none and a colour again; the caret where a double click was; a text that is left as it was, which is no command; a new label that is left empty, which is none; an eraser of each kind over the texts, which stay; and that the page asks no other site for anything. The walk of the texts is a file of its own, `test/e2e/scribbles-texts-walk.mjs` |
| T054 | "On the clone a text is one added line and an edit one changed line" | And a label and a memo that are written into the file by hand are drawn within two seconds, the label with no size in its file, and the file is as it was written a second later |

## 24. What the tests of phase 8 found

| Found | Where | What was done |
| --- | --- | --- |
| In the showcase a project made of the Smart Charging Strategy example stopped answering when "Charging day" was opened. That example gives a document to its tool as JSON unless it is a text or a table; a drawing is its file, so the read threw, and the page asked again every time it was drawn | `src/storage/backends/_example/knowledge.ts` | A drawing is given as its file holds it, as a text is. `test/unit/scribbles-examples.test.ts`, "a copy of each example gives its drawings to the tool as their files hold them, under the id and name the copy has", which failed first with "Charging day is not read in a copy of Smart Charging Strategy" |
| What made that a page that hangs and not an error a person reads: the store of what documents hold keeps a read that a storage refuses as unread, and asks again at every drawing of the page for a read that fails in any other way | `src/storage/stores/content.ts` | Said, and not changed: it is so for every kind of document, no storage answers that way now that the line above is right, and a change there is a change to every tool. It is named in the pull request of phase 8 |
| The comparison with the stable state numbers the ids of items in the order they first show. One new row of the Explorer gave every id after it the next number: 965 differences, of which a dozen say something | `test/e2e/allowed.mjs` | A new way of an entry, `item`: a pattern whose first group is the id of an item that only the second walk has. That id is not counted, so every id after it has the number it had, and what is left to explain is what the new item itself changes. `test/unit/allowed.test.ts`, "an item only the second walk has, which an entry names, does not shift the number of every id after it", which failed first. The stable state is not recorded again |
| The helper that makes a project of an example's files for the unit tests entered a document that is an `.adp` of its own with its name and its kind, so an example that was written again had another line in its level | `test/unit/project-of.ts` | Such a document is entered by its file alone, as the program enters it (`keptAsAdp`). `test/unit/examples-files.test.ts` found it |
| On the canvas of "Explore" the card of "Charging day" lay over the card "Charging options": the other cards of that level have a place in its file | `examples/smart-charging-strategy/explore/.adp` | A place for the card, written by hand. On the two levels of Atlas the new card is beside the others with no place written |
| In the light theme yellow and lime are an ochre and a deep green, and a text in ink on a shape that is filled with either is hard to read | The three drawings | The callouts of the drawings have no fill and their outline in the colour. A memo has a tint of its colour for this reason (section 23); a shape has the colour itself, which a person who fills one chooses with its text |
| Ten unit tests and one test of the showcase count what Atlas, its level "Ingestion" or a copy of the knowledge example holds | `test/unit/agent.test.ts`, `world.test.ts`, `levels.test.ts`, `examples.test.ts`, `contract/solution.ts`, `test/e2e/run.mjs` | Each count is the one with the drawings: 165 items in Atlas, three in "Ingestion", fifteen in a copy of the knowledge example. Nothing else of those tests is another (FR-041) |
| On develop, after the merge of phase 3, the test "views" of the knowledge tables on a clone ended once with "ENOENT: no such file or directory, scandir" of the folder of a command in the program's journal. The test waits for the program's commands by scanning the program's folder, all of it at once, and the program removed the folder of a command in that moment | `test/e2e/tables.mjs`, `carriedOut` | The folders are read one by one, with the scan the other tests have (`filesUnder` of `test/e2e/program.mjs`), for which a folder that is gone holds nothing. Measured in a folder whose folders are made and removed meanwhile: of 3000 scans of all at once, 58 ended with that error, and of 3000 scans folder by folder, none. The program is right: nothing reads its journal but itself |
| On develop, after the merge of the tool windows (#999), the walk "select" on a clone said once "the colour of two red strokes says that they differ", and passed when the job was run again and in every run since | `test/e2e/scribbles-select-walk.mjs` | Said, and not changed, as no cause is found. Every change of the page after the colour is chosen was written down, six times here: the Properties say that the two no longer differ first, and the surface draws them red about three milliseconds later, so by the time the walk has seen the two red strokes the Properties are as it expects. What was otherwise on that one run is not known |

Each new test was seen failing for the reason it names. In Node: a font, a type of end and a pen taken out of the drawings, which the list of SC-007 names; a byte of a drawing changed, which is not the file the writer gives; the knowledge example as it was, which does not read "Charging day"; and the comparison without the new way, in which every id after the new row has another number. In a browser: teal drawn in the colour of the surface, which the walk of the themes names with the object and both colours; and a line more in a file than the surface draws.

## 25. How a person who is new starts, after phase 8

Walked in a browser, in the showcase (`test/e2e/scribbles-examples-walk.mjs`, the tests "scribbles: examples" and "scribbles: themes"), and looked at as a picture of each drawing and of the canvas of each of the three levels, in the light and in the dark theme.

| Step | What a person meets |
| --- | --- |
| Finding a drawing | The showcase opens with Atlas Platform. "Smart meter data flow" is a row of the Explorer under "Ingestion" from the start, with the icon of Scribbles in orange; "Platform sketch" is the last row of "Documentation" once that is opened. On the canvas of each of the two levels the drawing is a card that says "Scribbles", and the card of the level on the canvas of the project lists it |
| Opening it | A click on the row, or going into the card. The drawing opens with everything in sight, with no message and nothing to answer |
| What it shows | "Platform sketch" is a flowchart from the smart meters to the portal: shapes of all six groups of primitives, joined by lines of each route with several types of begin and end, with what the lines say on them and labels beside them. "Smart meter data flow" is drawn by hand alone: strokes of every pen and stroke type, labels in four fonts and three memos. "Charging day" is a chart of one day in a street: two curves drawn by hand over an axis, with two callouts and a memo. None says of itself what it is for in the showcase |
| Drawing on it | The pen is chosen, as in a new document: a drag draws. In the showcase the stroke is kept in the browser; on a clone it is one added line of the example's file, which `git diff` shows |
| The third drawing | "Charging day" is in the Smart Charging Strategy example, which is not the project the showcase opens with. File, New project, the example "Smart Charging Strategy" and a name make a project of it; the drawing is under "Explore" |
| Light and dark | The theme is changed in the menu of the gear in the title bar. Every object of the three drawings is drawn in the colour the theme has for the colour its line names, and none is the colour of the surface |
| On a clone | `npm run workspace -- examples/atlas-platform` and the readme's "Login" row; the two drawings of Atlas are in the Explorer as they are in the showcase |

No error, question or setting is on the way. Two things a person has to know:

- **One of the three drawings is in another example.** Nothing in the project that opens says that a third drawing is to be seen in a project made of the Smart Charging Strategy example; the readme says so.
- **The hand font is the one the computer has.** "Smart meter data flow" is written in the font named `hand`. On a computer that has no handwritten font, as the Linux the tests run on, its labels are in the font the browser takes for the family, which is one with serifs there; on Windows and macOS they look handwritten. Section 22 says the same of every font.

The drawings were looked at through a browser that a script moves, and their pictures were read; a person's own hands on them are what the pull request of phase 8 asks Peter for.

## 26. Where phase 8 differs from its tasks as they were written

The tasks are corrected in the pull request of phase 8; none of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T056 | "drawn in the tool and kept as the file holds them" | Each was drawn in the tool, on a clone of its example that the program serves, by a script that moves the pointer, chooses the ways and the looks and types, gesture by gesture; the file is as the tool wrote it, with the id and the name it had on that clone. The scripts are not kept: the drawings are |
| T056 | "their entries `{ id, file }` in the `.adp` of their levels" | Written by hand into the three levels, as the last element of "Documentation" and of "Ingestion" and after the mind map of "Explore"; and one place on the canvas of "Explore", by hand as well (section 24) |
| T056 | "the showcase's example data generated anew (`npm run generate`)" | The generated data is no file of the repository: `npm run check` and the build make it from the examples |
| T056 | Not named | `src/storage/backends/_example/knowledge.ts` gives a drawing to its tool as its file holds it (section 24) |
| T057 | "each example document read and written again is the same file byte for byte; a list of what the tool offers ... finds each in the three documents together" | And that each drawing is entered in its level by its id and its file; that Atlas holds two and the knowledge example one (FR-037); that every stroke is of several places and no two are the same, so none was copied; that none says "example" or a word like it; and that a copy of each example made in the showcase gives its drawings to the tool as their files hold them |
| T057 | "`hosted/test/unit/examples-files.test.ts` names the files" | And `test/unit/project-of.ts`, which that test reads the examples through, enters a document that is a file of its own by its file alone |
| T058 | ""scribbles: themes", a drawing made in the light theme is read in the dark one and the other way round" | Each of the three drawings is read in both themes, object by object: what is painted in a colour of the palette is painted in the value the theme that shows has for it. Then a red stroke is made in the dark theme and a blue one in the light theme; the file names the two colours and holds no value of a theme, and each stroke is read in the other theme. The walk is a file of its own, `test/e2e/scribbles-examples-walk.mjs` |
| T058 | "differs by the three rows of the Explorer and the three cards of their levels alone, each a line of `hosted/test/golden/allowed.json`" | The walk of the stable state is of Atlas, which holds two of the three. Thirteen entries say what the two drawings change: two name the new items (the way `item`, section 24), and eleven name what shows of them: their rows of the Explorer, their cards on the canvas of their level and the fit of those two canvases, the counts on the cards of the two levels, in the table of the project, in the list of projects and in what validation says, the arrow that leaves the card of "Ingestion", which is a line higher, and the place of one menu under an Explorer that holds a row more. The comparison then says "0 differences" |
| T058 | Not named | `test/e2e/allowed.mjs` and `test/unit/allowed.test.ts` have the way `item`, and the readme says what it is |
| T059 | "the same commands run once on Windows on Peter's computer" | Section 29 |
| T060 | "`hosted/README.md` and `hosted/kinds.md`" | `kinds.md` is written by its test from the kinds themselves and is as it was: phase 8 adds no kind |

## 27. Every requirement and success criterion, traced

The specification has forty-three requirements and nine success criteria. The table names for each a file and a string of that file that shows it in what was built, and a file and a string that holds it: a test by its title, or a line of one. Paths are from `hosts/_experiments/hosted/`. The table is written by a script that looks every string up in its file and stops at the first that is not there, so a row cannot name what does not exist; and the ids of its rows are the ids the specification has, compared as two lists, which are the same fifty-two.

Two rows were read back to what they name, to see that the string is this requirement's and no other's.

- **FR-024**, "Deleting a shape MUST NOT delete the lines attached to it: their ends become loose where they were". The test `test/unit/scribbles-operations.test.ts`, "a shape that is removed leaves its line with a loose end where its anchor point was then, also where the shape was moved since the line was written", moves the right shape of two that a line joins, removes it, and asserts that the line is still there, that its end is the place `{ x: 350, y: 150 }`, where the anchor point was after the move, and that its other end is the end it was. That is the requirement.
- **FR-039** names seven things. As first written, its row named the tests of renaming, of moving and deleting, and of a file that cannot be read. Read back, none of the three makes a save over a file that changed meanwhile, or a change made outside the IDE that shows within two seconds: the row was complete in its count and not in what it showed. It now names `test/unit/real-scribbles.test.ts`, "a drawing that changed on disk shows the change, a write on the drawing as it was before is refused with the reason and read again, and two windows see what the other changed", the clone's "two windows: a stroke that is drawn in one window shows in the other within two seconds", and the words "no drawing is made from a part of it" of the test of a file that cannot be read. Adding is with FR-002.

The same reading changed two more rows. FR-027 named a walk that says "neither takes a shape or a line", which leaves the text out; it now names the unit test that says "and leaves every shape, line and text" first. SC-009 named the section of the quickstart that asks for the runs, which is a promise; it now names the command that runs every check, the job of the Build workflow that runs it on Linux for every pull request, and the entries that say what differs from the stable state. What the runs printed is in sections 28 and 29.

| Requirement | Shown by | Held by |
| --- | --- | --- |
| FR-001 | `src/tools/adp/knowledge-scribbles/tools-kind.ts`: "called: 'knowledge-scribbles'"<br>`src/tools/adp/knowledge-scribbles/tools-kind.ts`: "label: 'Scribbles'"<br>`src/tools/adp/structure-area/tools-relations.yml`: "- adp/knowledge-scribbles" | `test/e2e/scribbles.mjs`: "added: a Scribbles document that is added from the Toolbox is one new .adp and one line of its level" |
| FR-002 | `project-format.md`: "## 13. A Scribbles document: a drawing that is an '.adp' of its own"<br>`src/storage/disk/document.ts`: "export function stampDocument" | `test/unit/real-scribbles.test.ts`: "Add makes one new file that says what the document is, with no objects, and one new line of its level" |
| FR-003 | `src/storage/disk/scribbles.ts`: "export function writeScribbles" | `test/unit/scribbles-file.test.ts`: "the example of the contract is read as objects of the four types, and written again it is the same text"<br>`test/unit/scribbles-file.test.ts`: "a file in another layout of YAML is read, and is written in the one form" |
| FR-004 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const OBJECT_TYPES = ['stroke', 'shape', 'line', 'text'] as const;" | `test/unit/scribbles-file.test.ts`: "every key of every type is read and written back byte for byte" |
| FR-005 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export const tenth = "<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export const simplified = " | `test/unit/scribbles-geometry.test.ts`: "the places of a pointer are made fewer"<br>`test/unit/scribbles-geometry.test.ts`: "the box of what was drawn is the smallest around its places, and the places are counted from it in tenths" |
| FR-006 | `src/storage/disk/scribbles.ts`: "export function writeScribbles" | `test/unit/scribbles-file.test.ts`: "a change is the line of what changed: one written anew, one added after the last, one taken out, and none where nothing"<br>`test/merge/two-clones.mjs`: "scribbles" |
| FR-007 | `project-format.md`: "### 13.2 The document" | `test/e2e/scribbles.mjs`: "surface: the document opens with everything in sight"<br>`test/unit/scribbles-ways.test.ts`: "a window has the pen until another way is chosen, and a way that is none is not chosen" |
| FR-008 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function fitted("<br>`src/tools/adp/knowledge-scribbles/tools-view.tsx`: "id="sc-plane"" | `test/e2e/run.mjs`: "scribbles: surface: the wheel, the controls, a drag with the left and the middle button and two fingers zoom and move the surface"<br>`test/e2e/scribbles.mjs`: "surface: the document opens with everything in sight" |
| FR-009 | `src/tools/adp/knowledge-scribbles/tools-ways.ts`: "export" | `test/unit/scribbles-ways.test.ts`: "the ways are Select, the five pens and the two erasers in one group, a connection line of each route in another"<br>`test/e2e/run.mjs`: "scribbles: ways: the Toolbox offers Select and the five pens as ways to work" |
| FR-010 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function addStroke(" | `test/e2e/scribbles.mjs`: "draw: a stroke with each pen type, each stroke type, three sizes, a colour of the palette and one by its value is one added line each within a second"<br>`test/unit/scribbles-geometry.test.ts`: "a stroke stays as it was drawn: the curve through what is kept of it turns as sharply as the pointer did" |
| FR-011 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const PENS = ['pen', 'pencil', 'brush', 'marker', 'highlighter'] as const;"<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export const PEN_LOOKS" | `test/unit/scribbles-geometry.test.ts`: "the five pens are what research R7 says they are"<br>`test/unit/scribbles-operations.test.ts`: "a stroke lies over all others, and a highlighter stroke under them" |
| FR-012 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const DASHES = ['solid', 'dashed', 'dotted', 'dash-dot'] as const;"<br>`src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const SIZES = [1, 2, 3, 4, 6, 8, 12, 16, 24] as const;" | `test/unit/scribbles-geometry.test.ts`: "a stroke type is a dash pattern in multiples of the width that is drawn, and solid is none"<br>`test/unit/scribbles-ways.test.ts`: "each pen draws with a stroke type, a size and a colour of its own, which the file may hold" |
| FR-013 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const PALETTE = ["<br>`src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const COLOUR_VALUE = " | `test/unit/scribbles-colours.test.ts`: "every colour of the palette is a token of its own that both themes have a value for"<br>`test/unit/scribbles-colours.test.ts`: "a colour that is none of the palette is drawn as its value, and no colour as ink" |
| FR-014 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function setLook(" | `test/unit/scribbles-operations.test.ts`: "the look of a stroke is changed, and its points, its box and its place in the order are left"<br>`test/unit/scribbles-operations.test.ts`: "a look is given to every selected object that has the property, and to no other" |
| FR-015 | `src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export const PRIMITIVE_GROUPS = ['basic', 'arrows', 'flowchart', 'callouts', 'people', 'symbols"<br>`src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export const GROUP_NAMES" | `test/unit/scribbles-primitives.test.ts`: "the tool has six groups of primitives, with a name each, and at least forty primitives between them"<br>`test/e2e/run.mjs`: "scribbles: primitive: the Toolbox offers the primitives group by group and its search finds one by its name" |
| FR-016 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function addShape(" | `test/e2e/scribbles.mjs`: "primitive: the Toolbox offers the primitives group by group and its search finds one by its name; a primitive of every group that is dragged to where it i"<br>`test/unit/scribbles-operations.test.ts`: "a shape of a primitive is added with its middle at a place, at the size the primitive is dropped at, over all others" |
| FR-017 | `src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export type Form ="<br>`src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export type Paint = 'fill' \| 'line' \| 'none';" | `test/unit/scribbles-shapes.test.ts`: "a shape has its fill, of the palette or a value, its line colour, its size and its stroke type"<br>`test/unit/scribbles-shapes.test.ts`: "the line of a shape is as wide at every size, and its corners are as round as its shorter side" |
| FR-018 | `src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export const BOX_ANCHORS"<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function anchorsOf(" | `test/unit/scribbles-primitives.test.ts`: "a primitive has an anchor point on each of its four sides, named for the side, from which a line leaves that way"<br>`test/unit/scribbles-geometry.test.ts`: "the anchor points of a shape are where its primitive has them in its box, however large, and turned as the shape is" |
| FR-019 | `src/tools/adp/knowledge-scribbles/tools-primitive.ts`: "export interface Primitive {"<br>`src/tools/adp/knowledge-scribbles/tools-primitives.ts`: "export const primitiveOf" | `test/unit/scribbles-primitives.test.ts`: "a primitive that no file of the tool names, described here and handed to the tool, is offered, dropped, coloured, drawn," |
| FR-020 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const ROUTES = ['straight', 'curve', 'angled', 'rounded'] as const;"<br>`src/tools/adp/knowledge-scribbles/tools-routes.ts`: "export function routed(" | `test/unit/scribbles-routes.test.ts`: "a curve is one cubic Bézier curve whose handles leave each end in the direction of its anchor"<br>`test/unit/scribbles-routes.test.ts`: "a rounded line is the angled one with corners that are round, and no rounder than its parts are long" |
| FR-021 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function nearestAnchor("<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function endOn(" | `test/unit/scribbles-geometry.test.ts`: "the end a place makes is on the nearest anchor point of the shape that lies over the others there"<br>`test/e2e/scribbles.mjs`: "line: a line that is drawn between two shapes is one added line of the file, which names the shape and the anchor point of each end" |
| FR-022 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function routeOf("<br>`src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function setBend(" | `test/unit/scribbles-operations.test.ts`: "a shape that is moved, turned or scaled leaves its lines the objects they were, and they end on its anchor points where"<br>`test/unit/scribbles-routes.test.ts`: "the bend of a curve is where its middle is, counted from the middle between its ends" |
| FR-023 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const LINE_ENDS = ['none', 'arrow', 'open-arrow', 'triangle', 'dot', 'diamond', 'bar'] a"<br>`src/tools/adp/knowledge-scribbles/tools-routes.ts`: "export function markOf(" | `test/unit/scribbles-routes.test.ts`: "each of the seven types of begin and end is a path that is larger with a thicker line"<br>`test/unit/scribbles-operations.test.ts`: "a line has a route, a begin and an end, for one and for several, and a curve a bend that no other route has" |
| FR-024 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function remove(" | `test/unit/scribbles-operations.test.ts`: "a shape that is removed leaves its line with a loose end where its anchor point was then" |
| FR-025 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function eraseStrokes(" | `test/unit/scribbles-operations.test.ts`: "the stroke eraser takes every stroke its circle came over as a whole, and leaves every shape, line and text" |
| FR-026 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function eraseArea("<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function left(" | `test/unit/scribbles-operations.test.ts`: "the area eraser takes what was under its circle: of the parts that are left of a stroke the first keeps its id"<br>`test/unit/scribbles-ways.test.ts`: "the two erasers are ways: the stroke eraser has a circle of one size, and the area eraser one of six" |
| FR-027 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function eraseStrokes(" | `test/unit/scribbles-operations.test.ts`: "the stroke eraser takes every stroke its circle came over as a whole, and leaves every shape, line and text"<br>`test/e2e/run.mjs`: "neither takes a shape or a line"<br>`test/e2e/scribbles.mjs`: "eraser: a stroke that the stroke eraser takes is its line of the file gone, and no other line is another one" |
| FR-028 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function under<"<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function touched<" | `test/unit/scribbles-geometry.test.ts`: "a frame touches a stroke where its line passes through the frame"<br>`test/e2e/scribbles.mjs`: "select: one object and several are selected, moved, scaled, turned, given another colour, copied, pasted here and into another document" |
| FR-029 | `src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function frameOf("<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export function scaling(" | `test/unit/scribbles-operations.test.ts`: "what is selected is turned together about a place, each about its own middle as well, and in steps of fifteen degrees"<br>`test/unit/scribbles-geometry.test.ts`: "a handle that is dragged scales about the handle across from it" |
| FR-030 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function sharedLook(" | `test/unit/scribbles-operations.test.ts`: "what the selected objects have of a look in common: a key none of them has is not named" |
| FR-031 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function remove(" | `test/unit/scribbles-operations.test.ts`: "remove takes the named objects out, and the others are the objects they were, in their order" |
| FR-032 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function addLabel("<br>`src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function addMemo(" | `test/unit/scribbles-operations.test.ts`: "a label is added at a place and a memo in a box, over all others"<br>`test/unit/scribbles-texts.test.ts`: "the background of a memo is a tint of a colour of the palette, a value as it is, and nothing for none" |
| FR-033 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const FONTS = ['sans', 'serif', 'mono', 'hand', 'rounded'] as const;"<br>`src/tools/adp/knowledge-scribbles/tools-document.ts`: "export const WEIGHTS = ['light', 'normal', 'semibold', 'bold'] as const;" | `test/unit/scribbles-texts.test.ts`: "no file of the tool brings a font or asks another site for one (FR-033)"<br>`test/unit/scribbles-operations.test.ts`: "a text has a font, a size of its letters, a weight, italic, an alignment and a colour, for one and for several" |
| FR-034 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function setText(" | `test/unit/scribbles-operations.test.ts`: "what a label or a memo says is changed, and one that says nothing is gone"<br>`test/e2e/run.mjs`: "a double click and Enter type into it again; a label that says nothing is gone" |
| FR-035 | `src/tools/adp/knowledge-scribbles/tools-document.ts`: "export interface ScribblesWords {" | `test/unit/scribbles-operations.test.ts`: "a shape and a line carry a text of their own, typed later: it is kept with the object" |
| FR-036 | `src/tools/adp/knowledge-scribbles/tools-view.ts`: "Draw stroke" | `test/unit/real-scribbles.test.ts`: "a stroke that a pen draws is one command, "Draw stroke", and a look that is changed one, "Change stroke""<br>`test/e2e/run.mjs`: "a drag is one Erase of the history, and one that is given up or took nothing is none" |
| FR-037 | `examples/atlas-platform/documentation/platform-sketch.adp`: "name: "Platform sketch""<br>`examples/atlas-platform/ingestion/smart-meter-data-flow.adp`: "name: "Smart meter data flow""<br>`examples/smart-charging-strategy/explore/charging-day.adp`: "name: "Charging day"" | `test/unit/scribbles-examples.test.ts`: "the Atlas Platform example holds two drawings, one of them about its smart meter data, and the Smart Charging Strategy example one (FR-037)" |
| FR-038 | `src/storage/disk/scribbles.ts`: "export function readScribbles" | `test/unit/real-scribbles.test.ts`: "what the tool writes is the lines of what changed in the file of the document, a command each, and a program that is sta"<br>`test/e2e/scribbles.mjs`: "unfinished: a stroke that is being drawn when the window loses the focus, or when the document is left for its text, is one line of the file within a seco" |
| FR-039 | `src/storage/disk/scribbles.ts`: "export function readScribbles" | `test/unit/real-scribbles.test.ts`: "a drawing that changed on disk shows the change, a write on the drawing as it was before is refused with the reason and read again, and two windows see what the other changed"<br>`test/e2e/scribbles.mjs`: "two windows: a stroke that is drawn in one window shows in the other within two seconds"<br>`test/unit/real-scribbles.test.ts`: "no drawing is made from a part of it"<br>`test/unit/real-scribbles.test.ts`: "Rename writes the name in the document own file, renames the file and its entry, under the id it had"<br>`test/unit/real-scribbles.test.ts`: "Move takes the file of a drawing to another level with its entry, and Delete takes both; Undo puts each back"<br>`test/e2e/scribbles.mjs`: "cannot be read: a file cut short, with an unknown key and with two lines for one object is each a row in the Problems within two seconds" |
| FR-040 | `src/tools/adp/knowledge-scribbles/tools-kind.ts`: "word: 'Diagram'" | `test/e2e/run.mjs`: "scribbles: added: a Scribbles document that is added from the Toolbox opens as an empty surface at 100%, with Text and Diagram as its views" |
| FR-041 | `test/golden/allowed.json`: "spec 100, FR-037: the example drawings" | `test/e2e/allowed.mjs`: "An item only the second trace has is named by an entry as item"<br>`test/unit/examples-files.test.ts`: "an example that is read is written again as the same files, byte for byte" |
| FR-042 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export function paste("<br>`src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export const duplicate = " | `test/unit/scribbles-operations.test.ts`: "a paste gives every copy an id no object of the document has, and nothing that is no line of a file is pasted"<br>`test/unit/scribbles-operations.test.ts`: "a line that is copied with its shapes stays on the copies" |
| FR-043 | `src/tools/adp/knowledge-scribbles/tools-operations.ts`: "export const toFront = "<br>`src/tools/adp/knowledge-scribbles/tools-geometry.ts`: "export const stacked = " | `test/unit/scribbles-operations.test.ts`: "to the front gives what is selected numbers above the highest of the others, and to the back numbers under the lowest"<br>`test/unit/scribbles-operations.test.ts`: "a step forward or backward swaps numbers with the nearest object over or under what is selected" |
| SC-001 | `test/e2e/scribbles.mjs`: "first stroke: a new person adds Scribbles from the Toolbox, opens it and drags: three actions" | `test/e2e/run.mjs`: "scribbles: first stroke: a new person adds Scribbles from the Toolbox, opens it and drags: three actions, with no error, question or setting on the way" |
| SC-002 | `test/e2e/scribbles.mjs`: "draw: a stroke with each pen type, each stroke type, three sizes, a colour of the palette and one by its value is one added line each within a second" | `test/e2e/scribbles.mjs`: "primitive: the Toolbox offers the primitives group by group"<br>`test/e2e/scribbles.mjs`: "line: a line that is drawn between two shapes is one added line of the file"<br>`test/e2e/scribbles.mjs`: "text: a label and a memo that are typed are one added line of the file each once they are left" |
| SC-003 | `test/merge/two-clones.mjs`: "One try on the drawing: each clone draws a stroke and a shape, each commits, and one merges the other." | `test/merge/two-clones.mjs`: "if (!merge.ok) problems.push('git ended the merge with a conflict');"<br>`test/merge/two-clones.mjs`: "const TRIES = 10;"<br>`package.json`: ""test": "npm run test:unit && npm run test:merge" |
| SC-004 | `test/e2e/scribbles.mjs`: "await selects(page, {"<br>`test/e2e/run.mjs`: "import { selects } from './scribbles-select-walk.mjs';" | `test/e2e/scribbles.mjs`: "await shapes(page, { read: () => text(clone, EMPTY) });"<br>`test/e2e/scribbles.mjs`: "await connects(page, { read: () => text(clone, EMPTY) });"<br>`test/e2e/scribbles.mjs`: "await erases(page, { read: () => text(clone, EMPTY) });"<br>`test/e2e/scribbles.mjs`: "await writes(page, { read: () => text(clone, EMPTY) });" |
| SC-005 | `test/unit/scribbles-large.test.ts`: "a drawing of five thousand objects with two hundred thousand points is read, read again after one line changed, and writt" | `test/e2e/scribbles.mjs`: "large: on a drawing of five thousand strokes a stroke follows the pointer, the page goes on answering while it is drawn"<br>`test/e2e/scribbles.mjs`: "large selection: on a drawing of five thousand strokes a hundred objects and more are selected with a frame and move with the pointer" |
| SC-006 | `test/unit/scribbles-primitives.test.ts`: "a primitive that no file of the tool names, described here and handed to the tool, is offered, dropped, coloured, drawn," | the same test: it is what the criterion asks for |
| SC-007 | `test/unit/scribbles-examples.test.ts`: "what the tool offers is in the example drawings together: every pen type, stroke type, group of primitives, route, type of end, kind of text and font (SC-007)" | `test/e2e/run.mjs`: "scribbles: examples: the three drawings of the examples open in the showcase without an error" |
| SC-008 | `test/unit/scribbles-colours.test.ts`: "no colour of the palette is the colour of the surface in either theme, and each stands out from it" | `test/e2e/run.mjs`: "scribbles: themes: every object of an example drawing is drawn in the colours of the palette its file names, as the light and the dark theme have them" |
| SC-009 | `package.json`: ""test": "npm run test:unit && npm run test:merge && npm run test:workspace && npm run test:e2e""<br>`.github/workflows/build.yml`: "run: npm test" | `test/golden/allowed.json`: "spec 100, FR-037: the example drawings" |

## 28. The scenarios of the quickstart, run on Linux

Run on 2026-12-05 in a cloud container (Linux, Node 22, Chromium through Playwright), on the working tree of phase 8, after `npm ci` and `npm run check`, which passed. Every command ended with the exit code 0.

| Scenario | Command | What it printed last |
| --- | --- | --- |
| 1 (SC-001) | `node test/e2e/run.mjs "scribbles: first stroke"` | "1 of 1 passed" |
| 1 (SC-001) | `node test/e2e/scribbles.mjs "first stroke"` | "All 1 tests of the Scribbles documents of a clone in a browser passed." |
| 2 (SC-002) | `node test/e2e/scribbles.mjs "one line"` | "All 4 tests of the Scribbles documents of a clone in a browser passed." |
| 3 (SC-003) | `npm run test:merge` | For the drawing: "10 of 10 merges of a stroke and a shape each ended without a conflict, and the drawing holds all four.", and "good" for two moves of one object, which is the error that names the object and both lines |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-file` | 13 tests, 13 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-geometry` | 40 tests, 40 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-routes` | 10 tests, 10 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-operations` | 55 tests, 55 pass |
| 4 (SC-004) | `node test/e2e/run.mjs "scribbles"` | "13 of 13 passed", in 61 seconds |
| 4 (SC-004) | `node test/e2e/scribbles.mjs` | "All 18 tests of the Scribbles documents of a clone in a browser passed.", in 106 seconds |
| 5 (SC-005) | `node test/unit/run.mjs scribbles-large` | 1 test, 1 pass: five thousand objects with two hundred thousand points read, read again and written, each within its limit |
| 5 (SC-005) | `node test/unit/run.mjs real-scribbles` | 15 tests, 15 pass |
| 5 (SC-005) | `node test/e2e/scribbles.mjs "large"` | "All 2 tests of the Scribbles documents of a clone in a browser passed." |
| 6 (SC-006) | `node test/unit/run.mjs scribbles-primitives` | 16 tests, 16 pass |
| 7 (SC-007) | `node test/unit/run.mjs scribbles-examples` | 11 tests, 11 pass |
| 7 (SC-007) | `node test/e2e/run.mjs "scribbles: examples"` | "1 of 1 passed" |
| 8 (SC-008) | `node test/unit/run.mjs scribbles-colours` | 5 tests, 5 pass |
| 8 (SC-008) | `node test/e2e/run.mjs "scribbles: themes"` | "1 of 1 passed" |
| 9 (SC-009) | `npm run check` | The types, the formatting and the build, with no finding |
| 9 (SC-009) | `npm test`, as its four parts | `npm run test:unit`: 761 tests, 761 pass. `npm run test:merge`: every line "good". `npm run test:workspace`: every one of its fourteen files passed, the last with "All 16 tests of the changes, the commit, the shelf, the update, the push, the branches and the log passed." `npm run test:e2e`: 76 tests of the showcase and the look of the tables and of the pages, all passed; one of the 76, of the canvas, counted two cards on "Ingestion" at its first run here and was changed to three (section 24) |
| 9 (SC-009) | `node test/e2e/record.mjs dist test/out/after.json` | "223 steps, 0 problems" |
| 9 (SC-009) | `node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json 20` | "0 differences", and under it the differences that are meant, by their entry |

The by-hand part of scenario 1 and of scenario 7 was done through a browser that a script moves, on a clone of each example and in the showcase (section 25). `npm test` was run as its four parts and not as one command: here a long run is not left to the cloud, and the Build workflow runs it whole for the pull request.

## 29. The same commands on Windows

Run once on 2026-12-05 on Peter's computer (Windows NT 10.0.26300, Node 26.3.0, git 2.54.0), in a worktree of its own of the clone at `C:\git\adp`, on the commit fb6b095e of the pull request of phase 8, after `npm ci` and `npm run check`, which passed. No other test or build ran meanwhile; the programs a person has open were open. Every command ended with the exit code 0, at its first run.

| Scenario | Command | What it printed last |
| --- | --- | --- |
| 1 (SC-001) | `node test/e2e/run.mjs "scribbles: first stroke"` | "1 of 1 passed" |
| 1 (SC-001) | `node test/e2e/scribbles.mjs "first stroke"` | "All 1 tests of the Scribbles documents of a clone in a browser passed." |
| 2 (SC-002) | `node test/e2e/scribbles.mjs "one line"` | All 4 tests passed |
| 3 (SC-003) | `npm run test:merge` | "10 of 10 merges of a stroke and a shape each ended without a conflict, and the drawing holds all four.", in 36 seconds |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-file` | 13 tests, 13 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-geometry` | 40 tests, 40 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-routes` | 10 tests, 10 pass |
| 4 (SC-004) | `node test/unit/run.mjs scribbles-operations` | 55 tests, 55 pass |
| 4 (SC-004) | `node test/e2e/run.mjs "scribbles"` | "13 of 13 passed", in 52 seconds |
| 4 (SC-004) | `node test/e2e/scribbles.mjs` | All 18 tests passed, in 88 seconds |
| 5 (SC-005) | `node test/unit/run.mjs scribbles-large` | 1 test, 1 pass |
| 5 (SC-005) | `node test/unit/run.mjs real-scribbles` | 15 tests, 15 pass |
| 5 (SC-005) | `node test/e2e/scribbles.mjs "large"` | All 2 tests passed |
| 6 (SC-006) | `node test/unit/run.mjs scribbles-primitives` | 16 tests, 16 pass |
| 7 (SC-007) | `node test/unit/run.mjs scribbles-examples` | 11 tests, 11 pass |
| 7 (SC-007) | `node test/e2e/run.mjs "scribbles: examples"` | "1 of 1 passed" |
| 8 (SC-008) | `node test/unit/run.mjs scribbles-colours` | 5 tests, 5 pass |
| 8 (SC-008) | `node test/e2e/run.mjs "scribbles: themes"` | "1 of 1 passed" |
| 9 (SC-009) | `npm test`, as one command | Exit code 0 after 24 minutes. The unit tests: 761 tests, 759 pass, none failed, and 2 are skipped on Windows by what they say themselves ("a script cannot stand in for git here" and "Windows is not watched folder by folder"). The merges: 10 of 10 for the table and for the drawing. Every file of the tests on the program ended with all of its tests passed, the 18 of Scribbles among them. The showcase: 76 of 76, and the look of the tables and of the pages |
| 9 (SC-009) | `node test/e2e/record.mjs dist test/out/after.json` | "223 steps, 0 problems" |
| 9 (SC-009) | `node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json 20` | "0 differences" |

The commit that was run is the one before the test helper of the knowledge tables was changed (section 24, the scan of the journal); that change is to one function of `test/e2e/tables.mjs` and was run on Linux alone.

## 30. What the Build workflow found after the feature was merged

The walk of the texts in the showcase, "scribbles: text", failed now and then on the build machine, on pull requests that touch nothing of Scribbles (#1007, #1011) and on `develop`, each time with the same words: "the text of the shape that was moved has its middle at -340,-112 and the shape at 460,270". It never failed in a cloud session.

| Found | Where | What was done |
| --- | --- | --- |
| The two places differ by exactly what the walk makes of a box of nothing but zeros: the text was read as an element that has no box. An element in the page has one, so the element was in the page no longer. A shape that is let go is drawn on the layer of the move until the document holds the move, and in its place from then on: the page draws it anew, in one go, and the text is in sight all the time. The walk read the text with a locator's `evaluateAll`, which takes two steps, finding the elements and then asking them. Where the page drew between the two, the element that was found was the one of the layer, which was gone by then. It is a read of the walk, and no defect of the tool | `test/e2e/scribbles-texts-walk.mjs`, `texts` and `shapeBox` | Made on purpose first: the element of the text held while the layer is up and measured once it is gone is not connected, its box is 0, 0, 0, 0, and the walk's arithmetic makes -340,-112 of it. Then counted, with reads started every 2 ms while a move ends: in two steps 22 of 1,600 reads were of an element without a box, in one step none of 1,600. What a walk measures of a drawing is asked in one step now, `allOf` of `test/e2e/scribbles-walk.mjs`, which finds and asks in one evaluation of the page: the texts and the box of a shape, and the same reads of the other walks of Scribbles (the strokes, the shapes, the lines, what the erasers took, the file written by hand) |

The unit test of a large drawing, `test/unit/scribbles-large.test.ts`, failed once on the build machine after the unit tests were made to run eight files at once (#1012), on a pull request that touches nothing of Scribbles (#1018): "Reading a file whose every line was read before took 45 ms", where 40 is the limit and 13 to 21 ms were measured on the four runs before.

| Found | Where | What was done |
| --- | --- | --- |
| The test held the time that passed on the clock to its limits. With eight test files on four processors a run waits for a processor, and the clock goes on: beside twelve busy processes the same read took 24 to 33 ms in a cloud session where it takes 8 to 10 ms alone. The reader was as fast as before; the test measured the waiting | `test/unit/scribbles-large.test.ts` | It measures how long the process worked, with `process.cpuUsage`, and holds that to the same limits: 9 to 11 ms beside twelve busy processes, and 8 to 10 ms alone. Seen failing still: with the memory of lines taken out of the reader an object is no longer the same object, and with 60 ms of work added to the reader "Reading a file whose every line was read before took 67 ms" |
