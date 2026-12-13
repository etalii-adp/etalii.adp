# Record: Plicea's tools reach Plicea only through system tools (spec 116)

What the build of this feature found and decided along the way, with the plicea commits each step was measured on.

## Baseline (T001)

- Measured on plicea `develop` at `bef94c1`, the base of plicea PR 205 (part A), after the merge of `ide-symbols` (plicea PR 201) had begun to move the icons out of the core.
- `npm run check` passed there. The boundary check of part A found 158 crossings of the core from tools that are not system tools, listed in `scripts/checks.boundary.json` in six groups: `git-storage` 75, `collaborate` 31, sharing 28, hierarchy 17, contracts 6, administration 1.
- The analysis behind the specification counted 171 (157 of backends, 14 of the `collaborate` page) at `2726b86`. The difference is that the generated gatherers (`tools-*.generated.ts`) are exempt, since `npm run generate` writes them, and that plicea PRs merged between the two commits had already removed some.
- Part A merged as plicea PR 205 (merge commit `2f1553b`).

## Shape of the tool dependency declarations (T002)

The other work, plicea PR 202 (head `216730a` at the time of writing), declares a tool's dependencies as `needs: [{ tool, min, max, optional }]` in its statement and in `tool.json`, gives every tool the version `0.0.1`, treats an imported public face as a required dependency (held by `test/unit/tool-interface.test.ts`) and settles the dependencies when a tool is loaded. This plan uses that shape unchanged: "names `<tool>` in its dependencies" in the tasks means an entry of `needs`, and "optional" means `optional: true`.

## Deviations from the plan

- Part B shrinks: the check that a tool's imports of system tools are declared (T012) is the test PR 202 adds, so part B keeps only the `ServiceHost` shape and its assembly.
- Part E: `ServiceHost` is used only for the faces that hold state (git, files, processes); the stateless members a tool imports stay public faces of the system tools, which is what FR-011 asks of them.
- Part H: most of it (versions per tool, dependency ranges, settling at load) arrives with PR 202; what is left is the comparison of a package's `plicea` range with the running Plicea.
- Part K (C7): the contracts of the tools (`src/tools/*.ts`, `src/tools/_client/*`, `src/tools/_service/*`, without the generated gatherers) are not a tool, so the core may import them. A cycle between the core and a tool cannot form because the core imports no tool outside the listed composition root (T049); the listed entry points import the tools but no tool imports them.

## Part K (T049-T053)

- Merged as plicea PR 209. The core no longer imports `ide-symbols` or the code designer's highlighter. The pages are handed the symbols by `src/core/client/common/symbols-given.ts` and the service by `src/core/service/common/catalogue/icons-given.ts`, and the IDE, admin and collaborate entries hand the highlighter through `portal.highlight`.
- `coreReachesIn` in `scripts/checks.mjs` refuses a core file that imports a tool other than the tools' contracts. The 60 imports that remain are all in entry points and the start-up files listed under `composition-root` in `checks.boundary.json`.
- PR 202 added `cyclesIn`, which refuses every import cycle, so T049's cycle rule is that check. No separate check was added for it.
- SC-007: the core imports no tool outside the composition root, and no core-to-tool cycle remains.

## Parts C and D (T013-T018, T021)

- Merged as plicea PR 210, which removed 76 crossings.
- `ide-collaboration/public.ts` offers the forms, patches and canvas, and `ide-collaboration/client/public.ts` offers the sharing engine. The plan named this file `client/engine.ts`; it became `client/public.ts` because `scripts/checks.mjs` only lets one tool import another's public faces.
- `ide-hierarchy` offers a `disk/public.ts`, which the form on disk may import, and a `service/public.ts`. A tool's `disk/public.ts` is now a public face too.
- `ide-settings` is a new system tool with a `disk/public.ts` and a `service/public.ts`. Its page face (T019) and the move of the page tools onto it (T020) are left open: no tool's page imports the core's settings.
- Rule change: a tool that imports the public face of `ide-collaboration` or `ide-agent` needs it as a required dependency, not an optional one. Its code cannot run without that face.
- `ServiceHost.hierarchy` (T017) is not built. The faces are modules the tools import, because the members are stateless; `ServiceHost` is kept for the faces that hold state (part B).
- `src/tools/_service/inside.ts` and the other contracts of the tools still import core types: the `contracts` group, 6 crossings. Moving them would point a contract at a system tool, which sits in a layer above it.

## Parts E and F (T027, T028, T030-T034)

- Merged as plicea PR 211. The `git-storage` crossings (75) and the `administration` crossing (1) are gone. What `checks.boundary.json` still lists is the `contracts` group (6) and the `composition-root` group.
- `ide-git/service/public.ts` offers git's runners of the program, and only the program loads it (`PROGRAM_FACES` in `scripts/checks.mjs`). `ServiceHost.git` (T027) is not built: these are stateless modules.
- `ide-io` is a new system tool. Its files face (`files.real`, `files.about`, `files.read`) reads only by an absolute path with no `..` step, and `test/unit/io.test.ts` fails without that guard. Still open: its processes and network faces, the limit to declared commands and hosts, and the per-host offer (T025, T026, T029).
- `host.capability(...)` became `host.administration`, the face of the new system tool `ide-administration`, and `HostAccounts` was merged into `HostAdministration`. On every page but the administration portal, asking for it is refused with "This page offers no administration". The user portal's account toasts are gone with it.

## Part H (T036, T038, T040; T037 and T039 in part)

- Merged as plicea PR 212.
- `tool.json` now says what each side's code takes from the modules Plicea lends, in `imports`: for each module, the names it imports, or `*` for a module taken whole. `scripts/tool-package.mjs` reads these from the code after bundling it with the lent modules left as imports. The `dependencies` of contracts/package.md are the `needs` that PR 202 already writes. The `plicea` field is kept for packages made before this change; nothing compares it.
- The program refuses a version before importing its `service.js` in two cases. Either its service code takes a module or a name that this Plicea does not lend, or it requires a version of a system tool that the one Plicea comes with does not fit. Each refusal is an error in the project's Problems. An optional need that does not fit is still only said, by `settleNeeds`.
- The program sends a version's client imports with the layers snapshot (`client_imports` in `layers.proto`). The page refuses a version whose page code takes what the page does not lend, says so in Problems, and keeps the tool Plicea comes with.
- `test/unit/packages.test.ts` is new, and `test/unit/tool-versions.test.ts` now covers this. A package that takes a name that is not lent is refused, and its code never runs; with the check removed, the test fails because the code ran.
- Still open:
  - T035: a version per system tool.
  - T037: a package is not yet typechecked against declarations of the lent modules. Only `LentModules` types the lent record.
  - T039: Settings › Tools does not yet show refusals in its rows. They show in Problems.

## Part G, first half (T023, T024)

- Merged as plicea PR 213. The tool kit no longer passes on `storage/text`, `storage/remotes`, `storage/changes` or `storage/backend`.
- Only the page sides of the system tools `ide-git` and `ide-commit` used those modules. They now import them directly; `GIT_PAGE`/`GIT_READS` in `scripts/checks.mjs` allow that and nothing more, replacing `KIT_READS`.
- `slug` stays in the kit, a deviation from T023. It turns a name into a key and does not reach the storage. The generic designers' form uses it and sits in a layer below `ide-hierarchy`. If `web-page` took `slug` from `ide-hierarchy`'s disk face, that would make a type cycle through `storage/documents.ts`.
- T022 (the `page-base` library) is still open.

## Part J (T046, T047)

- T046 merged as plicea PR 214. `docs/system-tools.md` lists every system tool with its faces and what each took over. The README, `docs/architecture.md` and `docs/where-things-are.md` link to it.
- T047 merged as etalii.adp PR 1172: constitution 1.15.0 (principle VIII) and Plicea principles 1.3.0 (principle I).
- T035 is superseded by PR 202's design. Every tool, system tools included, is at 0.0.1 (`COMES_WITH`), and every need runs to `<1.0.0`. A version of 1.0.0 per system tool would break every need. A loaded version is refused before its code runs if it needs another version of a system tool (part H).

## ide-settings page face (T019, T020)

- Merged as plicea PR 215. `HostSettings` is in the contract, and `host.settings.setting` replaces `host.shell.setting`.
- data-geojson, the one page tool that read settings, now needs `ide-settings`.
- No tool's own code imported `core/disk/settings`; only the tests of web-page and scribbles did. They now read settings files through `ide-settings`' disk face.
- The `contracts` group of `checks.boundary.json` (6 crossings) is kept. Those files are the tools' contracts (`_service/inside.ts`, `statement.ts`, `store-host.ts`, `disk.ts`, `set.ts`), and they sit in a layer below the system tools. Pointing them at a system tool would reverse the layers.

## ide-io processes and network (T025, T026, T029)

- Merged as plicea PR 216.
- A tool declares what it runs and asks in `ToolShared.io { commands, hosts }`.
- `processesOf(tool).run` runs only a declared command, with its arguments as a list and no shell, in a folder inside the root.
- `networkOf(tool).ask` asks only a declared host, over https only, with no redirects.
- Where each runs: a program on a person's own computer offers both. A deployment that others reach runs no commands unless `ADP_TOOL_PROCESSES=on`. The online version loads none of this.
- `io.test.ts` fails with the checks removed.
- The files face stays read-only and keeps the absolute-path guard. The plan's limit to "the project's root and the account's data folder" applies to processes through `root`, not to file reads.

## Page base, typed lent modules, refusals shown, packages in the build (T022, T037, T039, T041)

- Merged as plicea PR 217.
- T022: `src/core/client/common/page-base/index.ts` hands the kit the page's primitives (`dom`, `drag`, `keys`, the menu types of `popups`). A check in `checks.mjs` refuses the kit importing them any other way.
- T037: `tools-modules.generated.ts` writes `MODULES satisfies LentModules` and exports `type Lent`. The repository's typecheck holds every tool's folder to what is lent, so no second typecheck runs while packaging.
- T039: a version that is not run says why in a `refused` field of the Layers snapshot (field 10). Settings › Tools shows it under the version as "Not run: …", and Problems lists it as an error.
- T041: `scripts/tool-index.mjs`, run by the build, writes 59 packages to `dist/tools/<tool>@0.0.1/` (each with its settings schema) and writes `dist/tools/index.json`. `test/unit/tool-index.test.ts` covers it.

## Part I, the page (T043, in progress)

- plicea PR 218: the views of the tools that can be taken away load as chunks of their own when a page first needs a kind, and the pages no longer carry those tools' services.
- In the IDE page's static import graph, the code of those tools went from 442 KB to 201 KB, and the whole page from 1,473 KB to 1,235 KB.
- This uses the build's code splitting instead of each tool's package. That deviates from FR-034, which is a SHOULD. Chunks need no lending and work the same in the program, the online version and the shared view.
