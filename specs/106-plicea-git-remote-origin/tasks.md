# Tasks: New Projects in Plicea Get a Remote Origin

**Input**: [plicea-git-remote-origin.spec.md](plicea-git-remote-origin.spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/)

Paths start with their repository. Each phase lands in `etalii.adp.ide.plicea` in a pull request of its own, merged once every check passed; a task is ticked here only once its pull request is merged.

## Phase 1: Principles

- [ ] T001 Amend `etalii.adp/.specify/memory/repositories/etalii.adp.ide.plicea.md` through `/speckit-constitution` (MINOR, 1.2.0): principle IV lets the relay pass on a visitor's push and fetch of their own repository on a listed host, with the visitor's credential passed through and never kept or logged; Plicea's own repository stays read-only (FR-024)

## Phase 2: Foundation, remotes in the program's git (blocks every story)

- [ ] T002 Add rows `remotesWithAddresses`, `remoteAdd`, `remoteRename`, `remoteSetUrl`, `remoteRemove` and the check `address()` to `etalii.adp.ide.plicea/workspace/git/run.ts` (contracts/git-remotes.md, research R7); unit tests against real git in `test/unit/real-git-remotes.test.ts`, including refused addresses (option-like, newline, password) (FR-016, FR-017)
- [ ] T003 Add `Remote`, `GitRoot.remotes`, `AddRemote`, `RenameRemote`, `SetRemoteAddress`, `RemoveRemote`, `PushRequest.define/credential/remember`, `ForgetCredentials` and `CreateProjectRequest.remote` to `etalii.adp.ide.plicea/src/storage/contract/adp/storage/v1/git.proto` and `projects.proto`; regenerate
- [ ] T004 Write `etalii.adp.ide.plicea/workspace/git/remotes.ts`: remotes read into each root of the snapshot with the refs, only when `.git/config` changed (research R4); the four calls in `workspace/stores/git/`, refused on a read-only root; unit tests in `test/unit/program-remotes.test.ts`
- [ ] T005 [P] The same four calls and `GitRoot.remotes` on the in-page state in `etalii.adp.ide.plicea/src/backend/backends/common/server/` (Atlas's root has `origin`, a project the wizard made has none), so the walk and the page tests see them
- [ ] T006 [P] The four rows in the browser runner `etalii.adp.ide.plicea/src/clone-worker/runner.ts` (isomorphic-git `addRemote`, `deleteRemote`, `listRemotes`, `setConfig` for rename and set-url, moving `branch.*.remote` on a rename); `test/unit/browser-git-remotes.test.ts` compares each with real git's `.git/config`
- [ ] T007 [P] `etalii.adp.ide.plicea/src/backend/backends/_example/hosting.yaml` with the four services of research R2, read by the catalogue into the wizard's data; `test/unit/hosting.test.ts` checks each pattern makes the documented address and a name made of a project's name

## Phase 3: User Story 3, the warning (P1)

- [ ] T008 [US3] The status-bar warning in `etalii.adp.ide.plicea/src/common/ide/titlebar.ts(x)`: shown while a root that is not read-only has no remote, naming the roots, "this computer" or "this browser" by backend; pressing it opens Manage Remotes (or, before T012, the add form) for that root (FR-010, FR-011)
- [ ] T009 [US3] `etalii.adp.ide.plicea/test/e2e/remotes.mjs` (registered in `test:workspace:2`): a project with no remote shows the warning in every view; `git remote add` in a terminal takes it away within two seconds and `git remote remove` brings it back (FR-012, SC-002)

## Phase 4: User Stories 1 and 2, the wizard (P1)

- [ ] T010 [US1] [US2] The step "Repository" in `etalii.adp.ide.plicea/src/wizard/`: the services of `hosting.yaml`, "Another address" and "Not now"; the fields each asks, the name prefilled, the address shown and editable, the link to the service's page for a new repository (and the name to type where its address takes none); where the folder's repository has remotes, it names the one used and asks nothing (FR-001 to FR-008)
- [ ] T011 [US1] `remote` of `CreateProjectRequest` sets `origin` right after `init` in the program's create (`workspace/stores/projects.ts`), in the in-page create and in the clone worker; e2e in `test/e2e/remotes.mjs`: each choice, checked with `git remote -v`; "Not now" leaves none and the warning shows (US1 AS1 to AS4)

## Phase 5: User Story 4, Manage Remotes (P2)

- [ ] T012 [US4] `etalii.adp.ide.plicea/src/common/ide/remotes.ts(x)`: Git › Manage Remotes… lists each remote of the chosen root, adds (with the quick set-up of T010), renames, changes the address and removes, saying first which branches follow a remote that is removed (FR-013, FR-014)
- [ ] T013 [US4] "Define remote" in the push dialog for a branch that follows nothing: defines it through `PushRequest.define`, pushes, and the branch follows it (FR-015)
- [ ] T014 [US4] e2e in `test/e2e/remotes.mjs` against a local bare repository: add `upstream`, fetch shows its branches, rename, change the address, remove; compare `git remote -v` after each; Define remote on a first push (SC-003)

## Phase 6: User Stories 5 and 6, push (P2)

- [ ] T015 [US6] Unit test that a push of a project the wizard made goes through the program's `push`/`pushNew` rows with no credential asked or kept (`test/unit/program-remotes.test.ts`), and a refusal quotes git (FR-022)
- [ ] T016 [US5] The relay's passage for a visitor's own repository in `etalii.adp.ide.plicea/relay/handler.ts` and `relay/wrangler.toml` (`HOSTS`, `MOST_PUSH`), as contracts/relay-push.md says; `test/unit/relay.test.ts` gains: listed host passes, unlisted refused, Plicea's own repository refused on it, only the named headers pass, nothing is logged (FR-023, FR-024)
- [ ] T017 [US5] `etalii.adp.ide.plicea/src/clone-worker/credentials.ts` and push in the runner: a visitor's repository pushes through the relay's passage with `onAuth` from the push's credential; remembered ones in IndexedDB; "Forget credentials" in the Git menu and Start Over remove them; a refusal forgets the token and quotes the service (FR-020, FR-025, FR-026); the examples' clone still refuses push (FR-019)
- [ ] T018 [US5] The push dialog of the showcase asks for the token, with the service's page that makes one and "Remember in this browser" (`src/common/ide/`)
- [ ] T019 [US5] e2e `showcase clone: a new project gets a remote and pushes` in `test/e2e/showcase-clone.mjs`: a stand-in hosting service that requires a token behind the relay's handler; push arrives; a wrong token is refused and nothing is kept; after a reload a not-remembered token is asked again; the examples' clone sends nothing (SC-004, SC-005)

## Phase 7: Documents and record

- [ ] T020 [P] `etalii.adp.ide.plicea/README.md` (rows of the program's table, the warning, Manage Remotes, the showcase's push) and `architecture.md` (the relay's two passages); `relay/README.md`
- [ ] T021 [P] `etalii.adp.ide.plicea.site/docs/` getting-started and IDE pages: a new project's repository, the warning, pushing from the showcase with a token
- [ ] T022 `etalii.adp/specs/106-plicea-git-remote-origin/record.md`: each requirement and success criterion traced to its code and test; deviations

## Dependencies

- T001 before T016. Phase 2 before every later phase. T008 before T012 only for the warning's target. T010 before T011. T012 before T013. T016 before T017, T017 before T019.
- Parallel: T005, T006, T007 after T003; T020, T021.
