# Quickstart: checking the knowledge designer on its `.adp` file

How to see that the feature works, end to end, once its tasks are done. Each scenario names the success criteria it shows. The commands are for PowerShell on Windows, in a clone of etalii.adp at `C:\git\adp\etalii.adp`; on macOS and Linux only the paths differ. The form of the file and its errors are in [contracts/table-file.md](contracts/table-file.md).

## What is needed

- Node.js 22 or newer, and git 2.38 or newer, on the `PATH`.
- A clone of etalii.adp.

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm ci
npm run check
```

## 1. Each example table is one `.adp` file, and opens as the table (SC-001)

```powershell
node test/unit/run.mjs table-file
node test/e2e/tables.mjs "opens"
```

- The first holds each of the four example tables to the contract byte for byte: read and written again, the file is the same.
- The second starts the program on a clone of the Smart Charging Strategy example, opens "Technologies", "Stakeholders", "Milestones" and "Risks", and compares the rows, properties and views each shows with what the showcase shows.

By hand: `npm run workspace -- examples/smart-charging-strategy`, sign in, and open "Risks" under "Knowledge". It opens as the table, and not as text. In the folder `knowledge` there is one file a table, `risks.adp`, and no `risks.knowledge.yaml`.

## 2. A change is one line of that file (SC-002)

```powershell
node test/e2e/tables.mjs "one line"
```

- It adds a row, changes a cell, renames a property and adds a view, and after each reads the file and asks git: the change is there within a second, `git status` names the table's file alone, and `git diff` shows one line.
- It stops the program, starts it again, and finds every change. Undo takes each back, and the clone is as it was.

By hand, in the clone the program runs on: add a row to "Risks" and type its name, then

```powershell
git status --short
git diff
```

`git status` names `knowledge/risks.adp` alone, and `git diff` shows one added line.

## 3. Two people merge without a conflict (SC-003)

```powershell
npm run test:merge
```

- Beside the levels of spec 096 it makes two clones that each change one table, ten times, and then two clones that each add a row and a property to it, merges one into the other with git itself ten times, and reads the table: no conflict, and both rows and both properties are there.

## 4. Every function, in the showcase and on a clone (SC-004)

```powershell
node test/unit/run.mjs table-operations
node test/unit/run.mjs table-query
node test/e2e/tables.mjs
node test/e2e/run.mjs "knowledge"
```

- The first two ask every operation and every rule of a view without a browser: the comparisons of each type, the conversions of a change of type, the keys of a group, the calculations of each type.
- The last two make every gesture of FR-012 to FR-027 in a browser, on a clone and in the showcase, and after each compare the table with what the definition says the gesture does.

By hand, on "Risks": add a view from the `+` after the tabs and rename it in its tab; open the settings control and add a filter, two sorts and a grouping; press a column's header and change its type; edit a cell of each type in place; tick three rows and set one property for all three; choose a calculation under a column; add a relation to "Milestones", pick two rows in a cell and make a third by typing a name that is no row. One Undo after the last takes the new row out of "Milestones" and out of the cell.

## 5. A file that cannot be read is an error, and is repaired as text (FR-010)

```powershell
node test/e2e/tables.mjs "cannot be read"
```

- It leaves a table's file empty, cut short, with a key the form does not know, with two different lines for one row and with the markers of a conflict. Each is in the error panel within two seconds with what is wrong, the tool says it cannot read the file and draws no table, "Open as Text" opens it, and repairing it brings the table back.

## 6. The look is the concept's (SC-005)

```powershell
node test/e2e/table-look.mjs
node test/unit/run.mjs tools
```

- The first reads the computed fonts, colours and spacing of the table's parts on the same data and view and compares them with the record made before the feature.
- The second reads the table's styles and refuses a colour value and a font name.

## 7. A table of two thousand rows (SC-006)

```powershell
node test/e2e/tables.mjs "two thousand"
```

- It makes a table of two thousand rows in a clone, opens it, scrolls to its end and changes a cell, and measures that the page goes on answering and that the file differs in one line.

## 8. Everything else is as it was (SC-007)

```powershell
npm test
node test/e2e/record.mjs dist test/out/after.json
node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json 10
```

- Every check of the showcase and of a real workspace passes. The walk differs from the record in the pages of the knowledge tables alone, by the lines of `test/golden/allowed.json`.
- On Windows the same commands are run on Peter's computer and written down in the feature's record.
