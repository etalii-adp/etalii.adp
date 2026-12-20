# Contract: a sheet as one `.mml` file

```xml
<math xmlns="http://www.w3.org/1998/Math/MathML" display="block" data-adp-sheet="1">
  <mtable columnalign="left" rowspacing="1em">
    <mtr data-adp-card="c0123456789abcdefghijklmn" data-adp-x="40" data-adp-y="60" data-adp-numbered="">
      <mtd>
        <mtable columnalign="right left" displaystyle="true">
          <mtr data-adp-step="s…">
            <mtd><mrow>…left side…</mrow></mtd>
            <mtd><mrow><mo>=</mo>…right side…</mrow></mtd>
          </mtr>
          <mtr data-adp-step="s…" data-adp-why="subtract 6">…</mtr>
        </mtable>
      </mtd>
    </mtr>
    <mtr data-adp-card="c…" data-adp-from="s…" data-adp-x="420" data-adp-y="60">…a branch…</mtr>
    <mtr data-adp-frame="f…" data-adp-x="0" data-adp-y="0" data-adp-width="800" data-adp-height="400"><mtd><mtext>Lemma</mtext></mtd></mtr>
  </mtable>
</math>
```

- The root is one `math`. Its first `mtable` holds the sheet: each `mtr` with `data-adp-card` is a card, each with `data-adp-frame` a frame. A reader outside Plicea shows the cards one under the other.
- A card's `mtd` holds an `mtable` of its steps, two columns (left side, relation and right side), so other readers align the steps on their relation sign too. A step that is no relation has one cell spanning both (`columnspan="2"`).
- Card attributes: `data-adp-x`, `data-adp-y` (pixels at zoom 1), `data-adp-label` (a label set by hand), `data-adp-numbered` (numbered in reading order), `data-adp-definition`, `data-adp-in` (frame id), `data-adp-from` (the step a branch starts from), `data-adp-collapsed` (frames). Step attributes: `data-adp-step` (id), `data-adp-why` (justification).
- A fold is `<mrow data-adp-fold="A">…</mrow>` inside a step: its content stays where it is, so the meaning is unchanged.
- An empty slot is an empty `<mrow/>`.
- Ids are a letter (`c` card, `s` step, `f` frame) and a base36 ShortGuid.
- A file of plain MathML (no `data-adp-sheet`) is read as one card per top-level `math`, each step a row of its top-level `mtable` where it has one; Plicea writes the sheet form only once something is added to the canvas.
