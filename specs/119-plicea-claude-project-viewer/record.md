# Record: Claude Project Viewer (spec 119)

The code is in etalii.adp.ide.plicea [PR 279](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/279), merged 2026-12-15, built from the tasks of etalii.adp commit `5aa46e3`.

## What each source was checked against

- **Local Claude Code projects**: the `.jsonl` session files Claude Code writes under `~/.claude/projects/<folder>/` (lines `user`, `assistant`, `summary`, with `cwd`, `uuid`, `timestamp`, `isSidechain`, `message.content` blocks `text`, `tool_use`, `tool_result`, `thinking`). A message is sent with `claude -p --resume <session> [--model <alias>] --output-format json <text>`.
- **Claude Compliance API**: `GET /v1/compliance/apps/projects` (paged by `next_page`), `GET /v1/compliance/apps/chats` (`project_ids[]` with the project creator's `user_ids[]`, paged by `after_id` / `has_more` / `last_id`), `GET /v1/compliance/apps/chats/{id}/messages`; `anthropic-version: 2026-10-21`, `Authorization: Bearer <key>`. Checked against Anthropic's documentation pages, not against a live organization.
- **Managed Agents**: `GET /v1/agents`, `GET /v1/sessions`, `GET /v1/sessions/{id}/events`, `GET /v1/sessions/{id}/events/stream` (SSE), `POST /v1/sessions/{id}/events` with `user.message`; `anthropic-beta: managed-agents-2026-04-01`. Checked against the documentation, not against a live organization.
- **Plan usage**: `GET https://api.anthropic.com/api/oauth/usage` with a claude.ai sign-in token and `anthropic-beta: oauth-2025-04-20` (`five_hour` and `seven_day` with `utilization` in percent and `resets_at`). Not documented by Anthropic (Peter's choice, 2026-12-15).

All three sources and the usage are covered by unit tests over a pretend ide-io (`src/tools/adp-users/ai-anthropic-project/tests/sources.test.ts`).

## Deviations from the plan

- Parts A to F landed in one pull request: the contract test refuses a host face no tool uses, so part A could not land alone.
- No `folder` setting kind and no `ownComputer` flag: the Claude Code folder is an `own` text setting, and the service decides where Local Claude Code projects is offered. ide-io has no named-folder rule.
- A tool's calls reach ide-io through `ToolServiceHost.io(tool)`, handed by the program's entry point, because the pages' type check carries no types of Node and a tool's service module is part of it.
- The tool's service code is in `service/calls/` (calls, source, local, compliance, managed, http, sse, usage); the shapes both sides read are in `format/`; the page's state is `client/live.ts`. Kept data and watches are in `calls.ts` rather than `kept.ts` and `watch.ts`.
- A watch is held by a lease the page renews every 45 seconds (90-second lease), not counted per connection.
- An agent function reads kept data through `AgentFunction.keeps` and `AgentContext.kept`, added to the agent statement.
- Compliance: coordinated-project remote sessions are not read; their list endpoint was not found in the documentation.
- The local send uses `--output-format json`, not `stream-json`.

## Not done yet

T015 (fixture folder on disk; the tests use an in-memory one), T021, T023 (state filter, rows drawn in parts), T025 (list width kept per person), T026 (page walk), T029, T033 (context menu, opening project files from a message), T035, T036, T038 (screenshot and catalogue), and the success criteria SC-001 to SC-006, which need a run against real sources.
