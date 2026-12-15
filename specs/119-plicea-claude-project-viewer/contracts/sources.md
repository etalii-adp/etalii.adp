# Contract: the sources

The tool's service reads every source through one face; nothing outside `service/sources/` knows which one answers.

```ts
interface Source {
  readonly id: 'local' | 'compliance' | 'managed';
  readonly sends: boolean;                                  // false for compliance (FR-028)
  projects(): Promise<Project[]>;                           // FR-011
  threads(project: string): Promise<Thread[]>;              // FR-014
  messages(project: string, thread: string, after?: string): Promise<{ items: Message[]; cursor: string }>;
  watch(project: string, chosen: string | undefined, changed: (topic: string) => void): () => void;  // FR-022
  models(): Promise<{ id: string; label: string }[]>;       // FR-029
  send?(project: string, thread: string, text: string, model?: string): Promise<void>;  // FR-028
}
```

Types as in [data-model.md](../data-model.md). Every failure is an `Error` with a sentence a person can act on ("The Compliance access key was refused (401)."), which the page puts in Problems once per item and cause (FR-034, FR-037).

| | local | compliance | managed |
| --- | --- | --- | --- |
| Needs | `claudeFolder` (read), `claudeCommand` (send) | `complianceKey`, `organization?` | `apiKey` |
| Projects | subfolders of `projects/`, named by their sessions' `cwd` | `/v1/compliance/apps/projects` | `/v1/agents` |
| Threads | `*.jsonl` of the subfolder | chats or remote sessions of the project | `/v1/sessions` of the agent |
| Messages | `user`, `assistant` lines | messages or transcript | `/v1/sessions/{id}/events` |
| Watch | folder watch | every `checkEvery` min | stream of the chosen session + sessions every 30 s |
| Models | `default`, `opus`, `sonnet`, `haiku` and the session's last | none (read-only) | the agent's, fixed |
| Send | `claude -p --resume` in the session's `cwd` | refused: read-only | `POST /v1/sessions/{id}/events` `user.message` |
| Offered | own computer only | everywhere but the online version | everywhere but the online version |

## Plan usage (`usage.ts`)

`usage(): Promise<Usage>` with the `usageToken`, as research R7. Its failure is the line "Usage cannot be read", never a problem.

## The tool's calls

`projects`, `threads {project}`, `messages {project, thread, after?}`, `send {project, thread, text, model?}`, `models`, `usage`, `forget {project}`, `watch {project, chosen?}` / `unwatch {project}` (counted per connection; a connection that closes lets go of its watches).
