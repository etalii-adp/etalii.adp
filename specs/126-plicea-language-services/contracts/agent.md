# Contract: what the agent may ask a language service

Made by `languageFunctions(language)`; each has a title and an effect (`meta`) and typed, validated parameters.

| Function | Parameters | Effect | Says |
| --- | --- | --- | --- |
| `<language>_findings` | `path: string` (a file or a folder) | reads | each finding as `file:line:column: severity code: message`, 40 at most and how many more |
| `<language>_describe` | `file`, `line`, `column` | reads | what the name is |
| `<language>_definition` | `file`, `line`, `column` | reads | where it is defined |
| `<language>_uses` | `file`, `line`, `column` | reads | each use with its line of text |
| `<language>_rename` | `file`, `line`, `column`, `to` | changes files | the files that changed, as one step of the history |
| `<language>_state` | | reads | whether it runs, and what is missing |

- Where the language service is not installed, off, or its project not trusted, each function says so in one sentence and does nothing. The agent cannot install, trust or change telemetry (FR-043).
- With tool search on, these functions are deferred like those of every other tool.
