# Contract: agent functions

Every function carries meta (title, effect) in `service/agent/meta.ts`; parameters are typed and asserted.

| Function | Parameters | Effect | Answers |
| --- | --- | --- | --- |
| `choose_project` (skeleton) | `project: string`, `name?: string` | writes the file | the chosen project |
| `clear_project` (skeleton) | none | writes the file | nothing |
| `describe` (skeleton) | none | reads | the item's project and source |
| `list_threads` | `state?: 'running' \| 'idle' \| 'ended'`, `limit?: integer 1..200` | reads | threads: id, title, state, updated |
| `read_thread` | `thread: string`, `last?: integer 1..500` | reads | the thread's last messages as text, tool calls folded to one line |
| `threads` | `project?: string` | reads | the threads read anew from the source, the 50 that changed last |
| `messages` | `thread: string`, `project?: string`, `after?: string` | reads | the thread read anew from the source, its last 20 messages as text, tool calls folded to one line |
| `models` | `project?: string`, `thread?: string` | reads | the models a message can be sent with, or that the source is read only |
| `send` | `thread: string`, `text: string 1..100000`, `project?: string`, `model?: string` | changes, not repeatable | that the message was sent, and that `messages` reads the answer |
| `usage` | none | reads | how much of the five-hour and weekly limits is used, and when each resets |

`choose_project`, `clear_project`, `list_threads` and `read_thread` work on the item's file and on what the program last read. The last five reach the source: they are calls of the tool's service (`service/calls/calls.ts`), offered to the agent with meta of their own, and take the project the item shows where `project` is left out.

`send` sends a message into a thread as the prompt panel does (FR-028): where the source is read only, as the Claude Compliance API is, it is refused with a sentence and nothing is sent. Its description tells the agent to use it only where the person asks for a message to be sent, with what they want to say.
