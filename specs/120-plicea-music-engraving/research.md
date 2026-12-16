# Research: Music Engraving Designer

Research for the plan of spec 120, 2026-12-15, against etalii.adp.ide.plicea `develop` at `4090d33`.

## R1. Reading LilyPond's modal language with an LALR(1) grammar

**Decision**: one Lark grammar, `format/lilypond.lark`, read with `@etalii/lark` 0.4.0 in LALR mode with its contextual lexer, plus a post-lexer (`postlex`, offered by 0.4.0) that keeps a stack of LilyPond's input modes (notes, lyrics, chords, figures, drums, markup, Scheme) and turns the words of each mode into that mode's terminals. The mode is pushed by the command that opens it (`\lyricmode`, `\addlyrics`, `\lyricsto`, `\chordmode`, `\chords`, `\figuremode`, `\figures`, `\drummode`, `\drums`, `\markup`, `#`, `$`) and popped at the brace, bracket or closing parenthesis that ends what it opened. Scheme is read as balanced S-expressions with strings, comments (`;`, `#| |#`) and characters, kept as one opaque node with its text and place. Every token keeps its offset, line and column; comments (`%`, `%{ %}`) and the space between tokens are kept as trivia on the token that follows, so the writer can splice without losing them.

**Rationale**: Peter's rule puts every LALR(1) grammar on the EtAlii Lark packages; LilyPond's own parser is Bison (LALR(1)) with a lexer that switches states the same way, so the shape is known to fit. The contextual lexer alone cannot tell `a4` as a note from `a4` as a lyric syllable; the mode stack can.

**Alternatives considered**: one grammar per mode joined by hand (duplicates the music expression rules); a hand-written lexer (excluded by the rule); Lark's Earley mode (slower and ambiguous, and not LALR).

**Check**: the grammar is held by reading every `.ly`/`.ily` of the examples and of LilyPond 2.26's `input/regression/` without a parse error (SC-001); LilyPond's regression inputs are fetched by the test job at tag `v2.26.0` from `gitlab.com/lilypond/lilypond` (reachable from CI and from this container) and never committed (R6).

## R2. What draws the signs

**Decision**: VexFlow 5.11 (MIT, published 2026-11-24), which carries the SMuFL fonts Bravura, Petaluma and Gonville under the SIL Open Font Licence 1.1; Bravura is used. It is packaged as the library tool `library-vexflow`, whose public face draws one system (staves, clefs, keys, times, notes, rests, accidentals, dots, stems, beams, tuplets, ties, slurs, articulations, dynamics, lyrics) into SVG at positions the engraver gives. The engraver (R4) decides widths, breaks and vertical placement; VexFlow formats within a measure and draws.

**Rationale**: Peter chose that Plicea engraves itself (card, 22:53 UTC). VexFlow is the most complete engraving library in TypeScript with a licence compatible with Apache-2.0, and works in the browser with no WebAssembly.

**Alternatives considered**: Verovio 6.4 (LGPL-3.0-only, WebAssembly, reads MEI/MusicXML/Humdrum, not LilyPond: every edit would be translated and the result is harder to tie back to the text); OpenSheetMusicDisplay 3.0 (BSD-3, MusicXML only, on VexFlow anyway); abcjs (ABC notation only); writing glyph placement from nothing (months).

## R3. A score over several files

**Decision**: the item is the `.ly` file that is opened. Its `\include`s are resolved relative to the including file, then to the item's level folder, as LilyPond does with its default include path; the files are read through `ide-hierarchy.file(owner, path)` on the page and through files beside an item on the service (part A), and saved with `saveFile`, or with the new `saveFiles` where one edit changes several files. LilyPond's own system files (`english.ly`, `deutsch.ly`, `articulate.ly`, `predefined-guitar-fretboards.ly`, the language files and the rest of `ly/` at 2.26) are known by name from a list in `format/system-files.ts` and never read. A path that leaves the project, a missing file and a cycle each give a warning in the Problems on the including line. `.ily` files open in the same designer through the kind's `also: ['.ily']` (part A); opened alone, each variable they define shows as its own staff (spec User Story 2, scenario 4), and the files that include them are found by a search of the level's `.ly` files.

**Rationale**: the Mutopia scores keep their parts in `-lys/` folders with relative includes (`\include "Common/defs.ily"`), which this reads as is (FR-045, kept as their source published them).

**Alternatives considered**: a kind stored as a folder of fixed names (`stored: [...]`) cannot hold an open-ended set of includes; copying included music into one file would break FR-045 and FR-010.

## R4. Engraving: spacing, breaking and incremental drawing

**Decision**: the engraver works by system. Horizontal spacing follows LilyPond's duration-based rule (space grows with the logarithm of a note's duration relative to the shortest in the system, with LilyPond's default `spacing-increment` and `shortest-duration-space` values), with fixed widths for clefs, keys, times and bar lines. Line breaking chooses breaks at bar lines that minimise a penalty of stretch and squeeze over the whole score (a Knuth-Plass style search, as LilyPond's optimal breaker), honouring `\break`, `\noBreak` and `\pageBreak`; page breaking fills pages by system height with LilyPond's default paper margins and staff size (20 pt), honouring the file's `\paper` and `#(set-global-staff-size ...)` where given as numbers. A change engraves again the systems from the changed bar to the first system whose break is unchanged, which is one system in the common case; pages out of view keep only their system breaks until they are shown.

**Rationale**: SC-004 asks the same breaks as LilyPond for 95% of systems; only an optimal breaker with the same spacing rule comes close. Engraving by system keeps an edit under 200 ms (SC-002).

**Alternatives considered**: greedy line filling (simpler, breaks differ often from LilyPond's); engraving the whole score on every change (seconds for the Haydn quartets).

## R5. Holding the drawing to LilyPond's own

**Decision**: a Scheme file `tests/reference/dump.ly`, given to LilyPond 2.26 with `-dinclude-settings=dump.ly`, adds an engraver that writes for every grob of the drawn set its kind, staff (by context id and instrument name), bar number, moment, pitch and duration where it has them, staff position, and its X and Y extent on its page; and for every system, its page and the bar that starts it. `tests/reference/make.mjs` runs LilyPond on every example and every construct score (`tests/constructs/*.ly`) and writes one JSON per book under `tests/reference/`. The comparison tests read the same files with the designer, engrave them, and compare: content per bar (kinds, pitches, durations, order, staff, words) exactly (FR-044); system starts and page count (SC-004); positions within a tolerance of 0.5 staff space horizontally and 0.25 vertically, differences recorded per example in `record.md` (FR-043). The `music-reference` job of Build installs LilyPond 2.26.0 from its release on gitlab.com, runs `make.mjs`, and fails where the made JSON differs from the committed one, so a reference cannot drift from what LilyPond makes.

Mutopia's PDFs (made by Mutopia with the LilyPond version each score names) are read with `pdftotext -layout` for their page count and the bar numbers printed at the start of systems, which are compared with the designer's for the same paper; a person compares three pages per example with the printed source scan on IMSLP and records the outcome (FR-041, SC-005).

**Rationale**: comparing pixels between two engravers fails on every font difference; comparing what was placed, where, by bar, tells a musician's difference from a typographer's.

**Alternatives considered**: comparing SVGs or images (brittle); LilyPond's `event-listener.ly` (gives music events, not layout: used inside dump.ly for the content part).

## R6. Licences

**Decision**: examples only where the score's own `license` header (and its tagline) say CC0 or public domain, or CC BY, and agree; the seven of the spec's Context table all say CC0 in their own files (read 2026-12-15 in a sparse clone of `MutopiaProject/MutopiaProject`). Each is taken from that repository at a named commit, with `LICENSE` (the CC0 1.0 text) and `PROVENANCE.md` (Mutopia id, path, commit, SHA-256 of each file, the printed source, `convert-ly` changes if any) beside it. A check script reads the `license` field of every `.ly` under `examples/atlas-platform/arts/` and fails on anything not CC0, public domain or CC BY. LilyPond's regression inputs (GPL-3.0) are fetched by the test job and never committed. VexFlow (MIT), Bravura (OFL-1.1), jspdf (MIT) and svg2pdf.js (MIT) are recorded in `scripts/open-source.vendored.json` or by the packages' own entries, as Plicea records the licences of what it ships.

## R7. Keyboard entry and the cursor

**Decision**: a cursor is a place between two events of one voice. Typing a note name in the file's pitch language inserts a note with the last duration used; a digit sets the duration of the next or selected note; `.` adds a dot; `+`/`-` (or `is`/`es` in the Dutch default) set the accidental; `r` a rest; Left and Right move by event, Up and Down by step (with Ctrl, by octave) on the selection, Alt+Up/Down by staff. Each keystroke is one command. Keys go through Plicea's shared key handling, so no key of the shell is taken.

## R8. Export

**Decision**: Export SVG writes one SVG per page of the shown book, the files named `<book>-<page>.svg`, through the shell's file saving; Export PDF builds one PDF of the book's pages with `jspdf` and `svg2pdf.js` in `library-pdf`, with Bravura embedded. Both are menu items "Export as SVG" and "Export as PDF" (no ellipsis).

## R9. What the online version can do

**Decision**: everything: the reader, engraver and editor run in the page, and the examples are read as every example is (over the published commit). Nothing of the tool needs a process or a host (`io` is empty).
