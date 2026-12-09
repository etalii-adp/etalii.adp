---

description: "Tasks of spec 113: git storage and collaboration as tools other tools depend on in Plicea"
---

# Tasks: Git Storage and Collaboration as Tools Other Tools Depend On in Plicea

**Input**: [plicea-store-tools.spec.md](plicea-store-tools.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Prerequisites**: the plan approved by Peter on 2026-12-09 ("Approve, make tasks"). The paths below were read at etalii.adp.ide.plicea `develop` `a967ac5`; where a later change moved a file, the task follows the file and the move is written to `record.md`.

**Tests**: the spec's independent tests and success criteria are checks the code must hold, so each part adds or extends the guard that holds it, seen to fail before it is trusted. No existing test is removed, skipped or loosened (FR-025).

**Organization**: by user story, as the spec has them. Each heading names the part of the plan (A to H), and each part is one pull request in etalii.adp.ide.plicea from `claude/project-thread-d8ee3g` with auto-merge on. Paths are given with their repository as prefix. Each part is checked locally first (`npm run check`, the unit tests it touches, `npm run test:tools`, the walks it touches); the full suites run in the pull request's checks.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task)
- **[Story]**: the user story of the spec the task serves (US1 to US6)

## Phase 1: Setup

- [x] T001 Create `specs/113-plicea-store-tools/record.md` in etalii.adp with the commit of etalii.adp.ide.plicea the work starts from, and sections for measures, differences and choices made while building
- [x] T002 Record the baseline for SC-001, SC-002, SC-004 and SC-006 in `specs/113-plicea-store-tools/record.md`: the `git-store` entries of `etalii.adp.ide.plicea/checks.layers.json` (55), the shell modules importing `etalii.adp.ide.plicea/src/core/client/common/collaborate/` (7) and its imports of the shell (4), the unit test count of `node test/unit/run.mjs`, and the sizes of the login, projects and wizard pages from `npm run build`

---

## Phase 2: Foundational, part A (tools without a kind and the `base` set)

**Purpose**: what every later part builds on. Serves US3 directly.

- [x] T003 Make `kind` optional in `ToolShared` in `etalii.adp.ide.plicea/src/tools/kind.ts`, with a comment that a tool without a kind cannot be placed in the hierarchy (research R2); let `system` be said on the statement of a tool without a kind
- [x] T004 Teach `etalii.adp.ide.plicea/tools.mjs` the set `base` (`src/tools/base/`), gathered like `adp` and `github`; skip tools without a kind in the kinds gatherer (`tools-kinds.ts`); refuse a folder name that two sets share (research R3)
- [x] T005 Give the `base` set's gatherers to every entry that is given a set today: the IDE page and the collaborate page (`etalii.adp.ide.plicea/src/core/client/common/tools-given.ts`, `etalii.adp.ide.plicea/src/core/client/collaborate/tools-given.ts`), the administration page, the worker (`etalii.adp.ide.plicea/src/core/client/worker/`), the program's workspace and administration services, and the union in `etalii.adp.ide.plicea/src/tools/set.ts`
- [x] T006 Read `needs` across every set in `etalii.adp.ide.plicea/test/tools/removable.mjs` (a name is looked up in all sets), and say so in its header comment
- [x] T007 Add `base` to the layers of `etalii.adp.ide.plicea/checks.mjs` (its tools in the `tool` layer, its gatherers in `gatherer`) and to the F1 guard of `etalii.adp.ide.plicea/build.mjs`, so that login, projects and wizard may not load it (FR-026)
- [x] T008 Create the two folders with their statements only: `etalii.adp.ide.plicea/src/tools/base/git-storage/tool.ts` and `etalii.adp.ide.plicea/src/tools/base/collaborate/tool.ts`, each with no `kind`, and an empty `public.ts` each

**Checkpoint**: `npm run check` and `npm run test:tools` pass; both new tools are listed as removable.

---

## Phase 3: User Story 3, never offered as something to add (P1), part A continued

**Goal**: a tool without a kind is offered nowhere and refused as a kind of item.

**Independent Test**: with both tools present, the wizard, Toolbox, New, Accepted Tools and starters offer neither; an item of kind `git-storage` is refused in words.

- [x] T009 [US3] Add a unit test `etalii.adp.ide.plicea/test/unit/unplaced-tools.test.ts` that lists what the catalogue's kinds (`kinds()` of `src/core/catalogue/kinds.ts`), the wizard's recipes and areas, the starters and the default accepts offer, and asserts that no tool without a kind appears; see it fail by giving `git-storage` a kind, then pass
- [x] T010 [US3] Add to the same test a project item whose kind is `git-storage` and assert that reading the project refuses it as an unknown kind, with the sentence an unknown kind gets today
- [x] T011 [US3] Extend the "names" rule of `etalii.adp.ide.plicea/checks.mjs` (FR-009) so that a quoted name of a tool without a kind outside its folder and `src/tools/system.ts` is refused, as for any tool

**Checkpoint**: part A is one pull request; open it, auto-merge on.

---

## Phase 4: User Story 1, an engineer changes git storage without touching the program (P1), parts B, C, D and E

**Goal**: everything that answers the Git service is in `src/tools/base/git-storage/`; nothing under `src/core/git/` or in the tool imports the program's service.

**Independent Test**: the layering check passes with no `git-store` group in `checks.layers.json`; every Git test passes as before.

### Part B: `GitHost` on the port

- [x] T012 [US1] Add `GitHost` (`kept.read`, `kept.write`, `watch`, `hosting`) to `etalii.adp.ide.plicea/src/core/git/port.ts` as [contracts/store-host.md](contracts/store-host.md) has it, and move the type `port.ts` reads of `program/run.ts` into the port (GH-1)
- [x] T013 [P] [US1] Hand `GitHost` to the Node adapter: `etalii.adp.ide.plicea/src/core/git/program/executable.ts`, `changelists.ts`, `shelf.ts` read and write through `kept`, `status.ts` watches through `watch`; drop their imports of `src/core/service/workspace/system` and `watch` (GH-2: `git-settings.yaml` stays where it is)
- [x] T014 [P] [US1] Hand `GitHost.hosting` to `etalii.adp.ide.plicea/src/core/git/browser/remotes.ts` instead of its import of `src/core/service/example/gen/hosting`
- [x] T015 [US1] Make the adapters with their `GitHost` where they are made: the program's entry (`etalii.adp.ide.plicea/src/core/service/workspace/main.ts`, `stores/opened.ts`, `stores/projects.ts`, `admin/data-folder.ts` as they make one) and the worker (`etalii.adp.ide.plicea/src/core/client/worker/main.ts`, `examples-start.ts`, `published.ts`, `administration.ts`)
- [x] T016 [US1] Take the entries of `src/core/git/port.ts`, `program/*` and `browser/*` off `etalii.adp.ide.plicea/checks.layers.json`; run `npm run check` and the Git unit tests (`node test/unit/run.mjs git`)

### Part C: `StoreHost`, `serve` and the fallback

- [x] T017 [US1] Declare `StoreHost`, its facets `server`, `accounts`, `projects`, `history`, `own`, and `OpenedProject` in `etalii.adp.ide.plicea/src/tools/service/store-host.ts`, as [contracts/store-host.md](contracts/store-host.md) has them (SH-2: an interface, not the program's `Opened`)
- [x] T018 [US1] Add `serve?: (host: StoreHost) => void` to `ToolService` in `etalii.adp.ide.plicea/src/tools/service/statement.ts`, and gather it in `etalii.adp.ide.plicea/tools.mjs` into the set's service gatherer
- [x] T019 [US1] Implement `StoreHost` once in `etalii.adp.ide.plicea/src/core/service/workspace/store-host.ts` from the workspace (accounts, opened projects, history, status, nodes, where, text, folders, clock); `accountOf(call)` keeps one account's call to its own projects (principle IV)
- [x] T020 [US1] Call `serve` of every tool of the given set in `etalii.adp.ide.plicea/src/core/service/workspace/service.ts` and `etalii.adp.ide.plicea/src/core/service/workspace/admin/service.ts`, beside their `serveGit` for now
- [x] T021 [US1] Add the fallback `etalii.adp.ide.plicea/src/core/service/workspace/no-git.ts`: served where no tool of the set serves the Git service; the status call answers with `gitMissing` set to a sentence that git is not part of this program, every other Git call is refused with it (research R6, FR-024); a unit test `etalii.adp.ide.plicea/test/unit/no-git.test.ts` serves a workspace with no git tool and reads both answers

### Part D: the Git store into `git-storage`

- [x] T022 [US1] Move `etalii.adp.ide.plicea/src/core/git/stores/*.ts` to `etalii.adp.ide.plicea/src/tools/base/git-storage/service/` with `git mv`, keeping their history
- [x] T023 [US1] Replace every import of `src/core/service/` in the moved files with the facet of `StoreHost` that holds it (contracts/store-host.md table); `gitContext(workspace)` becomes `gitContext(host)`; the account folders stay under `host.own.folders.data` (SH-3)
- [x] T024 [US1] Write `etalii.adp.ide.plicea/src/tools/base/git-storage/service/tool.ts` with `serve` calling what `serveGit` did; remove `serveGit` and its imports from both services (T020) so the Git service is answered through the set alone (FR-010)
- [x] T025 [US1] Remove the `git-stores` layer and the `git-store` group from `etalii.adp.ide.plicea/checks.mjs` and `etalii.adp.ide.plicea/checks.layers.json`; follow the moved paths in `etalii.adp.ide.plicea/test/unit/checks.test.ts` (FR-025); assert in that test that nothing under `src/core/git/` or `src/tools/base/git-storage/` imports `src/core/service/` (FR-004, FR-013)
- [x] T026 [US1] Check locally: `npm run check`, `node test/unit/run.mjs git`, `npm run test:tools`, and the Git walks (`node test/e2e/run.mjs 'git|commit|history|blame|branches|shelf|conflicts|remotes'`); compare with T002

### Part E: `PagePart` and the Git window into the tool

- [x] T027 [US1] Add `PagePart`, `PageReach` and `PageSharing` to `etalii.adp.ide.plicea/src/core/client/common/tool/contract.ts` as [contracts/page-part.md](contracts/page-part.md) has them, and `page?: PagePart` to `ToolClient` in `etalii.adp.ide.plicea/src/tools/client/statement.ts`, gathered by `tools.mjs` into the set's client gatherer
- [x] T028 [US1] Let the shell take parts: `etalii.adp.ide.plicea/src/core/client/common/ide/shell.ts` starts every part of its sets with a `PageReach` and mounts their windows and commands; `titlebar.ts` shows their title entries; `explorer.ts` shows their marks
- [x] T029 [US1] Move the Git user interface with `git mv` to `etalii.adp.ide.plicea/src/tools/base/git-storage/client/`: `git.ts`, `git.tsx`, `commit.ts`, `commit.tsx`, `commits.ts`, `branches.ts`, `branches.tsx`, `remotes.ts`, `remotes.tsx`, `shelf.ts`, `shelf.tsx`, `file-history.ts`, `git-graph.ts`, `git-missing.ts` from `src/core/client/common/ide/`; replace their imports of the shell with `PageReach` (PP-2)
- [x] T030 [US1] Write `etalii.adp.ide.plicea/src/tools/base/git-storage/client/tool.ts` with its `page` (the Git window, the title-bar entries, the Explorer marks of changed files, the commit and update commands); remove the shell's imports of the moved files from `shell.ts`, `titlebar.ts`, `explorer.ts` (PP-1)
- [x] T031 [US1] Follow the moved files in the tests and docs that name them (`etalii.adp.ide.plicea/test/`, `etalii.adp.ide.plicea/docs/where-things-are.md`); check locally as T026, and that the IDE page's bundle stays within 1% of T002

**Checkpoint**: parts B, C, D and E are each one pull request (B and C may share one). After E, `src/core/git/` holds only `port.ts`, `browser/`, `program/`, `diff/` (US1 scenario 3).

---

## Phase 5: User Story 2, a tool that shows git history says so (P1)

**Goal**: a tool that asks git storage for history, differences or blame names it in `needs`, and taking git storage away takes those tools and nothing else.

**Independent Test**: `npm run test:tools` takes `git-storage` away and passes.

- [x] T032 [US2] Fill `etalii.adp.ide.plicea/src/tools/base/git-storage/public.ts` with what other tools may use (reading a file's history, its differences, its blame), as thin functions over the Git service of the storage
- [x] T033 [US2] Find every tool under `etalii.adp.ide.plicea/src/tools/` that reads git history, differences or blame (none at `a967ac5`); give each `needs: ['git-storage']` and make it import `public.ts` alone; write the list, empty or not, to `record.md`
- [x] T034 [US2] Assert in `etalii.adp.ide.plicea/test/tools/removable.mjs` that taking `git-storage` away takes exactly the tools that name it and leaves the program's Git service answering through `no-git.ts` (FR-022, FR-024)

---

## Phase 6: User Story 4, a shareable tool depends on collaboration (P2), parts F and G

**Goal**: the thirteen sharing tools name `collaborate` and use only its public face; the shell imports nothing of collaboration.

**Independent Test**: a collaboration of a test tool's document, described with `public.ts` alone, works between a host and a guest; no shell module imports collaboration.

### Part F: the helpers

- [x] T035 [US4] Move `etalii.adp.ide.plicea/src/core/storage/collaborate/text.ts` to `etalii.adp.ide.plicea/src/core/storage/merge-text.ts` and follow it in `storage/index.ts` and the tool host (research R8)
- [x] T036 [US4] Split `etalii.adp.ide.plicea/src/core/storage/collaborate/canvas.ts`: the types (`CanvasDocument`, `CanvasNote`, `CanvasObject`, `CanvasShared`) stay; the form functions move to `etalii.adp.ide.plicea/src/tools/base/collaborate/canvas.ts`
- [x] T037 [US4] Move the registry of forms (`sharedFormOf`, `sharedKinds`) out of `etalii.adp.ide.plicea/src/core/storage/collaborate/forms.ts` into `etalii.adp.ide.plicea/src/tools/base/collaborate/forms.ts`, reading the set's `collaborate` statements; `forms.ts` in the storage keeps the `SharedForm` interface and no import of `src/tools/`; the guest backend (`src/core/service/backends/guest/`) is handed the forms by the set it is given
- [x] T038 [P] [US4] Move `json-form.ts` and `order.ts` from `etalii.adp.ide.plicea/src/core/storage/collaborate/` to `etalii.adp.ide.plicea/src/tools/base/collaborate/` with `git mv`
- [x] T039 [US4] Write `etalii.adp.ide.plicea/src/tools/base/collaborate/public.ts`: the helpers (JSON form, canvas forms, order) and the channel's types tools describe sharing with (`SharedForm`, `Shared`, `Change`, canvas types)
- [x] T040 [US4] Give each of the thirteen sharing tools `needs` naming `collaborate` and make their `service/collaborate/` import only `../../../base/collaborate/public` (or its set-relative path): `ai-prompt-queue`, `analysis-map`, `data-geojson`, `document-html`, `document-markdown`, `knowledge-causal-loop`, `knowledge-designer`, `knowledge-mind-map`, `knowledge-scribbles`, `structure-area`, `structure-group`, `structure-solution` under `etalii.adp.ide.plicea/src/tools/adp/`, and `etalii.adp.ide.plicea/src/tools/github/github-spec-kit/` (FR-016)
- [x] T041 [US4] Narrow the `collaborate-kit` layer in `etalii.adp.ide.plicea/checks.mjs` to the files that stay, and add a rule that a tool imports nothing of `src/tools/base/collaborate/` but `public.ts`; check locally (`npm run check`, `node test/unit/run.mjs collaborate`, `npm run test:tools`)

### Part G: the page side

- [x] T042 [US4] Move `etalii.adp.ide.plicea/src/core/client/common/collaborate/` (`hosted.ts`, `session.ts`, `panel.ts`, `panel.tsx`, `presence.ts`, `guest.ts`) with `git mv` to `etalii.adp.ide.plicea/src/tools/base/collaborate/client/`; replace their imports of `ide/state`, `ide/model`, `ide/storage`, `ide/card-places`, `ide/types` with `PageReach` (PP-2, FR-020)
- [x] T043 [US4] Write `etalii.adp.ide.plicea/src/tools/base/collaborate/client/tool.ts` with its `page`: the Collaborate title entry, the panel, canvas presence, Explorer marks of shared items, the `collaborate` capability, and `sharing` (`PageSharing`)
- [x] T044 [US4] Make the seven shell modules read `PageSharing` from the parts (an empty one where none offers it) instead of importing `hosted.ts`: `document-area.ts`, `explorer.ts`, `open.ts`, `titlebar.ts`, `tool-host.ts`, `undo.ts` in `etalii.adp.ide.plicea/src/core/client/common/ide/` and `tools/shared.ts` there (FR-019)
- [x] T045 [US4] Put the guest's shared view together from its set (`etalii.adp.ide.plicea/src/core/client/collaborate/main.ts`, `tools-given.ts`), with collaboration given like any tool (FR-021)
- [x] T046 [US4] Add to `etalii.adp.ide.plicea/test/unit/checks.test.ts` that no module under `src/core/client/` imports `src/tools/base/` and no module under `src/tools/base/` imports `src/core/client/common/ide/` (PP-1, PP-2); see it fail on one import before the move, then pass
- [x] T047 [US4] Check locally: `npm run check`, `node test/unit/run.mjs collaborate`, and the collaboration walks (`node test/e2e/run.mjs 'collaborate'`), host and guest on every shareable tool the walks cover

**Checkpoint**: parts F and G are each one pull request.

---

## Phase 7: User Story 5, taking collaboration away removes sharing everywhere and nothing else (P2), part H

**Goal**: the removability test proves both tools can be taken away.

**Independent Test**: `npm run test:tools` with `collaborate` taken away passes, and the IDE shows no Collaborate entry and no error.

- [x] T048 [US5] Make `etalii.adp.ide.plicea/test/tools/removable.mjs` take `collaborate` away and assert that the thirteen tools that name it go with it and nothing else, and that the pages, storage and program type-check and the recipes and examples run (FR-022)
- [x] T049 [US5] Add a page check (unit, with no page, as `test/unit/two-views.test.ts` does) that with no part offering `sharing` the title bar has no Collaborate entry, `host.capability('collaborate')` says the page offers none (PP-3), and nothing is reported as an error (FR-023)
- [x] T050 [US5] By hand once, as [quickstart.md](quickstart.md) section 2 says: delete each tool's folder, build, start the program with `npm run application`, open a project; write what was seen to `record.md`

---

## Phase 8: User Story 6, nothing a person sees changes (P1)

**Goal**: every test that passed before passes after, and the pages load no more.

**Independent Test**: the full suites in the last part's pull request checks, compared with T002.

- [x] T051 [US6] After the last part merges, read its pull request's checks (unit, program 1 to 3, pages 1 to 4) and compare the test count with T002 (SC-004); write both to `record.md`
- [x] T052 [US6] Compare the sizes of the login, projects and wizard pages and of the IDE page with T002 (SC-006, plan's performance goal); write them to `record.md`

---

## Phase 9: Polish and record, part H

- [x] T053 [P] Update `etalii.adp.ide.plicea/docs/tools.md` (tools without a kind, the `base` set, `serve`, `page`), `etalii.adp.ide.plicea/architecture.md` (git storage and collaboration as tools; the core's git folder; the channel in the storage) and `etalii.adp.ide.plicea/docs/where-things-are.md`
- [x] T054 [P] Update `etalii.adp.ide.plicea/docs/storage.md` where it names `src/core/git/stores/` or the collaboration helpers
- [x] T055 Write SC-001 to SC-007 as measured to `specs/113-plicea-store-tools/record.md`, with every difference from the plan and the reason
- [x] T056 Tick the tasks of each part in this file once its pull request in etalii.adp.ide.plicea has merged, batched in one etalii.adp pull request per merged part or batch

---

## Dependencies and Execution Order

- Phase 1 first, then Phase 2 (part A), which every story needs.
- US3 (Phase 3) completes part A.
- US1 (Phase 4) runs B, then C, then D, then E. D needs B and C; E needs D only for the folder it moves into.
- US2 (Phase 5) needs D and E.
- US4 (Phase 6) runs F, then G; G needs E (the `PagePart` of the contract). F can start after A, in parallel with B to D.
- US5 (Phase 7) needs G and US2's removable changes.
- US6 (Phase 8) and Phase 9 come last.

## Parallel Opportunities

- T013 and T014 (different adapters).
- Part F (T035 to T041) beside parts B to D, once part A has merged.
- T053 and T054 (different documents).

## Implementation Strategy

- MVP: part A and US3, then US1 through part D. That alone removes the 55 Git store exceptions (SC-001), the largest structural gain.
- Then E and US2, then F and G (US4), then the proofs (US5, US6) and the record.
- One pull request per part, auto-merge on, tested locally before the push; fixes are batched so that the pull request's checks are not cancelled by a run of pushes.
