# TypeScript architecture principles

How ADP's TypeScript code bases are put together: folders, layers, boundaries, contracts, plug-ins, views, state and the checks that hold them. It is the companion of [TypeScript guiding principles](typescript-guiding-principles.md), which says how a single file of TypeScript is written; this page says how files, folders and packages relate. The two pages share one scheme: every rule has a unique identifier of the form `ADP-<CATEGORY>-<NNN>`, where the middle part names its category, and no category is used on both pages, so an identifier is unique across them. Every rule uses one of three forms:

- **DO**: always follow it. Breaking it needs a written reason at the place where it is broken.
- **DON'T**: never do it, with the same exception.
- **CONSIDER**: follow it in most cases; deviate when you understand why it exists and the case is different.

Where the sources disagree, one choice was made and the rule says why; the choices are listed in [How conflicts were settled](#how-conflicts-were-settled). A repository's own written rules (its `CLAUDE.md`, its lint configuration and its build checks) win over this page where they are stricter or more specific.

## Rules from Plicea

Many rules here were taken from [Plicea](https://github.com/etalii-adp/etalii.adp.ide.plicea), where they are written in its README and documents and refused by its build (`scripts/checks.mjs`, its unit tests and its lint configuration). They are put forward for evaluation as rules for every ADP code base, and each carries the mark **[Plicea]** right after its identifier. [Evaluating the Plicea rules](#evaluating-the-plicea-rules) lists every one of them, says where Plicea holds it, and whether a general guide says the same: a rule whose general sources are "none" is Plicea's alone.

## Sources

| Tag | Source |
| --- | --- |
| ANG | [Angular style guide](https://angular.dev/style-guide), and its earlier edition written as Do, Consider and Avoid (single responsibility, LIFT, folders by feature, lazy loading, presentational and container components) |
| NODE | [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices); `NODE 1` is its chapter 1 (project structure), `NODE 2` its chapter 2 (error handling), `NODE 5` its chapter 5 (going to production) |
| FSD | [Feature-Sliced Design](https://feature-sliced.design): layers, slices, segments and public APIs |
| BPR | [Bulletproof React](https://github.com/alan2207/bulletproof-react): project structure, unidirectional imports, state, the API layer, error handling and testing |
| E | *Effective TypeScript* by Dan Vanderkam, 2nd edition; `E67` is its item 67, as on the guiding principles page |
| FDG | *Framework Design Guidelines* by Cwalina, Barton and Abrams, 3rd edition: layering, API design, extensibility and exceptions |
| PLICEA | Plicea's own rules: its [README](https://github.com/etalii-adp/etalii.adp.ide.plicea/blob/develop/README.md), [docs/tools.md](https://github.com/etalii-adp/etalii.adp.ide.plicea/blob/develop/docs/tools.md), [scripts/checks.mjs](https://github.com/etalii-adp/etalii.adp.ide.plicea/blob/develop/scripts/checks.mjs), its unit tests and its `.oxlintrc.json` |

## Categories

| Category | Covers |
| --- | --- |
| [STRUCTURE](#structure-folders-and-files) | Folders, files and where code goes |
| [LAYER](#layer-layers-and-the-direction-of-dependencies) | Layers and which way imports point |
| [DEPEND](#depend-cycles-and-composition) | Import cycles, composition roots and handing collaborators in |
| [BOUNDARY](#boundary-public-faces-and-encapsulation) | What a unit offers others and what it keeps to itself |
| [CONTRACT](#contract-contracts-between-parts) | Contracts between client and server, host and plug-in |
| [PLUGIN](#plugin-plug-ins-and-extensibility) | Plug-ins (in Plicea: tools) and how a host finds them |
| [VIEW](#view-views-and-presentation) | Templates, components and the logic beside them |
| [STATE](#state-state-and-change) | Where state lives and how it changes |
| [CROSSCUT](#crosscut-cross-cutting-concerns) | Ids, logging, reporting problems and other concerns every part shares |
| [RUNTIME](#runtime-configuration-errors-and-operation) | Configuration, error handling and the life of a process |
| [BUILD](#build-builds-bundles-and-deployable-units) | Generated code, bundles and what is deployed on its own |
| [VERIFY](#verify-checking-the-architecture-and-testing-it) | Automated architecture checks and how tests are laid out |

## STRUCTURE: folders and files

- **ADP-STRUCTURE-001** · **[Plicea]** · **DO** organise a code base by what it does for its users (a feature, a business component, a tool), not by technical role: one folder per feature holds its views, its logic, its data access and its tests. **DON'T** make top-level folders such as `components/`, `services/` and `models/` that each hold a slice of every feature. *Why:* a change to one feature then stays in one folder, and a feature can be understood, moved or removed as a whole. *Sources:* NODE 1, ANG, FSD, BPR, PLICEA (one folder per tool, `src/tools/<set>/<tool>/<version>/`).
- **ADP-STRUCTURE-002** · **[Plicea]** · **DO** split a feature's folder by the side or segment that reads a file, with the same folder names in every feature (Plicea: `client/` for what the pages alone read, `service/` for what the service alone reads, and what both read beside them; FSD: `ui/`, `model/`, `api/`, `lib/`, `config/`). *Why:* the folder of a file says where it runs and what it may import. *Sources:* FSD, PLICEA (docs/tools.md).
- **ADP-STRUCTURE-003** · **[Plicea]** · **DO** keep the files of one unit side by side under one stem: its logic `explorer.ts`, its template `explorer.tsx`, its styles `explorer.css`, and what both of the first two read `explorer-shared.ts`. *Sources:* ANG, PLICEA (README, "Templates").
- **ADP-STRUCTURE-004** · **DO** name a file so that its name says what it holds and which unit it belongs to, in the case ADP-NAMING-011 sets. *Why:* a file is found by its name (ANG's LIFT: locate, identify, flat, try to stay DRY). *Sources:* ANG.
- **ADP-STRUCTURE-005** · **CONSIDER** splitting a file that grows past about 400 lines; ADP-MODULE-008 already asks for one logical part per file, and length is the usual sign that a file holds two. *Sources:* ANG.
- **ADP-STRUCTURE-006** · **CONSIDER** keeping a folder flat until it holds about seven files, and only then grouping its files into subfolders. *Sources:* ANG.
- **ADP-STRUCTURE-007** · **[Plicea]** · **DON'T** leave code of one feature anywhere but in that feature's folder. Code no feature owns is either the platform every feature is built on, kept in the core, or a unit of its own that features depend on (ADP-BOUNDARY-006). *Sources:* PLICEA (`outsideToolsIn` in `scripts/checks.mjs`).
- **ADP-STRUCTURE-008** · **[Plicea]** · **DON'T** make catch-all folders without an owner (`utils/`, `helpers/`, `common/`, `_shared/`, `misc/`). A folder is named for what its code is for. *Why:* such a folder grows into a second, unstructured code base that everything depends on. *Sources:* FSD (segments are named by purpose, not by essence), PLICEA (no folder of a set starts with `_`, `sharedFoldersIn`).
- **ADP-STRUCTURE-009** · **[Plicea]** · **DO** keep example and demonstration data in a folder of its own, and **DON'T** let its names appear in code anywhere else. *Why:* code that names its examples works for the examples and nothing else. *Sources:* PLICEA (the names of the example data are refused outside `examples/`, `findingsIn`).

## LAYER: layers and the direction of dependencies

- **ADP-LAYER-001** · **[Plicea]** · **DO** arrange the folders of a code base in layers, from what everything may use at the bottom to the entry points at the top, and let a layer import only its own layer and the layers below it. *Why:* dependencies that point one way can be read, tested and replaced from the bottom up. *Sources:* FSD, BPR (shared, features, app), FDG, NODE 1, PLICEA (`checks.layers.json`).
- **ADP-LAYER-002** · **[Plicea]** · **DO** keep the domain free of the platform: document shapes, rules and computations import neither the DOM, a UI library nor Node's modules for files, processes and the network. *Why:* the same domain then runs in the browser, in the service and in a test without a page. *Sources:* NODE 1, FDG, PLICEA (the form of a project on disk "knows neither Node nor a page"; `query.ts` and `operations.ts` are worked out without a page).
- **ADP-LAYER-003** · **DO** keep the transport layer (an HTTP handler, a gRPC service, a message listener) thin: it turns a request into a call of the domain and the answer back, and holds no business rule. *Sources:* NODE 1.
- **ADP-LAYER-004** · **[Plicea]** · **CONSIDER** ports and adapters for an outside system that is reached in more than one way: the domain calls an interface (the port), and each environment has an adapter for it. *Sources:* FDG, PLICEA (git is asked through `src/core/git/port.ts`, answered by the program's git and by the browser's).
- **ADP-LAYER-005** · **[Plicea]** · **DON'T** let a type import go up a layer either. *Why:* a type that goes up ties two layers together as much as a value does, and is the first step to a value import. *Sources:* PLICEA ("Imports of types count as well", `checks.layers.json`).
- **ADP-LAYER-006** · **[Plicea]** · **DON'T** import a page of one application (a portal, an app) into another. Move what both use into a layer both import, and **DON'T** copy a file from one into the other. *Sources:* PLICEA (the administration portal reuses the user portal through a common folder, and copies are refused).

## DEPEND: cycles and composition

- **ADP-DEPEND-001** · **[Plicea]** · **DON'T** create an import cycle, however many files it goes through and whether its imports are of values or of types; ADP-MODULE-009 forbids the cycle, and this rule counts every path and every kind of import. *Why:* a module in a cycle can run before a module it reads from, and no file in it can be read, tested or moved on its own. *Sources:* FDG, FSD, PLICEA (`cyclesIn`, oxlint `import/no-cycle`).
- **ADP-DEPEND-002** · **[Plicea]** · **DON'T** create cycles between folders, layers or packages either, even where no two files form one. *Sources:* FDG, FSD, PLICEA (the folders "form no circle", `checks.layers.json`).
- **ADP-DEPEND-003** · **[Plicea]** · **DO** choose implementations in a composition root: one module per entry point decides which backend, adapter or set of plug-ins is used and wires them together, and no other module imports an implementation in order to choose it. *Why:* a choice made in one place can be read and changed in one place; it is also the only place allowed to import what it composes. *Sources:* ANG (dependency injection), PLICEA (`src/core/client/common/connect.ts`, the `tools-given.ts` modules).
- **ADP-DEPEND-004** · **[Plicea]** · **DO** hand a unit its collaborators, as parameters, constructor arguments or a context object it is given, rather than letting it import a shared instance. *Sources:* ANG, FDG, PLICEA (the page hands a tool its host where it calls it).
- **ADP-DEPEND-005** · **[Plicea]** · **DON'T** keep an instance in a module for others to import (a service locator or a mutable singleton); ADP-MODULE-004 forbids exporting a mutable binding, and this rule forbids reaching a shared instance by import at all. *Sources:* PLICEA ("holds a host for others to import" is refused).
- **ADP-DEPEND-006** · **[Plicea]** · **DON'T** let a module act on the page, the process or the world when it is imported. An entry point calls named functions (`mountExplorer`, `mountDocks`, `start`) in an order that can be read there. *Sources:* PLICEA ("Only `ide/main.ts` touches the page when it is loaded").
- **ADP-DEPEND-007** · **[Plicea]** · **DO** use one library per concern (one UI library, one schema library, one logger), chosen once for the code base. *Why:* two libraries for one concern double what a reader must know and what a bundle carries. *Sources:* BPR, PLICEA (Preact is "the one library the pages are built with").
- **ADP-DEPEND-008** · **CONSIDER** the size, upkeep, licence and security of a third-party package before depending on it, and prefer what the platform offers. *Sources:* NODE 1, BPR.

## BOUNDARY: public faces and encapsulation

- **ADP-BOUNDARY-001** · **[Plicea]** · **DO** give every feature, slice and package one explicit public face (`public.ts`, or `index.ts` where the tooling expects it) that exports what others may use, and nothing more. *Why:* what a unit keeps to itself can then change without another unit changing. *Sources:* FSD (public API), BPR, E67, PLICEA (`public.ts`).
- **ADP-BOUNDARY-002** · **[Plicea]** · **DON'T** import another unit's internal files; import its public face. ADP-MODULE-010 says the same of packages, and this rule holds it for every unit inside one package too. *Sources:* FSD, BPR, PLICEA (a file "another tool keeps to itself" is refused).
- **ADP-BOUNDARY-003** · **[Plicea]** · **DO** split a public face by side where the sides differ: what every side may use, what only the client may use, and what only the service may use. *Sources:* PLICEA (`public.ts`, `client/public.ts`, `service/public.ts`, `disk/public.ts`).
- **ADP-BOUNDARY-004** · **DON'T** write barrel files that re-export a whole folder tree (`export * from` every file). A public face lists what it chose to offer. *Why:* a wholesale barrel hides what is public, defeats tree shaking and makes cycles easy. *Sources:* BPR.
- **ADP-BOUNDARY-005** · **[Plicea]** · **DON'T** import a sibling unit of the same layer (one feature into another) unless it is a declared, versioned dependency (ADP-PLUGIN-007), and then only through its public face. Otherwise compose the two in the layer above, or move what they share one layer down. *Sources:* FSD, BPR, PLICEA (a tool uses another through its public face, and declares it as a need).
- **ADP-BOUNDARY-006** · **[Plicea]** · **DO** make code that several features share a unit of its own, with a name, a public face and a version, which they declare as a dependency, rather than a shared folder they reach into. *Sources:* NODE 1 (wrap common utilities as packages), PLICEA ("Code that several tools share is a tool of its own", `library-geo`, `library-graph-query`).
- **ADP-BOUNDARY-007** · **[Plicea]** · **DO** let a plug-in or feature reach its host only through the contract it is given (the host's faces, its kit, its contract types), and **DON'T** let it import the host's internals. Every crossing that is still there is listed with its reason (ADP-VERIFY-003). *Sources:* PLICEA (etalii.adp spec 116: a tool reaches Plicea only through the faces of the system tools, `crossingsIn`, `checks.boundary.json`).
- **ADP-BOUNDARY-008** · **[Plicea]** · **DO** give one module the sole right to each kind of outside access, and route every other module through it: the network, what a browser keeps, the file system, processes, and the console (ADP-CROSSCUT-003). *Why:* one place then decides how the outside is reached, can be faked in a test and can be audited. *Sources:* BPR (one API client), NODE 1 (a data access layer), PLICEA (only the storage uses `fetch`, `localStorage`, `WebSocket` and the like; only `ide-io` reaches files, processes and the network).
- **ADP-BOUNDARY-009** · **DON'T** expose an internal type on a public face. Export the types the public signatures need (ADP-API-001) and no others. *Sources:* FDG, E67.

## CONTRACT: contracts between parts

- **ADP-CONTRACT-001** · **[Plicea]** · **DO** define a contract between two sides (client and server, host and plug-in) in one module both sides import, which imports nothing of either side's implementation, not even its types. *Sources:* FDG, PLICEA (`src/core/client/common/tool/contract.ts` "imports no module at all but types", and "nothing of the page, not even its types").
- **ADP-CONTRACT-002** · **[Plicea]** · **DO** generate the types of a wire contract from its schema (protobuf, OpenAPI, JSON Schema) rather than writing them on both sides; ADP-SECURITY-002 asks the same of a run-time check. *Sources:* E58, NODE 2 (document the API and its errors), PLICEA (the TypeScript of the storage contract is generated at every build).
- **ADP-CONTRACT-003** · **[Plicea]** · **DO** validate what arrives through a contract on the side that receives it, at run time, including the arguments an agent or a language model supplies; ADP-SECURITY-001 asks this of every input from outside. *Sources:* NODE 2 (validate arguments with a dedicated library), FDG (validate the arguments of public members), PLICEA (agent parameters are asserted and typed).
- **ADP-CONTRACT-004** · **[Plicea]** · **DO** type every parameter of a contract call as structured data. **DON'T** pass a complex value as JSON inside a string. *Why:* a string defeats both the schema and the type checker. *Sources:* PLICEA (Peter, 2026-12-13: "no complex JSON strings").
- **ADP-CONTRACT-005** · **[Plicea]** · **DO** answer a contract with one implementation, which every environment reaches, rather than implementing it again for each. *Sources:* PLICEA (etalii.adp spec 109: "One server answers the storage contract").
- **ADP-CONTRACT-006** · **DO** design a public API from code samples of its main scenarios, and make the common case simple: few required parameters and sensible defaults, with the rarer cases reachable but not in the way. *Sources:* FDG.
- **ADP-CONTRACT-007** · **DO** version a contract others depend on, and change it compatibly (add; never change a meaning or remove) until a deliberate breaking release; ADP-API-002 says the same of a published API's types. *Sources:* FDG.

## PLUGIN: plug-ins and extensibility

- **ADP-PLUGIN-001** · **[Plicea]** · **DO** make a plug-in self-contained in one folder or package: adding it is adding its folder, removing it is removing its folder, and nothing outside it names it. *Sources:* PLICEA ("a tool is added and taken away by its folder alone and nothing names it").
- **ADP-PLUGIN-002** · **[Plicea]** · **DON'T** name a specific plug-in in shared code: no name of its kind, folder, element types or messages in a string or an import. Shared code reads what plug-ins declare. *Sources:* PLICEA (etalii.adp spec 110, FR-010; `test/unit/tools.test.ts`).
- **ADP-PLUGIN-003** · **[Plicea]** · **DO** find plug-ins at build or run time from their folders or packages. **DON'T** keep a list in source that names them, hand-written or generated. *Sources:* PLICEA (no `*.generated.ts` gatherers, `generatedIn`; tools are loaded from their packages).
- **ADP-PLUGIN-004** · **[Plicea]** · **DO** let a plug-in declare itself with a typed object (a manifest in TypeScript), so that a mistake in its shape is a compile error naming the plug-in. *Sources:* PLICEA (`tool.ts`, `client/client.ts` and `service/service.ts`, typed by the platform).
- **ADP-PLUGIN-005** · **[Plicea]** · **DO** express what one plug-in does differently as a property or a callback of its declaration, and **DON'T** branch on which plug-in it is in shared code. *Sources:* FDG (extensibility through abstractions and callbacks), PLICEA (a kind says what it does differently in its `tool.ts`, "so nothing that is shared by the tools names a kind").
- **ADP-PLUGIN-006** · **[Plicea]** · **DO** let a plug-in provide only the capabilities it has, each in a folder of its own that implements a named contract of the host. *Sources:* PLICEA (capability folders under `service/`, each against a contract in `src/core/platform/`).
- **ADP-PLUGIN-007** · **[Plicea]** · **DO** version every plug-in, and let it declare the plug-ins it depends on with their versions. *Sources:* NODE 1, PLICEA (version folders and versioned tool needs).
- **ADP-PLUGIN-008** · **[Plicea]** · **DON'T** let the core import any plug-in, the host's own system plug-ins included. What the core needs of one it is handed at the composition root (ADP-DEPEND-003). *Sources:* PLICEA (etalii.adp spec 116, C7, `coreReachesIn`).
- **ADP-PLUGIN-009** · **[Plicea]** · **DO** load a large plug-in lazily: the host knows what it shows before the plug-in opens (its name, icon and thumbnail), and loads the rest the first time it is used. *Sources:* ANG (lazy-loaded feature areas), PLICEA (`later(() => import('./opened'))`).
- **ADP-PLUGIN-010** · **[Plicea]** · **DO** change everything a plug-in offers together: its user interface, its functions for agents and their argument schemas and descriptions, how it is shared in a collaboration, and the checks of its files. *Why:* a person and an agent must be able to do the same things with it. *Sources:* PLICEA (Peter, 2026-12-12: tool parity; every agent function carries its metadata).

## VIEW: views and presentation

- **ADP-VIEW-001** · **[Plicea]** · **DO** separate what something looks like from what it does: a template holds markup and nothing else, and what it works out, its constants, its types and its handlers are in the module beside it. *Sources:* ANG (keep logic out of templates, delegate it to services), PLICEA (README, "Templates", Peter, 2026-12-18).
- **ADP-VIEW-002** · **[Plicea]** · **DO** hand a template what it shows and the callbacks it may call as its properties, and **DON'T** let a template import the application's state, storage or services. *Sources:* ANG (presentational components), BPR, PLICEA ("a template imports ...; it is handed what it shows and what it can ask for").
- **ADP-VIEW-003** · **[Plicea]** · **DO** put a component's state, derived values and handlers in a hook named for it (`useMindMap` for `MindMap`) in the module beside its template; the component calls the hook and draws what it returns. *Sources:* BPR, PLICEA.
- **ADP-VIEW-004** · **[Plicea]** · **DON'T** let a template and its module import each other. Put what both read (the types of the template's properties, shared constants) in `<name>-shared.ts`, or let the template import the module and hand it its components. *Sources:* PLICEA (README, "Templates"; ADP-DEPEND-001).
- **ADP-VIEW-005** · **CONSIDER** splitting components into presentational ones, which only draw what they are given, and container ones (or routes and hooks), which fetch and hold the data; **DON'T** fetch data in a presentational component. *Sources:* ANG, BPR.
- **ADP-VIEW-006** · **[Plicea]** · **DON'T** draw by setting `innerHTML`, `outerHTML` or `insertAdjacentHTML`; draw through the UI library. The few things kept as HTML text (an icon's drawing, highlighted lines) are named, and escaped where they hold text. ADP-SECURITY-004 forbids the same for untrusted text; this rule makes it the architecture. *Sources:* PLICEA ("a script sets ...; what it draws belongs in its template file").
- **ADP-VIEW-007** · **[Plicea]** · **DO** make every reusable element of the interface (a row of tabs, a dropdown, a dialog, a button) one shared component with one style sheet, and **DON'T** write or style a local copy. *Sources:* BPR (shared components), PLICEA (`TabStrip` and `Tab`, `test/unit/tabs.test.ts`; one dropdown).
- **ADP-VIEW-008** · **[Plicea]** · **DO** raise popups (menus, toasts, dialogs) through one popup layer, not by drawing them into the element that happens to be at hand. *Sources:* PLICEA (`raise`, `redraw`, `drop`).
- **ADP-VIEW-009** · **[Plicea]** · **DO** key what is drawn for a document or an item by its id, so that drawing it again keeps its elements, focus and scroll position, and another item starts fresh. *Sources:* PLICEA.

## STATE: state and change

- **ADP-STATE-001** · **DO** know which kind each piece of state is, and keep it where that kind belongs: the state of one component in its hook, state the application shares in one store, data of the server in the cache of the data layer, the state of a form in the form, and what an address says in the URL. *Sources:* BPR.
- **ADP-STATE-002** · **DO** keep state as close as possible to where it is used, and lift it only when a second part needs it. *Sources:* BPR, ANG.
- **ADP-STATE-003** · **[Plicea]** · **DO** keep the state a window shares in one module, changed by one mechanism. *Sources:* PLICEA (`src/core/client/common/ide/state.ts`, made of signals).
- **ADP-STATE-004** · **[Plicea]** · **DO** let a part draw again because what it read changed (signals, subscriptions), and **DON'T** call another part to make it draw. *Why:* parts that never name each other can change what the other shows without importing it. *Sources:* PLICEA ("nothing names a part to draw it"; `repaint` calls are refused).
- **ADP-STATE-005** · **[Plicea]** · **DO** make every change of a document a command on a history: one gesture is one command and one step of undo, and there is no second way to change a document. *Sources:* PLICEA (tool operations; the Notion add-ons hold the same rule).
- **ADP-STATE-006** · **[Plicea]** · **DO** write the changes of a document as pure functions from a document to a new document that shares what did not change. A refused change changes nothing and says why. *Sources:* E (prefer `readonly` and immutable data), PLICEA (`operations.ts`).
- **ADP-STATE-007** · **CONSIDER** keeping a service stateless between requests, and what must survive in a store. *Why:* it can then be restarted and run more than once. *Sources:* NODE 5.

## CROSSCUT: cross-cutting concerns

- **ADP-CROSSCUT-001** · **[Plicea]** · **DO** have one mechanism for each concern every part shares (ids, logging, reporting problems, keyboard shortcuts, settings, confirmation), and **DON'T** add a second. *Why:* a second mechanism is a second set of rules a reader must learn, and the two drift. *Sources:* PLICEA (one shortcut mechanism, one id shape, one Problems panel, one tab look).
- **ADP-CROSSCUT-002** · **[Plicea]** · **DO** make every id through one module, in one shape. *Sources:* PLICEA (`src/core/platform/ids.ts`, a 25-character base36 UUID).
- **ADP-CROSSCUT-003** · **[Plicea]** · **DO** write logs through one logger module, and **DON'T** write to the console anywhere else. *Sources:* NODE 2 (use a mature logger), PLICEA (`src/core/log.ts`, oxlint `no-console`).
- **ADP-CROSSCUT-004** · **[Plicea]** · **DO** write each log record as structured data (a JSON line) with its level, where it was made and a few words, and **DON'T** log a password, a sign-in or the content of a file; ADP-SECURITY-005 forbids secrets in a log. *Sources:* NODE 2, PLICEA.
- **ADP-CROSSCUT-005** · **[Plicea]** · **DO** report every error and warning a person should act on through one channel of the interface (a problems list), and **DON'T** show them as notifications, alerts or messages of each part's own. *Sources:* PLICEA (Peter, 2026-12-12: the Problems panel).
- **ADP-CROSSCUT-006** · **[Plicea]** · **DO** check a file of a format a tool owns on the service side whenever it changes, whoever changed it, and report what is wrong as problems of the item without refusing to open it. *Sources:* PLICEA (`service/checks/checks.ts`; Peter, 2026-12-13).
- **ADP-CROSSCUT-007** · **[Plicea]** · **DO** keep what a program keeps for a person (indexes, caches, a tool's own data) in the program's data folder, not in the person's project files. *Sources:* PLICEA (`data/tools/<tool>/<account>/`, `data/items/<project>.json`).

## RUNTIME: configuration, errors and operation

- **ADP-RUNTIME-001** · **DO** read configuration in one module that merges its levels (defaults, files, environment), validates it when the program starts, and refuses to start when it is wrong. *Sources:* NODE 1.
- **ADP-RUNTIME-002** · **[Plicea]** · **DO** keep secrets out of the repository and read them from the environment or a secret store at run time; ADP-SECURITY-005 forbids them in source. *Sources:* NODE 1, PLICEA (a tool's secrets and the agent's keys are kept by the program, in no file of the repository or the project).
- **ADP-RUNTIME-003** · **DO** handle errors in one place: one handler decides how an error is logged, reported and answered, and code below it throws or returns a result (ADP-ERROR-006) rather than reporting by itself. *Sources:* NODE 2, BPR (error boundaries, one interceptor for the API client).
- **ADP-RUNTIME-004** · **DO** tell operational errors (invalid input, a missing file, a refused call) from programmer errors (bugs): handle the first, and for the second log and stop, or restart, rather than go on in an unknown state. *Sources:* NODE 2, FDG (don't use exceptions for ordinary control flow).
- **ADP-RUNTIME-005** · **[Plicea]** · **DO** catch, at the level of the process or the page, every promise rejection and exception that nobody handled, and log it. *Sources:* NODE 2, PLICEA (`src/service/logging.ts`).
- **ADP-RUNTIME-006** · **[Plicea]** · **DO** let an error that should stop nothing go explicitly and by name (`.catch(ignored('<where>'))`), so that it is still logged at the lowest level; ADP-ERROR-004 forbids ignoring it silently. *Sources:* PLICEA (README, "How the code is written").
- **ADP-RUNTIME-007** · **DO** separate an application (its wiring and routes) from the server that runs it, so it can be tested without listening on a port. *Sources:* NODE 1.
- **ADP-RUNTIME-008** · **DO** let a service shut down gracefully (finish or refuse what is in progress, then close its connections) and report its health. *Sources:* NODE 5.

## BUILD: builds, bundles and deployable units

- **ADP-BUILD-001** · **[Plicea]** · **DON'T** keep generated code in the repository or in the source folders of plug-ins; generate it in the build, every time, from its source. *Why:* a build is then never made on what an earlier state of the sources left behind. *Sources:* PLICEA (`npm run generate` before every build; no `*.generated.ts` under `src/tools/`).
- **ADP-BUILD-002** · **[Plicea]** · **DO** split what is built so that a page loads only what it uses, with what pages share in chunks of their own, and **CONSIDER** a check that fails the build when a page would load what it does not need. *Sources:* ANG (lazy loading), PLICEA (the start page loads none of the storage, and "the build fails if it would").
- **ADP-BUILD-003** · **[Plicea]** · **DO** keep a unit that is deployed on its own (a worker, a relay, a cloud function) free of imports of the rest of the program but the contracts it shares with it. *Sources:* PLICEA (the relay to GitHub "imports nothing of the pages or the program"; the worker of a clone imports nothing of the IDE's window).
- **ADP-BUILD-004** · **[Plicea]** · **DO** keep a module that runs on more than one side (in a page and in the service) free of every side's specific code, including the UI library. *Sources:* PLICEA (a declaration the storage reads "imports nothing of a page").

## VERIFY: checking the architecture and testing it

- **ADP-VERIFY-001** · **[Plicea]** · **DO** enforce the rules of this page with automated checks in the build (dependency-cruiser, eslint-plugin-boundaries, `import/no-restricted-paths`, Steiger or a script of the repository's own), not by review alone. *Sources:* BPR, FSD, PLICEA (`scripts/checks.mjs`, run by `npm run check`).
- **ADP-VERIFY-002** · **[Plicea]** · **DO** make a finding of such a check name the file and line, the rule that was broken, and what to do instead. *Sources:* PLICEA (every finding of `scripts/checks.mjs`).
- **ADP-VERIFY-003** · **[Plicea]** · **DO** list every accepted exception to an architecture rule in one checked file, each with its reason, and let the check fail when an entry is no longer needed, so that the list only shrinks. *Sources:* PLICEA (`checks.layers.json`, `checks.boundary.json`).
- **ADP-VERIFY-004** · **[Plicea]** · **DO** keep a feature's tests in the feature's folder, and let them use the shared test helpers through one support module only. *Sources:* ANG (the test beside the file), BPR, PLICEA (`src/tools/<set>/<tool>/<version>/tests/`, helpers through `test/support/`).
- **ADP-VERIFY-005** · **[Plicea]** · **DO** test the domain without a page or a network: pure modules directly, the interface through what a person does with it. *Sources:* BPR, PLICEA (`query.ts` and `operations.ts` are tested without a page).
- **ADP-VERIFY-006** · **CONSIDER** an in-memory implementation of an outside service as the stand-in for integration tests, rather than mocking each call. *Sources:* BPR (a mocked API server).
- **ADP-VERIFY-007** · **[Plicea]** · **DO** check that the product still builds and its tests pass with each plug-in that can be removed taken away. *Why:* it is the proof of ADP-PLUGIN-001 and ADP-PLUGIN-002. *Sources:* PLICEA (`test/tools/run-without.mjs`, `test/unit/tool-removed.test.ts`).

## How conflicts were settled

| Topic | The sources | Choice |
| --- | --- | --- |
| A unit's public face | FSD: an `index.ts` public API per slice. BPR: avoid barrel files | One explicit public face per unit that lists what it offers; no barrels that re-export a whole tree (ADP-BOUNDARY-001, 004) |
| Imports between siblings | FSD, BPR: never between slices or features of one layer. PLICEA: through the public face of a declared dependency | PLICEA's rule: only a declared, versioned dependency, and only its public face (ADP-BOUNDARY-005) |
| Type imports across layers | Most boundary linters can be told to ignore type-only imports. PLICEA: they count | They count (ADP-LAYER-005, ADP-DEPEND-001) |
| Shared code | NODE: a package. FSD: the `shared` layer. PLICEA: a unit of its own, never a shared folder | A named, versioned unit with a public face (ADP-BOUNDARY-006); FSD's `shared` layer fits as long as each part of it is such a unit (ADP-STRUCTURE-008) |
| Handing in collaborators | ANG: an injector. NODE: modules and factories. PLICEA: the host is handed in where a tool is called | Hand collaborators in explicitly; a framework's injector is allowed where it is the framework's way (ADP-DEPEND-004) |
| File length | ANG: about 400 lines. The others: no number | A sign, not a limit (ADP-STRUCTURE-005, a CONSIDER) |
| Generated code | Kept in the repository by many projects. PLICEA: never | Never; generated in the build (ADP-BUILD-001) |
| Where logic of a view goes | ANG: the component class. BPR: hooks. PLICEA: a module beside the template, with a hook per component | PLICEA's split, which is BPR's hooks in a file of their own (ADP-VIEW-001, 003) |

The guiding principles page settles the layout of the source text by ADP's `.editorconfig` (ADP-FORMAT-001, 002: double quotes). Plicea's Prettier configuration uses single quotes; that is not an architecture rule, and is noted here only so it can be evaluated with the rules from Plicea.

## Evaluating the Plicea rules

Every rule marked **[Plicea]**, with where Plicea holds it and which general guides say the same. "none" means the rule is Plicea's alone.

| Rule | In short | Where Plicea holds it | General sources |
| --- | --- | --- | --- |
| ADP-STRUCTURE-001 | One folder per feature | `docs/tools.md` | NODE, ANG, FSD, BPR |
| ADP-STRUCTURE-002 | Side folders inside a feature | `docs/tools.md` | FSD |
| ADP-STRUCTURE-003 | One stem for a unit's files, `-shared.ts` | README, "Templates" | ANG |
| ADP-STRUCTURE-007 | No feature code outside its folder | `outsideToolsIn` | none |
| ADP-STRUCTURE-008 | No ownerless catch-all folders | `sharedFoldersIn` | FSD |
| ADP-STRUCTURE-009 | Example names only in the examples | `findingsIn` | none |
| ADP-LAYER-001 | Layers import downwards | `checks.layers.json` | FSD, BPR, FDG, NODE |
| ADP-LAYER-002 | Domain free of the platform | `findingsIn` (form of a project on disk) | NODE, FDG |
| ADP-LAYER-004 | Ports and adapters | `src/core/git/port.ts` | FDG |
| ADP-LAYER-005 | Type imports count for layers | `checks.layers.json` | none |
| ADP-LAYER-006 | No imports or copies between applications | `findingsIn` (administration portal) | none |
| ADP-DEPEND-001 | No cycles, also through types | `cyclesIn`, oxlint `import/no-cycle` | FDG, FSD |
| ADP-DEPEND-002 | No cycles between folders | `checks.layers.json` | FDG, FSD |
| ADP-DEPEND-003 | Composition roots | `connect.ts`, `tools-given.ts` | ANG |
| ADP-DEPEND-004 | Collaborators handed in | the tool host | ANG, FDG |
| ADP-DEPEND-005 | No instance kept for import | `findingsIn` (host) | none |
| ADP-DEPEND-006 | No action on import | README, "How the scripts fit together" | none |
| ADP-DEPEND-007 | One library per concern | README, "Templates" | BPR |
| ADP-BOUNDARY-001 | One public face per unit | `findingsIn` (public face) | FSD, BPR, E |
| ADP-BOUNDARY-002 | No deep imports between units | `findingsIn` (public face) | FSD, BPR |
| ADP-BOUNDARY-003 | Public face split by side | `findingsIn` (public face) | none |
| ADP-BOUNDARY-005 | Siblings only as declared dependencies | `findingsIn`, tool needs | FSD, BPR (stricter) |
| ADP-BOUNDARY-006 | Shared code is a unit of its own | `sharedFoldersIn` | NODE |
| ADP-BOUNDARY-007 | Plug-ins reach the host through its faces | `crossingsIn`, `checks.boundary.json` | none |
| ADP-BOUNDARY-008 | One owner per kind of outside access | `findingsIn`, `crossingsIn` | BPR, NODE |
| ADP-CONTRACT-001 | A contract imports neither side | `findingsIn` (contract) | FDG |
| ADP-CONTRACT-002 | Contract types generated | `npm run generate` | E, NODE |
| ADP-CONTRACT-003 | Validate on receipt, agent arguments too | agent function schemas | NODE, FDG |
| ADP-CONTRACT-004 | No JSON in strings | agent function schemas | none |
| ADP-CONTRACT-005 | One implementation per contract | `findingsIn` (one server) | none |
| ADP-PLUGIN-001 | A plug-in is its folder | `test/unit/tool-removed.test.ts` | none |
| ADP-PLUGIN-002 | Shared code names no plug-in | `test/unit/tools.test.ts` | none |
| ADP-PLUGIN-003 | No lists of plug-ins in source | `generatedIn` | none |
| ADP-PLUGIN-004 | Typed manifest | `tool.ts`, `client/client.ts`, `service/service.ts` | none |
| ADP-PLUGIN-005 | Differences declared, not branched on | `test/unit/tools.test.ts` | FDG |
| ADP-PLUGIN-006 | Capability folders against named contracts | `docs/tools.md` | none |
| ADP-PLUGIN-007 | Versioned plug-ins and needs | version folders, tool needs | NODE |
| ADP-PLUGIN-008 | Core imports no plug-in | `coreReachesIn` | none |
| ADP-PLUGIN-009 | Large plug-ins load lazily | `view.ts` of large tools | ANG |
| ADP-PLUGIN-010 | Interface, agent functions and sharing change together | agent function metadata checks | none |
| ADP-VIEW-001 | Templates hold markup only | README, "Templates" | ANG |
| ADP-VIEW-002 | Templates are handed what they show | `findingsIn` (template imports) | ANG, BPR |
| ADP-VIEW-003 | One hook per component | README, "Templates" | BPR |
| ADP-VIEW-004 | Template and module never import each other | `cyclesIn` | none |
| ADP-VIEW-006 | No drawing through `innerHTML` | `findingsIn` | none |
| ADP-VIEW-007 | One shared component per interface element | `test/unit/tabs.test.ts` | BPR |
| ADP-VIEW-008 | One popup layer | README, "Templates" | none |
| ADP-VIEW-009 | Drawn items keyed by id | README, "Templates" | none |
| ADP-STATE-003 | One module for a window's shared state | `checks.mjs` (window state) | none |
| ADP-STATE-004 | Parts redraw on what they read | `checks.mjs` (`repaint`) | none |
| ADP-STATE-005 | Every change a command | tool operations | none |
| ADP-STATE-006 | Changes as pure functions | `operations.ts` | E |
| ADP-CROSSCUT-001 | One mechanism per shared concern | keys, ids, Problems, tabs | none |
| ADP-CROSSCUT-002 | One id module and shape | `src/core/platform/ids.ts` | none |
| ADP-CROSSCUT-003 | One logger, no console | `src/core/log.ts`, oxlint `no-console` | NODE |
| ADP-CROSSCUT-004 | Structured logs without secrets | `src/core/log.ts` | NODE |
| ADP-CROSSCUT-005 | One channel for problems | the Problems panel | none |
| ADP-CROSSCUT-006 | Files checked on every change | `service/checks/checks.ts` | none |
| ADP-CROSSCUT-007 | A program's own data outside projects | `data/` folder of the program | none |
| ADP-RUNTIME-002 | Secrets at run time only | the service's secrets | NODE |
| ADP-RUNTIME-005 | Catch what nobody handled | `src/service/logging.ts` | NODE |
| ADP-RUNTIME-006 | Ignore an error by name | `ignored(...)` | none |
| ADP-BUILD-001 | No generated code kept | `generatedIn`, `npm run generate` | none |
| ADP-BUILD-002 | Pages load only what they use | `scripts/build.mjs` | ANG |
| ADP-BUILD-003 | Deployed units stand alone | `findingsIn` (relay, worker) | none |
| ADP-BUILD-004 | Shared modules free of each side | `findingsIn` (declarations) | none |
| ADP-VERIFY-001 | Architecture checked in the build | `scripts/checks.mjs` | BPR, FSD |
| ADP-VERIFY-002 | Findings say file, rule and the way out | `scripts/checks.mjs` | none |
| ADP-VERIFY-003 | Exceptions listed, list only shrinks | `checks.layers.json`, `checks.boundary.json` | none |
| ADP-VERIFY-004 | Tests in the feature, helpers through one module | `findingsIn` (tool tests) | ANG, BPR |
| ADP-VERIFY-005 | Domain tested without a page | unit tests of `query.ts`, `operations.ts` | BPR |
| ADP-VERIFY-007 | Builds with each plug-in removed | `test/tools/run-without.mjs` | none |
