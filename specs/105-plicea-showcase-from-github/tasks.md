# Tasks: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

**Input**: [plicea-showcase-from-github.spec.md](plicea-showcase-from-github.spec.md) (approved by Peter, 2026-12-07), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Repositories**: paths carry their repository as prefix: `etalii.adp/`, `etalii.adp.ide.plicea/`, `etalii.adp.ide.plicea.site/`. Each phase is one pull request into that repository's `develop`, merged with a merge commit once every check of its Build passed. A task is ticked here in the pull request after the one it merged in.

**Precondition**: Plicea pull request 9 (one lazily loaded bundle per example) has merged.

**Tests**: written with the code they hold, and seen to fail before it is right (Plicea's workflow: "A bug that is found leaves a test behind that failed before its fix").

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup and the one unknown

- [x] T001 Add `isomorphic-git`, `@isomorphic-git/lightning-fs` and `@noble/hashes` to `etalii.adp.ide.plicea/package.json` (and `wrangler` as a development dependency), with a line each in `etalii.adp.ide.plicea/README.md`'s list of dependencies saying which requirement needs it
- [x] T002 Write `etalii.adp.ide.plicea/test/support/git-stand-in.mjs`: a bare copy of a given repository served by `git http-backend` behind a Node server, with a switch that blocks it (research R10)
- [x] T003 Spike, kept as `etalii.adp.ide.plicea/test/unit/clone-by-commit.test.ts`: isomorphic-git clones the stand-in at a commit given by its id with `depth: 1`, then fetches a newer commit by id relative to it; record in `etalii.adp/specs/105-plicea-showcase-from-github/research.md` R4 whether the fallback (a tag per publication) is needed, and if so add its task to Phase 7

---

## Phase 2: The relay (US6, FR-014 to FR-018, FR-030)

- [x] T004 [US6] Write `etalii.adp.ide.plicea/test/unit/relay.test.ts` from contracts/relay.md: every request it passes on, every refusal (another repository, `git-receive-pack`, another method, a foreign origin, no origin, a body over 1 MB, over the limit, GitHub down), and that no `Authorization` or cookie crosses in either direction
- [x] T005 [US6] Write `etalii.adp.ide.plicea/relay/handler.ts` (platform-free) until T004 passes
- [x] T006 [P] [US6] Write `etalii.adp.ide.plicea/relay/worker.ts` and `relay/wrangler.toml` (`name = "plicea-git"`, `ALLOWED_ORIGINS`, the rate limiting binding `LIMIT` at 60 per 60 s), and `relay/README.md` saying what it is for and how it is deployed
- [x] T007 [US6] Put the stand-in of T002 behind `relay/handler.ts`, so every later test reaches git through the relay's own code
- [x] T008 [P] Add rules to `etalii.adp.ide.plicea/checks.mjs`: `relay/` imports nothing of `src/` or `workspace/`; `src/clone-worker/` imports nothing of `src/common/ide/` or a tool folder
- [x] T009 Add the job `relay` to `etalii.adp.ide.plicea/.github/workflows/build.yml`: on a push to `develop`, `wrangler deploy --config relay/wrangler.toml` with `CLOUDFLARE_API_TOKEN` and the account id the Notion service uses; without the secret it says so and passes (as `publish` does)

**Checkpoint**: the relay exists, is tested, and deploys once the secret is set (T040).

---

## Phase 3: The browser runner (US1, US2, FR-004, FR-009, FR-011, FR-012, FR-019)

- [x] T010 [P] Write `etalii.adp.ide.plicea/src/clone-worker/fs.ts`: lightning-fs with `rm` recursive, `cp`, the `Stats` the program reads, and a notice for every write; with a test in `test/unit/browser-fs.test.ts` that runs in Node on an in-memory IndexedDB
- [x] T011 [P] Write `etalii.adp.ide.plicea/src/clone-worker/diff.ts` (unified diff of two texts, as `git diff` prints it) with `test/unit/browser-diff.test.ts` comparing its output with real `git diff` on a set of pairs
- [x] T012 Write `etalii.adp.ide.plicea/test/unit/browser-git.test.ts`: for every row of contracts/browser-git.md that the browser answers, the same row run by real git and by the browser runner on two copies of one repository gives the same output (after the paths); every "not available" row is refused with its words; `push` and `pushNew` are refused and send nothing
- [x] T013 Write `etalii.adp.ide.plicea/src/clone-worker/runner.ts`, the reading rows first (`version` to `checkName`), until their part of T012 passes
- [x] T014 Add the writing rows to `runner.ts` (`add` to `apply`, `fetch`, `clone`), until T012 passes whole
- [x] T015 Run `etalii.adp.ide.plicea/test/unit/real-git*.test.ts` once more with the browser runner in place of git (a second entry in `test/unit/run.mjs`), and list each test that cannot pass in the browser, with its row, in `etalii.adp/specs/105-plicea-showcase-from-github/record.md`

**Checkpoint**: the program's git table is answered in the browser, row for row, or refused in words.

---

## Phase 4: The worker and the `clone` backend (US1, US2, US3, US4, US5)

- [x] T016 [P] Write the shims in `etalii.adp.ide.plicea/src/clone-worker/shims/` (`node:path` as POSIX, `node:crypto` from `@noble/hashes` and Web Crypto, `node:os`, `node:zlib` from pako, `node:fs` `watch` from the notices of T010) and the seam in `workspace/watch.ts` and `workspace/git/status.ts` that takes a source of change notices; the program's tests unchanged and green
- [x] T017 Add the worker bundle to `etalii.adp.ide.plicea/build.mjs`: `src/clone-worker/main.ts` as a module worker, with the aliases of T016, never imported by a page; and `PLICEA_COMMIT` written into the pages from a clean checkout (research R9)
- [x] T018 Write `etalii.adp.ide.plicea/src/clone-worker/published.ts` with `test/unit/clone-published.test.ts` against the stand-in: first clone at the published commit on a branch `showcase`; nothing fetched when current; a newer commit fetched and the visitor's commits replayed (cherry-pick, stash around it); a conflict leaves the visitor's branch as it was and sets `differs`; start over drops everything; the log deepens on demand (data-model.md, research R4, R8)
- [x] T019 Write `etalii.adp.ide.plicea/src/clone-worker/main.ts`: makes the file system and the one showcase account (data-model.md), runs `published.ts`, starts the program's service with the browser runner, and serves it on every port that connects
- [x] T020 [P] Write `etalii.adp.ide.plicea/src/storage/backends/clone/port-socket.ts` (the wire's Socket over a MessagePort) with a test that runs the wire's own test cases over it
- [x] T021 Write `etalii.adp.ide.plicea/src/storage/backends/clone/tabs.ts` (SharedWorker, else a Web Locks leader and BroadcastChannel) and `clone/index.ts` (`backendFor('clone')`, `?git-relay=` for tests); add `clone` to `BACKENDS` in `src/storage/backends/index.ts`, imported dynamically
- [x] T022 [US4] The messages: repository not readable with "Try again" (FR-025), the notice when working from what is kept (FR-026), the relay's reasons (FR-027), the room of the browser full, all through the storage's existing state of a backend, so the page shows them where it shows "offline" today
- [x] T023 [US2] "Start over" in the IDE (File menu, with a confirmation) and the "differs" notice with it (FR-021, FR-022)
- [x] T024 [US2] The author of commits on a page "Git" of the Settings dialog, with the default of data-model.md (FR-012)
- [x] T025 [US1] Write `etalii.adp.ide.plicea/test/e2e/showcase-clone.mjs` against the stand-in: Atlas opens; the log shows real commits; edit, commit, branch, switch, reload, all kept (SC-004); a second tab sees a commit of the first (FR-024); Push says it sends nothing; with the stand-in blocked, the message and "Try again" (SC-006); a second visit makes no request to the stand-in (SC-003, FR-007)
- [x] T026 [US5] Add to `etalii.adp.ide.plicea/test/e2e/showcase-clone.mjs` and the program's tests a check that the program's pages make no request to a relay, and run the program's suites unchanged (FR-005, SC-007)

**Checkpoint**: `?backend=clone` works against the stand-in in every story.

---

## Phase 5: The published showcase on `clone` (US1, US3, FR-002, FR-003, FR-028)

- [x] T027 Add the published build to `etalii.adp.ide.plicea/build.mjs` (`PLICEA_PUBLISH=1`): `clone` is the default backend, the relay's address is written in, `connect-src` of the pages' policy names it, and the backends that read the bundled examples (memory, browser, slow, loopback, administration) and the example bundles are left out, so no file of `examples/` is in `dist/` (FR-002); a build without `PLICEA_COMMIT` refuses (FR-028)
- [x] T028 [US1] The showcase's administration portal on `clone`: the worker opens `examples/administration` of the clone as the data folder of a program's administration service, pre-signed-in as the showcase is today
- [x] T029 [US1] The New Project wizard on `clone`: the examples offered are those found in the clone's `examples/` (FR-013), made as the program makes them from a folder
- [x] T030 [US1] Run the golden walk (`test/e2e/diff.mjs`) with the published build against the stand-in; add each difference FR-003 allows (git's real state and history, the first load) as lines of `test/golden/allowed.json`, each with its reason; anything else is fixed
- [x] T031 [P] [US3] A test of `etalii.adp.ide.plicea/test/e2e/showcase-clone.mjs` that the splash page, the documentation, sign-in and the projects list make no request to the relay (FR-006, SC-002)
- [x] T032 Add the stand-in tests to the parts of `etalii.adp.ide.plicea/.github/workflows/build.yml` (the published build and `showcase-clone.mjs` in a part of their own if they add more than two minutes to one)

**Checkpoint**: a published build of Plicea is the showcase on a real clone, against the stand-in.

---

## Phase 6: Publication and the live check (FR-028, FR-031)

- [x] T033 In `etalii.adp.ide.plicea.site/.github/workflows/publish.yml`, build Plicea with `PLICEA_PUBLISH=1`, the relay's address and the commit of the checkout
- [x] T034 Add the live check to `etalii.adp.ide.plicea.site/.github/workflows/publish.yml`: after publishing, Chromium opens `https://plicea.net/ide/` through the deployed relay and waits for Atlas's first level; the run fails with the relay's or GitHub's answer otherwise (FR-031)
- [x] T035 [P] Update `etalii.adp.ide.plicea.site`'s documentation page of the showcase: what a visitor's commits are, where they are kept, "Start over"

---

## Phase 7: Records, documents and Peter's Cloudflare steps

- [x] T036 [P] `etalii.adp.ide.plicea/architecture.md`: a section "The showcase on a clone": the worker, the runner, the relay, with a diagram; the tenancy note (review recommendation 9) that the showcase runs one program per browser
- [x] T037 [P] `etalii.adp.ide.plicea/README.md`: the `clone` backend in the table of backends, `relay/`, `PLICEA_COMMIT` and `PLICEA_PUBLISH`, the stand-in
- [x] T038 [P] Amend `etalii.adp/.specify/memory/repositories/etalii.adp.ide.plicea.md` through `/speckit-constitution` (MINOR): the showcase is the program's stores in the browser on a clone of the repository; the relay reads only (principle IV gains the relay's rules)
- [ ] T039 Write `etalii.adp/specs/105-plicea-showcase-from-github/record.md`: each requirement and success criterion traced to its code and test, the rows not available in the browser, the measurements of SC-002 and SC-003 (research R11)
- [x] T040 When T009 has merged: post Peter the Cloudflare steps of quickstart.md ("Deploying the relay"), as a message with the links; once he has done them, re-run the Build and check the relay answers from a browser of his (cloud sessions cannot reach `workers.dev`) *Done: the relay answers at `plicea-git.notion-adp.workers.dev` (Plicea 16) and the clone is live on plicea.net since the first publication ([record.md](record.md), sections 1 and 7); ticked 2026-12-09.*
- [ ] T041 After T040 and T033: the first publication on `clone`; check the live check of T034 passed, and measure SC-003 on plicea.net from Peter's browser or the Build's runner; record it in record.md

---

## Phase 8: Amendment 1, accounts in the showcase (US7, FR-023, FR-032 to FR-038, SC-008)

One pull request into Plicea's `develop`.

- [x] T042 [US7] Write `etalii.adp.ide.plicea/test/unit/showcase-accounts.test.ts` on the worker's showcase in Node (as `clone-showcase.test.ts` runs it): an account is made without a start code and signed in; a second one too; each signs out and in; a wrong password is refused; each sees Atlas; a project one makes is not in the other's list; a reset of a password is refused; no Identity call brings the clone up (R13); a browser with the former visitor's `visitor.json` gives its projects to the first account made (FR-038)
- [x] T043 [US7] Add `in_browser` to `IdentitySnapshot` in `etalii.adp.ide.plicea/src/storage/contract/adp/storage/v1/identity.proto` and the store's `identity.inBrowser`; the workspace's `showcase` option in `src/service/workspace/service.ts` and `src/service/workspace/stores/identity.ts`: no start code, no reset, `in_browser` (R12)
- [x] T044 [US7] In `etalii.adp.ide.plicea/src/client/clone-worker/showcase.ts`: Identity before the clone, the clone at the first other call (R13); no visitor sign-in; the first window of Atlas per account; the takeover of the former visitor (R14); until T042 passes
- [x] T045 [US7] The pages: `src/client/login/login.ts` and `src/client/common/sign-in/forms.tsx` offer creating an account and signing in on `clone`, without the start code field and the reset, with the line that accounts are kept in this browser only (FR-037); `CloneWire.visitor`, `Storage.visitor` and `Link.visitor` go, the Git page of Settings follows `visitsClone()`, and the projects page offers Sign Out (FR-036)
- [x] T046 [US7] Extend `etalii.adp.ide.plicea/test/e2e/showcase-clone.mjs` with the walk of SC-008: two accounts in one browser, each signs out and in, each sees Atlas, a project of one is in its list only, and no request goes anywhere but the pages and the relay; the test that the sign-in page makes no request to the relay stays (FR-006)
- [x] T047 [P] Update `etalii.adp.ide.plicea/docs/` (the showcase's part) and `etalii.adp.ide.plicea.site/docs/` (the showcase page): accounts are made on the sign-in page and kept in this browser only; Start Over removes them too
- [x] T048 Record amendment 1 in `etalii.adp/specs/105-plicea-showcase-from-github/record.md`: FR-032 to FR-038 and SC-008 traced to their code and tests

**Checkpoint**: a person makes an account on plicea.net, signs in and out, and sees Atlas from the clone.

---

## Phase 9: Amendment 2, workspaces in the showcase (US8, FR-039 to FR-047, SC-009)

One pull request into Plicea's `develop`, after Phase 8's.

- [x] T049 [US8] Extend `etalii.adp.ide.plicea/test/unit/clone-showcase.test.ts`: a new account has Examples (Atlas, the example's other projects, Smart Charging Strategy) and Default; a workspace is added, renamed, given a project and deleted; Examples refuses rename, delete and new projects; a second account sees none of the first's workspaces; a project made before amendment 2 shows in Default; a delete without the exact name is refused; `ReadWorkspaceLoss` names a project with no remote, one with commits not pushed and one that is safe
- [x] T050 [US8] Add `ReadWorkspaceLoss` and `DeleteWorkspaceRequest.confirm_name` to `etalii.adp.ide.plicea/src/storage/contract/adp/storage/v1/projects.proto`, the store's calls in `src/storage/stores/projects.ts`, and answers in the in-page server and the administration portal (research R17)
- [x] T051 [US8] In `etalii.adp.ide.plicea/src/client/clone-worker/showcase.ts`: the showcase's data folder in the browser, a user per account and its workspace "Default" made with the account (R15)
- [x] T052 [US8] In `etalii.adp.ide.plicea/src/service/workspace/stores/projects.ts`: the Examples workspace of a program started on a clone, Default for projects outside the data folder, `readWorkspaceLoss`, and the check of `confirm_name` (R16, R17), until T049 passes
- [x] T053 [US8] The pages: `src/client/projects/projects.ts(x)` group by workspace on the showcase, Examples' menu offers neither Rename nor Delete, and the delete dialog lists what is lost for good and enables Delete only once the name is typed; `src/client/login/login.ts` hides the Workspace field where `in_browser` (FR-039)
- [x] T054 [US8] Extend `etalii.adp.ide.plicea/test/e2e/showcase-clone.mjs` with the walk of SC-009
- [x] T055 [P] Update `etalii.adp.ide.plicea/architecture.md` and `etalii.adp.ide.plicea.site/docs/` (the showcase page): workspaces, Examples and Default, deleting
- [x] T056 Record amendment 2 in `etalii.adp/specs/105-plicea-showcase-from-github/record.md`: FR-039 to FR-047 and SC-009 traced to their code and tests

**Checkpoint**: a person on plicea.net works in Examples, Default and workspaces of their own.

---

## Dependencies

- Phase 1 before everything; T003 decides whether Phase 7 gains the tag fallback.
- Phase 2 and Phase 3 can run side by side after Phase 1.
- Phase 4 needs Phases 2 and 3. Phase 5 needs Phase 4. Phase 6 needs Phase 5 and T040.
- T040 needs T009 merged; T041 needs T040 and T033.
- Phase 9 needs Phase 8 merged; T049 before T050 to T053.
- Phase 8 needs Phase 7's code (all merged); T042 before T043 to T045; T047 and T048 after the pull request of T042 to T046 merged.

## Parallel opportunities

T006, T008 (Phase 2); T010, T011 (Phase 3); T016, T020 (Phase 4); T031 (Phase 5); T035 to T038.
