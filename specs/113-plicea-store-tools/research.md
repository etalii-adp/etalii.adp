# Research: Git Storage and Collaboration as Tools in Plicea

**Feature**: `113-plicea-store-tools` | **Date**: 2026-12-09 | **Plan**: [plan.md](plan.md)

Measured on etalii.adp.ide.plicea `develop` at `a967ac5`, after PR 119 (composition root, F1) and PR 120 (layering check F2, system tools F4, lazy registry reads F5, typed contract F7). The technical context had no open unknowns; each decision below settles a choice the spec left to the plan.

## R1. Which set the two tools go in

- **Decision**: A new set, `src/tools/base/`, gathered by `tools.mjs` like `adp` and `github`, and given to every page and program entry that is given a set today: the user portal, the administration portal, the worker of the showcase, the guest's shared view and the program.
- **Rationale**: FR-006 requires git storage in both portals' sets. The administration set's gatherers are hand-written, so putting git storage in `adp` would make the administration set import an `adp` tool by name, and removing the folder would then need a hand edit, which spec 110 forbids. A set of its own that every entry is given keeps "removing a tool = deleting its folder".
- **Alternatives considered**: `adp` set (the spec's assumption): fails the removability rule for the administration portal. The administration set (`admin`): the user portal would then depend on the administration set. A folder under `src/core/`: not a tool.

## R2. How a tool says it cannot be placed in the hierarchy

- **Decision**: `ToolShared.kind` becomes optional. A tool without a `kind` is a tool that cannot be placed: the kinds gatherer (`tools-kinds.ts`) skips it, so the catalogue, the wizard, the Toolbox, New, Accepted Tools and the starters never see it, and an item naming its folder is refused as an item of an unknown kind already is. A tool that cannot be placed and is a system tool says `system: true` on its statement instead of its kind (FR-009).
- **Rationale**: Every place that offers something to add reads the kinds; removing the kind removes the offer everywhere at once, with no new flag to check in five places.
- **Alternatives considered**: a `placeable: false` flag on the kind: every offering place would have to check it, and a missed check is a visible defect (User Story 3). A separate statement file (`unplaced.ts`): a second shape for the same thing.

## R3. How `needs` names a tool of another set

- **Decision**: `needs` keeps naming folders, and a name is looked up in every set. Folder names are unique across sets today, and `tools.mjs` starts refusing a duplicate so that they stay so. `test/tools/removable.mjs` reads the needs of every set, not only the tool's own.
- **Rationale**: The thirteen sharing tools live in `adp` and `github`; both must name `collaborate` in `base`.
- **Alternatives considered**: `base/collaborate` qualified names: longer and redundant while names are unique.

## R4. What git storage is handed by the program

- **Decision**: A declared interface of the service side, `StoreHost` (`src/tools/service/store-host.ts`), and a new member of the service statement, `serve?: (host: StoreHost) => void`. The program implements `StoreHost` once (`src/core/service/workspace/store-host.ts`) and the workspace service and the administration service call `serve` of every tool of the set they are given. See [contracts/store-host.md](contracts/store-host.md).
- **Rationale**: The 55 imports listed under `git-store` in `checks.layers.json` reach 13 modules of the service: the workspace and its accounts, opened projects, history (`inTurn`, `carryOut`), status (`conflictedIn`), nodes (`readOnly`), project (`DiskProject`), where (`localPathOf`), text (`versionOf`), the call (`Call`), system (`readKept`, `writeKept`) and watching. Grouped, they are five facets: the call and its account, the opened project, recording history, status, and the program's own files. Those five are `StoreHost`.
- **Alternatives considered**: Passing the `Workspace` object itself: keeps the upward dependency as a type. An event bus: hides the dependency instead of declaring it.

## R5. What git's adapters are handed through the port

- **Decision**: The port (`src/core/git/port.ts`) gains a `GitHost` given when an adapter is made: `kept` (read and write a file of the program's own, for the git settings, changelists and shelves) and `watch` (watch a folder, with the timing the program uses). The program's entry makes the Node adapter with its `readKept`, `writeKept` and `watch`; the worker makes the browser adapter with its own. `port.ts` stops importing `program/run` (the type it needs moves to the port), and `browser/remotes.ts` is handed the hosting address it reads from `service/example/gen/hosting` today.
- **Rationale**: FR-012; it removes the remaining git exceptions of the `git-store` group (`port.ts -> program/run`, `program/* -> service/workspace/system|watch`, `browser/remotes.ts -> service/example`).
- **Alternatives considered**: Moving `readKept`/`writeKept` into `src/core/disk/`: they belong to the program's settings folder, which the browser does not have.

## R6. What answers git when git storage is taken away

- **Decision**: Where no tool of the set serves the Git service, the program and the worker serve a fallback of the core (`src/core/service/workspace/no-git.ts`): the status call answers with its `gitMissing` field set, as it is today where no git can be run, and every other Git call is refused with the same sentence. The page's Git window already shows `gitMissing` in words; with the tool taken away there is no Git window, and the title bar shows nothing of git.
- **Rationale**: FR-024: taking the tool away must leave a working program that says git is not available.
- **Alternatives considered**: Making git storage a system tool: the spec's assumption prefers removable, and nothing in the program needs git to start (the program runs where no git is installed today).

## R7. What of the page's Git user interface moves into the tool

- **Decision**: The Git tool window and its dialogs (`git.ts/tsx`, `commit.ts/tsx`, `commits.ts`, `branches.ts/tsx`, `remotes.ts/tsx`, `shelf.ts/tsx`, `file-history.ts`, `git-graph.ts`, `git-missing.ts`, about 4,000 lines) move to `src/tools/base/git-storage/client/`. The shell reaches them only through a new client statement member, `page?: PagePart` ([contracts/page-part.md](contracts/page-part.md)): tool windows, title-bar entries, Explorer marks and commands. Three shell modules import them today (`shell.ts`, `titlebar.ts`, `explorer.ts`); they read the parts the set contributes instead.
- **Rationale**: FR-001 puts what the page draws of git in the tool. The same `PagePart` serves collaboration (R9), so the shell gains one way of taking part contributions, not two.
- **Alternatives considered**: Leaving the user interface in the shell and moving only the service side: FR-001 and User Story 1 ask for one folder.

## R8. Which collaboration helpers move, and which stay in the storage

- **Decision**: Measured by their users in the core:
  - Stay in `src/core/storage/collaborate/` as the channel's own model, because the guest backend applies changes: `patch.ts` (shared document, change, steps), the types of `canvas.ts` (`CanvasDocument`, `CanvasObject`) and the `SharedForm` interface of `forms.ts`, beside `wire`, `link`, `protocol`, `host`, `guest`, `channel`, `avatars`.
  - `text.ts` (three-way merge of texts) leaves the collaborate folder for `src/core/storage/merge-text.ts`: the tool host's `merged` uses it for every tool, not only sharing.
  - Move to the tool: the registry of forms (`sharedFormOf`, `sharedKinds`, the import of `src/tools/set` that is today's only upward import of the folder), `json-form.ts`, the form functions of `canvas.ts`, and `order.ts`. The tool's `public.ts` re-exports, for tools, the channel types they describe sharing with.
- **Rationale**: FR-015 keeps the channel in the storage; the guest backend (storage) must not import a tool.
- **Alternatives considered**: Moving `patch.ts` too: the guest backend would import a tool, an upward import.

## R9. How the page reaches collaboration

- **Decision**: The page side of `collaborate` (`hosted.ts`, `session.ts`, `panel.ts/tsx`, `presence.ts`, `guest.ts`, 1,207 lines) moves to `src/tools/base/collaborate/client/`. It contributes a `PagePart` (R7): the Collaborate entries, the panel, the canvas presence and the marks of shared tabs. The shell reads the sharing state through a small facet it declares, `PageSharing` (`hostings`, `sharingShown`, `tabsShared`, `changed`, `scopeHosting`), offered by the part and empty when no tool offers it. `host.capability('collaborate')` is provided by that part. What collaboration needs of the page (state, model, storage, card places) is handed to the part when the page starts it, as `PageReach`.
- **Rationale**: FR-019 and FR-020: today seven shell modules import `hosted.ts` and the page side imports four shell modules; with the facet and the reach, neither imports the other.
- **Alternatives considered**: A global event emitter: the dependency stays but becomes invisible.

## R10. Is either tool a system tool

- **Decision**: Neither. Both are taken away in the removability test (FR-022). Taking `collaborate` away takes the thirteen sharing tools with it, as FR-022 states; taking `git-storage` away takes no tool (no tool names it today; FR-003 applies to future tools).
- **Rationale**: The program and the pages run without either today (no git installed; a page without sharing).

## R11. Delivery and testing

- **Decision**: Eight parts, each its own pull request into `develop` with auto-merge, tested locally first (`npm run check`, the unit tests that touch the part, `npm run test:tools`, and the page walks of Git and collaboration), with the full suites left to the pull request's checks, as the owner asked ("test locally ... the cloud CI will slow you down").
