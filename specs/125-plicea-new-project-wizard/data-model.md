# Data Model: A Quicker New Project Wizard in Plicea

Nothing here is a file of a project. The answers live in the page; what is kept lives in the person's browser.

## Answers

What the wizard has been told, complete from the moment `start` is set.

| Field | Is | Rule |
| --- | --- | --- |
| `name` | text | As `projectName` of `storage/rules.ts`: not empty, none of `\ / : * ? " < > \|`, no other project's name |
| `named` | `typed` or `suggested` | A suggested name is replaced by the next suggestion; a typed one never (spec, Edge Cases) |
| `start` | none, a kind of solution by id, an example by id, or empty | Exactly one |
| `chosen` | set of choice ids | Only choices the kind is asked about |
| `touched` | set of choice ids | Those the person switched themselves, in either direction (research R5) |
| `aside` | set of recipe ids | Recipes offered and not kept |
| `workspace` | id | One the person can make projects in |
| `path` | text, may be empty | Empty means the folder made of the name |
| `branch` | text | `main`, or the remembered one; an example's own for a copy |
| `remote` | none, or a hosting service by id with its fields, or another address | As spec 106 |
| `step` | index | The step that shows |

Made from it, never kept:

- **Request**: the `CreateProjectRequest` of [create-project.md](contracts/create-project.md).
- **Summary**: name, start, items and recipes that would be made, place, repository.
- **Stops**: the list of what keeps Create Project from being offered, each with the step it is about: no start, a name that cannot be used, a repository whose fields are incomplete.

## Transitions

| From | Act | To |
| --- | --- | --- |
| no start | a kind is chosen | `chosen` is what is usual for it, `touched` and `aside` empty |
| a kind | another kind is chosen | `chosen` is what is usual for the new one, then every touched choice it is asked about applied; `aside` keeps what is still offered |
| a kind | an example or empty is chosen | `chosen`, `touched`, `aside` say nothing but are kept in the page, so that going back to a kind finds them |
| any | a choice is switched | in or out of `chosen`, and into `touched` |
| any | "As last time" | `chosen` and `aside` are those remembered for the kind, through the same check as a kept answer |
| complete, nothing stops | Create Project | the request is sent; when it is answered, the kept answers are discarded and the preferences written |
| any | the wizard is left | the answers are written as kept answers, if a start was chosen |

## Kept answers and remembered preferences

Their form in the browser is [kept-answers.md](contracts/kept-answers.md). Kept answers are the fields above without anything FR-017 excludes, with the time they were left. Preferences are the hosting service and its fields, the workspace and the branch of the last project made, and per kind the `chosen` and `aside` of the last project of that kind.
