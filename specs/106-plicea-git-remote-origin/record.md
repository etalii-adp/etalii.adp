# Record: what was built, traced and found

What task T022 of [tasks.md](tasks.md) asks to be noted. Every path is from `etalii.adp.ide.plicea/` unless it starts with `specs/` or names another repository. The runs named here were made on 7 December 2026 in a cloud container with Node.js 22 and git 2.43, and by the Build workflow on every pull request.

## 1. The pull requests

| Tasks | Pull request | What it brought |
| --- | --- | --- |
| T001 | etalii.adp 1083 | Plicea's principles 1.2.0: the relay may carry a visitor's fetch and push of their own repository to a listed host |
| T002 to T007 | Plicea 30 | The rows of the program's table for remotes, the contract's messages, the remotes in each root of the snapshot, the same calls in the page and in the browser runner, `hosting.yaml` |
| T008 to T011 | Plicea 32 | The status-bar warning, the wizard's step "Repository", `origin` set by the program's create |
| T012 to T020 | Plicea 34 | Manage Remotes, Define remote in the push, the relay's second passage, the showcase's push with the visitor's token, the tests and the documents of the code |
| T021 | plicea.site 9 | The getting-started and IDE pages of plicea.net |
| FR-003, FR-010 (Peter's ask after T022) | Plicea 40 | The wizard keeps the remotes of a repository a project is made in; every repository of a project that goes nowhere, linked ones too, is warned of |

## 2. Each requirement and where it is held

| Requirement | Code | Test |
| --- | --- | --- |
| FR-001, FR-002 | `src/client/wizard/wizard.ts`, `src/client/common/repository.ts(x)` | `test/e2e/remotes.mjs` "the wizard asks where the repository goes" |
| FR-003 | `Projects.ReadRepositoryAt` in `src/service/workspace/stores/projects.ts`, `KeptRemotes` of `src/client/common/repository.tsx`, the wizard's step | `program-remotes.test.ts` "a project made in a repository that goes somewhere…", `test/e2e/remotes.mjs` (wizard) |
| FR-004 | `src/service/workspace/stores/projects.ts` (create), `stores/git/push.ts` | `test/e2e/remotes.mjs` (wizard), `test/unit/program-remotes.test.ts` |
| FR-005, FR-007 | `src/service/backends/_example/hosting.yaml`, `RemoteSetup.service`, `repositoryName` in `src/storage/remotes.ts` | `test/e2e/remotes.mjs` (wizard) |
| FR-006 | `#wz-remote` of `repository.tsx`: the address shown and editable | `test/e2e/remotes.mjs` (wizard) |
| FR-008, FR-009 | `RemoteSetup.newPage` (a link, no API call) | `test/e2e/remotes.mjs` (wizard) |
| FR-010, FR-011, FR-012 | `goingNowhere`, `noRemoteWarning` and `askManageRemotes` in `src/client/common/ide/remotes.ts`, `titlebar.ts`; `GitRoot.repository` and the remotes of linked roots in `src/service/workspace/stores/git/context.ts` | `test/e2e/remotes.mjs` "the status bar warns…" (2 s after a terminal adds a remote) and "a linked repository that goes nowhere…", `real-links.test.ts` |
| FR-013, FR-014 | `src/client/common/ide/remotes.ts(x)`, rows `remoteAdd`, `remoteRename`, `remoteSetUrl`, `remoteRemove` | `test/e2e/remotes.mjs` "Manage Remotes…", `program-remotes.test.ts`, `in-page-remotes.test.ts` |
| FR-015 | `DefineRemote`, `PushRequest.define` | `test/e2e/remotes.mjs` (first push), `program-remotes.test.ts`, `in-page-remotes.test.ts` |
| FR-016 | `address()` of the program, `addressRefusal`; in the showcase `RemoteSetup.check` and `showcaseAddress` of `src/client/clone-worker/runner.ts` | `browser-git-push.test.ts` "the showcase takes only an https address…" |
| FR-017 | The four rows of the program's table; addresses checked before git sees them | `program-remotes.test.ts`, `test/unit/git-run.test.ts` |
| FR-018 | The same calls in the program, the page and the browser runner | the three unit files above and `test/e2e/showcase-clone.mjs` |
| FR-019 | `readOnly` of Manage Remotes and no warning for the examples' clone; the runner refuses a push to it | `test/e2e/run.mjs` "walk on a clone", `browser-git-push.test.ts` |
| FR-020, FR-025 | `src/client/clone-worker/credentials.ts` (memory, or IndexedDB when asked), Git › Forget Credentials, Start Over | `browser-git-push.test.ts` first test, `showcase-clone.mjs` push test |
| FR-021 | Commit as before | `showcase-clone.mjs` push test, `program-remotes.test.ts` |
| FR-022 | No credential in `PushRequest` reaches the program's git | `program-remotes.test.ts` third test, `git-run.test.ts` |
| FR-023, FR-024 | `relay/handler.ts` second passage (`HOSTS`, `MOST_PUSH`), principles 1.2.0 | `test/unit/relay.test.ts` (last five tests) |
| FR-026 | The service's words passed back; commits kept | `program-remotes.test.ts`, `browser-git-push.test.ts` (401) |
| SC-001 | | Not measured with a person; the wizard's step is one choice and one name |
| SC-002 | | `test/e2e/remotes.mjs`, 2 s |
| SC-003 | | `test/e2e/remotes.mjs` and `program-remotes.test.ts`, each step checked with `git remote -v` |
| SC-004 | | `browser-git-push.test.ts` "a push reaches a stand-in of each listed hosting service", `relay.test.ts` "no credential or cookie crosses…", `showcase-clone.mjs` |
| SC-005 | | `walk on a clone` and spec 105's tests, unchanged |

## 3. Deviations from the tasks and the plan

- FR-003 and FR-010's linked repositories were first left out, and built after the record on Peter's ask (Plicea 40).
- A linked repository is read here (spec 096, FR-041): Manage Remotes shows its remotes and says where to define them, and changes nothing of it. A link into the project's own repository goes where the project goes and is not warned of on its own. The warning of a linked repository follows a remote added there in a terminal at the project's next read of git, not within two seconds: nothing watches that repository's configuration.
- The program lives in `src/service/workspace/` and the pages in `src/client/` (Plicea's layout changed during the work); the tasks name the old paths.
- `GitRoot.remotes` is field 16 (15 was taken by `recent`), and the message is named `GitRemote` because `admin.proto` already has a `Remote`.
- The checks of a remote's name and address are shared in `src/storage/remotes.ts` (`remoteNameRefusal`, `addressRefusal`, `repositoryName`, `filled`).
- A new project made by the program has no first commit; a push before a commit fails in git's own words.
- The examples' clone refuses remote rows with `NOT_HERE`.
- Peter's asks during the work: "Not now" shows a warning sign and says "Commits stay local until a remote is defined", the sign in the top-right corner of the choice; each hosting service shows its mark there too (Azure DevOps from Devicon, MIT, the others from Simple Icons, CC0).
