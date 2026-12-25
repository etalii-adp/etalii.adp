# Record: what was built, measured and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Paths are from `etalii.adp.ide.plicea/` unless they start with `specs/`. Runs named here were made on 24 December 2026 in a cloud container (Linux, 4 cores, Node.js 22, Chromium) and by the Build workflow on every pull request.

## 1. The success criteria

| Criterion | Result |
| --- | --- |
| SC-001 | **Open.** It needs a person who has never used Plicea, and nobody has tried it yet. |
| SC-002 | Met. In the online version an error in "Live outage map" was in the Problems 1.0 to 1.1 s after the last key, and gone as fast after the correction (five edits). With a connection of 100 Mbit/s and 20 ms, the first check ended 1.7 s after the IDE was drawn. The compiler is 9.0 MB, 1.8 MB as the web server sends it. |
| SC-003 | Met. `typescript-check.test.ts` compares each component of the test set, its packages installed, with what `tsc --noEmit` of the same version recorded for it. |
| SC-004 | Met on Linux: one press of Build installed the packages of "Live outage map" and built it in 25 s, and `index.js`, `index.d.ts` and `outage-map.css` equal those of `npm run build` run by hand. Met on Windows 11 too (25 December 2026, Node.js 26.3.0): the three files Build made have the SHA-256 of those the script made by hand, and one press installed and built in 22.3 s. **Open on macOS.** |
| SC-005 | Met: no error in the example and in a component that was just added, online and on a person's own computer (`component-check.test.ts`, `starter.test.ts`, `test/e2e/typescript-component.mjs`). |
| SC-006 | Met after a correction (section 2): the New Project wizard, the projects page, the administration portal and the project "Smart Charging Strategy" fetch no compiler. |
| SC-007 | Met by its design, and not yet timed by hand: the compiler runs in a thread of its own (a worker in the online version), so the page and the service wait for none of it. A component of 200 files was checked in 3.2 s the first time and in 1.6 s after an edit (`typescript-large.test.ts`). |

## 2. What was found while measuring, and corrected

- Every page of the online version that needed a setting of a project fetched the compiler, because the checks started as soon as the service had read a project. They start now once somebody asks what is wrong in it, which a page does that opens it (`src/core/service/workspace/folder-checks.ts`, `want`). A test holds it (`test/unit/folder-checks.test.ts`).
- "Live outage map", which the example links in, could not be built: a tool's service was told where the link is, and not the folder it leads to. It is told that folder now, and whether the link follows a branch or a tag, whose files nobody changes here (`where.fixed` in `src/core/platform/service/tool-service.ts`). A test holds it (`component-build.test.ts`).

## 3. What differs from the plan

- The state of the check and the buttons stand at the right of the row with the breadcrumbs, and not in a bar over the canvas.
- What an installation or a build writes shows in a popup under its button, and not in a panel.
- Why a component cannot be built is said in a menu under the button, with the way to the Settings of Node.js where that helps, since a notice may say no error.
- The `tsconfig.json` of the example covers `src` alone: its tests and stories need packages that are not declared.
- The link to the example follows the folder as it is checked out, and no longer a fixed version, so that a person can change it and build it.
- A component is shared in a collaboration as its canvas. Its files stay with the host, so a guest reads an error and does not open the file.
- The files of a check are answered to a guest by its own host, and the version of the protocol stays 1: a message a guest does not know is passed over (contract of spec 102, "The findings of the checks").
- Parts C and D came in one pull request, since the check has nothing to show without the component that asks for it.
- The browser tests of this specification run in `test:workspace:1`, and not in `test:workspace:3` as T036 says: other work added to that line at the same time, and the two conflicted.

## 4. What the merge queue found

A pull request runs few browser tests; the merge queue runs them all. It found four that this work touched or met:

- `test/e2e/clone.mjs` counted "Live outage map" among the links that follow a branch, which it no longer is.
- `test/e2e/tool-worker.mjs` counted every worker of the page, and the compiler's is now one of them.
- `test/e2e/walk.mjs` gave the opening of the IDE the 3 s of a step. It takes about 3.5 s at half the speed of the container, with and without this work, and has the time of a page now.
- `test/e2e/save-as.mjs` looked for a message after the click that causes it. The message is gone after 3.6 s, which a runner that stalls can let go by; the test looks for it from before the click now.

## 5. What is left

- T045 stays open for two things: the build compared on macOS, and SC-001, which a person who has never used Plicea has to try.
- Found on Windows, and not part of this specification: `npm run check` of etalii.adp.ide.plicea fails there, because `scripts/style-units.mjs` starts `node_modules/.bin/tsc`, which Windows cannot start that way, and reports that as an error in a style.
