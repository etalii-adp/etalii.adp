# Data Model: Music Engraving Designer

The model is built from the tree the grammar reads (contracts/language.md) and is never stored: the `.ly` files are the only stored form. Every element keeps `from`, its source place (file, offset, length, line, column), so a selection, an edit and a problem point to the same text.

| Entity | Fields | Rules |
| --- | --- | --- |
| Score | `files` (paths of the opened file and every included one), `version` (`\version` text), `language` (pitch language), `headers` (title, subtitle, composer, arranger, opus, instrument, dedication, copyright, tagline), `paper` (size, orientation, margins, staff size), `books`, `variables`, `gaps` | One per opened item; `files` in include order; cycles stopped |
| Book | `id`, `title`, `kind` (`book`, `bookpart`, `score`), `headers`, `paper`, `groups` | Offered in the book dropdown in file order; a `\score` outside any `\book` is its own book |
| Staff group | `kind` (`StaffGroup`, `PianoStaff`, `GrandStaff`, `ChoirStaff`, none), `name`, `shortName`, `children` (groups or staves) | Draws a bracket or brace by kind |
| Staff | `id` (context id or made from its place), `instrument`, `shortInstrument`, `kind` (`Staff`, `RhythmicStaff`, `DrumStaff`, `TabStaff` as gap), `clef`, `transposition`, `voices`, `lyrics`, `chordNames`, `figuredBass` | `TabStaff` is kept but not drawn (gap) |
| Voice | `id`, `events`, `relativeTo` (pitch a `\relative` starts from, if any), `fixed` (pitch of `\fixed`, if any), `transpose` (interval of an enclosing `\transpose`, if any), `defined` (variable or file it comes from) | Events in time order |
| Event | `kind` (`note`, `chord`, `rest`, `fullBarRest`, `multiBarRest`, `spacer`, `clef`, `key`, `time`, `partial`, `bar`, `repeat`, `volta`, `tempo`, `mark`, `break`, `gap`), `at` (moment), `bar` (number), `duration` (log, dots, tuplet factor, multiplier), `pitches` (step, alter, octave as written and as sounding), `marks`, `grace` | A `gap` holds the text it stands for and its length when known |
| Mark | `kind` (`tie`, `slur`, `phrasingSlur`, `beam`, `articulation`, `ornament`, `fermata`, `dynamic`, `hairpin`, `text`, `fingering`), `value`, `direction` (up, down, default), `ends` (event for spanners) | Spanner start and end are events of the same voice |
| Lyrics | `voice` (the voice it follows), `verses` (lists of syllables with hyphen and extender) | One syllable per note, skipping tied and slurred notes as LilyPond does by default |
| Variable | `name`, `value` (music, markup, number, string, or Scheme), `uses` (places it is used) | Edits to its music change its definition (FR-036) |
| Gap | `construct` (command name or `scheme`), `from`, `length` (moment length when known) | One warning each in the Problems (FR-017) |
| Engraved page | `book`, `number`, `systems` | Made by the engraver; not kept between sessions |
| System | `bars` (first, last), `staves` (y positions), `width`, `breakForced` | Engraved again only where a change touches it (R4) |

**State**: the book shown, the page mode and the zoom are per person and window. Selection and cursor are per window and shared in a collaboration as presence, not as content.
