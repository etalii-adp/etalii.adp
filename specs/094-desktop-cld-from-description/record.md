# Record: The Causal Loop Diagram Run from Its Description in the Desktop Host

What the pilot of spec 094 found, part by part (FR-013). Each row says whether the tool run from `definitions/diagrams/causal-loop-diagram.atd` does what the original desktop tool does, and for a difference what was expected, what happened and where it is closed. The comparisons are tests in `etalii.adp.ide.desktop`; the session by hand (T022) adds what only a person sees.

The examples are the three causal loop diagrams the desktop repository has with a registration: `reference` and `on-call` of the parity fixtures and `business-philosophy`.

## Parts of the tool

| Part | Result | How it was compared |
|------|--------|---------------------|
| Opening: the elements read | Same | Ids, types, kinds and parents of every element, three examples (`canvas/tests/described.rs`) |
| Opening: the findings | Same | Severity, rule and message of every finding, three examples |
| Opening and closing writes nothing | Same | Every file of the folder byte for byte, three examples |
| Toolbox: Variable, Causal link, Feedback loop | Same, after two fixes | Id, label, icon, description and drop action of every entry (`tests/described_causal_loop.rs`) |
| The canvas's menu | Same | Every entry with its id, label, icon, shortcut and reason |
| Every element's menu (variables, links, loops) | Same | Every entry, every element, three examples |
| The diagram's own rows (title, flow settings) | Same | Every row with its id, label, value, editor, reason, group and candidates |
| Every element's property rows | Same, after one fix | Every row, every element, three examples |
| Edits: rename, polarity, delay, curvature, weight, label | Same | The `reference` parity script against its golden, byte for byte |
| Edits: add a variable, add a link, claim, rename and remove a loop, remove a link, remove a variable | Same | The `reference` parity script |
| Drag of a variable; a new `layout:` block | Same, after a line in the description | Both parity scripts; the block's CRLF |
| Arrange diagram | Same | The `on-call` parity script, and the canvas scenario |
| Undo and redo | Same | Both parity scripts; the canvas scenario undone to its first bytes |
| The drawing: ring, pills, links, loop identifiers | Same to a millionth of a unit | The whole scene after every step of the canvas scenario |
| The dark and the light theme | Same, see D5 | The whole scene of three examples in both themes |
| Two tools on one diagram | Same | Twenty edits by the two tools in turn against the original alone, files compared after every edit, findings on every opening |
| Flow page export | Same, after a fix in the host | The page's bytes with either tool |
| Links to its elements, hierarchy, search | Nothing to compare, see N1 | |
| The choice, the mark, the fall-back | Works as specified | `shell.rs` tests of FR-001, FR-011, FR-012 |

## Differences found

| # | Expected | What happened | Closed by | State |
|---|----------|---------------|-----------|-------|
| D1 | A new `layout:` block in the registration written with CRLF, as the standalone tool wrote it | Written with LF | The description: `registration { newline: crlf }` in its `.cld` binding (etalii.adp 922) | Closed |
| D2 | The Stated polarity row says why it cannot be edited, naming the loop and what the arrows say | No reason shown | The runtime: a list whose items are expressions was read as empty, in the ATD syntax tree | Closed |
| D3 | Each toolbox entry says what dropping it does | No description | The runtime: a tool's comment was not carried into its toolbox entry; a comment's lines are now read as one paragraph | Closed |
| D4 | The flow page export offered on a causal loop diagram | Not offered: the host asked the tool that has the document open for its exports, and the described tool is not the module | The host: the exports are those of the module registered for the document's tool type | Closed |
| D5 | The described tool takes its colours in each theme from the description | The drawings are the same only because the canvas gives both tools the module's theme tokens by tool type (`canvas/mod.rs`, `tool_tokens`) | The description, once it states its tokens per theme; the host's table would then go | Open |
| D6 | A first opening no more than twice the original's (research R9) | 437 ms against 187 ms, 2.3 times: the description is checked and lowered the first time its tool is asked for | The runtime: keep what a delivered description lowers to, or lower it when the program is built | Open, measured in a debug build only |

Numbers in a scene differ between the two tools in their last binary digit (the same arithmetic in another order). The comparison rounds to a millionth of a unit; no pixel moves.

## Not compared

- **N1**: The causal loop diagram declares no document id, so its elements take no part in links (FBL section 17), and the desktop host has no search or hierarchy over a diagram's elements. What the host reads of a diagram for links is the same from both tools, and is empty for both.
- What only a person sees is for the session by hand (T022): the feedback while dragging, the diagram arranging itself as one works, renaming in place, how opening feels, and a new person's first minute (SC-001).

## Timings

Apple M2, debug build, `business-philosophy` (149 lines, the largest example), median of five (`timings_of_the_two_tools`):

| | Original | Described |
|---|---------:|----------:|
| First opening, with the tool types loaded | 187 ms | 437 ms |
| A later opening | 0.2 ms | 0.2 ms |
| An edit to its new drawing | 62 ms | 66 ms |

The first opening's extra quarter of a second is paid once per run. A release build has not been measured.

## What the pilot says

A description written for conformance cases ran a whole tool in the host with one line added to it. Everything else that differed was in the runtime or the host, small, and found by comparing with the original rather than by the cases: the cases never look at the toolbox, a row's reason or an export.
