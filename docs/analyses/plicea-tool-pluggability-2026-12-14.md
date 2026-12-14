# How pluggable are Plicea's tools? Runtime replacement, surface by surface

| | |
| --- | --- |
| Subject | The tools of Plicea (etalii-adp/etalii.adp.ide.plicea), `src/tools/` |
| Read at | `develop` at `030b6c9` (14 December 2026), after plicea PRs 158, 202, 205 to 226 |
| Earlier analyses | Tool modularity, 8 December 2026 (at `04d4d50`); modularity afresh, 9 December 2026 (at `e183a05`) |
| Kind | Analysis only: no code was changed |

## Summary

Plicea's tools are now genuinely pluggable, and on one surface already replaceable at runtime. A tool is a folder (`src/tools/<set>/<tool>/`) with a typed statement (`tool.ts`, `client/client.ts`, `service/service.ts`), a settings schema, and a versioned list of the tools it needs as npm semver ranges. It reaches the rest of Plicea only through the faces of the IDE's system tools (`src/tools/ide/ide-*`), and core no longer imports any tool. The build ships the 59 tools of the user portal as packages (`tool.json`, `client.js`, `service.js`, `style.css`) with an index, and the program, the online version's worker and a guest's shared view load those packages rather than bundled code.

On top of this, the program has a working runtime replacement mechanism: a project may choose another version of any tool of a kind from a folder or a git repository, and when its settings change the program rebuilds that project's tool sets, settles what the tools need of each other, and tells the open pages, which import the new client code, swap the view and stylesheet, and redraw without a reload. An end-to-end test (`test/e2e/tool-versions.mjs`) holds exactly this.

The verdict is therefore not "no", but "yes for versions of user tools in the program, at project granularity; not yet for anything else". What remains is concentrated in five places: brand-new tools are picked up only at program start; the online version and a collaboration guest run only the versions Plicea was built with; nothing reconciles open documents or collaboration sessions with a version change; the base, IDE and administration sets are compiled in at a fixed version; and caches key on tool@version, so a package republished under the same version is not reloaded.

## Verdict per surface

| Surface | Add a tool | Replace (other version) | Upgrade | Remove | Verdict |
| --- | --- | --- | --- | --- | --- |
| Program (service), local or hosted | At start only (`ProjectTools.start`) | Yes, live, per project (`ProjectTools.follow`) | Yes, live ("Latest", "Latest preview", or a pinned version) | Revert to the bundled version live; a bundled tool cannot be removed without a rebuild | Runtime replacement works for user tools |
| IDE page in the browser (against the program) | Yes, once the program added it | Yes, live: `loadTools` imports the package's `client.js`, `ShownTools.place` swaps the view, styles are swapped, the page redraws | Yes, as replace | Switch off per project (page only); bundled code stays in the page | Follows the program without a reload |
| Desktop app | As the program | As the program | As the program; the app itself updates through its own release channel | As the program | Identical to the program: the Electron shell spawns the same program |
| Online version on plicea.net | No | No: the worker loads the packages that were published with the site | Only by publishing the site | No | Pluggable by construction, not at runtime |
| Administration page | No | No: the administration set is bundled and has no versions | Rebuild | No (system tools) | Not pluggable, by design |
| Shared view of a collaboration (guest) | No | No: the guest loads its own site's packages, not the host's versions | No | No | Not pluggable; also no version check between host and guest |
| Collaboration (host side) | n/a | The host's sets change; the sharing forms come from the new version | n/a | n/a | Running sessions are not told and keep their wire format |
| Agent (built-in) and MCP | Follows the program | Agent functions are read per call from the project's sets, so a new version's functions apply at once | Yes | Yes | Built-in agent follows; MCP clients are not told (`listChanged: false`) |

## The tool contract as it stands

- **Statement.** `tool.ts` (`ToolShared`, `src/tools/kind.ts`) carries the kind, `needs` and `libraries`; since plicea PR 223 the former `kind.ts` is folded into it. `client/client.ts` (`ToolClient`) and `service/service.ts` (`ToolService`) carry each side. A mistake in shape is a type error naming the tool.
- **Settings.** `settings-schema.json` (JSON Schema 2020-12) per tool, checked on every read of an `.adp` with findings in Problems.
- **Agent functions.** Declared by a tool's `service/agent/`, with metadata in `meta.ts` (nine tools today); refused by the checks when a function lacks a title and effect. Read through `agentForms()` at call time, never at module load.
- **Dependencies.** `needs` as `{ tool, range, optional? }` with npm semver ranges (plicea PR 222). `test/unit/tool-interface.test.ts` holds them to what a tool imports; `settleNeeds` refuses a loaded version whose required needs do not fit, or that would break a running tool, and the bundled version runs instead.
- **Boundary.** Tools reach Plicea only through the faces of the IDE's system tools (`host.shell`, `host.hierarchy`, `host.settings`, `host.collaboration`, `host.administration`, `ide-io`, and so on). `scripts/checks.mjs` refuses other crossings, with the remaining exceptions listed in `checks.boundary.json`; since plicea PR 209 core reaches tools only through slots filled by composition roots.
- **Packaging.** `scripts/tool-package.mjs` makes a package; `tool.json` records what each side imports of the modules Plicea lends (`imports`), and a package that takes a module or name the running Plicea does not lend is refused before its code runs, on the page and in the program alike.
- **Locations and versions.** Places are set at the workspace or host instance level only (`toolLocations.folders`, `toolLocations.repositories`), never in a project's files; repository versions are tags `<tool>@<version>`, cloned once into the data folder.

## How runtime replacement works today

1. Settings › Tools lists every version found in the places, beside "Latest" and "Latest preview".
2. When a project's levels change, `ProjectTools.follow` resolves the choice per tool, imports the chosen package's `service.js`, settles needs, and builds the project's own `GivenTools` with `setWithLoaded`. Every call for that project runs inside `ProjectTools.within`, an `AsyncLocalStorage` scope that `useToolScope` reads, so two projects in one program can run two versions of the same tool side by side.
3. Everything derived from the sets is computed through `once()`, a `WeakMap` keyed on the set object, so a project's new sets get fresh forms, checks and agent functions without invalidation code.
4. The project's pages receive the versions in the Layers snapshot; `loadTools` imports each `client.js` from `plicea-tools/<tool>@<version>/`, replaces the view, reads and stylesheet, gives the sets again, and calls `toolChanged` and `pageChanged`.

This is a sound design: replacement is per project, consistent across everyone in it, refused safely, and reported in Problems.

## What still blocks full runtime replacement

Ranked by effort, smallest first.

| # | Blocker | Where | Effort |
| --- | --- | --- | --- |
| B1 | A package republished under the same version is never reloaded: `ProjectTools.loading` and the ES module caches of Node and the browser key on `tool@version`, and the page compares only `tool@version` before taking versions in | `tool-loading.ts` `load`, `tools-loaded.ts` `loadTools` | Small: key on a content hash from `tool.json` or the files, and add it to the import address |
| B2 | MCP clients are never told that a project's functions changed | `agent/mcp.ts` (`listChanged: false`) | Small: declare `listChanged`, send `notifications/tools/list_changed` when `told(projectId)` fires |
| B3 | Switching a tool off is known to the page alone: the service still offers its agent functions and runs its checks | `client/common/ide/kinds.ts`, `layered.ts` (`tools.` keys) | Small: let `follow` read the same keys and drop those kinds from the project's sets |
| B4 | A tool Plicea does not come with is added only when the program starts; one put in a place later waits for a restart | `ProjectTools.start` | Small to medium: run the same discovery from `follow` (what a place holds is already cached for only five minutes) and rebuild the catalogue per project rather than once |
| B5 | Nothing reconciles what is already open with a new version: documents held in the page's `ContentStore`, open editors' local state, and in-progress undo stacks keep the shape the old version read; there is no migration hook between document shapes of two versions | `storage/stores/content.ts`, tool contract | Medium: re-read held documents of the replaced kinds on a version change, and add an optional `migrate(from, document)` to the statement for shape changes |
| B6 | Collaboration has no version handshake: the welcome carries no tool versions, a guest loads its own site's bundled packages, and a running session is not told when the host's version changes | `storage/collaborate/protocol.ts`, `client/collaborate/tools-given.ts` | Medium: put `tool@version` of each shared kind in the welcome, refuse or warn on a mismatch, and end or re-welcome a session when the host's versions change; serving the host's packages to a guest over the channel is larger |
| B7 | The online version and a guest run only the packages published with the site; there are no places a browser can reach and no `ProjectTools` for the worker | `client/worker/tools-given.ts`, `tools-packaged.ts` | Medium to large: a browser-side `ProjectTools` over https places (a release asset, a registry, or the same git repositories through the existing git proxy), with the same `settleNeeds` and lent-module checks |
| B8 | The page still carries every bundled tool's statement statically (`tools-later.generated.ts` imports each `tool.ts`), plus the languages of 10 tools and the linked properties of 3; the removable tool code left in the page bundle was measured at 159 KB after plicea PR 221, and is somewhat less since PR 224, and views are lazy chunks of the bundle rather than packages | `_client/tools-*.generated.ts`, `scripts/tools.mjs` (`SAID_FIRST`) | Medium: serve the catalogue's statements from `index.js` (task T042 of spec 116, still open) and load views from packages on the page too, as the program does |
| B9 | The base set (git-storage, collaborate, the shared designers), the 13 IDE system tools and the 5 administration tools are compiled into every entry point at a fixed 0.0.1; a loaded package may not require another version of them, and the administration set has no versions at all | `tools-given.ts`, `tools-packaged.ts`, `admin/main.ts`, `tool-loading.ts` `loaded` | Large, and partly by design: replacing the faces core depends on means versioning the contract between core and system tools |
| B10 | Loaded code is never unloaded: modules stay in the module cache and `ProjectTools.loading` grows with every version ever chosen | `tool-loading.ts` | Small to tolerate, large to solve: ES modules cannot be unloaded; a long-running hosted program needs a bound, or worker isolation per version |

## What changed since the earlier analyses

| Finding then | State now |
| --- | --- |
| Core names some 30 tool kinds by string (8 December) | Gone: core names no tool; `test/unit/tools.test.ts` and `removable.mjs` hold it, and every non-system tool can be taken away |
| Fourteen core files import set gatherers directly (8 December) | Reduced to the composition roots (`tools-given.ts`, `tools-packaged.ts`, `stores-given.ts`, `tools-loaded.ts` and the page entry points), which `checks.mjs` allows and nothing else may follow |
| `storage/index.ts` is also the composition root; the login page loads all tools (9 December, F1) | Entry points give their sets through `provideTools` in their own `tools-given.ts`; views, forms, readers and sharing forms load on demand |
| Sets read at module load (9 December, F5) | Sets are read when asked for, through `once()` per set object, which is what makes per-project versions possible |
| Folder cycles; administration tools outside the removable test (9 December, F2, F4) | No file import cycles (types included, `cyclesIn`); administration tools are system tools named in `system.ts`; the one tool cycle was removed in plicea PR 202 |
| Tools reach the page through broad imports of core | Spec 116: tools reach Plicea only through the IDE system tools' faces, with lent modules typed and checked per package |
| No notion of versions or dependencies | Versions per project from folders and repositories (PR 158), needs as semver ranges settled at load (PRs 202, 222), packages built for the user portal (PR 225) |

## Recommended steps to runtime replacement everywhere

1. **Close the small gaps (B1 to B3).** Content-hash the package key, announce `list_changed` to MCP clients, and let the service honour switched-off tools. Together these make the program and its pages fully correct for what they already do.
2. **Discover tools while running (B4).** Move the discovery of `start` into `follow`, so that a tool put in a place appears in the next settings change or once the five-minute cache of a place expires, and serve the catalogue per project.
3. **Make a version change safe for open work (B5, B6).** Re-read held documents of replaced kinds, add an optional `migrate` to the tool statement, and add tool versions to the collaboration welcome with a refusal on mismatch. This is the step that turns "replaceable" into "replaceable while people are working".
4. **Bring the page to packages (B8).** Finish T042 (catalogue from `index.js`) and load views from packages, so that the page holds no tool of the user portal and a bundled tool can be removed by not shipping its package.
5. **Give the browser surfaces places (B7).** A browser-side `ProjectTools` for the online version's worker and the shared view, reading https places, reusing `settleNeeds` and the lent-module checks.
6. **Decide on the system tools (B9).** Either keep the base, IDE and administration sets fixed by design and say so in the principles, or version the core-to-system-tool contract; the first is recommended until a concrete need arises.

## Method

The current `develop` of etalii.adp.ide.plicea was read directly: `src/tools/` (`loaded.ts`, `packaged.ts`, `set.ts`, `system.ts`), `src/core/service/workspace/tool-loading.ts`, `tools-packaged.ts`, `tools-given.ts`, the page entry points (`client/ide/main.ts`, `client/admin/main.ts`, `client/collaborate/`, `client/worker/`), `client/common/tools-loaded.ts`, the generated gatherers after `npm run generate`, `docs/tools.md` and `docs/system-tools.md`, and the e2e test `test/e2e/tool-versions.mjs`. The merged pull requests 158, 202 and 205 to 226 and the record of etalii.adp spec 116 were used to date the changes. No test was run for this analysis; claims about runtime behaviour rest on the code and on the existing tests named above.
