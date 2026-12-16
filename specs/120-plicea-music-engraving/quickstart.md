# Quickstart: Music Engraving Designer

1. Start Plicea as its README says, or open the online version; open the Atlas Platform example.
2. In the hierarchy open Arts, then "Eine kleine Nachtmusik": the first page shows four braced string staves; the Problems stay empty.
3. Click a note: its pitch, duration and marks show in the Properties. Change its duration to an eighth; the bar is engraved again. Undo.
4. From the Toolbox drag a forte under a note and a slur between two notes; open the file as text and see only those places changed.
5. Open "Violin Concerto" (Tchaikovsky): choose the solo violin's book in the toolbar; page through it.
6. Export as PDF; compare its pages with Mutopia's PDF of the same score.
7. Run the reference comparison: `node test/unit/run.mjs src/tools/adp-users/arts-music-engraving/tests/reference.test.ts`. To remake the references, install LilyPond 2.26.0 and run `node src/tools/adp-users/arts-music-engraving/tests/reference/make.mjs` (on the Mac mini, or let the `music-reference` job do it).
