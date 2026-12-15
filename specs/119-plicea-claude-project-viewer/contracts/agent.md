# Contract: agent functions

Every function carries meta (title, effect) in `service/agent/meta.ts`; parameters are typed and asserted.

| Function | Parameters | Effect | Answers |
| --- | --- | --- | --- |
| `choose_project` (skeleton) | `project: string`, `name?: string` | writes the file | the chosen project |
| `clear_project` (skeleton) | none | writes the file | nothing |
| `describe` (skeleton) | none | reads | the item's project and source |
| `list_threads` | `state?: 'running' \| 'idle' \| 'ended'`, `limit?: integer 1..200` | reads | threads: id, title, state, updated |
| `read_thread` | `thread: string`, `last?: integer 1..500` | reads | the thread's last messages as text, tool calls folded to one line |

No function sends a message: sending stays a person's act in the prompt panel (FR-028; an agent sending into another agent's thread is not asked for).
