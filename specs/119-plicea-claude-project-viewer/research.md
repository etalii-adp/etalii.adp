# Research: Claude Project Viewer

Made on 2026-12-15 against etalii.adp.ide.plicea `develop` at `c06d076` and Anthropic's documentation of that day.

## R1. How a tool's page reaches its own service

- **Decision**: one new service of the storage contract, `Tools`, with `Call(ToolCallRequest) returns (ToolCallAnswer)`, and one event, `ToolEvent`, pushed to the connections that hold the item open. A tool's service declares `calls` (name to a function of typed arguments) next to `collaborate`, `agent` and `checks`; its page reaches them through `host.service.call(name, args)` and `host.service.on(topic, run)`, a face of `ide-io`'s page side.
- **Rationale**: today a tool's service is reached only by the agent (functions), by checks and by collaboration, and the only tools that answer calls of their own (`ide-links`, `git-storage`) have their methods in the storage contract, which no tool of `adp-users` may extend. One generic channel keeps every future tool out of the core. Arguments and answers are JSON checked on both sides against the call's declared shape, as agent parameters are (VALIDATION RULES: typed, asserted).
- **Alternatives considered**: a method per tool in the contract (tool code in the core); routing through agent functions (meant for the agent, carry meta and effects, and a page has no agent in the online version); the page calling Anthropic itself (the key would reach the browser, against FR-007 and Plicea IV).

## R2. Where the key is read

- **Decision**: `ToolServiceHost.secret(call, key)` answers the value of `toolSecrets.<kind>.<key>` for the account of the call (the person's own, else the host's), only for the calling tool's own kind. No call to a page answers it.
- **Rationale**: the skeleton already keeps tool secrets with the agent's secrets (`secrets.ts`, `isSecretKey`); the agent reads its key the same way (`connected.ts`).
- **Alternatives considered**: environment variables (not per person); the workspace's settings (would reach git).

## R3. Local Claude Code projects

- **Decision**: read `<Claude Code folder>/projects/<folder>/<session>.jsonl` (the folder defaults to the person's `~/.claude`). A project is one subfolder, named by Claude Code after the working folder; its name in Plicea is the `cwd` its sessions record, its id the subfolder's name. A thread is one `.jsonl` file: its title is the line of type `summary` where there is one, else the first words of the first user message; its messages are the lines of types `user` and `assistant`, with `tool_use` and `tool_result` content folded (FR-016). Lines it does not know are skipped. Changes are followed with `ide-io`'s `files.watch` on the project's subfolder (a file that grows is read from where it was read last). A session is "running" while its file changed in the last minute.
- **Rationale**: these files are what Claude Code itself writes and reads to resume a session; they are the only source of a person's local sessions.
- **Alternatives considered**: Claude Code's SDK (a dependency and a process per read); reading `history.jsonl` (holds prompts only).
- **Format risk**: the format is not a published contract. The reader is tolerant (unknown types skipped, a broken line reported once as a warning of the item) and its fixtures are real sessions with names replaced; `record.md` records the Claude Code version they came from.

## R4. Sending with local Claude Code

- **Decision**: `claude -p --resume <session> --model <model> --output-format stream-json <message>` run through `ide-io`'s processes, with no shell, in the session's `cwd` as its root. The command is the setting `claudeCommand` (default `claude`); `ide-io` accepts a path only when its file name is `claude`, `claude.exe` or `claude.cmd`, so the declared command is the only one that runs. A session whose file changed in the last minute is not sent to (FR-010c). The answer arrives through the watch of the session's file, as any change does.
- **Rationale**: this is how Claude Code continues a session non-interactively; the person's own sign-in of Claude Code is used, no key of Plicea's.
- **Alternatives considered**: an interactive terminal (cannot be driven from the panel); the Agent SDK (a dependency).
- **Security**: `claudeCommand` and `claudeFolder` are `own` settings (person and host only), so a project's settings cannot name another command or folder.

## R5. The Claude Compliance API

- **Decision**: `GET https://api.anthropic.com/v1/compliance/apps/projects` (with `organization_ids[]` when an organization is set, paged by `next_page`), the project's chats when `is_coordinated` is false, its remote sessions (`project_ids[]` filter) and their transcripts when true, with `anthropic-version` and the access key as `Authorization: Bearer`. Read every *Check every* minutes while a viewer is open, with an `updated_at.gte` window that starts well before the previous reading and duplicates removed by id, as the documentation advises. Organizations for the dropdown from `GET /v1/compliance/organizations`. The exact paths of chats, messages, sessions and transcripts are taken from the documentation when part B is built, and recorded in `record.md`.
- **Rationale**: the only documented way to read claude.ai's projects (Peter pointed at it). Read-only, so FR-028's "the panel says so" applies.
- **Alternatives considered**: claude.ai's own web endpoints (undocumented, not consented).

## R6. Managed Agents sessions

- **Decision**: with the beta header `managed-agents-2026-04-01`: projects are `GET /v1/agents`; threads are `GET /v1/sessions` filtered by the agent (archived ones only when *Show archived sessions* is on); messages are `GET /v1/sessions/{id}/events`, followed live with `GET /v1/sessions/{id}/events/stream` (text/event-stream, read by `sse.ts`) while the thread is chosen, and the list by reading sessions again every 30 seconds while a viewer is open. Sending is `POST /v1/sessions/{id}/events` with one `user.message`. The model is the session's agent's, shown and not changed (FR-010b).
- **Rationale**: documented, live, and the one source that accepts a message into an existing thread.
- **Alternatives considered**: webhooks (need a public address).

## R7. Plan usage

- **Decision**: `GET https://api.anthropic.com/api/oauth/usage` with `Authorization: Bearer <sign-in token>` and `anthropic-beta: oauth-2025-04-20`; the five-hour and seven-day windows (`utilization`, `resets_at`) are shown. Read after each sent message and every five minutes while shown, never more than once a minute (FR-031). Any failure shows "Usage cannot be read" and nothing else depends on it (FR-032).
- **Rationale**: Peter's choice on 2026-12-15 13:28 UTC; it is what Claude Code shows.
- **Alternatives considered**: none documented.

## R8. The online version

- **Decision**: the tool is offered; its settings panel says a key cannot be kept, and the viewer shows that one line (FR-041). Local Claude Code projects is not offered in the dropdown on a host instance or in the online version; a `source: local` found there is read as the Compliance API with one warning in Problems (FR-010).
- **Rationale**: the online version keeps no secret and reaches no model (Plicea IV; `connected.ts`).

## R9. Shared parts of the page

- **Decision**: the list's filter is `library-filter-bar` (text and state), Markdown is `library-markdown`, the sash is the tool kit's `sash.tsx`, dropdowns are the page's `<select>` as `base.css` draws every dropdown, menus the shared context menu without ellipses. Lists are drawn in parts by a small windowing of fixed-height rows for the list and measured rows for the conversation, inside the tool's folder.
- **Rationale**: FR-018, FR-038; no shared virtual list exists in Plicea, and one inside the tool keeps the core unchanged.
