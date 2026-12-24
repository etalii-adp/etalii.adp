# Contract: what the agent can do with a TypeScript component

The component gets an agent form, named `typescript_component`. Each function carries its meta, and takes the item as every function does.

| Function | Effect | Takes | Answers |
| --- | --- | --- | --- |
| `check` | reads | `most`: a whole number from 1 to 200, 50 where none is given | Whether it was checked, with which compiler, how many errors and warnings, the packages without types, and each finding with its file, line, column, code and message. Waits for a check that is under way, 30 s at most, and says so when it is still running |
| `build` | changes | nothing | What the build of a Node.js Project answers. Installs first where nothing is installed. Offered only where a person can build |

`build` is the call of `library-nodejs` with its own statement for the agent, so its rules are those of the Node.js Project. The agent changes the files of a component with the functions there are for text files and the hierarchy. Reading the state of the last build is part of `check`'s answer.

## New components

A component a person adds holds `package.json` (name, version, `type`, `exports`, a `build` script `tsc -p .`, `typescript` as a development dependency), `tsconfig.json` (strict, `rootDir` `src`, `outDir` `dist`, `declaration`), `.gitignore` (`node_modules`, `dist`) and `src/index.ts` with one small typed function. One the agent adds has the first three alone.
