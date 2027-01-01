# Research: The TypeScript Component Compiles in Plicea (spec 124)

Made 2026-12-24 against etalii.adp.ide.plicea `develop` at `38e608e` and npm. Times were measured in the cloud container (Chromium headless, Node), on the example component `examples/components/outage-map`; they compare the options with each other and are no promise for a person's computer.

## R1. Which compiler comes with Plicea

- **Decision**: `typescript` 6.0.3 (Apache-2.0), exact version, inside a new library tool `library-typescript`. The same compiler checks in the online version and on a person's own computer.
- **Rationale**: TypeScript 6 is the last version written in JavaScript, so it runs in a browser and inside the single executable of the program. Minified it is 3.6 MB, 1.03 MB compressed; its declarations of the language and the browser are 0.55 MB compressed, and those of React 19 with `csstype` 0.17 MB: about 1.8 MB to download, once, and only where a component is checked.
- **Alternatives considered**:
  - TypeScript 7 (`7.1.2`), which Plicea itself is built with: a native program, one per system. Its package has an entry `./wasm`, marked experimental, that holds no WebAssembly file, so nothing runs in a browser today. When it ships one, only `library-typescript` changes.
  - TypeScript 7 on a person's computer and 6 online: two compilers whose findings differ, against Plicea principle I.
  - The component's own compiler for the check: FR-007 forbids it, since a file of the project would then run by opening the project.
  - esbuild: removes types and checks none.

## R2. Where the compiler runs

- **Decision**: never on the thread that serves. The program runs it in a worker thread of Node, started from the code as text, as the single executable needs. In the online version a page starts a dedicated worker and lends it to the service. Contract [tool-worker.md](contracts/tool-worker.md).
- **Rationale**: a first check took 0.6 to 0.8 s and would hold up every other answer of the service. The online service runs in a `SharedWorker`, and there `typeof Worker` is `undefined` (tried in Chromium), so it cannot start a worker itself; a page can, under the policy Plicea has now (`worker-src 'self' blob:`). In Node the serving thread was held up at most 7 ms while a check ran.
- **When a page goes away**: the service asks another connected page; with none connected nobody waits for a finding, and the check runs when a page connects.
- **Alternatives considered**: checking inside the shared worker (holds up storage for every tab); checking in the page that shows the component and reporting from there (misses changes nobody shows, against constitution VIII, which has the service check).

## R3. Loading it only when needed

- **Decision**: a package of a tool gets a fourth side, `worker.js`, beside `client.js`, `service.js` and `serve.js`. It is one self-contained file, named in `tool.json` as `worker`, which nothing loads until a tool first asks for work.
- **Rationale**: the online version loads `service.js` of every tool as it starts (`src/core/client/worker/tools-given.ts`), and only the client side is split into chunks (`scripts/tool-package.mjs`). A compiler imported by a service side would be downloaded by every visitor, against FR-012 and SC-006.

## R4. Giving the compiler its files

- **Decision**: the compiler gets no disk. It is handed the files of the component, and for each path it asks for that it was not given it answers a list; the service reads those and asks again, until nothing is missing. What was read is kept for the next check.
- **Rationale**: reading stays with the service, inside the project's folders, with links resolved as everywhere (`src/core/service/workspace/paths.ts`), and one way serves both places. With the 285 files that the example and its installed packages come to, this took 20 rounds and 1.6 s, and 2.3 s with the check itself. A later edit took 0.3 s.
- **Alternatives considered**: a worker thread that reads the disk itself (passes by ide-io and the folders a project is held to); waiting on shared memory (needs headers GitHub Pages cannot send).

## R5. Speed

| Measured | Time |
| --- | --- |
| Example, first check in a browser worker, from starting the worker | 1.1 s |
| Example, after an edit, in a browser worker | 0.1 s |
| Example with 325 installed packages, first check, in Node | 2.3 s |
| The same after an edit | 0.3 s |
| 200 components more, first check, in a browser worker | 1.4 s |
| The same after an edit | 0.8 s |

- **Decision**: check the whole component again on a change with the previous program handed in, 150 ms after the last change; a newer change replaces a check that has not begun. No finer division is built. SC-002 and SC-007 hold with room to spare.

## R6. Packages that are not there

- **Decision**: an import that finds no package is left unresolved. Its own errors (TS2307, TS2882, TS7016 for a package) become one warning of the component that names every such package. In a file that uses one, errors that only say that a type could not be worked out (TS7005 to TS7053) are left out, and so is a missing member (TS2339) on a class that extends something of such a package. Everything else is reported.
- **Rationale**: tried on the example, whose five missing packages gave errors at their imports alone, and on a file written to provoke more, where those two were the only errors that followed.
- **Alternatives considered**: declaring each missing package as an empty module. Names from it can then not be used as types (TS2709), which adds errors where there were none.
- **React**: its declarations come with `library-typescript` and are used only where the component has none installed.

## R7. Files that are not code

- **Decision**: an import that names a file by a relative path that is there, and that is no code (`.css`, `.svg`, `.png` and the like), is not reported, whatever the compiler says.
- **Rationale**: FR-011. TypeScript 6 reports the example's `import './OutageMap.css'` (TS2882) and TypeScript 5.9 did not, so an older component would show an error that its own build does not have. For SC-003 this is the one intended difference from the compiler run by hand, and its test set keeps such imports apart.

## R8. How a folder is checked

- **Decision**: a tool whose item is a folder may declare `folderChecks` in its `service/service.ts`, beside `checks`. It answers findings with the path of the file each is in. The service runs it when the project is read and whenever a file it read changes. Contract [folder-checks.md](contracts/folder-checks.md).
- **Rationale**: `checks` is asked about one document and its findings belong to that document's file (`findingsOf` in `src/core/service/workspace/project.ts`). An error in a component is in any of its files and can be caused by a change in another. The existing record of which element read which file (`readers`) already says when to check again.

## R9. The build

- **Decision**: `nodeCalls` of `library-nodejs`, as the Node.js Project uses it, told that the item is the folder and its `package.json` is in it. Its build is changed to start the script as a run does, telling its output line by line and answering to Stop, for the Node.js tools too.
- **Rationale**: FR-014 to FR-016 ask for the same behaviour, and one implementation keeps it the same. Today a build waits for its command to end and shows the output then (`ranNode`), and cannot be stopped; the specification asks for both.
- **Errors listed once (FR-017)**: a finding of the build is left out where the check lists the same file, line, column and code.

## R10. Collaboration

- **Decision**: the host sends its guests the findings of the items it shares, and the guest's page gets the Problems window, read-only. This is done for every tool at once.
- **Rationale**: a guest's page has only the Toolbox and the Properties today (`src/core/client/collaborate/main.ts`) and is told of no problem, so FR-021 cannot be met for one tool alone.

## R11. The example

- **Decision**: a small `src/parts.tsx` in the component takes the place of `Map` and `Notice` of `@atlas/design-system`, which is not on npm, and `src/env.d.ts` names Vite's declarations for style sheets.
- **Rationale**: tried with these two changes: the component's own `npm run build` succeeds and leaves `index.js`, `index.d.ts` and `outage-map.css`.
- **Alternatives considered**: publishing a design system for it (a package to maintain for one example); linking the example's Design system folder (it holds no code).
