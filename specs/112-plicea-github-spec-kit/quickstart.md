# Quickstart: GitHub Spec Kit (spec 112)

1. `npm ci`, `npm run generate`, `npm run check` in `etalii.adp.ide.plicea`; the gatherers name `github-spec-kit` (`src/tools/adp/tools-kinds.ts`).
2. `npm run test:tools`: every tool of both sets is removable by its folder.
3. `node test/unit/run.mjs speckit`: the reader and the tasks, and the count check over etalii.adp's `specs/` (the clone beside Plicea).
4. Showcase (`npm run dev`): open Atlas Platform, open "Spec Kit" under the solution. The Overview shows 4 features, 1 done; the cards show the four stages.
5. Open the Implementing feature, its Tasks tab: phases with bars; filter open tasks; Copy prompt and paste it; tick a task and see the bar move; Undo.
6. Open Constitution.
7. Real workspace: open a clone of etalii.adp with Plicea's program, add a Spec Kit item at the solution from the Toolbox; the Overview counts equal SC-001's; tick a task and `git diff` shows one character changed.
8. `node test/e2e/spec-kit.mjs`.
