# Contract: Engraving and Its Reference (parts E and I)

- **Input**: a Book of the model, the paper (size, margins, staff size), the page width the window allows for a continuous scroll.
- **Output**: pages of systems; a system holds its bars, its staves' y positions and, once drawn, one SVG group per staff with an `data-from` on every sign that maps to its source place (selection and the text view use it).
- **Drawn set**: FR-016; everything else becomes a Gap drawn as a hatched box the length of its music with the construct's name.
- **Incremental**: `engrave(book, changedFrom?)` re-engraves from the system holding `changedFrom` until a system's first bar and break are as before.
- **Reference JSON** (made by `tests/reference/make.mjs` with LilyPond 2.26.0 and `dump.ly`):

```json
{ "lilypond": "2.26.0", "file": "arts/kv525/kv525.ly", "book": 1,
  "pages": [ { "number": 1, "systems": [ { "firstBar": 1, "staves": ["Violino I", "Violino II", "Viola", "Violoncello e Basso"] } ] } ],
  "bars": [ { "number": 1, "staff": "Violino I", "events": [ { "kind": "note", "pitch": "g'", "duration": "4", "x": 12.4, "y": 1.0, "marks": ["f"] } ] } ] }
```

- **Comparison**: content of `bars` equal (kinds, pitches, durations, order, staff, marks, words); `firstBar` of each system equal for at least 95% of systems and page count equal (SC-004); `x` within 0.5 staff space and `y` within 0.25 staff space, else recorded in `record.md` (FR-043). A content difference fails (FR-044).
