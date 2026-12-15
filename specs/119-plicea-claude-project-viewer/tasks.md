# Tasks: Claude Project Viewer, a Designer in Plicea for a Claude Project's Threads

**Input**: [plicea-claude-project-viewer.spec.md](plicea-claude-project-viewer.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [quickstart.md](quickstart.md), [contracts/](contracts/)

**Tests**: written first and seen failing. `plicea` is `etalii.adp.ide.plicea`; `cp/` is `plicea/src/tools/adp-users/ai-anthropic-project/`; `io/` is `plicea/src/tools/ide/ide-io/`.

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: each part of the plan (A to G) is one pull request into `develop` of `etalii.adp.ide.plicea`, with auto-merge (merge commit) on, naming this folder and the etalii.adp commit its tasks were taken from; the ticks a pull request here. Full test runs on the Mac mini or in the pull request's checks. Every tool change keeps its agent functions and collaboration in step (tool parity); every error goes to Problems; no menu item ends in an ellipsis; tabs and dropdowns are the shared ones.

## Phase 1: Setup

- [x] T001 Bring the skeleton (plicea branch `claude/project-thread-3efa24`, `779674f`) up to `develop` and keep it as the first commit of part A; `npm run generate`, `npm run typecheck`, `node test/unit/run.mjs project-file.test.ts tool-interface.test.ts kinds.test.ts` pass
- [x] T002 [P] In `cp/tool.ts` declare `io: { hosts: ['api.anthropic.com'], commands: ['claude'] }` and the needs `ide-io` (required), `library-filter-bar`, `library-markdown` (required) with ranges `>=0.0.1 <1.0.0`; `test/unit/tool-interface.test.ts` holds [plan, R9]

## Phase 2: Foundational, part A: a tool's own calls, events, kept data and secrets (blocks every story)

- [x] T003 Test first in `plicea/test/unit/tool-calls.test.ts`: a tool declaring `calls.echo` with arguments `{ text: string }` answers `Tools.Call`; wrong arguments are refused `invalid` with a sentence; a kind without the call is refused; an answer never holds a value of `toolSecrets.*` [contracts/tool-calls.md]
- [x] T004 `plicea/src/core/storage/contract/adp/storage/v1/tools.proto` with `service Tools { rpc Call }`, `ToolCallRequest` (project_id 1, item_id 2, kind 3, name 4, arguments 5), `ToolCallAnswer` (answer 1), `ToolEvent` (kind 1, topic 2, body 3); regenerate; register in the envelope's methods and the browser backend [contracts/tool-calls.md]
- [x] T005 `ToolCall`, `ToolService.calls` and `ToolServiceHost` in `plicea/src/tools/_service/tool-service.ts` (beside `statement.ts`); arguments checked with the shape checker the agent's parameters use [contracts/tool-calls.md, VALIDATION RULES]
- [x] T006 `plicea/src/core/service/workspace/tool-calls.ts`: answers `Tools.Call` for the item's kind with the tool's `calls`, gives `ToolServiceHost` (`secret` reads `toolSecrets.<own kind>.<key>` of the account, else the host's, through `stores/secrets.ts`; `kept/keep/forget` under `<data>/tools/<called>/<account>/`, refusing names that are not plain relative segments; `push` emits `ToolEvent` to connections holding an item of the kind in the project); gathered calls through the generated `tools-service` [FR-007, FR-019, FR-023, Plicea IV]
- [x] T007 Test first in `plicea/test/unit/tool-settings-own.test.ts`: an `own` setting is refused at project and workspace levels (`rules.ts`) and hidden there in the Settings dialog; `shownWhen` hides a setting until its key has one of the values; a `folder` setting is `own` and `ownComputer`, not offered by a host instance or the online version [contracts/tool-calls.md]
- [x] T008 `ToolSetting.own`, `shownWhen`, `ownComputer`, kind `folder` in `plicea/src/core/client/common/tool/types.ts`; levels in `plicea/src/core/client/common/ide/layered.ts` and `plicea/src/core/storage/rules.ts`; the panel under the tool's row in `plicea/src/core/client/common/settings/dialog.tsx` shows `shownWhen` settings beneath their key and a folder field with a Browse button in the desktop program [FR-005, FR-010]
- [x] T009 [P] Test first in `plicea/test/unit/io-folders.test.ts`: `files.list`, `files.watch` (debounced 250 ms) and `files.readFrom` accept a path inside a folder named in the asking tool's `folder` setting, refuse `..`, a link leading out, and any other folder [contracts/tool-calls.md]
- [x] T010 [P] `files.list`, `files.watch`, `files.readFrom` in `io/service/public.ts` with the named-folder rule; `processesOf` accepts a command path whose file name is `claude`, `claude.exe` or `claude.cmd` for a tool that declares `claude` [R4]
- [x] T011 `io/client/public.ts`: the page face `host.service.call(name, args)` and `host.service.on(topic, run)`, reached through the tool contract; a refusal returns as an `Error` the caller reports through `host.problems.failed` [contracts/tool-calls.md, FR-037]
- [x] T012 `plicea/docs/tools.md`: how a tool declares calls, pushes events, keeps data and reads its own secret, and `own`, `shownWhen`, `folder` settings; `docs/kinds.md` regenerated (`WRITE_KINDS=1`)

## Phase 3: User Story 1, choosing the project (P1), part B: the sources and the settings

**Goal**: the Properties' Project dropdown lists the chosen source's projects; choosing writes the file. **Independent test**: quickstart 1 steps 1 and 2, and the same with each source's fixtures.

- [x] T013 [US1] `cp/client/tool-settings.ts`: the settings of data-model.md: `source` (choice local / compliance / managed, `own`; default `local` where the program runs on a person's own computer, else `compliance`; `local` offered only there), `claudeFolder` (folder, `shownWhen source=local`), `claudeCommand` (text, `own`, default `claude`), `complianceKey` (secret), `organization` (choice read from the key), `checkEvery` (choice 1 / 2 / 5 / 10, default 2), `apiKey` (secret, `shownWhen source=managed`), `showArchived` (toggle, default off), `usageToken` (secret, always) [FR-005 to FR-010c]
- [x] T014 [P] [US1] `cp/service/sources/source.ts`: the `Source` face and `sourceFor(host, call, project)`, which reads `source` and reads `local` as `compliance` with one warning in Problems where local is not offered; the online version answers every call with the sentence of FR-041 [contracts/sources.md, FR-010, FR-041]
- [x] T015 [P] [US1] Fixtures in `cp/tests/fixtures/`: a Claude Code folder with two projects and four sessions (names replaced, one `summary` line, tool calls, one broken line), recorded answers of the Compliance API (projects in two pages, a classic project's chats, a coordinated project's sessions and transcript) and of Managed Agents (agents, sessions, events, a stream) [Plicea II]
- [x] T016 [US1] Test first in `cp/tests/sources-local.test.ts`, then `cp/service/sources/local.ts`: projects are the subfolders of `projects/` named by their sessions' `cwd`; threads are `*.jsonl`, titled by `summary` or the first user words, `running` while changed in the last minute; messages are the `user` and `assistant` lines, tool use and results as folded parts; unknown lines skipped, a broken line one warning [R3, FR-014 to FR-016]
- [x] T017 [US1] Test first in `cp/tests/sources-compliance.test.ts`, then `cp/service/sources/compliance.ts`: `GET /v1/compliance/apps/projects` paged by `next_page`, `organization_ids[]` when set, `anthropic-version` and `Authorization: Bearer`; chats or remote sessions by `is_coordinated`; messages or transcripts; `sends: false`; 401/403/429 each a sentence; the exact paths of chats, messages, sessions and transcripts checked against Anthropic's documentation and written in `record.md` [R5]
- [x] T018 [US1] Test first in `cp/tests/sources-managed.test.ts`, then `cp/service/sources/managed.ts` and `cp/service/sources/sse.ts`: beta header `managed-agents-2026-04-01`; agents, sessions of an agent (archived only with `showArchived`), events; `send` posts one `user.message`; the model is the agent's [R6]
- [x] T019 [US1] `cp/service/calls.ts`: the calls `projects`, `threads`, `messages`, `models`, with arguments as contracts/sources.md; wired as `calls` in `cp/service/service.ts` [contracts/sources.md]
- [x] T020 [US1] `cp/client/properties.ts`: the Project field becomes a searchable dropdown of `projects` (name, id beside it); while the source cannot be read it says where the source and key are set; choosing keeps the skeleton's one-change write [FR-011, FR-012]
- [x] T021 [US1] `cp/client/view.tsx`: a project the source does not know shows one line naming the source, and one warning in Problems [FR-010d]

## Phase 4: User Story 2, reading threads (P1), parts C and D

**Goal**: the viewer lists the threads and shows a conversation, from kept data first. **Independent test**: quickstart 1 steps 3 and 7.

- [x] T022 [US2] Test first in `cp/tests/kept-watch.test.ts`, then `cp/service/kept.ts`: kept data per account, source and project as data-model.md (`version: 1`), read first, written after each reading, made again when unreadable; `forget {project}` removes it; removing a source's key forgets what that source read [FR-019 to FR-021]
- [x] T023 [P] [US2] `cp/client/thread-list.tsx`: newest first, title, state, last change; `library-filter-bar` by text and state; fixed-height rows drawn in parts [FR-014, FR-017, FR-018]
- [x] T024 [P] [US2] `cp/client/conversation.tsx`: messages in order, the person's and Claude's apart, Markdown through `library-markdown`, tool calls folded to one line that opens, measured rows drawn in parts [FR-015 to FR-017]
- [x] T025 [US2] `cp/client/view.tsx` and `cp/client/view.css`: the list beside the conversation with the tool kit's sash, its width kept per person; in a narrow document area the list folds above the conversation; context menu Forget Kept Data (no ellipsis) [FR-021, FR-027, FR-038]
- [x] T026 [US2] Page walk in `plicea/test/e2e/`: 'claude project viewer' opens an item over the local fixtures, chooses a project, a thread, filters, folds a tool call; 500 threads and 5,000 messages scroll without long frames [SC-002]

## Phase 5: User Story 3, watching a thread (P2), part C

**Goal**: changes show without being asked. **Independent test**: quickstart 1 step 4.

- [x] T027 [US3] `cp/service/watch.ts`: one watch per account, source and project, counted by `watch`/`unwatch` calls and let go when a connection closes; local through `files.watch`, Managed Agents through the chosen session's stream and sessions every 30 s, Compliance every `checkEvery` minutes with an overlapping `updated_at.gte` window, duplicates removed by id; each change `push`es `threads` or `messages:<thread>` [FR-022, FR-023, R5, R6]
- [x] T028 [US3] The page follows `host.service.on`: the list and the chosen conversation update; a thread that changed while not chosen is marked until chosen; a source that limits asking slows down and the state line says it waits [FR-022, FR-024]
- [x] T029 [US3] Tests in `cp/tests/kept-watch.test.ts`: two viewers share one watch; a grown session file is read from where it was read last; within 10 s for local and Managed Agents fixtures [SC-003]

## Phase 6: User Story 4, sending and limits (P2), part E

**Goal**: the prompt panel sends where the source allows and shows the plan's usage. **Independent test**: quickstart 1 steps 5 and 6, quickstart 2 and 3.

- [x] T030 [US4] Test first in `cp/tests/send-usage.test.ts`, then `send` in `cp/service/calls.ts`: local runs `claude -p --resume <session> --model <model> --output-format stream-json <text>` through `ide-io` in the session's `cwd`, refused for a session changed in the last minute; Managed Agents posts the message; Compliance refuses as read-only; empty text, no thread, no key refused with a reason [FR-010b, FR-010c, FR-028, FR-034, R4]
- [x] T031 [US4] `cp/service/usage.ts` and the call `usage`: `GET https://api.anthropic.com/api/oauth/usage` with the `usageToken` and `anthropic-beta: oauth-2025-04-20`; five-hour and weekly use and resets; read after each send and every five minutes while shown, never more than once a minute; a failure is the answer "cannot be read", never a problem [FR-030 to FR-032, R7]
- [x] T032 [US4] `cp/client/prompt.tsx`: text box, Send, the model dropdown (the page's `<select>`, the choice kept per person and never in the file; the agent's model shown fixed for Managed Agents), the usage line, the one-line notice for a read-only source; refusals to Problems [FR-028, FR-029, FR-034]

## Phase 7: User Story 5, links (P3), part D

**Goal**: links in messages lead where they say. **Independent test**: a message with an https address, a path of the project and a thread id.

- [x] T033 [US5] `cp/client/conversation.tsx`: https addresses open outside Plicea; a path of a file of the project opens it in Plicea (`host.hierarchy`); a thread's id chooses it; every thread's context menu has Open in Claude (the source's `href`; for local, none) [FR-025, FR-026]

## Phase 8: Agent, collaboration, checks (part F)

- [x] T034 Test first in `cp/tests/agent-claude-project.test.ts`, then `list_threads` (`state?`, `limit?` 1..200) and `read_thread` (`thread`, `last?` 1..500) in `cp/service/agent/agent.ts` with meta in `meta.ts`; `describe` names the source [FR-035, contracts/agent.md]
- [x] T035 [P] Collaboration stays the file (`cp/service/collaborate/collaborate.ts`); a test that two participants each read with their own key and share only the file [FR-036]
- [x] T036 [P] `cp/service/checks/checks.ts` unchanged in rule, a test that `source:` in the file is a warning (the source is never in the file) [FR-010d, FR-013]

## Phase 9: Polish (part G)

- [x] T037 `plicea/docs/tools.md` row and `plicea/docs/ide-page.md` section for the Claude Project Viewer, saying that plan usage is read through an endpoint Anthropic does not document, and that a Compliance key reads every member's data [FR-033, FR-040]
- [x] T038 [P] A screenshot of the viewer over the fixtures for plicea.net and the catalogue (the tool's row in the Notion "Tools" database and Akmeon's refresh), never presented as evidence [FR-040]
- [x] T039 `record.md` here: what each source was checked against (versions, the Compliance paths), SC-001 to SC-006, deviations from this plan

## Dependencies

Setup, then part A (T003 to T012) blocks everything. US1 (T013 to T021) before US2. US3, US4, US5 need US2; US4 and US5 can go at once. Phase 8 can go beside US2. Phase 9 last.

## Parallel examples

- Part A: T009 and T010 beside T003 to T008.
- US1: T014 and T015 at once, then T016, T017, T018 at once.
- US2: T023 and T024 at once.

## Implementation strategy

MVP is US1 and US2 over local Claude Code projects (parts A to D): a person sees their own sessions. Then US3 (live), US4 (send and limits), US5, the other two sources' sending, and the documentation.
