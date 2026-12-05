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
| The warning of a `.gitattributes` without the line `*.adp text eol=lf merge=union` spoke of "one knowledge table" in a project that holds a drawing | `src/storage/disk/root-files.ts` | It says "one document that is a file of its own". `test/unit/real-scribbles.test.ts`, `test/unit/real-table.test.ts`, `test/unit/disk.test.ts` |
