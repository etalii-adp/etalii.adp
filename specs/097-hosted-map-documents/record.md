# Record: what was measured and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `hosts/_experiments/hosted/` unless it starts with `specs/`.

## 1. A mind map of three thousand branches (T027)

`test/unit/real-tools.test.ts`, "a mind map of three thousand branches in a real folder is written, read and changed, each within its limit, a changed branch is its line of the file, and a call that reads the hierarchy is answered meanwhile". The map has thirty branches under its topic, nine under each of those and ten under each of those, and is a file of 220 kB. It is handed to the storage whole, read by a second window that did not have it, and changed in one branch twenty times, each time another branch; a call that reads the hierarchy is made beside the write of the whole map, beside the read of the second window and beside the first change.

| What | Linux, a cloud container | Windows, Peter's computer | Limit of the test |
| --- | --- | --- | --- |
| Written whole | 60 ms | 27 ms | 2000 ms |
| Read by a second window | 6 ms | 20 ms | 2000 ms |
| One renamed branch written, the median of twenty | 49 ms | 20 ms | 500 ms |
| The slowest of the twenty | 68 ms | 27 ms | 1000 ms |
| A call that reads the hierarchy meanwhile, the slowest of three | 2 ms | 1 ms | 1000 ms |

After each of the twenty changes the file has as many lines as before and one other line, the line of the branch. `git status` names the file of the map alone. The test was seen failing with a second branch renamed in the same change, which is a second line of the file.

## 2. What the tests of phase 3 found

| Found | Where | What was done |
| --- | --- | --- |
| Nothing differs: each of the ten documents is drawn on a clone as in the showcase, element for element, once both have drawn | `test/e2e/maps-same.mjs` | The comparison waits up to five seconds for both to be the same and names the first element that is not. Seen failing with another colour for a layer of "Loaded transformers" in the clone: "a real workspace draws `<button class="gm-point c-purple" ...>` where the showcase draws `<button class="gm-point c-red" ...>`" |
| A change from outside shows well within its two seconds: between 133 and 197 ms in thirty tries here, and a file broken on disk is in the Problems after about 200 ms | `test/e2e/maps.mjs`, "from outside" | Seen failing with a limit of 100 ms, where it names the ten times |
| The comparison is of what the document area draws. The Toolbox and the Properties of a map are not compared with the showcase's | `test/e2e/maps-same.mjs` | Said, and not changed: `test/e2e/maps.mjs` makes every gesture through those tool windows on a clone, with the names the showcase's walk uses, so a tool window that lacked a field would fail there |
| A map draws its tiles from OpenStreetMap, which a test does not ask: both the showcase and the clone get the same tile from the test | `test/e2e/maps-same.mjs` | Said: the comparison holds that the same tiles are asked for at the same places, and not what OpenStreetMap answers |

## 3. How a person who is new starts

Walked in a browser on a clone of each example (`test/e2e/maps.mjs`, `test/e2e/maps-same.mjs`), in a window of 1280 by 800.

| Step | What a person meets |
| --- | --- |
| Starting | `npm run workspace -- examples/atlas-platform`, the page the program names, and the readme's "Login" row. The project opens with its Explorer |
| Finding a map | "Data analysis", then "Maps" and "Map data" in the Explorer: four map views and five GeoJSON data, each with the icon of its kind. The mind map "Charging options" is under "Explore" of the Smart Charging Strategy example |
| Opening it | A double click. A map view opens as the map with its layers, GeoJSON data as the table of its features, and a mind map as the mind map: none as text, with no message and nothing to answer |
| Changing it | As in the showcase: a layer's colour in the Properties, a value in the table, a branch that is renamed. The file holds the change within a second, `git status` names that file alone, and Undo takes it back |
| A file that is changed elsewhere | The open document shows the change within a fifth of a second here, and is never gone in between |
| A file that is broken | A row in the Problems that names the file and what is wrong; the document shows as no map, "Open as Text" opens the file, and the map draws again once the text is right |

No error, question or setting is on the way. Two things a person has to know:

- **The tiles of a map are asked of OpenStreetMap.** On a computer with no network the tiles do not arrive; what else a map shows, the table of its data and the mind map are read from the files of the project.
- **A Wardley map opens as text.** It was taken out of this feature by its amendment, and nothing on its row says that its tool is not for real files yet.

## 4. Where phase 3 differs from its tasks as they were written

None of this changes what the specification asks for.

| Task | As written | As built, and why |
| --- | --- | --- |
| T025 | "what the document area draws is compared element for element" | Each element with its name, its classes, the attributes that say what it is and where it is drawn, the text that is its own, and what a field holds; the comparison waits until both are the same, for five seconds at the most |
| T026 | "a map's file is changed ten times as a terminal changes it and the open map is timed" | For a map view, for GeoJSON data and for a mind map, ten times each, in two tests; each also holds that the document is never gone from the document area in between |
| T027 | "a mind map of three thousand branches is read, changed and written, and a call that reads the hierarchy is answered while it is" | Written whole, read by a second window, and changed twenty times; the call that reads the hierarchy is made beside each of the three and is held to a second. Whether it was answered before the write ended is not held: a write of 50 ms leaves no room to say so |
| T028 | "every requirement and success criterion traced" | Section 5; FR-014 and the Wardley map are as the amendment has them |

## 5. Every requirement and success criterion, traced

The specification has fifteen requirements and six success criteria. The table names for each a file and a string of that file that shows it, and a file and a string that holds it: a test by its title, or a line of one. It is written by a script that looks every string up in its file and stops at the first that is not there, and the ids of its rows are the ids the specification has.

Two rows were read back to what they name.

- **SC-004**, "shows in the open map within two seconds in 9 of 10 tries, and always within five". The two tests "from outside" of `test/e2e/maps.mjs` wait for each of ten changes with a limit of 5000 ms, which is the "always", and then hold `took.filter(time => time > FOLLOWS).length <= 1` with `FOLLOWS` of 2000, which is the nine of ten. That is the criterion.
- **FR-015**, "The level's settings files MUST keep the entry of a map as they do today". As first written, its row named section 11 of `project-format.md`, which is of the knowledge table, and a test title that says "which Undo takes back": neither is of the entry of a map. It now names section 4, of the elements of a level, the test that writes every example again as the same files, and the lines of `test/e2e/maps.mjs` that hold that git names the file of the map alone after a change, so that the `.adp` of its level is as it was.

| Requirement | Shown by | Held by |
| --- | --- | --- |
| FR-001 | `src/tools/adp/knowledge-mind-map/tools-kind.ts`: "files: true"<br>`src/tools/adp/analysis-map/tools-kind.ts`: "files: true"<br>`src/tools/adp/data-geojson/tools-kind.ts`: "files: true" | `test/unit/real-tools.test.ts`: "a map view and its GeoJSON data are served with their own tools on real files and read as those read them, and the rest opens as text"<br>`test/unit/real-tools.test.ts`: "a mind map is served with its own tool on a real file, read as that reads it and written as its lines" |
| FR-002 | `src/tools/adp/analysis-map/tools-kind.ts`: "tool: 'geomap'"<br>`src/tools/adp/knowledge-mind-map/tools-kind.ts`: "tool: 'mind'"<br>`src/tools/adp/data-geojson/tools-kind.ts`: "tool: 'geodata'" | `test/e2e/maps-same.mjs`: "each of the four map views and the five GeoJSON data of the Atlas example is drawn in a real workspace as in the showcase, element for element"<br>`test/e2e/maps-same.mjs`: "the mind map of the Smart Charging Strategy example is drawn in a real workspace as in the showcase, element for element" |
| FR-003 | `test/e2e/maps-same.mjs`: "what the document area draws of it is compared element for element" | `test/e2e/maps.mjs`: "a mind map of a clone opens as the mind map and a Wardley map as text, a branch that is renamed, added, given a note and removed is that change in its file"<br>`test/e2e/maps.mjs`: "a layer is given other data, a name, a filter and names, hidden, moved, added and removed and the map shown as a table"<br>`test/e2e/maps.mjs`: "GeoJSON data of a clone gets a point, a line and an area from the Toolbox, a name and a value are typed and a feature is removed" |
| FR-004 | `workspace/write.ts`: "else if (step.do === 'write') {" | `test/e2e/maps.mjs`: "a map view of a clone opens as a map and its data as a table, read from their files, and a change in a tool is that change in its file, which Undo takes back"<br>`test/e2e/maps.mjs`: "equal(status(clone), [' M ${DATA}'], 'what git says changed after a value was typed');" |
| FR-005 | `src/tools/adp/knowledge-mind-map/tools-reads.ts`: "export const reads = document(doc => needed(doc.root, 'root', node));"<br>`src/tools/adp/analysis-map/tools-reads.ts`: "export const reads = document(doc =>"<br>`src/tools/adp/data-geojson/tools-reads.ts`: "export const reads = document(doc =>" | `test/unit/reads.test.ts`: "every file of the examples that such a tool reads is read by it, and is laid out as the tool writes it"<br>`test/unit/reads.test.ts`: "a mind map is a central topic with a text, and branches that are nodes" |
| FR-006 | `test/unit/real-tools.test.ts`: "assert.deepEqual(changed(MIND), ['-        "text": "Shift the load",', '+        "text": "Move the load",']);" | `test/unit/real-tools.test.ts`: "what a tool writes one right after the other lands each on the one before, as the lines that changed, and Undo takes it back"<br>`test/unit/real-tools.test.ts`: "a mind map of three thousand branches in a real folder is written, read and changed, each within its limit, a changed branch is its line of the file, and a call that reads the hierarchy is answered meanwhile (spec 097, FR-007)" |
| FR-007 | `test/e2e/maps.mjs`: "each in its file within a second" | `test/e2e/maps.mjs`: "and it is there when the program is started again"<br>`test/unit/real-tools.test.ts`: "a mind map of three thousand branches in a real folder is written, read and changed, each within its limit, a changed branch is its line of the file, and a call that reads the hierarchy is answered meanwhile (spec 097, FR-007)"<br>`test/e2e/write.mjs`: "a text that is typed in while the program is stopped is kept, and is saved when the program is back" |
| FR-008 | `src/tools/adp/knowledge-mind-map/tools-starter.ts`: "export const starter = (name: string): MindMapDocument => ({" | `test/unit/real-tools.test.ts`: "a new mind map, map view and GeoJSON data each get a file with what the showcase gives a new one, which their tool reads, and a map keeps its data when both are renamed and moved, and is deleted with its file"<br>`test/unit/real-tools.test.ts`: "two windows hold one map open: what one changes shows in the other, and a change on the map as it was before is refused with a reason, read again, and made on what is there" |
| FR-009 | `src/tools/adp/analysis-map/tools-view.ts`: "a layer shows the features of GeoJSON data of" | `test/e2e/maps.mjs`: "each map view of a clone draws what the showcase draws with the level of its data never opened, a layer is given other data"<br>`test/unit/real-tools.test.ts`: "a layer whose data cannot be read, and one whose data is deleted, leave the map as it is and no error: the error is the file of the data" |
| FR-010 | `workspace/watch.ts`: "export function watch(" | `test/e2e/maps.mjs`: "from outside: a map view and GeoJSON data whose file a terminal changes ten times show each change within two seconds in at least nine and never later than five"<br>`test/e2e/maps.mjs`: "from outside: a mind map whose file a terminal changes ten times shows each change within two seconds in at least nine and never later than five" |
| FR-011 | `src/tools/adp/knowledge-mind-map/tools-reads.ts`: "export const reads = document(doc => needed(doc.root, 'root', node));" | `test/e2e/maps.mjs`: "cannot read: a mind map that is left empty, cut short, as JSON that is no mind map and with the markers of a conflict is each an error that names its file and what is wrong, shows no mind map, and is repaired as text"<br>`test/unit/real-tools.test.ts`: "a file that is empty, that is not JSON, and that is JSON its tool does not read is each an error in its own words, for every kind whose tool reads real files" |
| FR-012 | `test/unit/real-tools.test.ts`: "shows as no document" | `test/unit/real-tools.test.ts`: "a file its tool cannot read is an error that names it, shows as no document, is not written by its tool and is repaired as text"<br>`test/e2e/maps.mjs`: "cannot read: a map whose file is not what its tool reads says so in the Problems, shows no empty map, and is repaired as text" |
| FR-013 | `test/e2e/run.mjs`: "maps: GeoJSON data is managed as a table and shows on a map and as its text, and a map view draws its layers over the tiles of OpenStreetMap" | `test/e2e/diff.mjs`: "allowed.json"<br>`README.md`: "The recording is never made again: a difference is either a mistake or an entry of 'allowed.json'." |
| FR-014 | `src/tools/adp/knowledge-wardley-map/tools-kind.ts`: "stored: '.owm'" | `test/unit/real-tools.test.ts`: "and a Wardley map stays text"<br>`test/e2e/clone.mjs`: "a document opens as text and a level as its canvas, and nothing in the clone is touched" |
| FR-015 | `project-format.md`: "## 4. 'children': the elements of a level" | `test/unit/examples-files.test.ts`: "an example that is read is written again as the same files, byte for byte"<br>`test/e2e/maps.mjs`: "equal(status(clone), [' M ${MAP}'], 'what git says changed after a layer got another colour');"<br>`test/e2e/maps.mjs`: "equal(status(clone), [' M ${MIND}'], 'what git says changed after a branch was added');" |
| SC-001 | `test/e2e/maps-same.mjs`: "Each map view," | `test/e2e/maps-same.mjs`: "each of the four map views and the five GeoJSON data of the Atlas example is drawn in a real workspace as in the showcase, element for element"<br>`test/e2e/maps-same.mjs`: "the mind map of the Smart Charging Strategy example is drawn in a real workspace as in the showcase, element for element" |
| SC-002 | `test/e2e/maps.mjs`: "each in its file within a second" | `test/e2e/maps.mjs`: "a mind map of a clone opens as the mind map and a Wardley map as text, a branch that is renamed, added, given a note and removed is that change in its file, Undo takes it back, and it is there when the program is started again"<br>`test/e2e/maps.mjs`: "GeoJSON data of a clone gets a point, a line and an area from the Toolbox, a name and a value are typed and a feature is removed, each in its file within a second, and Undo takes them back" |
| SC-003 | `test/unit/real-tools.test.ts`: "assert.deepEqual(changed(MIND), ['-        "text": "Shift the load",', '+        "text": "Move the load",']);" | `test/unit/real-tools.test.ts`: "a mind map of three thousand branches in a real folder is written, read and changed, each within its limit, a changed branch is its line of the file, and a call that reads the hierarchy is answered meanwhile (spec 097, FR-007)"<br>`test/unit/real-tools.test.ts`: "what a tool writes one right after the other lands each on the one before, as the lines that changed" |
| SC-004 | `test/e2e/maps.mjs`: "within two seconds in at least nine and never later than five" | `test/e2e/maps.mjs`: "from outside: a map view and GeoJSON data whose file a terminal changes ten times show each change within two seconds in at least nine and never later than five, the document is never gone in between"<br>`test/e2e/maps.mjs`: "from outside: a mind map whose file a terminal changes ten times" |
| SC-005 | `test/e2e/maps.mjs`: "is in the Problems within two seconds" | `test/e2e/maps.mjs`: "and a file that is broken on disk is in the Problems within two seconds"<br>`test/unit/real-tools.test.ts`: "is not written by its tool and is repaired as text" |
| SC-006 | `package.json`: "node test/e2e/maps.mjs && node test/e2e/maps-same.mjs && node test/e2e/tables.mjs"<br>`.github/workflows/build.yml`: "run: npm test" | `package.json`: ""test": "npm run test:unit && npm run test:merge && npm run test:workspace && npm run test:e2e"" |

## 6. The scenarios of the quickstart, run on Linux

Run on 2026-12-05 in a cloud container (Linux, Node 22, Chromium through Playwright), on the working tree of phase 3, after `npm ci` and `npm run check`, which passed. Every command ended with the exit code 0.

| Scenario | Command | What it printed last |
| --- | --- | --- |
| 1 (SC-001) | `node test/e2e/maps-same.mjs` | "All 2 tests of the maps of the examples beside the showcase passed.", in 22 seconds: the nine documents of Atlas and the mind map of Smart Charging Strategy, with no difference |
| 2 (SC-002, SC-003) | `node test/e2e/maps.mjs` | "All 10 tests of the maps of a clone in a browser passed.", in 70 seconds |
| 4 (SC-004) | `node test/e2e/maps.mjs "from outside"` | All 2 tests passed. A map view: 191, 135, 145, 151, 140, 136, 135, 142, 144 and 138 ms; GeoJSON data: 159, 136, 136, 155, 148, 133, 138, 136, 145 and 148 ms; a mind map: 197, 144, 145, 138, 146, 152, 146, 145, 144 and 146 ms |
| 4 (SC-005) | `node test/e2e/maps.mjs "cannot read"` | All 3 tests passed. Broken on disk, a map view is in the Problems after 215 ms, GeoJSON data after 226 ms and a mind map after 184 ms |
| 5 (SC-006) | `npm test`, as its four parts | `npm run test:unit`: 762 tests, 762 pass. `npm run test:merge`: every line "good". `npm run test:workspace`: every one of its fifteen files passed, the comparison with the showcase among them. `npm run test:e2e`: 76 of 76 tests of the showcase, and the look of the tables and of the pages |
| 5 (SC-006) | `node test/e2e/record.mjs dist test/out/after.json` | "223 steps, 0 problems" |
| 5 (SC-006) | `node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json` | "0 differences" |

Scenario 3 is part of `maps.mjs`. `npm test` was run as its four parts, one after the other; the Build workflow runs it whole for the pull request.

## 7. The same commands on Windows

Run on 2026-12-05 on Peter's computer (Windows NT 10.0.26300, Node 26.3.0, git 2.54.0, 32 logical processors), in a worktree of its own of the clone at `C:\git\adp`, on the commit 3282fbeb of the pull request of phase 3, after `npm ci` and `npm run check`, which passed. Every command of the scenarios ended with the exit code 0 at its first run. `npm test` as one command did not, in four runs.

| Scenario | Command | What it printed last |
| --- | --- | --- |
| 1 (SC-001) | `node test/e2e/maps-same.mjs` | "All 2 tests of the maps of the examples beside the showcase passed.", in 14 seconds |
| 2 (SC-002, SC-003) | `node test/e2e/maps.mjs` | "All 10 tests of the maps of a clone in a browser passed.", in 72 seconds |
| 4 (SC-004) | `node test/e2e/maps.mjs "from outside"` | All 2 tests passed. A map view: 155, 150, 150, 160, 141, 150, 151, 148, 150 and 150 ms; GeoJSON data: 116, 149, 152, 118, 148, 151, 150, 150, 115 and 152 ms; a mind map: 128, 126, 148, 126, 126, 128, 131, 152, 149 and 151 ms. Broken on disk, a map view is in the Problems after 201 ms, GeoJSON data after 202 ms and a mind map after 195 ms |
| 4 (SC-005) | `node test/e2e/maps.mjs "cannot read"` | All 3 tests passed |
| 2 (FR-007) | `node test/unit/run.mjs real-tools` | 11 tests, 11 pass; the times of the mind map of three thousand branches are in section 1 |
| 5 (SC-006) | `node test/e2e/record.mjs dist test/out/after.json` | "223 steps, 0 problems" |
| 5 (SC-006) | `node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json` | "0 differences" |
| 5 (SC-006) | `npm test`, as one command | Exit code 1, four times, each time in the unit tests, so the merges, the tests on the program and the showcase's tests did not run. Of 762 unit tests 24 failed and one was cancelled in the first run and 33 and two in the second, on 3282fbeb; 42 failed and six were cancelled in the third and 52 and six in the fourth, on e76c2c7a, which differs by this record alone |

What failed in `npm test` are unit tests that start git or the program on a clone or a real folder, of every tool alike, and not the same ones in each run. They say "Unreachable: The storage does not answer.", which is a call that got no answer within its limit, or ran into the 30 seconds a test has. None is a test of this phase: the tests of the maps on real files passed by the commands above, in the same hours on the same computer.

What was measured, to find why:

| Measured | Found |
| --- | --- |
| A game ran on the computer during the first three runs, and starting a git process took 726 ms during the first two | Not the cause: the fourth run was with the game closed, with a git process starting in 71 to 82 ms and the processor at 5 to 8 percent before and after, and it failed the most |
| How many test files run at once | Node's test runner runs one file less than the computer has logical processors: 31 here, and three in the cloud container of section 6, which has four |
| One test file alone, `node test/unit/run.mjs contract` | 13 tests, 13 pass, in 39 seconds. The tests of the program on a clone take about four seconds each; within the whole suite the same tests took 9 to 12 seconds and stopped |
| The whole suite with three files at once (`--test-concurrency=3`) | 743 of 762 pass, 12 fail and five are cancelled: the tests that run many git commands, as a merge, a rebase, a push, a cherry-pick and the history of a file |
| The whole suite as it is, once more | 689 pass, 62 fail, nine are cancelled |
| What the runs leave behind | 10,345 empty folders named `adp-` in the temporary folder of the computer, some 400 to 800 from each run of the unit tests, the oldest of September. The antivirus of Windows is on, with its protection of files as they are written |
| The same unit tests, but the one this phase adds, earlier the same day | `npm test` passed as one command at 16:55 on the commit fb6b095e of specification 100 (its record, section 29), with no change since to what these tests run. In that run a test of the program on a clone took 9.7 seconds |

So on Windows every scenario of the quickstart passed by its own command, and `npm test` as a whole was not seen passing on the commit of this phase. Said, and not changed in this phase: on this computer the unit tests that start git have little room, most of all with 31 files at once, and how much room they have varied within the day; what took the last of it that evening was not found. It is so for the tests of every tool on real files and for `develop` alike, and it is no finding about the map documents. The Build workflow runs `npm test` whole on Linux for the pull request.

## 8. What the Build workflow found once the pull request was open

The check of the hosted experiment failed twice on the pull request, each time in another test, and passed in between.

| Found | Where | What was done |
| --- | --- | --- |
| "cannot read: a mind map ..." of `test/e2e/maps.mjs` waited eight seconds for the mind map and did not get it, once, at the end of the test: after its file was deleted and written again. It passed in the runs before and after, and in some 250 runs in the cloud session, slowed down and under load | The program, `workspace/project.ts` | The cause is in the program and not in the test. A file that was deleted and is there again was told as an item, and never as a document that is another. A page that asked for it while it was gone held the answer "it is no longer there" and went on holding it: the mind map opened as "This mind map has no central topic yet". A page that held the file as it was went on showing that, whatever the file held when it came back. Whether a page asks in that moment is a matter of which the program says first, that the file changed or that its item is gone, so it was seen once. Now the program remembers the files that left, and one that is there again is told as stale to whoever has the project open; a file that was never there is told once, as an item, as before |
| The guard in the unit tests | `test/unit/watch.test.ts`, "a file that is deleted and is there again ..." | Seen failing first: the page was told the item and no stale document |
| The guard in a browser | `test/e2e/maps.mjs`, "gone and back ..." | Opens the mind map in the moment its file is deleted, and brings the file back as another mind map. Seen failing first with the message the Build workflow gave: eight seconds without the mind map |
| "a second start asks the administrator to sign in ..." of `test/e2e/set-up.mjs` waited eight seconds for the sign-in after signing out, once. It fails in the cloud session in about one run of twelve | The administration portal, specification 101 | Not of this phase and not changed here: after a new password the sign-in form was listened to twice, so the administrator was signed out twice, the second was refused, and the page went to the login page of the user portal. etalii.adp #1008 repairs it, and is merged into this branch |
| The file `contract` of the unit tests was cancelled at its thirty seconds in one of two runs of the whole suite in the cloud session; alone it takes 22 seconds, and the next whole run passed | `test/unit/run.mjs` | Said, and not changed in this phase: it is the room the unit tests that start git have, which section 7 found on Windows, and which Peter asked on 2026-12-05 to have repaired as work of its own after this phase |
