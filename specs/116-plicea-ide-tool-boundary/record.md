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
