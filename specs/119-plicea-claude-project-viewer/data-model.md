# Data Model: Claude Project Viewer

## The item's file (`.claude-project.yaml`)

| Key | Type | Rule |
| --- | --- | --- |
| `project` | text | The id of the project in the chosen source; absent until chosen (FR-009) |
| `name` | text | Its name when chosen, shown until the source answers; only with `project` |

Any other key is a warning of the item (FR-013). The source is never in the file (FR-010d). Choosing and clearing write the file as one change (FR-012).

## Settings (`toolSettings.ai-anthropic-project.<key>`, secrets `toolSecrets.ai-anthropic-project.<key>`)

| Key | Kind | Shown when | Levels | Default |
| --- | --- | --- | --- | --- |
| `source` | choice `local` / `compliance` / `managed` | always | person, host | `local` on a person's own computer, else `compliance` |
| `claudeFolder` | folder | `source = local` | person, host | the person's `~/.claude` |
| `claudeCommand` | text | `source = local` | person, host | `claude` |
| `complianceKey` | secret | `source = compliance` | person, host | none |
| `organization` | choice (read from the key) | `source = compliance` | all | none |
| `checkEvery` | choice 1 / 2 / 5 / 10 minutes | `source = compliance` | all | 2 |
| `apiKey` | secret | `source = managed` | person, host | none |
| `showArchived` | toggle | `source = managed` | all | off |
| `usageToken` | secret | always | person, host | none |

The skeleton's `apiKey` keeps its key; `complianceKey` and `usageToken` are new.

## What the service reads (the `Source` face, [contracts/sources.md](contracts/sources.md))

- **Project**: `id`, `name`, `href` (Open in Claude), `updated`.
- **Thread**: `id`, `title`, `state` (`running`, `idle`, `ended`, `unknown`), `updated`, `href`, `model?`.
- **Message**: `id`, `role` (`user`, `assistant`, `tool`), `at`, `parts` (text in Markdown, or a tool call with its name, input and result, folded), `model?`.
- **Usage**: `fiveHour { used: 0..1, resets }`, `week { used: 0..1, resets }`, `read` (when).

## Kept data (`<data>/tools/ai-anthropic-project/<account>/<source>/<project>.json`)

`{ version: 1, read: <time>, threads: Thread[], messages: { <thread>: { read: <cursor>, items: Message[] } } }`. Written after each reading, read first when a viewer opens (FR-020), removed by Forget Kept Data and when the key of its source is removed (FR-021). A file that cannot be read is made again.

## The watch

One per account, source and project in the program, counted by the viewers that hold it (FR-023): local follows the folder, Managed Agents follows the chosen thread's stream and reads sessions every 30 s, the Compliance API reads every *Check every* minutes. Each change is a `ToolEvent` (`threads` or `messages:<thread>`) to the connections holding an item of that project. A thread that changed while not chosen is marked in the page until chosen (FR-024); the mark is the page's, not kept.

## States

`thread.state` follows the source: local (`running` while the file changed in the last minute, else `idle`), Managed Agents (`session.status_*`), Compliance (`ended` for chats, the session's state for remote sessions).
