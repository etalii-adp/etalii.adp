# Record: Plicea's git storage and collaboration as tools (spec 113)

What was measured, what differs from the plan and why, and how the success criteria came out.

## 1. Start

The work starts from etalii.adp.ide.plicea `develop` at `a967ac5` (T001). It was built in two pull requests of etalii.adp.ide.plicea: [#122](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/122) (parts A to E, tasks T003–T031) and [#127](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/127) (parts F, G and H, tasks T035–T049, T053, T054). Both merged; `develop` after them is `6ba0a4d`.

## 2. Measures

| Measure | Before (`a967ac5`, T002) | After (`6ba0a4d`) |
| --- | --- | --- |
| Upward imports in `checks.layers.json`, all groups | 63 | 8 |
| of which in the `git-store` group | 55 | 0 (the group is gone) |
| Shell modules importing the page's collaboration | 7 | 0 |
| Imports of the shell by the page's collaboration | 4 | 0 |
| Unit tests, fast (`node test/unit/run.mjs`) | 971 (2 fail in the cloud container, 2 skipped) | 981 (980 pass, 1 skipped) |
| Unit tests, slow | 205 | 207 |

Page sizes, static closure of each page's entry in the built pages, in KB:

| Page | Before | After | Change |
| --- | --- | --- | --- |
| login | 229 | 230 | +1 |
| projects | 231 | 233 | +2 |
| wizard | 243 | 244 | +1 |
| IDE | 872 | 890 | +18 |
| admin | 757 | 775 | +18 |
| collaborate (guest) | 1023 | 1041 | +18 |

The checks of the last pull request (#127, T051) all passed: unit, program 1 to 3, pages 1 to 4, plicea-large, the outputs (service, desktop on Windows and Linux, hostable, version) and terminology.

The 8 upward imports left are the composition root (4), the tool documents (1) and the tool contract (3), none of them git's or collaboration's.

## 3. Differences from the plan

Parts A to E (#122):

- `serve` is a gathered `service/serve.ts` per tool plus `provideStores`, not a member of `ToolService`, so the pages never compile the program's types.
- `RootRead`, `GitRoot` and `GitRows` live in the port; `conflictedIn` moved to `git/program/status.ts`.
- git-storage's code ranks in a layer of its own (`store-tools`, rank 7), above git's adapters and below the service.
- `PagePart` has `start`, `drawn` (the windows with the stores they read) and `git` (the commands the shell asks for), rather than `windows`, `titleEntries`, `explorerMarks` and `commands`: the title bar's Git menu and the Explorer's Git entries stay in the shell and call the part.
- `storage/changes`, `backend` and `listeners` rank in the shared layer; `PUSH_ACTION` moved into `changes.ts`.
- Parts B, C, D and E went into one pull request with part A, to limit CI runs.

Parts F, G and H (#127):

- F, G and the code of H are one pull request, not three: the page could not drop the storage's forms registry before its collaboration had moved into the tool.
- Ten sharing tools, not thirteen. The solution, area and group are system tools, which cannot need a tool that can be taken away. Their canvas sharing is now collaborate's own (`service/structure.ts`; `ToolService.collaborate` may be a list), and their `service/` folders are gone. Taking collaborate away still takes their sharing away.
- The helpers live in `collaborate/service/` (the backend side), not at the tool's root; the page side of the tool imports them there.
- The text merge went to `src/core/storage/merge-text.ts` (in the shared layer), since the storage merges texts without collaboration too.
- The connection helpers (`connectingOf`, `connectingFor`, `sharedViewFor`) moved into `storage/collaborate/wire.ts`, so that the shell and the guest page build connections without the tool.
- Layers: `collaborate-kit` is everything of `storage/collaborate/` but `channel.ts`. One new rule allows `src/tools/base/collaborate/client/` to drive the protocol.
- The page side reaches the shell through a `SharedPage` handed to the part (`common/ide/shared-page.ts`), and the shell reads sharing through `common/ide/sharing.ts`, which is empty where no part shares.
- The collaboration unit tests that need the forms moved into the tool's `tests/` (collaborate-hierarchy, -presence, -session, text-collaborate, guest-scope); `test/support/for-tools.ts` exports `guestServer` and `MemoryWire`.

## 4. Success criteria

- **SC-001 met.** 0 upward imports for git code, down from 55; the `git-store` group is gone and a check refuses an import of the service by `src/core/git/` or the tool.
- **SC-002 met.** 0 shell modules import collaboration (was 7); collaboration imports 0 modules of the shell (was 4). `checks.test.ts` holds both (PP-1, PP-2).
- **SC-003 met.** `npm run test:tools` takes away all 56 tools, git-storage and collaborate included; without collaborate exactly the ten sharing tools go with it, without git-storage none (`MADE_OF` in `removable.mjs`).
- **SC-004 met.** Every test passes on the pull requests' checks; the count went up (fast 971 to 981, slow 205 to 207). The two fast tests that failed in the cloud container before are Scribbles timing tests that pass elsewhere.
- **SC-005 met, with ten tools.** The ten sharing tools name `collaborate` in their needs and import only its public face; the three system tools' sharing moved into collaborate (see section 3). No tool imports git-storage's or collaborate's inner files.
- **SC-006 not met by 1 to 2 KB.** The login, projects and wizard pages grew by 1 to 2 KB (the part and sharing shims the shell now reads), and load neither tool. The IDE, admin and guest pages grew by 18 KB.
- **SC-007 met.** `test/unit/unplaced-tools.test.ts` holds that the catalogue, wizard, starters and default accepts offer no tool without a kind.

## 5. The hand check (T050)

Peter ran it in the desktop program on 9 December 2026.

- Without `src/tools/base/git-storage/`: the build and the program worked. The title bar still showed the branch, Update Project, Push and Fetch all remotes. They are hidden now where no tool holds git's window, as are the status bar's branch and an empty Git dock a kept layout left open ([plicea #134](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/134)).
- Without `src/tools/base/collaborate/`: the build failed at first, because the ten sharing tools imported collaborate's helpers. Peter ruled (card, 17:45 UTC) that the tools stay and only lose sharing. Since [plicea #129](https://github.com/etalii-adp/etalii.adp.ide.plicea/pull/129), a tool says how its document is shared as a `Sharing`: a form, or one made with what collaborate hands it (`SharingKit`: `jsonForm`, `textForm`, `ordersOf`). The tools import nothing of collaborate and no longer name it in their needs. Their tests that need it are in `tests/with-collaborate/`, which go with it. Taking collaborate away now takes no other tool with it (`MADE_OF` is empty for both tools of the base). The check passed again after that.

This is a difference from the plan and from SC-005: the sharing tools do not declare collaborate as something they are made of; they say how they are shared, and collaborate makes their forms where it is there.
