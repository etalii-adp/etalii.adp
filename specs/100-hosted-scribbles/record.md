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

**One hurdle, which is the plan's and ends with phase 2**: after phase 1 a person can add a Scribbles document and cannot draw on it yet. A drag on the empty surface moves it, which shows nothing, and no pen is offered. Nothing says so on the page. Phase 2 (pull request B) brings the pens, and with them the first thing a person does on a new document works.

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
