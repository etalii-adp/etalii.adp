# Feature Specification: The Music Engraving Designer, a Designer That Shows and Edits LilyPond Scores as Sheet Music

**Feature Branch**: `features/120-plicea-music-engraving` (written on a cloud session's branch, `claude/project-thread-o3tibt`)

**Created**: 2026-12-15

**Status**: Approved by Peter on a card (2026-12-15, 23:06 UTC, "Approve as written"). On a card (2026-12-15, 22:53 UTC, "Plicea engraves itself") Peter chose that Plicea draws the score in its own code, online and on the desktop, with no install, and that LilyPond's own output is only the reference the tests compare against (FR-020, FR-040).

**Input**: Peter, 2026-12-15: "Add a specification for a new tool called Music Engraving Designer. Id is "arts-music-engraving". It should be a designer that visualizes sheets of notes, as per how Lilypond and other tools visualize musical information. Format of storage is in lilypond (.ly) files, so create a lark grammar to work with those. Find open source lilypond examples (also expansive ones) and add them as examples to the atlas example. Make it possible for the user to view and edit musical compositions, using the property grid and the toolbox. Make sure the visual representation is sound. Validate it from other sources. also for multi-file, multi-instrument and multi-sheet compositions."

## Context

Music is written down by engraving: notes, rests, clefs, keys, bars and words are set on staves and pages by rules that centuries of printed music settled, so that a player reads it at a glance. LilyPond is the open-source program that engraves music from plain text: a `.ly` file says what the music is, LilyPond decides where every sign goes, and its output is widely held to match fine hand engraving. Because the file is text, scores written in it live well in git, and large ones are split over many files joined with `\include` (one file per instrument, per movement, or for shared settings).

What LilyPond lacks is a view that answers as one types or clicks: a person edits text, runs LilyPond, and reads a PDF. This feature brings a LilyPond score into Plicea as a designer by ADP's terminology: the **Music Engraving Designer**, `arts-music-engraving`, the first tool of a new family, the arts. It shows the score as sheet music, page by page, and lets a person change it through the Properties and the Toolbox, while the `.ly` files stay the one place the music is kept, readable by LilyPond itself.

### The language

LilyPond's input language is large and open-ended: besides its music syntax it embeds Scheme (`#(...)`, `$(...)`), so a file can compute music and change LilyPond's own behaviour. No reader outside LilyPond can draw every file as LilyPond does. This specification therefore separates three things:

- **reading**: every file of LilyPond 2.26 (the stable release since 21 April 2026) and of the older forms the examples use is read into a tree, Scheme included as opaque expressions, without a parse error;
- **drawing**: a stated set of music is drawn (FR-016); what falls outside it is shown in its place as a marked gap, with a warning in the Problems, never dropped silently;
- **writing**: an edit changes only the text it is about; everything else, the comments, the layout of the text, the Scheme and what is not drawn, is kept byte for byte.

### Example scores found for the Atlas example

Research for this specification (2026-12-15) searched the Mutopia Project, whose scores are LilyPond sources each under a licence their contributor chose: public domain (CC0), CC BY, or CC BY-SA. Share-alike is refused for examples in this project, and a score whose own files disagree about its licence is refused too. Candidates that fit, by the licence their own header states (re-checked when they are taken):

| Score | Why it is wanted | Size | Licence stated |
| --- | --- | --- | --- |
| Tchaikovsky, Violin Concerto in D, Op. 35, all three movements | Full orchestra and a soloist, many pages, one file per part | 76 files, about 12,800 lines | Public domain (CC0) |
| Mozart, Piano Concerto No. 23, KV 488 | Orchestra with piano (a grand staff), parts and full score from shared files | 64 files, about 6,800 lines | Public domain (CC0) |
| Mendelssohn, Psalm 42 "Wie der Hirsch schreit", Op. 42 | Choir and orchestra: words under the notes | 69 files, about 12,400 lines | Public domain (CC0) |
| Haydn, String Quartets Op. 76 (six quartets) | The most expansive: four instruments, six works, 183 files | about 23,600 lines | Public domain (CC0) |
| Mozart, Eine kleine Nachtmusik, KV 525 | A middle-sized string score, a good first one to open | 44 files, about 3,300 lines | Public domain (CC0) |
| Beethoven, Piano Sonata Op. 13 "Pathétique", first movement | One file, piano, several pages | 1 file, about 780 lines | Public domain (CC0) |
| Schubert, "Einsamkeit" from Winterreise, D 911 | One file, voice and piano with words | 1 file, about 260 lines | Public domain (CC0) |

Refused: Beethoven's Third Symphony, Bach's BWV 988 and BWV 1055, Beethoven's Op. 131 and Buxtehude's Membra Jesu nostri (CC BY-SA); Dvořák's Seventh Symphony (its files say "public domain", "CC0" and "under GNU license" at once); Handel's Messiah (its header says CC BY 4.0, its tagline CC BY 3.0).

Every Mutopia score is also published as a PDF engraved by LilyPond, and most are taken from an older printed edition that IMSLP holds as a scan; together these are the other sources the drawing is held to (FR-040 to FR-044).

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A new designer, id `arts-music-engraving`, named Music Engraving Designer | FR-001 to FR-006 |
| C2 | Sheets of notes drawn as LilyPond and other engravers draw them | FR-016 to FR-027 |
| C3 | Kept in LilyPond `.ly` files, read through a Lark grammar | FR-007 to FR-015 |
| C4 | Open-source LilyPond scores, expansive ones too, in the Atlas example | FR-045 to FR-049 |
| C5 | Viewing and editing compositions through the Properties and the Toolbox | FR-028 to FR-039 |
| C6 | A sound drawing, validated against other sources, for multi-file, multi-instrument and multi-page scores | FR-040 to FR-044, SC-003 to SC-006 |
| C7 | Everything a tool of Plicea does (Problems, backend checks, agent, collaboration, dependencies, shared look, gestures, onboarding) | FR-050 to FR-060 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person reads a score as sheet music (Priority: P1)

A person opens the Atlas Platform example and, under Arts, opens "Eine kleine Nachtmusik". The designer shows its first page as a printed score would: the title and composer at the top, four staves braced together with the instrument names at their left, clefs, the key of G major, the time signature, and the notes, rests, beams, slurs, dynamics and bar numbers. They scroll through the pages, zoom in on a passage, and fit a whole page to the window.

**Why this priority**: showing the music is what the designer is for, and every other story builds on it.

**Independent Test**: open each example of the Atlas example and compare its pages with the PDF LilyPond engraves from the same files (FR-040).

**Acceptance Scenarios**:

1. **Given** a `.ly` file of the drawn set (FR-016), **When** it opens, **Then** its music shows on pages, with every staff, clef, key, time signature, note, rest, bar line and sign of the file in its place.
2. **Given** a score of several pages, **When** the person scrolls, **Then** the pages follow one another as sheets of the paper size the file sets (A4 when it sets none), with page numbers, and the toolbar says which page is shown and how many there are.
3. **Given** an open score, **When** the person zooms or fits a page or the width to the window, **Then** the drawing scales without losing sharpness and the same music stays in view.
4. **Given** a file with something outside the drawn set, **When** it opens, **Then** that place shows a marked gap of the length the music takes, and the Problems has one warning for it that names the construct and its line.

---

### User Story 2 - A person opens a score of many files and many instruments (Priority: P1)

The person opens the Tchaikovsky Violin Concerto: one main file that includes a file per part and a file of shared settings. The designer shows the full score, with the solo violin above the orchestra grouped by family, and long rests of the winds shown as the file asks. From a dropdown in the toolbar they choose to see the solo violin's part alone, as its own book of pages, and then the second movement only.

**Why this priority**: Peter asked explicitly for multi-file, multi-instrument and multi-page scores, and real scores are like this.

**Independent Test**: open the concerto, the Haydn quartets and the Mozart concerto; compare the full score and two parts of each with LilyPond's engraving of the same files.

**Acceptance Scenarios**:

1. **Given** a file that includes others (`\include`, relative to the file or to the folder of the score), **When** it opens, **Then** the music of all of them is shown as one score, and the Problems names any included file that is missing or cannot be read, with the line that includes it.
2. **Given** a score with several `\book`, `\bookpart` or `\score` blocks, **When** it opens, **Then** the toolbar offers each one to show, by its title, and shows the first by default.
3. **Given** staff groups, braces and brackets, **When** the score shows, **Then** the staves are grouped and named as the file says, and the names shorten on later systems where the file gives short names.
4. **Given** a file that only defines music and is included by others, **When** the person opens it alone, **Then** the designer shows the music it defines, each named variable as its own staff, and says in one line which files include it.

---

### User Story 3 - A person edits a note through the Properties and the Toolbox (Priority: P1)

The person clicks a note. It is selected, and the Properties show its pitch, octave, duration, dots, accidental, tie, and the articulations and dynamic on it. They change its duration from a quarter to an eighth: the bar is engraved again and the notes after it in the bar move. From the Toolbox they drag a rest into the bar, then a slur from one note to another, then a forte under the first note. Undo takes each step back; the text of the `.ly` file changed only where the music did.

**Why this priority**: editing through the Properties and the Toolbox is what Peter asked for, beside viewing.

**Independent Test**: make each kind of edit in the Toolbox and the Properties on an example, read the file as text, and run LilyPond on it: it must engrave without error, and the text outside the edit must be unchanged.

**Acceptance Scenarios**:

1. **Given** a selected note, rest, chord, bar, staff or score, **When** the Properties show, **Then** they show the fields of that element (FR-030) and changing one changes the music and the file at once, as one step of Undo.
2. **Given** the Toolbox, **When** the person drags an element onto the score, or chooses it and clicks a place, **Then** it is inserted at that place in the music, at the pitch the vertical position gives on that staff.
3. **Given** an edit that makes a bar too long or too short, **When** it is made, **Then** the score shows it as LilyPond would (the bar line where the time says) and the Problems warns which bar does not add up; the edit is not refused.
4. **Given** an edit to music that comes from an included file, **When** it is made, **Then** the included file is the one that changes, and an edit to music used in several places (a variable used twice) changes it everywhere, as the file says it should.
5. **Given** a selection of several notes, **When** the person transposes it, or changes the duration of all, from the Properties or a context menu, **Then** all of them change in one step.

---

### User Story 4 - A person writes a new piece (Priority: P2)

The person adds a Music Engraving Designer document to their own project. It starts as a short score of one staff in treble clef, 4/4, with a title they are asked for in the Properties. They add a second staff for a piano left hand from the Toolbox, set its clef to bass, enter notes from the keyboard (letter names, numbers for durations, arrow keys to move), and add words under the melody in the Properties of the staff.

**Why this priority**: making new music completes the designer, but reading and changing existing scores comes first.

**Independent Test**: create a new document, write eight bars on two staves with words, close and reopen it, and engrave the file with LilyPond.

**Acceptance Scenarios**:

1. **Given** a level that takes documents, **When** the person adds a Music Engraving Designer, **Then** it is made as one `.ly` file that LilyPond engraves without error and that opens with no problem in the Problems.
2. **Given** a chosen place in the music, **When** the person types a note name, a duration, an accidental or a rest key, **Then** the note is entered there and the cursor moves past it.
3. **Given** a staff, **When** the person types words for it in the Properties, **Then** they show under the notes, one syllable per note, as LilyPond places them.

---

### User Story 5 - A person or the agent works on the same score (Priority: P2)

The person asks the agent to "add a crescendo from bar 12 to bar 16 in the first violin and make bar 20 a fermata". The agent reads the score's structure, makes both changes, and they show at once and can be undone. Later a colleague joins a collaboration and edits the cello part while the person edits the violin; each sees the other's notes appear.

**Why this priority**: the agent and collaboration are part of every Plicea tool, and must stay in step with what the designer can do.

**Independent Test**: run every agent function of the tool on an example and check the file; edit one score in two windows of a collaboration and compare.

**Acceptance Scenarios**:

1. **Given** the agent a person set, **When** it is asked about a score, **Then** it can read the score's books, staves, bars and notes and each element's properties, and make every edit the Properties and the Toolbox make, through functions with titles, effects and typed parameters (FR-050).
2. **Given** two participants of a collaboration, **When** both edit the same score in different staves, **Then** both edits land in the files and both see both, within the time collaboration gives every tool.

---

### User Story 6 - A person new to Plicea opens a score (Priority: P2)

A person opens the online version of Plicea for the first time, opens the Atlas Platform example, finds Arts, and opens the Pathétique. The music shows without an install, a sign-in or a setting. They click a note, see its pitch in the Properties, and change it.

**Why this priority**: a tool that needs help to start with fails its first user.

**Independent Test**: a person who has never used Plicea does this without help, and the Problems stays empty.

**Acceptance Scenarios**:

1. **Given** the online version and the program, **When** a person opens any example score, **Then** it shows with no install, no setting and no problem in the Problems.

### Edge Cases

- A file is not valid LilyPond (an unclosed brace, a misspelled command): the Problems lists each error with its line; the designer shows what it could read up to the error and a marked gap after it, and editing in the designer is refused, with a line that says why, until the text is fixed.
- A file computes music in Scheme: the Scheme is kept; where the music it makes cannot be known, a gap with a warning stands in its place.
- A file uses a newer or older `\version` than the reader knows: it is read as far as it can be, and the Problems says which version the designer reads.
- `\include` names a file outside the project, a LilyPond system file (`"english.ly"`, `"articulate.ly"`), or forms a cycle: system files are known by name; a file outside the project is not read and a cycle is stopped, each with a warning.
- The same file is open as text and in the designer: an edit in either shows in the other at once.
- A score of thousands of bars (the Haydn quartets together): pages are engraved as they come into view, and the first page shows within the time SC-002 sets.
- Pitches in another language (`\language "deutsch"`, `"english"`, `"italiano"`): read and written in the file's own language.
- Relative (`\relative`) and absolute pitches, `\transpose` and `\fixed`: the Properties show the sounding pitch and an edit is written in the form the file uses there.

## Requirements *(mandatory)*

### Functional Requirements

**The tool**

- **FR-001**: Plicea **MUST** offer a designer, the Music Engraving Designer, of the kind `adp/arts-music-engraving`, in the set of ADP's own tools, as the first tool of a new family, Arts, with its own icon and icon colour.
- **FR-002**: A document of it **MUST** be kept as LilyPond files: one `.ly` file that is opened, and the `.ly` and `.ily` files it includes.
- **FR-003**: It **MUST** be offered wherever documents are offered (Toolbox, New menu), and a `.ly` file **MUST** open in it; an `.ily` file **MUST** open in it as music to be included (User Story 2, scenario 4).
- **FR-004**: Its file **MUST** be shown as text, in the row of views, beside the designer, with LilyPond's syntax coloured.
- **FR-005**: A new document **MUST** be a short, valid score (one staff, treble clef, 4/4, one empty bar, a title) that LilyPond 2.26 engraves without error.
- **FR-006**: The tool's documentation **MUST** say what it draws and edits of LilyPond, and what it keeps but does not draw.

**Reading and writing the files**

- **FR-007**: The files **MUST** be read with a grammar written in Lark and read through Plicea's library of Lark (the `@etalii/lark` package), as every grammar of ADP is; no other parser generator and no hand-written parser.
- **FR-008**: The grammar **MUST** read the whole input language of LilyPond 2.26 and the older forms the examples use, Scheme expressions included as opaque parts, such that every file of the Atlas example's scores and of LilyPond's own input regression tests reads without a parse error.
- **FR-009**: Reading **MUST** keep the place of every part in its file, so that the drawing, the Problems and the text view point to the same line and column.
- **FR-010**: Writing **MUST** change only the text an edit is about; reading and writing a file without an edit **MUST** give it back byte for byte, whatever its spacing, comments and line endings.
- **FR-011**: An edit **MUST** be written in the form the file already uses there: its pitch language, relative or absolute pitch, durations written or left implied, and its spacing and indentation.
- **FR-012**: `\include` **MUST** be followed relative to the including file and to the score's folder; LilyPond's own system files **MUST** be known by name and not read from disk; a missing file, a file outside the project and a cycle **MUST** each be a warning in the Problems.
- **FR-013**: Variables (`name = { ... }`) and their uses (`\name`) **MUST** be resolved, so that music defined once and used in a part and in the full score is one music.
- **FR-014**: The program **MUST** check the files of a score whenever one of them changes, on the backend, and list every syntax error, unknown command, unresolved variable, missing include and bar that does not add up in the Problems, with file, line and column.
- **FR-015**: The grammar and its reader **MUST** be part of the tool and offered to other tools as its public code, under the rules for tool dependencies (FR-056).

**Drawing**

- **FR-016**: The designer **MUST** draw at least: staves of any count with braces, brackets and staff groups and instrument names; treble, bass, alto, tenor, percussion and octave clefs and clef changes; key signatures and key changes; time signatures, changes and partial bars; notes and rests from breve to 128th, dotted and double-dotted, chords, tuplets, grace notes, ties, beams (automatic and manual), slurs and phrasing slurs; accidentals by LilyPond's default rules, cautionary and forced; full-bar and multi-bar rests; voices on one staff (`<< { } \\ { } >>`); bar lines of every kind, repeats with volte; articulations, ornaments, fermatas; dynamics, hairpins and text spans; tempo marks, rehearsal marks and text marks; chord names and figured bass; lyrics under a staff and several verses; headers (title, subtitle, composer, arranger, opus, instrument, dedication, copyright, tagline); bar numbers; page numbers.
- **FR-017**: Anything outside FR-016 **MUST** be shown in its place as a marked gap of its length in the music, with one warning in the Problems that names it and its line, and **MUST** be kept in the file unchanged.
- **FR-018**: The music **MUST** be laid out on pages of the paper size and orientation the file sets (A4 portrait by default), with systems broken into lines and lines into pages, and with the breaks the file forces (`\break`, `\pageBreak`, `\noBreak`) honoured.
- **FR-019**: The designer **MUST** draw any `\book`, `\bookpart` and `\score` of the file on its own, chosen from a dropdown, and a part extracted by the file (a book of one instrument) as that part's pages.
- **FR-020**: Plicea **MUST** engrave the music itself, in the program and in the online version alike, with no external program installed (Peter, card of 2026-12-15 22:53 UTC).
- **FR-021**: The engraving **MUST** follow the conventions of fine engraving that LilyPond follows (Context): note spacing by duration, stems and beams by staff position, accidentals and dots placed without collisions, slurs and ties around noteheads, lyrics aligned to their notes.
- **FR-022**: The signs **MUST** be drawn with a music font that follows SMuFL (Standard Music Font Layout), under a licence compatible with Apache-2.0, held as a tool the designer declares as a dependency (FR-056).
- **FR-023**: A page **MUST** be drawn again only where an edit changed it; pages out of view **MUST NOT** be engraved until they come into view.
- **FR-024**: The designer **MUST** offer zoom, fit page, fit width, a page indicator, and a choice of one page at a time, pages side by side, or a continuous scroll of systems.
- **FR-025**: The selected element **MUST** be marked in the drawing and its text in the text view; moving the cursor in the text view **MUST** select the element in the drawing.
- **FR-026**: The drawing **MUST** follow Plicea's light and dark appearance (paper and ink), and an Export **MUST** give the shown book as SVG per page and as one PDF.
- **FR-027**: The designer **MUST** play nothing; sound is out of scope (Assumptions).

**Viewing and editing through the Properties and the Toolbox**

- **FR-028**: Clicking an element **MUST** select it; dragging a frame with the left button **MUST** select the notes and rests in it; Shift and the shared selection keys **MUST** add to a selection; the canvas **MUST** follow Plicea's one mouse map (left drag frames, right drag moves the view).
- **FR-029**: The Properties **MUST** show the fields of the selection, in groups, with Plicea's shared editors and dropdowns; for a mixed selection, the fields its elements share.
- **FR-030**: At least these elements and fields **MUST** be shown and editable: score (title, subtitle, composer, arranger, opus, copyright, paper size, staff size); staff (instrument name and short name, clef, transposition, lyrics); bar (key, time, bar line, repeat, rehearsal mark, tempo, break before it); note and chord (pitch and octave of each note, duration, dots, accidental shown or cautionary, tie, articulations, dynamic, fingering, grace); rest (duration, dots, full-bar); tuplet (ratio); slur, phrasing slur, hairpin, text (start and end, text, above or below).
- **FR-031**: The Toolbox **MUST** offer, in groups: notes and rests by duration; accidentals and dots; clefs, keys and times; bar lines and repeats; ties, slurs, beams and tuplets; articulations, ornaments and fermatas; dynamics and hairpins; text, tempo and rehearsal marks; and a new staff of an instrument from a list of common ones.
- **FR-032**: A Toolbox element **MUST** be placed by dragging it onto the score or by choosing it and clicking a place, at the pitch the vertical position gives on that staff, and **MUST** be added to the selection where that is how it applies (an articulation on the selected notes).
- **FR-033**: The keyboard **MUST** enter and change music at a cursor: note names in the file's language, durations by number, `.` for a dot, accidentals, rest, arrow keys to move by note and by staff, up and down to change pitch by step and by octave, and Delete.
- **FR-034**: The context menu of a selection **MUST** offer at least Transpose, Change Duration, Add Tie, Add Slur, Make Chord, Split into Voices and Delete, none ending in an ellipsis.
- **FR-035**: Every edit, whether from the Properties, the Toolbox, the keyboard, the context menu or the agent, **MUST** be one command, undone by one Undo, and written to the file at once.
- **FR-036**: An edit to music from an included file or a variable **MUST** change that file or variable (User Story 3, scenario 4), and the Properties **MUST** say where the selected music is defined.
- **FR-037**: An edit that makes a bar add up wrongly **MUST** be made and warned of in the Problems, never refused.
- **FR-038**: An edit to a construct that is kept but not drawn **MUST** be refused, with the reason in the Problems; the person can still change it in the text.
- **FR-039**: Editing **MUST** be refused while the file has a syntax error, with a line in the designer that says why; the text view stays editable.

**A sound drawing**

- **FR-040**: The drawing **MUST** be held, by automated tests, to LilyPond 2.26's own engraving of the same files: for every example score and a test set of short scores, each covering one construct of FR-016, the same pages, systems and bars per system, and the same notes, rests, signs and words in each bar, in the same order and on the same staff line or space.
- **FR-041**: Where the Mutopia Project publishes a PDF of an example and an older printed edition is its source, the tests **MUST** also compare the example's content (notes, rests, signs and words per bar) with that PDF, and a reviewed sample **MUST** be compared with the printed source, the findings recorded beside the example.
- **FR-042**: The test set **MUST** cover a multi-file score, a score of ten instruments or more, a score of more than twenty pages, a part extracted from a full score, a piano grand staff, several voices on one staff, lyrics with several verses, and each clef, key and time of FR-016.
- **FR-043**: The positions of signs **MUST** be compared with LilyPond's within a tolerance the plan sets and states, and the differences found **MUST** be recorded per example, so that improvement can be measured.
- **FR-044**: Every difference from LilyPond's engraving that a reader would read as different music (another pitch, duration, order, staff or word) **MUST** be a failing test, never a recorded difference.

**The examples**

- **FR-045**: The Atlas Platform example **MUST** hold a new area, Arts, with the scores of the Context table that are still under a permitted licence when they are taken, kept as their source published them, their folder structure and `\include`s intact.
- **FR-046**: Only scores under the public domain, CC0 or CC BY **MUST** be taken; share-alike and scores whose files state conflicting licences **MUST NOT** be; the licence **MUST** be read from the score's own files and re-checked when it is taken.
- **FR-047**: Each score **MUST** carry beside it its licence text, its source (address, the Mutopia id, the version taken), its original printed source, and any change made to it (such as an update of its `\version` with LilyPond's own `convert-ly`), and what it does not demonstrate.
- **FR-048**: Every example **MUST** open with no error in the Problems and engrave without error with LilyPond 2.26.
- **FR-049**: The examples **MUST** include at least one score of more than 100 files or 20,000 lines, one of more than 10 instruments, one with a choir and words, and one single-file piano piece.

**Plicea's rules**

- **FR-050**: The agent a person set **MUST** be able to read a score's books, staves, bars, notes and their fields, and make every edit the Properties, the Toolbox and the context menu make, through functions that each carry a title and an effect, with typed, checked parameters (a staff by name or number, a bar by number, a pitch as a note name and octave), never a JSON or LilyPond string to be parsed; the functions **MUST** change with the tool.
- **FR-051**: In a collaboration the score **MUST** be shared as its files, and edits of two participants to different music **MUST** both land; collaboration **MUST** change with the tool.
- **FR-052**: Every error and warning of the tool **MUST** go to the Problems panel and nowhere else, never as a notification.
- **FR-053**: Tabs, dropdowns and menus **MUST** be Plicea's shared ones; no menu item ends in "..." or "…".
- **FR-054**: The canvas **MUST** use Plicea's one mouse map (FR-028) and its gesture settings.
- **FR-055**: All of the tool's code **MUST** be in its tool folder, `src/tools/adp-users/arts-music-engraving/`; no code of it elsewhere under `src/tools` and no generated gatherer.
- **FR-056**: What it uses of shared or external libraries (the Lark library, the music font, any engraving library) **MUST** come from tools it declares as dependencies, each packaged as a Plicea tool, under licences compatible with Apache-2.0.
- **FR-057**: A person new to Plicea **MUST** be able to open an example score and change a note without help, an install, a setting or a problem.
- **FR-058**: The tool **MUST** be listed in the ADP catalogue on akmeon.net with a screenshot, and in Plicea's documentation.
- **FR-059**: The online version of Plicea **MUST** offer the tool and its examples in full.
- **FR-060**: Example data **MUST** be data: no title, instrument or note of an example in the tool's code.

### Key Entities

- **Score**: the music of one opened `.ly` file and the files it includes; holds headers, paper settings, books.
- **Book**: one set of pages to engrave (`\book`, `\bookpart`, `\score`): a full score or a part.
- **Staff group and staff**: a bracket or brace and the staves in it; a staff has an instrument, a clef and voices.
- **Voice**: one line of music on a staff, a sequence of events.
- **Event**: a note, a chord, a rest, a spacer, or a change (clef, key, time, bar line), with duration and marks.
- **Mark**: an articulation, dynamic, slur, tie, hairpin, text or lyric syllable attached to events.
- **Variable**: named music defined once and used in one or more places.
- **Source file**: a `.ly` or `.ily` file, with the parts of the music read from it and their places.
- **Engraved page**: the drawn result of a book: systems, staves, bars and signs at positions.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every file of the examples and of LilyPond 2.26's input regression tests reads without a parse error, and reading and writing each without an edit gives it back byte for byte.
- **SC-002**: The first page of the largest example shows within 3 seconds of opening it, and an edit of one note shows engraved within 200 milliseconds.
- **SC-003**: For every example score, every bar of the designer's drawing holds the same notes, rests, signs and words, on the same staff and in the same order, as LilyPond 2.26's engraving of the same files.
- **SC-004**: For every example score, the number of systems and the number of pages are each within 10% of LilyPond's engraving of the same files (amended 2026-12-16 by Peter's card "Close: within 10%"; it asked 95% of the systems to break at the same bars and the same page count).
- **SC-005**: A person comparing three pages of each example with LilyPond's engraving, side by side, finds no collision of signs and no sign a musician would read differently.
- **SC-006**: Every edit the Toolbox, the Properties and the agent offer leaves files that LilyPond 2.26 engraves without error, checked by a test per kind of edit.
- **SC-007**: A person new to Plicea opens an example score in the online version and changes a note's pitch and duration within two minutes, without help and without a problem in the Problems.
- **SC-008**: Every edit in a collaboration of two participants on different staves lands in the files of both.

## Assumptions

- LilyPond 2.26.0 (21 April 2026) is the version the grammar and the tests are held to; LilyPond itself is used only to make the reference engravings the tests compare against (Peter's card, Status), so its licence (GPL) does not reach Plicea's code.
- "Other sources" for validation are LilyPond's own engraving, the Mutopia Project's published PDFs, and the printed editions they were taken from (scans on IMSLP).
- "Multi-sheet" is read as a score of many pages, and as several books (a full score and its parts) from one set of files.
- Sound (MIDI playback) is not asked and is out of scope; a later feature can add it.
- Importing or exporting MusicXML and other formats is out of scope; the files are LilyPond's.
- Scheme in a file is kept and never run; music that only Scheme makes is shown as a gap (FR-017).
- The Atlas Platform example grows an Arts area for these scores, though its other areas are about a data platform; the scores are there to show the tool.
