# Record: what was built, shown and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `etalii.adp.ide.plicea/` unless it starts with `specs/`. Runs named here were made on 7 December 2026 in a cloud container with Node.js 22 and git 2.43, and by the Build workflow on every pull request.

## 1. The pull requests

| Phase | Pull request | What it brought |
| --- | --- | --- |
| 1, 2 | Plicea 15 | The relay (`relay/`), the stand-in of GitHub (`test/support/git-stand-in.mjs`), cloning by a commit's id, the rules of `checks.mjs`, the Build job `relay` |
| 3 | Plicea 16 | git in the browser: `src/clone-worker/fs.ts`, `diff.ts`, `runner.ts` and their tests; the relay deployed at `plicea-git.notion-adp.workers.dev` |
| 4 | Plicea 22 | The clone backend (`src/backend/backends/clone/`, moved there from `src/storage/backends/clone/` by develop's new layout), the shared worker `src/clone-worker/`, the messages, Start over, the author of commits, the showcase tests `test/e2e/showcase-clone.mjs` |
| 5, 7 | Plicea 26 | The published build without examples, the wizard's examples and the administration portal from the clone (`src/clone-worker/examples.ts`, `administration.ts`), the visitor's first window, the published build's showcase tests in CI; architecture.md and README (T036, T037) |
| 5 | Plicea 27 | The walk on a clone (T030); the reason of a failed clone names the error |
| 6 | plicea.site 6, 7, 8 | The published build, the live check after each publication, the documentation (T033 to T035) |

## 2. The program's real-git tests with git in the browser (T015)

`node test/unit/run.mjs --browser-git` runs every `test/unit/real-git*.test.ts` with the browser runner of `src/clone-worker/runner.ts` in the place of git. 22 of 30 pass. The 8 that cannot pass in the browser, all in `test/unit/real-git.test.ts`, each with the row it needs:

| Test | Row | Why it cannot pass |
| --- | --- | --- |
| a folder in no repository, and a repository with no commit yet, are a project all the same | `init` | The showcase makes no repository: it clones the published one (not available) |
| a file that is gone, one that has another name and one that was added are committed as that; a hook that refuses is quoted | `commit` with a hook | The browser runs no hook; the rest of the commit passes in `test/unit/browser-git-writes.test.ts` |
| an update fetches and then merges or rebases, with local changes set aside on the shelf and put back, and says what came in | `fetch` of a local folder, `rebase` | The only remote is the published repository through the relay; rebase is not available |
| an update that meets a conflict says so and keeps the local changes on the shelf, and one git refuses leaves everything as it was | `fetch` of a local folder | As above |
| where there is nothing to update from, an update and a fetch say what is missing | `fetch` with no remote | The browser's fetch with no remote answers nothing instead of git's words |
| a push says what goes out before it goes, sends it, makes a new branch on the remote, and writes over only with a lease | `push`, `pushNew` | Refused: the showcase sends nothing to GitHub (FR-019) |
| a commit that is asked to push as well commits and then pushes, and a first push makes the branch on a remote that has none | `push`, `pushNew` | As above |
| a branch is merged and rebased with the changes set aside, stops at a conflict, and is compared with what is checked out | `rebase`, `mergePreview` | Not available; merge itself passes in `test/unit/browser-git-writes.test.ts` |

Rows the browser refuses as not available: `init`, `rebase`, `rebaseGoing`, `revert`, `revertGoing`, `blame`, `mergePreview`, `worktree`, `cloneBare`. `push` and `pushNew` are refused and send nothing.

## 3. Found on the way

- GitHub hands out a commit that is no branch's tip by its id over protocol v0, so no tag per publication is needed (research R4).
- A clone deepened relatively (`relative: true`) answers differently on git 2.43 and 2.56; the log deepens to an absolute depth counted from the commit shown.
- isomorphic-git's `isIgnored` drops the `/` of a folder, so a pattern such as `build/` did not match the folder `build`. The runner reads `.gitignore` with the package `ignore` itself.
- The row `checkIgnore` of `workspace/git/run.ts` fails with real git (`GIT_LITERAL_PATHSPECS` makes a pattern literal) but no reader uses it.
- Commits in the cloud container are signed by default; tests that compare hashes of git and the runner set `commit.gpgsign=false`.
- git 2.56 (the Build workflow's) ends a time in UTC in `%aI` with `Z`, git 2.43 with `+00:00`. The runner prints `Z` unless told otherwise; its tests ask the computer's git which (`test/unit/git-utc.ts`).

## 4. Where phase 4 differs from the tasks

- The clone's branch is `develop`, the branch the published commit is on, not a branch of its own.
- Where a browser has no SharedWorker (or no Web Locks), each tab runs the worker itself; a Web Lock makes sure only one tab writes at a time.
- Links of the example (other repositories of a component) are opened as worktrees of the one clone rather than as clones of their own.
- "Sign out" is hidden on the clone: the visitor has no account to leave.
- The author of commits is set through the program's `commitsAs`, which the Git page of the Settings dialog writes.
- The start page's test (no example and no backend in the first page) reads the scripts' source maps instead of counting chunks, since chunk names changed with the build.

## 5. Phase 5

- On its first push, CI's `program 2` failed once in `test/e2e/maps.mjs`: a layer whose data had been broken on disk still drew its 12 features 3 s after the Problems named the file. The test passed locally on the same commit and on CI's next run. Nothing in phase 5 touches the maps, so it is recorded as a race in that test to watch, not fixed here.
- The administration portal on the clone copies `examples/administration/` into a repository of its own in the browser, with one commit naming the published commit, since the data folder is a repository by its contract (spec 101).

## 6. The golden walk on a clone (T030)

The task asked for the golden walk compared field by field with the stable trace, the differences explained in `allowed.json`. On the clone that comparison differs in 206 of 211 steps (2768 differences), because the clone draws what the program draws (its Problems, its tabs, its titles and git's real state), not what the in-page server draws. The test (`test/e2e/run.mjs`, "walk on a clone") therefore holds which steps work: every step but the 27 of `test/golden/clone-refused.json` must, and those must fail, each with its reason. Peter accepted these 27 on 2026-12-07 (card "Accept, record as allowed"): editing of models, ontologies and pipelines is read-only as in the program, links have no tags of their own, push and update send nothing, there is no sign-out, and git's state is real rather than simulated.

## 7. The first publication (T041)

- The first publication on the clone failed its live check: the pages named the website repository's commit, since a workflow step cannot set `GITHUB_SHA` and the build preferred it. The page said only that the repository could not be reached; the reason now names the error (Plicea 27), here `CommitNotFetchedError`. plicea.site 8 builds with `GITHUB_SHA` unset, and the next publication's live check passed: plicea.net/ide/ shows Atlas Platform from the clone. Peter chose to keep the clone live while it was fixed.
- On Plicea 27's first run, the published build's "showcase clone: the administration portal" test failed once (no file to commit 5 s after a lock-out) and passed on the re-run; recorded as a race to watch.
- SC-003 (first visit within 10 s at 10 Mbit/s, at most 10 MB) is not measured yet.

## 8. Amendment 1: accounts in the browser (T042 to T048)

Plicea 46 (a page of a newer version takes the shared worker over, so an older one no longer holds the storage) and Plicea 49 (accounts) brought it; the documentation came with Plicea 52 and plicea.site 10.

| Requirement | Code | Shown by |
| --- | --- | --- |
| FR-032 Create an account and sign in, no start code | `src/client/login/login.ts` (Create Account with a second password, no start code), `src/service/workspace/stores/identity.ts` (`inBrowser`: no start code) | `test/unit/clone-showcase.test.ts` "two accounts of one browser…"; `test/e2e/showcase-clone.mjs` "the splash, offline and sign-in pages ask nothing of the repository, and an account is made without a start code" |
| FR-033 Accounts kept in the browser only | `src/client/clone-worker/showcase.ts` (the program's identity store on the browser's file system) | the same unit test, a reload of the pages in the e2e test |
| FR-034 Every account sees the examples | `showcase.ts` `cloneFor(account)` (first window of Atlas per account) | unit "two accounts…" (each sees Atlas); e2e "two accounts of one browser sign up, out and in…" |
| FR-035 One clone for the browser | `showcase.ts` (one clone, author per account through `commitsAs`) | unit "Atlas opens from the clone…" |
| FR-036 Sign out | `src/client/common/sign-in/` and the projects page offer Sign Out except on the clone's administration portal; `Storage.visitor` removed | e2e "two accounts…"; `test/golden/clone-refused.json` no longer refuses sign out |
| FR-037 No reset, said on the page | `identity.ts` refuses a reset where `inBrowser`; `#lg-in-browser` on the sign-in page; Start Over removes accounts (`showcase.ts` `fresh()`) | unit "two accounts…" (reset refused); e2e sign-in test |
| FR-038 The former visitor's work | `showcase.ts` `adopted()` | unit "the first account made where the former visitor worked takes the visitor's projects over" |
| SC-008 | | e2e "two accounts of one browser sign up, out and in, each sees Atlas, and a project of one is in its list only" |

Where it differs from the tasks:

- T042's tests went into `test/unit/clone-showcase.test.ts`, beside the showcase's other tests, not into a file of their own.
- Identity is answered before the clone (R13) by a hook of `attach` that brings the clone up before any other call; a clone that fails is refused with the code `clone-failed`, which the page shows as GitHub out of reach rather than a broken connection.
- After signing up or in on the showcase the page goes to the IDE, as the visitor did before, not to the projects page.
- The administration portal of the clone keeps its pre-signed-in administrator and shows no Sign Out.
- On Plicea 49's CI, `test/e2e/scribbles.mjs` "line:" failed once and passed on the re-run of the failed job; nothing in the amendment touches Scribbles.

## 9. Amendment 2: workspaces in the showcase (T049 to T056)

Plicea 52 and plicea.site 10 brought it.

| Requirement | Code | Shown by |
| --- | --- | --- |
| FR-039 No workspace on sign-in | `src/client/login/login.ts` hides the Workspace field where `in_browser` | e2e "a new account has Examples and Default…" |
| FR-040 Projects grouped by workspace | `src/client/projects/projects.ts(x)` on the workspaces the program lists with a data folder | the same e2e test |
| FR-041 Examples | `src/service/workspace/stores/projects.ts` (`examples` workspace, listed first; `withExamples`), `src/client/clone-worker/main.ts` (`examples`), `src/service/backends/clone/index.ts` (the example's other projects in Examples) | unit "every account has Examples and Default…"; walk on a clone |
| FR-042 Default | `showcase.ts` makes the browser's data folder with a user and its workspace Default per account (R15); `projects.makesIn` for the wizard and Clone Repository | unit and e2e as above; e2e wizard test (copies made in Default) |
| FR-043 Add and rename, unique names, not Examples | `projects.ts` refuses the `examples` id; the menu of Examples offers neither (`projects.tsx` `fixed()`) | unit (Research renamed Lab; Examples refused) |
| FR-044 Delete with the name typed, the loss named | `ReadWorkspaceLoss`, `DeleteWorkspaceRequest.confirm_name` (`projects.proto`), `lossOf()` in `projects.ts`; the dialog's "Delete for Good" waits for the name | unit (confirm refused "Type Lab…", loss "no remote", Default refused while the only one); e2e |
| FR-045 Per account | the data folder's users (spec 101) | unit (another account sees no Lab) |
| FR-046 One clone for Examples | Examples lists the clone's projects for every account | unit "Atlas opens from the clone…" |
| FR-047 Earlier projects in Default | `projects.ts` `workspaceIdOf`: a project outside the data folder is in Default | unit "the first account made where the former visitor worked…" (its project is in Default) |
| SC-009 | | e2e "a new account has Examples and Default, and adds, renames and deletes a workspace of its own, a delete naming what is lost for good" |

Found on the way:

- With a data folder, the settings of a user dropped every value that is an object; `src/service/workspace/admin/users.ts` now keeps Settings' values as `values.<key>`, so the author of commits is kept.
- A copy of an example made by the wizard is now named "Smart Charging Strategy 2", since Examples already holds "Smart Charging Strategy".
