# Contract: the calls of every language tool

Made by `languageCalls(language)`, so they are the same for every language. `file` is an address from the project's root; `line` and `column` count from 1; `version` is the page's count of the text it shows.

| Call | Takes | Answers |
| --- | --- | --- |
| `state` | | `{ state, name, version?, memory?, missing?: string[], offers: string[] }` |
| `opened` | `file`, `text`, `version` | nothing; starts the session where it may start |
| `typed` | `file`, `text`, `version` | nothing |
| `closed` | `file` | nothing |
| `describe` | `file`, `line`, `column`, `version` | `{ text, from?, to? }` or nothing |
| `complete` | `file`, `line`, `column`, `version` | `{ items: [{ label, detail?, insert, from, to }], more: boolean }` |
| `definition` | `file`, `line`, `column` | `[{ file, line, column }]`, files of the project only |
| `uses` | `file`, `line`, `column` | `[{ file, line, column, text }]` |
| `rename` | `file`, `line`, `column`, `to`, `apply: boolean` | `{ files: [{ file, changes: number }] }`; with `apply` the files are written as one step of the history |
| `restart` | | nothing |
| `trust` | `trusted: boolean` | nothing; only a page of the person may call it, never the agent or a guest |

- `offers` names the calls the language service answers; the page shows nothing for a call that is not in it (FR-018).
- An answer for a `version` older than the session's text is nothing.
- A call that waits longer than 5 s for the language service answers nothing; the session is not ended for it.
- Findings are not a call: the session tells them to the service's Problems (`found`), and tells the pages under the topic `language` that the state or the findings of a file changed.
- Arguments are held as an agent function's are before a call runs.
