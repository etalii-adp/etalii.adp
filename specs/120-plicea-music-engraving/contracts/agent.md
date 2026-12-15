# Contract: Agent Functions

Every function has `meta` in `service/agent/meta.ts` (title, effect, when, examples) and typed, asserted parameters; none takes JSON or LilyPond text to parse, except `set_text` of a text mark and lyrics, which take plain words.

| Function | Parameters | Effect | Does |
| --- | --- | --- | --- |
| `read_score` | `item` | reads | Books, staves (name, clef, key, time), bar count, files, gaps |
| `read_bars` | `item`, `book`, `staff` (name or number), `from`, `to` (bar numbers) | reads | Events of those bars with pitches as note name and octave, durations, marks |
| `set_header` | `item`, `book?`, `field` (enum), `value` | changes | A header field |
| `add_staff` | `item`, `book`, `instrument`, `clef` (enum), `after?` | adds | A staff with an empty voice |
| `set_staff` | `item`, `book`, `staff`, `field` (enum: instrument, shortInstrument, clef, transposition), `value` | changes | A staff field |
| `insert_notes` | `item`, `book`, `staff`, `bar`, `beat` (rational), `notes`: list of `{ pitches: { step (enum c-b), alter (-2..2), octave (int) }[], duration (enum 1,2,4,8,16,32,64,128), dots (0-2) }` or rests | adds | Notes or rests at that place |
| `set_note` | `item`, `book`, `staff`, `bar`, `index`, `field` (enum: pitch, duration, dots, accidental, tie), value typed by field | changes | One note or rest |
| `add_mark` | `item`, `book`, `staff`, `from` `{bar, index}`, `to?`, `mark` (enum: articulations, dynamics, slur, phrasingSlur, hairpin, fermata, text), `value?` | adds | A mark or spanner |
| `set_bar` | `item`, `book`, `bar`, `field` (enum: key, time, barLine, repeat, rehearsalMark, tempo, breakBefore), value typed by field | changes | A bar's field |
| `transpose` | `item`, `book`, `staff?`, `from`, `to`, `interval` `{ steps, semitones }` | changes | The notes in range |
| `set_lyrics` | `item`, `book`, `staff`, `verse`, `words` | changes | A verse |
| `remove` | `item`, `book`, `staff`, `from`, `to?` | removes | Events or marks in range |

Every changing function is one command, one step of Undo, and gives back the problems it caused. The set changes with the Properties, the Toolbox and the context menu (FR-050).
