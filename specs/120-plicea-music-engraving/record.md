# Record: Plicea's Music Engraving Designer (spec 120)

What was built, what differs from the plan and why, and how the success criteria came out. All four pull requests are merged (the last, #303, on 16 December 2026); the last section names what is still open.

## 1. Where it was built

In etalii.adp.ide.plicea, tool `src/tools/adp-users/arts-music-engraving`, with the library tools `library-vexflow` and `library-pdf`, in four pull requests:

| Pull request | Holds |
| --- | --- |
| [#292](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/292) | Setup and parts A to E: the kind, the core faces (`also`, `saveFiles`, files beside a level for checks), the grammar, the reader and the model, VexFlow as a library tool, the engraver |
| [#298](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/298) | Parts F, G, H and J: the designer, the edits, PDF and SVG, the agent, the checks, items and collaboration, the example scores |
| [#302](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/302) | Part I: LilyPond 2.26 as the reference, its job `music-reference`, the construct scores |
| [#303](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/303) | Part K and what the earlier parts left open: documentation, screenshot, speed, every edit engraved by LilyPond, page walks, lyrics, files of parts |

The tasks were taken from etalii.adp commit `bf7d8f72`.

## 2. Success criteria

| Criterion | Outcome |
| --- | --- |
| SC-001 | Met. All 2237 files of LilyPond 2.26's `input/regression/` and every file of the examples read without a parse error (`music-grammar`, the regression inputs fetched, never committed). The designer never writes a score from its model: an edit is a splice of the text, so a file read and not edited is never written, and what an edit leaves is byte for byte the text outside the splice. |
| SC-002 | Met for the score T054 names and for the largest example: in Haydn's Op. 76 No. 1 the first page is engraved in about 0.3 to 0.7 s and a note's duration changed, read again and engraved again in about 150 ms; in Mozart's KV 488 (49 pages, 25 files) the same edit takes about 165 ms (was 300 to 500 ms). Both are medians held by `music-speed`. |
| SC-003 | Met for notes and rests: every note, chord and rest of the six examples and the seven construct scores is on the same staff, in the same bar, at the same moment, with the same pitch and duration as in LilyPond 2.26's engraving (`music-reference`, 14 tests). Rests that `\partCombine` hides are counted rather than matched: 70 in Mendelssohn's Op. 42, under the 1% the test allows. Marks, words and lyrics are not compared yet. |
| SC-004 | Met as amended on 2026-12-16 (Peter's card "Close: within 10%"): for every example score the systems and the pages are each within 10% of LilyPond's, held by `music-breaks` ([plicea#306](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/306), [plicea#307](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/307)). Systems against LilyPond: Pathétique 63/59, Haydn 80/80, Mendelssohn 86/91, KV 488 101/97, KV 525 70/70, Schubert 8/9. Pages: 10/9, 14/14, 65/69, 47/44, 16/17, 2/2. Exact system starts agree for 22% to 61%. Positions are not compared yet. |
| SC-005 | Open: a person's comparison of three pages per example with LilyPond's engraving and the printed source (T055) is Peter's. |
| SC-006 | Met: every kind of edit of the Toolbox, the Properties, the keys and the agent, and a new score, leaves files LilyPond 2.26 engraves without an error (`music-edits-lilypond`, run by `music-reference`). |
| SC-007 | Shown by a page walk, not yet by a person: in the online version the Pathétique opens, a note is marked, its pitch and duration are changed in the Properties and taken back, with nothing in Problems (`test/e2e/run.mjs`, "music:"). |
| SC-008 | Met: two participants changing notes on different staves both keep what they changed (`music-collaborate`). |

## 3. Differences from the plan

- **The grammar** is a lexer of LilyPond's modes (`format/lexer.ts`: music, lyrics, figures, markup with the number of arguments of each markup command, Scheme as one token) feeding a structural Lark grammar on `@etalii/lark` (`format/grammar.ts`), not a `lilypond.lark` with a post-lexer (T009). The modes depend on what came before, which a post-lexer over Lark's own tokens could not follow.
- **No writer** (T010, T011): the model is never written back; every edit is a splice at the place the music is written, in that place's form, checked by reading the score again. So there is no `write.ts` and no round-trip test; SC-001's second half holds by construction.
- **Asks of Peter during the build (2026-12-16 01:24 and 01:29 UTC)**: a play and stop button that previews the music with the browser's own sound (`client/play.ts`); the book, the page indicator, the way the pages show and the play button in the row of the breadcrumbs, not in a toolbar of their own; the title and the rest of the header as a "Score" group in the Properties, not as a row above the pages.
- **The examples**: Tchaikovsky's Op. 35 was left out, since checking it made opening a project too slow for CI. Mozart's KV 488 and Mendelssohn's Op. 42 went to a new example, Orchestral Scores, since opening a project awaits every tool's check. The Atlas keeps Beethoven, Schubert, the Haydn quartet and KV 525, without the single parts and MIDI files no score includes. A file of parts (`.ily`, or no `\score`) is checked only by what it includes.
- **The reference**: LilyPond 2.26 engraves copies of the examples made current with `convert-ly` (some are written for 2.18), a stand-in for one missing EPS picture, and a shim for Haydn's `\deprecatedcresc`. The dump takes printed bar numbers (`currentBarNumber`), since LilyPond's own count of bars differs from what is printed.
- **The licence check** of the examples (T050) is a unit test (`music-examples`), not a step of `npm run check`.
- **Speed**: scores read from texts are kept (the last eight), so an edit and the drawing after it read each score once; a duration edit writes the next note's implied duration at once.
- **Documentation** (T052): Plicea's `docs/tools.md` says how a tool is made and has no row per tool, so the designer is described in `docs/ide-page.md` alone.
- **The catalogue** (T053): the Notion "Tools" database has a row for the designer (origin `lilypond/ly`), and akmeon.net takes it and the screenshot of KV 525 in through [etalii.adp.ide.akmeon#25](https://github.com/etalii-adp/etalii.adp.ide.akmeon/pull/25).
- **Lyrics** (T043) are typed in the Properties of a note, under its staff, as there is no staff sheet of its own; one more verse is added as `\addlyrics` where the staff's music is written right after `\new Staff`. The agent has `set_lyrics`. The reader now lets `\addlyrics` follow the whole music before it, as LilyPond does.
- **Breaks and pages (T030, after SC-004 was amended)**: lines are broken by a force-based breaker over LilyPond's spacing by duration; pages by LilyPond 2.26's own rules, taken from its source (10 mm margins, the header line, staff and system springs, each system a rod, optimal breaking over the fewest pages or one more). Scores outside a `\book` are one book, as LilyPond engraves them, so Haydn's four movements are one book. `\RemoveEmptyStaves` and `\RemoveAllEmptyStaves` leave staves that only rest out of a system. The test compares counts of systems and pages, not positions within 0.5 and 0.25 staff space.
- **Asks of Peter after the build (2026-12-16 10:03 UTC)**: edits in large scores are fast (file texts kept while re-read, systems that did not change kept), what plays is marked green, and every sign that can be picked is highlighted, beamed stems included.
- **The bar beside the breadcrumbs** gave way to them on a window of 1440 pixels, losing the book and the play button; a side marked `whole` now gives way to nothing (core `document.css`).

- **Incremental engraving (T018)** was built as incremental reading rather than re-engraving from the changed system: measured, the time of an edit in KV 488 went to reading the 25 files again, not to engraving. Now a variable whose file did not change is taken as read before as long as what it reads is the same, and the grammar gathers a group's items in linear time (@etalii/lark copied an inlined repeated rule's items at every item, which a group of thousands of notes made slow; the same fix could go into @etalii/lark). The shown book is still engraved whole, with the scores whose files did not change kept. An edit in the Properties now keeps its note selected, as edits of the context menu did ([etalii.adp.ide.plicea#311](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/311)).

- **Make Chord and Split into Voices (T036)**: Make Chord joins notes and chords written one after another in one voice into one chord in the first one's place, with its duration and marks; Split into Voices makes chords written one after another two voices at once, the highest note of each above with its marks. A selection of other music is refused with why. The agent has `group_notes` ([etalii.adp.ide.plicea#322](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/322)).

- **The Properties of staff, bar and spans (T034)** are groups of the sheet of a marked note, not sheets of their own: Staff sets the instrument name, the short name and the clef; Bar sets the key and the time from that bar on; Spans places each slur, phrasing slur, hairpin, text and fingering starting on the note above, below or where LilyPond puts it, and shows the ratio of a tuplet. Not built from FR-030: transposition, bar line, repeat, rehearsal mark, tempo, break, and changing a tuplet's ratio. The agent has `set_staff`, `set_bar` and `place_mark` ([etalii.adp.ide.plicea#324](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/324)).

## 4. Open

- T025: the page walk through the Tchaikovsky concerto's solo part, whose score was left out (see above).
- T031: comparison with Mutopia's PDFs.
- FR-030's transposition, bar line, repeat, rehearsal mark, tempo, break and tuplet ratio fields, and sheets of a staff or bar picked on its own (T034 built the rest).
- T055: Peter's comparison of three pages per example (SC-005).
