# Data Model: The TypeScript Component Compiles in Plicea (spec 124)

Nothing here is stored in a project. A component keeps the files it has; results live in the service until it stops.

## Folder finding

| Field | Meaning |
| --- | --- |
| `path` | The file, from the item's folder, with `/` between folders; empty for the component as a whole |
| `line`, `column` | From 1; 0 where there is no place |
| `severity` | `error` or `warning` |
| `code` | The compiler's, as `TS2322`; empty for Plicea's own |
| `message` | One sentence, the first of the compiler's chain, with the rest after it |

In the storage contract it is a `Problem` of the TypeScript file it is in, or of the component where the path is empty. `Problem.code` names errors of a project's own files, so the compiler's code gets a field of its own, `tool_code`.

## Check state

One per component, told to the pages.

| Field | Meaning |
| --- | --- |
| `state` | `off`, `waiting`, `checking`, `checked` or `failed` |
| `errors`, `warnings` | How many, of the last finished check |
| `missing` | The packages whose types were not found |
| `by` | The compiler and its version, as `TypeScript 6.0.3` |

`waiting` goes to `checking` when a worker takes it, and to `checked` or `failed` when it ends; any change of a file that was read goes back to `waiting`, keeping the last counts until the next result. `off` is the setting of FR-013. `failed` is a check that could not run, reported as a warning of the component.

## Build state

What `library-nodejs` keeps for a Node.js Project (`NodeState` in its `client/runner.ts`): what is being done, its output, and whether the last build succeeded. Added: the id of the running build, so that Stop reaches it, and the version of the compiler where the component's installed `typescript` says it.

## Setting

| Key | Values | Default | Levels |
| --- | --- | --- | --- |
| `toolSettings.tscomponent.check` | true, false | true | Project, workspace and host instance, as every setting a check reads |

## What decides whether Build is offered

| Situation | The one line shown |
| --- | --- |
| Online version, or a program that runs no commands | Building needs Plicea on your own computer |
| No `package.json` in the component's folder | A component is built by a package.json of its own |
| No `build` script | Add a script called build to its package.json |
| Read through a link at a fixed version | It is linked at a fixed version and cannot be changed |
| Node.js not found | Node.js was not found, with a way to its settings |
