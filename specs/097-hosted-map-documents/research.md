# Research: Map Documents in a Real Workspace of the Solution IDE Concept

Decisions the plan rests on. Each says what was chosen, why, and what else was weighed. What is said of the concept was read from its code on 2026-12-04 (`hosts/_experiments/hosted/` at `a63b4fad`, the merge of etalii.adp #973), and what is said to be measured was measured there, on Linux. Peter's choice on the decision card of 2026-12-04 is decision R1.

## R1. A map's data stays in its own file

- **Decision**: a map document is its own file, which the `.adp` of its level lists with its id, file, name and kind. Nothing of the map is written into the `.adp`. Peter chose "Approve as written" on 2026-12-04, over "Keep the map's data inside .adp".
- **Why**: it is how the examples keep them today, so every example file opens unchanged, and it is how spec 096 keeps every document: the `.adp` of a level lists an element with its id and its file, and the file holds the document.
- **Weighed**: the map's data inside the `.adp` of its level, which is one reading of "persisted in the document .adp file". It would be a new format, would move every example map, and would make one file change for two reasons.

## R2. The files keep the shape the showcase reads

- **Decision**: the four files hold JSON, in the shape their tool's `tools-document.ts` describes, as the examples hold them.
- **Why**: Peter asked for the minimum ("No need to make it more realistic"), and FR-005 holds it. Measured: each of the eleven example files parses, and written again as below is the same bytes.
- **Weighed**: FreeMind's XML for `.mm`, the text of OnlineWardleyMaps for `.owm`. Both are a later feature; the endings were chosen with them in mind.

## R3. A file a tool writes is laid out one thing to a line

- **Decision**: what a tool writes to a real file is `JSON.stringify(document, null, 2)` and a line end at its end. The showcase, whose storage has no file and gives no version, writes as it did.
- **Why**: it is the layout of the examples (R2: byte for byte), so opening and saving a document that was not changed leaves its file as it is, and a change to one element is the lines of that element (FR-006, SC-003). Measured in #973: a layer's colour is one line removed and one added, and a value of a feature the same.
- **Weighed**: keeping the bytes of the file and changing only the span of what changed, as FBL does with splices. It is what a real binding would do, and far more than the minimum; the layout is fixed, so the outcome is the same for a file the IDE wrote. A file a person laid out otherwise is laid out anew on the first change, which the contract says.

## R4. A kind is enabled by the switch spec 096 left for it

- **Decision**: `files: true` in the kind's `tools-kind.ts`. The catalogue of a real workspace (`realCatalogue`) keeps the tool of a kind that says so, and gives every other kind that keeps a document the text editor.
- **Why**: spec 096 built it for this (its storage contract: "`Kind` adds `files`: whether its tool is enabled for real files"). The four tools read and write through the content store alone, by one function (`editor()` in `src/ide/tools/shared.ts`), so nothing in a tool has to change.
- **Weighed**: nothing else.

## R5. A change of a tool is a command of its own

- **Decision**: each write of a tool is one command in the history, which Undo takes back alone. A text that is typed stays one command with what was typed before it, as spec 096 built it.
- **Why**: FR-003 has every gesture do what it does in the showcase, where each change of a tool is one step of Undo. Found in #973: the program joined a tool's writes as it joins typing, so one Undo took back three changes.
- **Weighed**: joining the changes of one element, as typing a name is many writes. The showcase does not join them either.

## R6. A tool goes on showing while its file is read again

- **Decision**: a document a tool shows from a real file is held until the file was read again, and what a tool wrote is what is held from the moment the write is answered. A document that changed again while it was being read is read once more.
- **Why**: a map that went blank at each save is not what the showcase shows (FR-002). Found in #973: the page let go of every document at the first change it was told of, and of a document at each change to it, which nobody saw while every document was text.
- **Weighed**: sending the document with the change, as the storage in the page does. The program would read a file for every connection that holds it open; reading it again when asked is what it does for text.

## R7. A file its tool cannot read is the error spec 096 has for it

- **Decision**: `project-format.md`, section 9, "A file its tool cannot read". The file is read as text; where its kind's tool reads real files and is not the text editor, it is an error when it is empty, is not JSON, or is JSON and not the shape the tool reads. The error names the file and what is wrong. The tool shows that it cannot read the file and no document, the tool's own write is refused, and "Open as Text" on the row of the Problems opens the file beside its item, where it is put right. A file with conflict markers is the conflict it already is.
- **Why**: FR-011 and FR-012, and Peter's ruling of spec 096 that errors show in the error panel and the files they touch cannot be changed with their tools. "As text" is how spec 096 repairs a settings file, so nothing new is built for it.
- **Weighed**: drawing what could be read of the file. FR-012 forbids it, and a tool that wrote back would lose the rest.

## R8. What a tool reads is said in the tool's folder

- **Decision**: a file `tools-reads.ts` beside each of the four tools, with one function that takes what was parsed and answers what keeps the tool from reading it, in words, or nothing. It checks what the tool would fail on, and no more: for a mind map a central topic with a text, and branches that are lists of the same; for a Wardley map components with a name, a visibility and an evolution that are numbers, and needs that are pairs of places that exist; for a map view a list of layers with a name and a colour; for GeoJSON data a `FeatureCollection` with a list of features, each with a geometry of a known type and its coordinates.
- **Why**: the concept's rule that what one tool is, is in that tool's folder, and the constitution's that a thing is said once. The program and a unit test over the examples use the same function.
- **Weighed**: JSON Schema, as the settings of a kind have (`tools-settings-schema.json`). The program would need a validator, which is a dependency, and the words of an error would be a schema's. A schema per document is worth having once a tool engineer specifies a tool type; this concept's tools are code.

## R9. A map view finds its data by the id of the item

- **Decision**: a layer names its data by the id the `.adp` of the data's level gives it, as the examples do. The tool asks the hierarchy for the item, which reads the levels down to it, and offers the GeoJSON documents of the whole project to choose from, which the hierarchy finds by their kind.
- **Why**: it is what the showcase does, and spec 096 built both: `Reveal` by an id and `Find` by kinds read the levels nobody opened. Measured in #973: a map draws its four layers while the level that holds its data is closed.
- **Weighed**: naming the data by its path. A rename or a move of the data would break the map; an id does not change.

## R10. A file that is read-only on disk

- **Decision**: a document whose file the system does not let the person write is read with the reason, shows in its tool, and is not changed there: the tool is locked as it is for linked content, the reason shows where the reason of linked content shows, and a write is refused with code `read-only` and nothing written.
- **Why**: the specification's edge cases. Spec 096 did not meet the case: its save writes a file beside the one that is there and renames it over, which on Linux and macOS replaces a file that is read-only.
- **Weighed**: leaving it as spec 096 has it. A person who marks a file read-only would see it replaced.

## R11. The showcase is compared document by document

- **Decision**: a test opens each of the eleven documents in the showcase and in a real workspace on a clone of the examples, and compares what the document area draws, element for element, with what differs by nature left out (the tiles of the map, which the test answers itself in both).
- **Why**: SC-001 asks for a comparison that finds no difference, and the showcase is built from the same example files with the same ids, so the two can be compared as they are drawn.
- **Weighed**: comparing pictures. A picture differs by a pixel of a font; what is drawn does not.

## R12. Where the long runs go

- **Decision**: the checks and the tests run in the Build workflow's `hosted-experiment` job on Linux. The runs on Windows that SC-006 asks for are on Peter's computer, as spec 096's were, and are written down in the record.
- **Why**: Peter's choice for long runs (2026-11-25), and spec 096's own practice.
- **Weighed**: a Windows runner in the Build workflow, which the repository does not have.
