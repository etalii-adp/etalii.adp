# Implementation Plan: Claude Project Viewer, a Designer in Plicea for a Claude Project's Threads

**Branch**: `claude/project-thread-3efa24` (a cloud session's branch; the feature's name is `119-plicea-claude-project-viewer`) | **Date**: 2026-12-15 | **Spec**: [plicea-claude-project-viewer.spec.md](plicea-claude-project-viewer.spec.md)

**Input**: Feature specification from `specs/119-plicea-claude-project-viewer/plicea-claude-project-viewer.spec.md`, approved by Peter on a card on 2026-12-15 (13:55 UTC, "Approve as written"), with the source as a tool setting (13:47 UTC) and local Claude Code projects as its default (13:54 UTC). Made against etalii.adp.ide.plicea `develop` at `c06d076`; the tool's skeleton is on plicea's branch `claude/project-thread-3efa24` at `779674f` (the file, its checks, its collaboration, its two agent functions, the Properties field and the tool secret kind).

## Summary

The designer `ai-anthropic-project` (kind `adp/ai-anthropic-project`, file `.claude-project.yaml`) keeps only the chosen project in its file. Everything it shows comes from one of three sources, chosen in its settings panel: local Claude Code projects (the default, on a person's own computer only), the Claude Compliance API, or Managed Agents sessions. The three are one face in the tool's service (`Source`: projects, threads, messages, watch, send, models), so the viewer, the cache, the watch and the agent functions do not know which one answers. The program reaches the sources only through `ide-io` (declared hosts and commands, and folders a person named), and reads a key only through a new service face that hands a tool its own secrets for the account that asks.

What is missing in Plicea today, and is made for every tool rather than for this one: a tool's page cannot call its own service, nor be told by it that something changed; a tool cannot keep data of its own in the program's data folder; `ide-io` cannot list or watch a folder; a tool setting cannot be limited to the person's and the host's levels, nor shown only when another setting has a value. Part A adds these, each through a system tool's face (spec 116), never a core import from the tool.

| Part | What it does | Spec |
| --- | --- | --- |
| A | Tool calls and tool events (`tools.proto`: `Tools.Call`, `ToolEvent`), the service face `ToolServiceHost` (own secrets, kept data, push), the page face `host.service` (call, on) through `ide-io`; `ide-io` files gain `list` and `watch` under folders a person named; tool settings gain `own` (person and host levels only), `shownWhen`, kind `folder` | FR-005 to FR-007, FR-010, FR-019, FR-022, FR-023 |
| B | The three sources behind `Source` in the tool's service: `sources/local.ts` (Claude Code's JSONL sessions), `sources/compliance.ts`, `sources/managed.ts`; `usage.ts` (plan usage); settings panel (Source and the settings of each) | FR-005 to FR-010d, FR-030 to FR-033, FR-041 |
| C | Kept data and the watch: one watch per account, source and project, shared by every viewer; kept data per account and project in the data folder; Forget Kept Data | FR-019 to FR-024 |
| D | The viewer: list of threads beside the conversation, filter bar (`library-filter-bar`), Markdown (`library-markdown`), folded tool calls, drawn in parts, sash and narrow layout, links, Open in Claude; the Properties' project dropdown | FR-009, FR-011, FR-014 to FR-018, FR-025 to FR-027 |
| E | The prompt panel: text box, model dropdown, send per source, usage line, refusals in Problems | FR-028 to FR-034 |
| F | Agent functions (list threads, read a thread, plus the skeleton's choose and clear), collaboration as the file, checks of the file, the record | FR-012, FR-013, FR-035 to FR-040 |
| G | Documentation (Plicea `docs/`, plicea.net page, catalogue entry with a screenshot), `record.md` with SC-001 to SC-006 | FR-033, FR-040; SC |

A first; B needs A; C needs B; D and E need C and can go at once; F can go beside D; G last. The skeleton's commit is carried onto the branch of part A.

## Technical Context

**Language/Version**: TypeScript 7 (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: Preact, `@preact/signals-core`, esbuild, `@bufbuild/protobuf`, `yaml` as today. No new dependency: the sources are read with `fetch` (through `ide-io`), Server-Sent Events of Managed Agents are read with a small reader of `text/event-stream`, Claude Code's sessions are JSON lines. Tools it needs: `library-filter-bar`, `library-markdown`, `ide-io`, and the IDE tools of the skeleton.

**Storage**: the file keeps `project:` and `name:` (contract of the skeleton, [data-model.md](data-model.md)). Kept data: `<data>/tools/ai-anthropic-project/<account>/<source>/<project>.json`, never in a project or its repository. Keys: `toolSecrets.ai-anthropic-project.<key>` in the program's secrets files (person or host). Other settings: `toolSettings.ai-anthropic-project.<key>`, layered; `source`, `claudeFolder`, `claudeCommand` only at the person's and host's levels (`own`).

**Testing**: `npm run check`; `node test/unit/run.mjs <file>` for the sources against recorded answers (fixtures of each API's answers, a folder of Claude Code sessions), the kept data, the watch, the tool calls and events, the agent functions; page walks `node test/e2e/run.mjs '<names>'` for the viewer, the prompt panel and the settings panel against a source that answers from fixtures. Full runs on the Mac mini or in the pull request's checks, never in the cloud container.

**Target Platform**: the program on a person's own computer (all three sources), a host instance (Compliance API and Managed Agents), the online version (the tool is offered and reads nothing, FR-041), the desktop app.

**Project Type**: web pages plus a local program, one repository.

**Performance Goals**: SC-002 (500 threads and a thread of 5,000 messages stay smooth: drawn in parts), SC-003 (a change shows within 10 s for local and Managed Agents, within 2 min for the Compliance API), kept data shown at once (FR-020).

**Constraints**: Plicea IV: no call answers a key (a page learns only whether one is set); the program reaches only `api.anthropic.com` (declared in `io.hosts`) and runs only `claude` (declared in `io.commands`); a folder or command a project could name is refused, because `own` settings exist only at the person's and host's levels; one account's kept data is in its own folder. Plicea V: no dependency. Constitution VIII: one folder, meta for every agent function, problems only through `ide-problems`, the file checked on the service. Spec 116: the new faces are in `ide-io` and the tool contract.

**Scale/Scope**: part A about 12 core files and two system tools; the tool grows from the skeleton's 15 files to about 35.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution VII, TypeScript | Strict types; checks in `checks.mjs`; one logger | Pass |
| Constitution VIII, tools taken away | One folder; needs with ranges; agent meta for every function; problems through `ide-problems`; the file checked on the service; removing the tool leaves part A's faces unused | Pass |
| Plicea I, one set of pages | The viewer is the same page everywhere; where a source is not offered the page says so | Pass |
| Plicea II, example data is data | Fixtures of answers and sessions are data under the tool's `tests/fixtures/`; no example project ships a key | Pass |
| Plicea III, specified here | Differences go to `record.md` | Pass |
| Plicea IV, safe on a computer | Keys read only by the tool's service for the asking account; no call answers one; hosts and commands declared; folder and command settings only for the person or the host; kept data per account | Pass |
| Plicea V, simplicity | No new dependency | Pass |
| Spec 116, the tool boundary | Tool calls, events, kept data and own secrets are faces of the tool contract and `ide-io`; no tool imports the core | Pass |
| Spec Kit process | Plan and tasks after approval; tasks ticked only once their plicea pull request merged | Pass |

Re-checked after Phase 1: the contracts add one service (`Tools`) and one event to the storage contract, both for every tool; no stored form beyond the file of the skeleton and the kept data. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/119-plicea-claude-project-viewer/
├── plicea-claude-project-viewer.spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   ├── tool-calls.md    # Tools.Call, ToolEvent, ToolServiceHost, host.service, ide-io list/watch, own/shownWhen settings
│   ├── sources.md       # the Source face and how each of the three answers it, plan usage
│   └── agent.md         # the agent functions
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks, after Peter's go
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/storage/contract/adp/storage/v1/tools.proto   # Tools.Call, ToolEvent (part A)
src/core/service/workspace/tool-calls.ts               # answers Tools.Call, pushes ToolEvent to the connections holding the item (A)
src/core/client/common/tool/types.ts                   # ToolSetting.own, shownWhen, kind 'folder' (A)
src/core/client/common/ide/layered.ts                  # own settings only at host and user levels (A)
src/core/storage/rules.ts                              # own settings refused at project and workspace levels (A)
src/tools/_service/tool-service.ts                     # ToolServiceHost: secret(call, key), kept/keep/forget, push (A)
src/tools/ide/ide-io/service/public.ts                 # files.list, files.watch under named folders (A)
src/tools/ide/ide-io/client/public.ts                  # host.service: call(name, args), on(topic, run) (A)
src/tools/adp-users/ai-anthropic-project/
├── tool.ts                    # needs + io { hosts: [api.anthropic.com], commands: [claude] }
├── document.ts                # from the skeleton
├── settings-schema.json
├── client/
│   ├── tool-settings.ts       # source, keys, sub-settings with shownWhen (B)
│   ├── properties.ts          # project dropdown from projects() (D)
│   ├── view.tsx, view.css     # list, conversation, sash, narrow layout (D)
│   ├── thread-list.tsx        # filter bar, drawn in parts (D)
│   ├── conversation.tsx       # messages, Markdown, folded tool calls, links (D)
│   └── prompt.tsx             # text box, model dropdown, usage line (E)
├── service/
│   ├── service.ts             # collaborate, agent, checks, calls
│   ├── calls.ts               # the tool's calls: projects, threads, messages, send, models, usage, forget (B, C)
│   ├── sources/source.ts      # the Source face (contracts/sources.md)
│   ├── sources/local.ts       # Claude Code folder, JSONL, watch, send with `claude -p --resume` (B)
│   ├── sources/compliance.ts  # Compliance API, polling (B)
│   ├── sources/managed.ts     # Managed Agents, event stream, send (B)
│   ├── sources/sse.ts         # reader of text/event-stream (B)
│   ├── usage.ts               # plan usage (B)
│   ├── kept.ts, watch.ts      # kept data and the shared watch (C)
│   ├── checks/, collaborate/, agent/   # from the skeleton, agent grows (F)
└── tests/ + tests/fixtures/   # answers of each API, a Claude Code folder
docs/tools.md, docs/ide-page.md, docs/kinds.md          # (G)
```

**Structure Decision**: all of the Claude Project Viewer in its tool folder; what any tool can use (calls, events, kept data, own secrets, listing and watching folders, own and conditional settings) in the tool contract and `ide-io`.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A new service of the storage contract (`Tools`) and one event | A tool's page must ask its service (FR-011, FR-014, FR-028) and be told of changes (FR-022) | A method per tool in the contract would put tool code in the core; agent functions are for the agent, not for pages |
| `ide-io` reads folders a person named (not only those the program gave) | Claude Code's folder is outside every project (FR-010c) | Copying sessions into the data folder would duplicate what Claude Code writes, and still need to read it |
| A command whose path a person may set | FR-010c's Claude Code command | Accepted only when its file name is `claude` (or `claude.exe`, `claude.cmd`), so the declared command stays the only one that runs (research R4) |
