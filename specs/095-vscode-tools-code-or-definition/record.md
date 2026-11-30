# Record: A Code or Definition Choice per Tool in the Visual Studio Code Host

Where each tool's Definition version matches its Code version in the Visual Studio Code host and where it does not (FR-017). It is written tool by tool as each is delivered. The comparisons are `test/core/described/versions.compare.test.ts` in etalii.adp.ide.vscode, which holds every difference left open by its name (`test/core/described/listed/<tool>.json`); the names below are those names.

The Definition versions run on the runtime of etalii.adp.ide.desktop, release `atd-v0.3.0`, shipped in the extension as WebAssembly.

## The tools

| Tool | Definition version | Edit steps the same | Differences listed |
|------|--------------------|--------------------:|-------------------:|
| Causal loop diagram | Delivered (vscode 150) | 20 of 22 | 9 |
| Dependency graph | Delivered (vscode 150) | 26 of 26 | 2 |
| Mind map | Not yet: node sizes that fit their text, and dragging a branch | | |
| Timeline diagram | Not yet | | |
| Gartner hype cycle graph | Not yet | | |
| Agent Behavior Modelling | Not yet | | |
| Agent activity diagram | Not yet | | |
| SLO map | Not yet: its notation draws a `cylinder`, which the runtime's scene does not know | | |
| Value stream map | Not yet: its notation calls `formatDuration`, which the runtime's evaluator lacks | | |
| Knowledge | Not yet: a designer's page (tasks T030, T031) | | |
| Hierarchical Requirement Designer | Not yet: a designer's page (T030, T032) | | |
| Post-incident review designer | Not yet: a designer's page (T030, T033) | | |

## What each description needs of the runtime

Eleven of the twelve descriptions load in the runtime the extension ships with every capability they require; `desktop/crates/adp-atd-host/tests/capabilities.rs` holds this. The value stream map does not load: `formatDuration` (a function of DISL 0.9) is not in the evaluator.

## Causal loop diagram

Compared over its six examples, and by a script of 22 edits on `reference.cld` made by each version and by the two in turn.

| Part | Result |
|------|--------|
| Findings: rule, severity, message, line, element | Same |
| Toolbox: label, icon, description | Same |
| Menus of the diagram, a variable, a link, a loop: id, label, icon, shortcut, reason | Same |
| Property rows of the diagram, a variable, a link | Same |
| Property rows of a loop | Differs: `fields:Loop` |
| Which nodes and edges are drawn, an edge's ends, markers, stroke, labels and delay strokes | Same |
| A variable's place and label | Same; its width differs for a long label: `node-size:Variable` |
| A loop | Differs: `node-drawn:Loop`, `node-place:Loop`, `node-size:Loop` |
| Rename, polarity, delay, curvature, weight, label; add a variable; add a link; claim, rename and remove a loop; remove a link and a variable; arrange | Same text |
| A drag | Same text, but for `node-size:Variable` |
| A line drawn between two variables | Differs: `connect` |
| A new `layout:` block | Differs in its line endings: `registration-newline` |
| A question an action asks first | Differs in its form: `ask-form` |
| Opening without an edit; the two versions in turn on one file | Nothing written; the same file after every step, the same findings |
| The flow page export | The tool type's, the same with either version |

| Difference | Expected, and what happened | Closed by |
|---|---|---|
| `ask-form` | The Code version asks under the operation's title, starts the field at the present value and says Apply. The runtime asks under the action's name, with an empty field and the action's name on the button | The runtime |
| `connect` | The Code version runs the description's connect operation: the link with its `+`, and the loop it closes named. The runtime's canvas makes the relation alone | The runtime |
| `fields:Loop` | The Code version always offers the loop's own cycle as a choice of Runs through. The runtime offers no choice where that cycle is the only one | The runtime |
| `node-drawn:Loop`, `node-place:Loop`, `node-size:Loop` | The notation draws a circular arrow at a loop's identifier, which the runtime draws and the Code version leaves out; the loop's box follows | This host's Code version |
| `node-size:Variable` | The Code version widens a pill to its label at the notation's font size and padding. The runtime widens it as the standalone canvas did, at 12 units with 8 at each side | The runtime, or a language (asked of Peter on 2026-11-30) |
| `registration-newline` | The description says a new layout block is written with CRLF, and the runtime does. The Code version writes LF | This host's Code version |
| `toolbox-ids` | An entry is named by its own id in the runtime and by its drop's action in the Code version. Nothing a person sees | Neither: each is asked by the id it gave |

## Dependency graph

Compared over its example, and by a script of 26 edits on `services.dgr`: renames of nodes and relations, rows, drags, removals, new nodes after and below, a toolbox drop, and lines drawn out of either side to a node and to an empty place. The ids each version mints for what it makes are told apart from the text.

| Part | Result |
|------|--------|
| Findings, toolbox, menus | Same |
| Property rows of a relation | Same |
| Property rows of a node | Differs: `fields:Node` |
| What is drawn: nodes, their places, sizes, labels and anchors; edges, their ends, markers, stroke and labels | Same |
| Every step of the script | Same text |
| Opening without an edit; the two versions in turn | Nothing written; the same file after every step |

| Difference | Expected, and what happened | Closed by |
|---|---|---|
| `fields:Node` | The Code version edits X and Row as numbers and shows X to four decimals. The runtime edits every value as text and shows it as the file writes it | The runtime |
| `toolbox-ids` | As for the causal loop diagram | Neither |

## What the runtime gained from the two tools

Found by the comparisons and closed in etalii.adp.ide.desktop before the release (pull request 228): a finding named by its rule's code; an arc told as curves; an edit of several steps told as the splices of each place it changes; a label edited in place; a drop made at the canvas's own point; a node placed by its attributes keeping no place in the registration when it is made; a line drawn out of an anchor its edge maps to the target; a relation's label renamed by its notation's id.

## Not compared yet

- What only a person sees: the feedback while dragging, renaming in place as it is typed, how opening feels (T035).
- Timings (SC-008).
