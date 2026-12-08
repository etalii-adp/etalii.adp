# Record: what was built, traced and found

This is what task T030 of [tasks.md](tasks.md) asks to be written down. Every path is relative to `etalii.adp.ide.plicea/` unless it starts with `specs/`, `definitions/` or names another repository; `pq/` is `src/tools/adp/ai-prompt-queue/`. The runs named here were made on 8 December 2026 in a cloud container with Node.js 22 and Chromium, and by the Build workflow on every pull request.

## 1. The pull requests

| Tasks | Pull request | What it brought |
| --- | --- | --- |
| spec, plan, tasks | etalii.adp 1111 | This feature's folder, with the amendment for the filter |
| T002 to T007 | etalii.adp 1113 | `definitions/designers/prompt-queue.{des,fbl,schema.json,md,atd,markdown.atd,trace.json}`, the example `examples/next-for-the-agent.prompts.md`, the README row and the reader in `validate-examples.py` |
| T001, T009 to T015, T017 to T023, T027 | Plicea 91 | The kind and its designer, the reader and writer of the file, Copy, the context menu, selection, the filter (with the knowledge designer's bar moved to `src/tools/client/filter-bar.tsx` and the `fb-*` styles of the common `tools.css`), the per-queue look kept in the browser, the Atlas Platform example, `kinds.md` and `docs/tools.md`, `test/e2e/prompt-queue.mjs` |
| (FR-033) | plicea.site 16 | The prompt queue in `docs/tools/index.html`: the AI designers and a section of its own |
| T008, T016, T024 to T026 | Plicea 94 | The tests PR 91 left out (the kind by its ending, the real workspace, 1,000 entries), the empty queue's hint, the new-user walk, and the prompt queue's browser tests in the Build workflow |
| T028 | (Notion) | The row "Prompt queue" in the Tools database |
| T029 | akmeon 16 | The catalogue's Notion snapshot and `published.json` with `adp/ai-prompt-queue` |
| T030, T031 | the pull request of this record | This record and the ticks |

## 2. Each requirement and where it is held

Test names are the names the tests print.

| Requirement | Code | Test |
| --- | --- | --- |
| FR-001, FR-003, FR-004 | `pq/disk/tools-kind.ts`, `pq/disk/tools-relations.yml`, `pq/disk/tools-starter.ts` | `queue-kind.test.ts` "a .prompts.md is a prompt queue, a .prompt.md a prompt and a .md a Markdown document", "a level that does not take queues leaves a .prompts.md to the next ending that fits"; `real-queue.test.ts` "Add makes one .prompts.md file…", "…a .prompts.md dropped into a level shows as a queue" |
| FR-002 | `pq/client/tools-view.ts` (`shows`) | `real-queue.test.ts` "a queue is opened by the designer as the text of its file"; `prompt-queue.mjs` reads every change through the Text view |
| FR-005 to FR-008, SC-006 | `pq/client/tools-queue.ts`, `definitions/designers/prompt-queue.*` | `queue-file.test.ts` (18 tests, from "the header gives the title and the three fields" to "two entries that say the same are told apart"); etalii.adp `validate-examples.py` on the example |
| FR-009, FR-027, SC-003 | `pq/client/tools-queue.ts` (splices of the entries' own lines), `host.documents` | `queue-file.test.ts` "a change of an entry writes only its lines", "entries are removed and moved with their own lines"; `real-queue.test.ts` "an entry that is changed and one that is added are their own lines of the file within a second, and git diff names no other"; `prompt-queue.mjs` "Copy + Set state to "Processing" changes the states as one step of Undo, and only their lines" |
| FR-010 to FR-014 | `pq/client/tools-view.tsx`, `pq/client/tools-view.css` | `prompt-queue.mjs` "the queue opens with its header and a row for each entry, in its states" |
| FR-015 to FR-018 | `pq/client/tools-view.tsx` | `prompt-queue.mjs` "an entry is added and typed in, moved with Alt+arrows, and deleted with its key"; `queue-file.test.ts` "entries dragged before another, and after the last, keep their own lines" |
| FR-019 | `pq/client/tools-view.tsx` (`paste`) | Not held by a test (section 5) |
| FR-020, FR-021 | `pq/client/tools-view.tsx` | `prompt-queue.mjs` "rows are selected with a click, Ctrl-click, Shift-click, Ctrl+A and Escape" |
| FR-022 to FR-026, SC-001, SC-002 | `pq/client/tools-view.tsx` (the menu), `copiedText` of `pq/client/tools-queue.ts` | `queue-copy.test.ts` (3 tests); `prompt-queue.mjs` "Copy puts one prompt as it is, and several under the preamble, numbered with their types", "Copy + Set state to "Processing"…", "a state is set from the icon, and from Set state for several rows" |
| FR-028 | `locked` of `pq/client/tools-view.tsx` | The showcase and the program by the tests above; a level the person may only look at is not held by a test (section 5) |
| FR-029 | `examples/atlas-platform/ai/prompts/next-for-the-agent.prompts.md` | `agent.test.ts`, `world.test.ts` (the example's items), `real-files.test.ts` |
| FR-030 | `definitions/designers/prompt-queue.*` | etalii.adp's Build (`validate-examples.py`, `atd-grammar.py`) |
| FR-031 | The Notion row "Prompt queue": Designer, the description of "Why it is useful", origin `adp/ai-prompt-queue`, `.prompts.md`, Plicea ⚗️ Prototype | Read back through the Notion connection |
| FR-032 | akmeon `src/content/catalogue/notion.json`, `published.json` | akmeon's Build (`npm run check`, the catalogue report) |
| FR-033 | `kinds.md`, `docs/tools.md`; plicea.site `docs/tools/index.html` | `kinds-named.test.ts`, `tool-interface.test.ts`; plicea.site's Build |
| FR-034 | No other host changed | The pull requests of section 1 |
| FR-035 to FR-037, SC-008 | `pq/client/tools-filter.ts`, `src/tools/client/filter-bar.tsx`, `looks` of `src/storage/local.ts` | `queue-filter.test.ts` (9 tests); `prompt-queue.mjs` "the filter by status and type and the search keep their rows, act on those alone, and stay out of the file" |
| SC-004 | `pq/client/tools-queue.ts`, `pq/client/tools-view.tsx` | `queue-large.test.ts` (2 tests); `test/e2e/prompt-queue-large.mjs` on the program |
| SC-005 | `pq/client/tools-view.tsx` (the hint) | `prompt-queue.mjs` "a new user finds the example queue, adds an entry, copies it with Copy + Set state to "Processing" and finds it marked; a new queue says how to start" |
| SC-007 | All of the above | The Build workflows of Plicea, etalii.adp, plicea.site and akmeon on their pull requests |

## 3. What was run where

- In the cloud container: Plicea's unit tests of `pq/` (36 pass), `node test/e2e/prompt-queue.mjs` (8 pass) and `node test/e2e/prompt-queue-large.mjs` on the program: 1,000 entries opened in 1,309 ms, a key showed in 12 ms at once and in 24 ms after a change was written.
- On every pull request, the Build workflows of each repository, which since Plicea 94 also run both browser tests of the queue.

## 4. The new-user walk (SC-005)

The walk of `prompt-queue.mjs` starts at the showcase, opens AI and Prompts, opens "Next for the agent", presses Add entry, types a prompt and a type, and uses Copy + Set state to "Processing" from the row's context menu; it finds the entry marked Processing and the prompt on the clipboard, well within the minute. One hurdle was found and removed: a new queue opened to an empty list with nothing to say how to start. It now says "Press Add entry or Ctrl+Enter to add your first prompt", and the hint goes once there is an entry. A new queue's file also ended in two line endings; it now ends in one.

## 5. Differences from the tasks, and what is not held by a test

- T001 names the kind `prompt-queue` and its tool `prompt-queue`; as built the kind's name is `promptqueue` and its tool `queue`, as the names of Plicea's other kinds are one word.
- T013, T014, T017 and T022 name `pq/client/tools-rows.tsx`, and T018 and T019 `pq/client/tools-menu.ts`; the rows and the menu are in `pq/client/tools-view.tsx`.
- T029 asks to run "Refresh the tool catalogue". That procedure only runs when a host's `docs/tools.md` changes and opens its pull request through a call this session could not make; the catalogue was refreshed with the procedure's own steps instead (`catalogue:notion` from an export of the Tools database, then `catalogue:report`) on an ordinary pull request.
- The Notion database has no option "Not available"; the hosts other than Plicea are "⛔ Not planned".
- Not held by a test: pasting text into the list as a new entry (FR-019), dragging rows in the browser (FR-017 by keys and the splices of a drag are held), and a queue in a level the person may only look at (FR-028).
