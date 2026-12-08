# Tasks: The Prompt Queue, a Designer for the Prompts Still to Be Sent to an AI

**Input**: [plicea-prompt-queue.spec.md](plicea-prompt-queue.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md)

**Tests**: written first and seen failing, against the code before the change or against the change taken out (research R9). `plicea` is `etalii.adp.ide.plicea`; `pq/` is `plicea/src/tools/adp/ai-prompt-queue/`; `defs/` is `etalii.adp/definitions/designers/`. "The contract" is [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md).

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged. `[P]` marks a task that touches no file of the tasks beside it in its phase.

**Delivery**: phase 2 is one pull request into `develop` of `etalii.adp`; phases 1 and 3 to 7 one pull request into `develop` of `etalii.adp.ide.plicea`; phase 8 the Notion row and Akmeon's refresh pull request; phase 9 the ticks. Each with auto-merge (merge commit) on, naming this folder and the etalii.adp commit its tasks were taken from. Full test runs on the Mac mini or the pull request's checks; targeted runs where the work is done.

## Phase 1: Setup (Plicea)

- [ ] T001 Create the tool's folder `pq/` with `disk/tools-kind.ts` (name `prompt-queue`, called `ai-prompt-queue`, label "Prompt queue", icon `list`, colour `orange`, stored `.prompts.md`, tool `prompt-queue`, word `Designer`, `files: true`, `text: true`, `at` after the Prompt; research R1), `disk/tools-relations.yml` (parents allowed: `adp/structure-solution`, `adp/structure-area`, `adp/structure-group`), `disk/tools-settings-schema.json` (as the Markdown document's), `tools-document.ts` (the text) and `client/tools-language.ts` (Markdown); run `node tools.mjs` so the gatherers name it [FR-001, FR-002, FR-003]

## Phase 2: The designer type in etalii.adp (pull request into etalii.adp)

- [ ] T002 [P] `defs/examples/next-for-the-agent.prompts.md`: a queue in the contract's form with every state, a multi-line prompt with a list and a code block, an entry without a type, the three fields and a note line [FR-029, SC-006]
- [ ] T003 [P] `defs/prompt-queue.schema.json`: the JSON form (title, description, target, preamble, entries of `state` in `prepared`/`processing`/`processed`, `type` of one line, `prompt`), refining `specifications/ded/ded.schema.json#/$defs/Definition` [FR-005 to FR-008]
- [ ] T004 `defs/prompt-queue.des` (DESL 0.4, origin `etalii/prompt-queue`, label "Prompt queue designer", the description of the spec's "Why it is useful" as its doc, the metamodel Entry with `state`, `type`, `prompt`) and `defs/prompt-queue.fbl` (FBL 0.7, `bullets` family, claims `.prompts.md` with the envelope as `marker`, header line required, sections `header` and `prompts`) as `post-incident-review.des` and `.fbl` are written [FR-030]
- [ ] T005 `defs/prompt-queue.md`: the companion, opening with the description of "Why it is useful", then the file form (pointing to the binding), the states, Copy's text and what DESL cannot say; a row in `defs/README.md` [FR-030]
- [ ] T006 Test first (a copy of the example with an entry in no known form must fail), then `etalii/prompt-queue` in `DESIGNERS` and a reader `queues_from_markdown` in `etalii.adp/.github/scripts/validate-examples.py`, with a paragraph in its header comment as the post-incident review has; `python .github/scripts/validate-examples.py` passes [FR-030, SC-006]
- [ ] T007 `defs/prompt-queue.atd`, `defs/prompt-queue.markdown.atd` and `defs/prompt-queue.trace.json` as the post-incident review's; `python .github/scripts/atd-grammar.py --check` and `validate-examples.py` pass. Open the pull request [FR-030]

## Phase 3: Foundational (Plicea; blocks every story)

- [ ] T008 Test first that the longest ending decides, with no shared change: `pq/tests/queue-kind.test.ts` (new) reads a level with an unentered `a.prompts.md`, `b.prompt.md` and `c.md`, and finds a Prompt queue, a Prompt and a Markdown document [FR-001, FR-004]
- [ ] T009 [P] Test first, then the reader and writer of the contract in `pq/client/tools-queue.ts`: text to header (title, fields, legend, notes), `listAt`, rows of entries and notes with their `lines` [from, to), as [data-model.md](data-model.md) has them; an entry or a field back to lines (type escaped `*`, `\`, `_`, line breaks of a type turned into spaces; each prompt line indented by two spaces, an empty line empty); splices that add, change, move and delete entries and change fields, each touching only its lines, and `## Prompts` added with the first entry where missing (contract section 4). `pq/tests/queue-file.test.ts` (new): every case of the contract's sections 2 to 4, the example of T002, CRLF and a missing final newline, and a corpus of 200 random changes after each of which every other line is as it was [FR-005 to FR-009, SC-003]
- [ ] T010 [P] Test first, then Copy's text in `pq/client/tools-queue.ts`: one entry gives its prompt as it is; several give the preamble, then `## <n>. <type>` (or `## <n>.`), a blank line and the prompt, entries apart by a blank line, empty prompts left out and unnumbered, one final newline (contract section 5). `pq/tests/queue-copy.test.ts` (new): the contract's example, 1, 2 and 10 entries, prompts holding lists, headings and code blocks, no character of the file's markup in the text [FR-023, SC-001]
- [ ] T011 `pq/disk/tools-starter.ts`: the envelope, `# <name>` escaped as the Markdown document's starter escapes it, the legend comment of the contract, a blank line and `## Prompts`; `pq/tests/queue-file.test.ts` reads it as an empty queue [FR-006, US1 scenario 1]

## Phase 4: User Story 1 - A person keeps the prompts they still have to send (P1) 🎯 MVP

**Goal**: a queue opens in its Designer view, entries are added, changed and moved, each row apart from the next.

**Independent test**: quickstart steps 1, 2 and 7; the queue's file read in a text editor and a Markdown viewer.

- [ ] T012 [US1] `pq/client/tools-view.ts` (`later(() => import('./tools-opened'))`, `shows = ['text', 'designer']`, `thumb`), `pq/client/tools-thumb.tsx` (three ruled lines with a status dot) and `pq/client/tools-opened.ts`: the document from `host.stores.doc`, `host.documents.waiting` until it arrives, `host.items.unwritable` for the read-only reason, every write `host.documents.editSeveral(() => [{ item, doc: text, from }], label)` and Undo `host.documents.undo` (research R7) [FR-002, FR-027]
- [ ] T013 [US1] `pq/client/tools-rows.tsx` and `pq/client/tools-view.css`: the header block (title and the fields Description, Target, Preamble, each changed in place; other fields as read-only notes), the header row "Status · Type · Prompt", one row per entry with the status button, a one-line type input and a prompt textarea that grows with its text in a font that keeps line breaks and indentation, a line between every two rows, a note row in its place, an "Add entry" button under the last row; a row is a component that draws again only when its lines or its selection change; a typing run is written when it ends (leaving the field or a second's pause) as one step of Undo; light and dark themes from Plicea's tokens (research R5) [FR-006, FR-010, FR-011, FR-013 to FR-016, FR-028, SC-004]
- [ ] T014 [US1] Adding and moving in `pq/client/tools-rows.tsx`: Add entry at the end (button and Ctrl+Enter), new entries Prepared with the type of the row beside them and the caret in the prompt; moving selected entries by dragging a row's handle and by Alt+Up and Alt+Down [FR-015, FR-017]
- [ ] T015 [P] [US1] `plicea/examples/atlas-platform/ai/prompts/next-for-the-agent.prompts.md` (the queue of T002, with Atlas Platform's prompts) and its entry among the `children` of that folder's `.adp`; `npm run generate`; the stable walk's new item as lines of `plicea/test/golden/allowed.json` [FR-029]
- [ ] T016 [US1] `pq/tests/real-queue.test.ts` (new), as `knowledge-designer/tests/real-table.test.ts` is written: in a real workspace a new queue is one `.prompts.md` file, an added and a changed entry are in the file within a second, and `git diff` names only their lines [FR-004, FR-009, FR-027, SC-003]

## Phase 5: User Story 2 - A person sends several prompts to an AI in one gesture (P1)

**Goal**: selection, the context menu, Copy, Copy + Set state to "Processing", Set state, and the filter by type and status.

**Independent test**: quickstart steps 3 to 5.

- [ ] T017 [US2] Selection in `pq/client/tools-rows.tsx`: click, Ctrl-click (Cmd on a Mac), Shift-click from the anchor, Ctrl+A, Escape; selected rows marked; the selection kept by entry key when the document arrives anew (data model) [FR-020]
- [ ] T018 [US2] `pq/client/tools-menu.ts`: the context menu through `host.ui.menu`, acting on the selection or on the row alone (FR-021), in the order Copy, Copy + Set state to "Processing", Set state (Prepared, Processing, Processed), Add entry above, Add entry below, Move up, Move down, Delete, each with its key; Ctrl+C, Delete and Ctrl+V act on rows only when no field has the focus; Paste adds one Prepared entry with the clipboard's text as its prompt (FR-019); the status button offers the three states [FR-012, FR-018, FR-019, FR-021, FR-022]
- [ ] T019 [US2] Copy and the states in `pq/client/tools-menu.ts`: `navigator.clipboard.writeText` of T010's text within the gesture, then `host.ui.toast` with the count ("2 prompts copied"; "Nothing to copy: the selected prompts are empty"); Set state as one step of Undo; Copy + Set state writes the states only after the clipboard was written, as one step, and says why when the clipboard or the level refuses (research R6, R7) [FR-023 to FR-026]
- [ ] T020 [US2] Move the knowledge designer's filter bar (search box, the removable condition items that open for editing, the all/any switch) out of `plicea/src/tools/adp/knowledge-designer/client/` into `plicea/src/tools/client/filter-bar.tsx` (and its styles beside it), as parts that name no tool and take the conditions' words from their caller; the knowledge designer imports them from there and looks and behaves as before (`plicea/test/e2e/table-look.mjs`, its tests under `knowledge-designer/tests/`); nothing in the queue's folder imports from another tool's folder (research R10) [FR-035]
- [ ] T021 [P] [US2] Test first, then `pq/client/tools-filter.ts`: conditions `{ on: 'type' | 'status', operator, values }` with operators "for `type`, `is`, `is-not`, `contains`, `is-empty`, `is-not-empty`; for `status`, `is` and `is-not`", `match` "`all` or `any`", search over type and prompt ignoring case, and the entries kept in sight after an add, as [data-model.md](data-model.md) has them; `pq/tests/queue-filter.test.ts` (new): a corpus of 50 queues and filters, the rows that show exactly those the conditions keep [FR-035, FR-036, SC-008]
- [ ] T022 [US2] The bar above the rows in `pq/client/tools-rows.tsx` through the shared parts of T020: Search, Filter (type, status), the condition items, "n of m" rows; Filter in the menus of the Type and Status headers; selection, Ctrl+A, Copy and Set state acting on rows that show; the filter kept per queue in the browser's storage by the item's id and never in the file [FR-035 to FR-037]
- [ ] T023 [US2] `plicea/test/e2e/prompt-queue.mjs` (new, in `test:e2e`): in the showcase open the example, add and type an entry, select one, several and a range, every item of the menu, the clipboard's text against T010's, states shown and in the Text view, a filter on status and type with Ctrl+A and Copy acting on the rows that show, the filter still there after the queue is closed and opened, Undo and Redo of each gesture, a queue in a read-only level copied but not changed with its reason shown [FR-010 to FR-028, FR-035 to FR-037, SC-001, SC-002, SC-008]

## Phase 6: User Story 3 - The queue reads as Markdown everywhere else (P2)

**Goal**: the Text view, files changed elsewhere, files nobody entered.

**Independent test**: quickstart step 6; the example in a Markdown viewer; a queue written by a text editor opened in Plicea.

- [ ] T024 [US3] The Text view through `shows` and the code editor; `pq/tests/real-queue.test.ts`: a queue's file changed by another program shows anew with the selection kept where its entries remain, and an unentered `.prompts.md` dropped into a level shows as a queue [FR-004, FR-009, US3 scenarios 2 to 4]
- [ ] T025 [P] [US3] `pq/tests/queue-large.test.ts` (new): a queue of 1,000 entries read and written within the budget of SC-004 on the Build workflow's computers, and `plicea/test/e2e/prompt-queue.mjs` opening it and typing a key in under 100 ms [SC-004]

## Phase 7: User Story 4 - A person who has never used Plicea starts a queue (P2)

**Goal**: no hurdle for a first-time user.

**Independent test**: quickstart step 8.

- [ ] T026 [US4] The empty queue's one-line hint ("Press Add entry or Ctrl+Enter to add your first prompt") in `pq/client/tools-rows.tsx`; the new-user walk in `plicea/test/e2e/prompt-queue.mjs`: from the showcase's start, find the example, add an entry, Copy + Set state to Processing, find it marked, with every hesitation written down in the record [US4, SC-005]
- [ ] T027 [US4] `plicea/kinds.md` (a row: "Prompt queue", `adp/ai-prompt-queue@0.0.1`, "One file, `*.prompts.md`", Designer) and the area row's list of kinds; run `npm run check` and the tests above. Open the Plicea pull request [FR-028, FR-033, SC-007]

## Phase 8: The catalogue

- [ ] T028 Notion "Tools" database, through the agent's own Notion connection (no token): a row "Prompt queue", Kind Designer, the description of the spec's "Why it is useful", the Plicea column set to its state once the Plicea pull request has merged, every other host column "Not available" [FR-031, FR-034]
- [ ] T029 `etalii.adp.ide.akmeon`: run "Refresh the tool catalogue" as `procedures/refresh-catalogue.md` says, after T028; nothing under `sources/` written by hand; its pull request merges by itself once `Build` and `refresh-checks` pass; akmeon.net lists the Prompt queue under Plicea with the description [FR-032]

## Phase 9: Polish

- [ ] T030 `specs/111-plicea-prompt-queue/record.md` (new): what each requirement is shown by, what was run where, the new-user walk's notes, and any difference raised; quickstart run end to end
- [ ] T031 Tick T001 to T030 in this file once their pull requests have merged, in one etalii.adp pull request

## Dependencies

- Phase 1 before phase 3; phase 2 is independent of Plicea and can run beside phases 1 and 3.
- Phase 3 (T008 to T011) blocks every story.
- US1 (phase 4) before US2 (phase 5), which uses its rows; US3 and US4 after US1, independent of each other.
- Phase 8 after the Plicea pull request has merged (T027), so Plicea's column states what is published.
- T031 last.

## Parallel examples

- Phase 2: T002 and T003 together; T004 after them.
- Phase 3: T009 and T010 together after T008 has started, since they touch only `pq/`.
- Phase 4: T015 beside T012 to T014.
- Phase 5: T021 beside T017 to T020.
- Phase 6: T025 beside T024.

## Implementation strategy

MVP is phases 1, 3 and 4: a queue that is kept, read and changed. Phase 5 makes it worth using (Copy + Set state); phases 6 and 7 make it complete; phase 2 and phase 8 put it in the rest of the ecosystem. In practice phases 1 and 3 to 7 land as one Plicea pull request, since the story phases are small.
