# Implementation Plan: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

**Branch**: `claude/project-thread-wzkho7` (etalii.adp); code in `etalii.adp.ide.plicea` and one workflow in `etalii.adp.ide.plicea.site`, each on a branch of its own | **Date**: 2026-12-07 | **Spec**: [plicea-showcase-from-github.spec.md](plicea-showcase-from-github.spec.md)

**Input**: Feature specification from `specs/105-plicea-showcase-from-github/plicea-showcase-from-github.spec.md`, approved by Peter on 2026-12-07.

## Summary

The showcase stops carrying its examples and its simulated git. A new storage backend, `clone`, starts a worker that runs **the program's own service and stores** (`workspace/`) in the browser, on a file system kept in IndexedDB, with a **git runner** that answers the program's table of git actions with isomorphic-git. The worker clones `etalii-adp/etalii.adp.ide.plicea` at the commit the pages were published from, through a **relay**, a Cloudflare Worker in `relay/` that passes on only read requests for that one repository, and keeps the visitor's changes, commits and branches in the browser. The page talks to the worker through the storage contract's existing wire, so no page changes. Published pages default to `clone` and no longer contain `examples/` or the in-page backends that read them; the tests keep the in-page backends and add a local stand-in of GitHub.

## Technical Context

**Language/Version**: TypeScript 5 (as Plicea), built with esbuild; the relay on Cloudflare Workers (`compatibility_date` 2026-12-01)
**Primary Dependencies**: `isomorphic-git` 1.45 (MIT), `@isomorphic-git/lightning-fs` 4.10 (MIT), `@noble/hashes` (MIT), `pako` (MIT, through isomorphic-git); `wrangler` as a development dependency for the relay. All compatible with Apache-2.0 (principle V).
**Storage**: IndexedDB through lightning-fs (research R3), per site
**Testing**: `node test/unit/run.mjs` (the runner against a real `git` on the same repositories, the relay's handler), `test/e2e/` in Chromium against a local stand-in of GitHub (`git http-backend` behind the relay's handler), the golden walk (`test/e2e/diff.mjs`), and a live check after each publication in `etalii.adp.ide.plicea.site`
**Target Platform**: current Chromium, Firefox and Safari (SharedWorker or Web Locks, IndexedDB, module workers); Cloudflare Workers for the relay
**Project Type**: web pages with a worker, plus a Cloudflare Worker
**Performance Goals**: SC-003 (first visit at most 10 MB and Atlas's first level within 10 s at 10 Mbit/s; a later visit within 2 s with nothing fetched), SC-004 (git actions show within 1 s)
**Constraints**: read-only to GitHub (FR-015, FR-019); no credential anywhere (FR-017, FR-023); the program on a person's computer unchanged (FR-005); tests never reach GitHub or the deployed relay (FR-029); cloud sessions cannot reach `workers.dev`
**Scale/Scope**: one repository (Plicea, about 9.3 MB of tree, about 2.1 MB compressed at one commit), four examples, 53 rows of git actions

## Constitution Check

*Against etalii.adp's constitution and Plicea's principles (`.specify/memory/repositories/etalii.adp.ide.plicea.md`, 1.0.1).*

| Principle | Check | Result |
| --- | --- | --- |
| Plicea I, One Set of Pages | The page still asks only the storage contract; `clone` is a backend like `workspace`, and its worker runs the same stores as the program. No page learns where its data is. | Pass |
| Plicea I, tool contract | No tool changes; `checks.mjs` gains rules for the worker's folder (it imports `workspace/` and its own shims, never `src/common/ide/`) | Pass |
| Plicea II, Example Data Is Data | The examples stay files under `examples/`, now read from a clone of the repository; the YAML of `_example/` stays for the in-page backends of the tests | Pass |
| Plicea III, Specified in etalii.adp | This feature; differences found go to `record.md` | Pass |
| Plicea IV, Safe on a Person's Computer | The program on a person's computer is unchanged. In the browser, git is started only through the table of `workspace/git/run.ts`, through `useGitRunner`; no shell exists there. The relay holds and sends no credential. The pages keep their content security policy; `connect-src` gains the relay's address and `worker-src 'self'` covers the worker | Pass |
| Plicea V, Simplicity | Three dependencies, each for a requirement (R1, R3, R2's hashes); the program is reused instead of a second git behaviour | Pass, see Complexity Tracking for the worker's build |
| etalii.adp, One Source of Truth | The git behaviour stays in `workspace/`; the browser runner prints git's own output for each row | Pass |

Re-checked after Phase 1 design: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/105-plicea-showcase-from-github/
├── plicea-showcase-from-github.spec.md
├── plan.md              # this file
├── research.md          # R1 to R11
├── data-model.md        # the browser's file system, the clone record and its states
├── quickstart.md        # running against the stand-in; deploying the relay (Peter's steps)
├── contracts/
│   ├── browser-git.md   # every row of the program's git table in the browser
│   └── relay.md         # what the relay passes on and refuses
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code

```text
etalii.adp.ide.plicea/
├── relay/                              # the Cloudflare Worker (R5, R6)
│   ├── handler.ts                      # platform-free: Request + config -> Response
│   ├── worker.ts                       # binds handler, ALLOWED_ORIGINS and the LIMIT binding
│   ├── wrangler.toml
│   └── README.md
├── src/storage/backends/clone/         # the page side of the new backend
│   ├── index.ts                        # backendFor('clone'): starts or joins the worker, wire over its port
│   ├── port-socket.ts                  # the wire's Socket over a MessagePort
│   └── tabs.ts                         # SharedWorker, or a Web Locks leader with BroadcastChannel (R7)
├── src/clone-worker/                   # the worker (built as a page asset of its own)
│   ├── main.ts                         # makes the file system, the account, the clone; serves the program's service on each port
│   ├── fs.ts                           # lightning-fs with rm -r, cp, and write notices for the watcher
│   ├── runner.ts                       # the browser runner: one function per row of the git table (contracts/browser-git.md)
│   ├── diff.ts                         # unified diff of two blobs
│   ├── published.ts                    # clone, update and replay of the visitor's commits (R4, R8)
│   └── shims/                          # node:path, node:crypto, node:os, node:zlib, node:fs watch for the worker build
├── workspace/                          # unchanged in behaviour; small seams where a Node module is reached directly
│   └── watch.ts, git/status.ts         # the watcher takes a source of change notices (the file system's own in the worker)
├── build.mjs                           # the worker bundle with aliases; PLICEA_COMMIT; the published build without in-page example backends
├── checks.mjs                          # rules for src/clone-worker/ and relay/
├── test/support/git-stand-in.mjs       # git http-backend behind relay/handler.ts (R10)
├── test/unit/relay.test.ts, browser-git.test.ts, clone-published.test.ts
├── test/e2e/showcase-clone.mjs         # the walk on clone, against the stand-in
└── .github/workflows/build.yml         # job relay: wrangler deploy on develop; the stand-in tests in the parts

etalii.adp.ide.plicea.site/
└── .github/workflows/publish.yml       # builds with PLICEA_PUBLISH=1 and the relay address; the live check after publishing (FR-031)
```

**Structure Decision**: the worker's own code lives in `src/clone-worker/` and imports the program from `workspace/`; it is built by `build.mjs` as one module worker beside the pages, loaded only by the `clone` backend (FR-006). The relay is in Plicea's repository so that its contract, its tests and the pages that use it change in one pull request.

## Amendment 1: accounts in the showcase (FR-023, FR-032 to FR-038, SC-008)

The worker stops signing a visitor in by itself. Its program serves Identity as the program on a computer does, with three differences the showcase sets when it makes the workspace (research R12): accounts are made without a start code, a forgotten password is not offered, and Identity says that its accounts are kept in this browser, so the sign-in page says so (FR-037). A connection from a page opens signed in to nothing; the page signs in over it, and keeps the session as it does for the program (`keep` decides whether it outlives the tab, FR-033 and User Story 7 scenario 4).

- **Before the clone** (FR-006): the worker makes the program's accounts and serves Identity as soon as a page connects, without the clone; the clone is brought up at the first call that is not Identity's, which is the projects list or the IDE (research R13). The sign-in page therefore fetches nothing of the repository.
- **The former visitor** (FR-038): an account made in a browser whose `visitor.json` names the former visitor's account takes that account over: it gets the new name, email address and password, so its projects, windows and settings stay where they are; `visitor.json` is removed after (research R14). Later accounts are made as new ones.
- **Per account** (FR-035): projects, windows, changelists and settings already are per account in the program; the first window of the project that opens (`firstWindow`) is written for each account when it first opens Atlas, not once for the visitor.
- **The pages**: `login.ts` no longer leads a showcase visit straight to the projects list, and offers creating an account as on a computer, without the start code field; `CloneWire.visitor` and `Storage.visitor` go, and what they decided goes by `visitsClone()` (the Git page of Settings, FR-012) or by whether somebody is signed in (sign out, FR-036).
- **Unchanged**: the administration portal (signed in, on the example data folder), Start Over (FR-021; it now removes every account too, since the settings folder goes with it), the relay and the clone.

Source files touched: `src/client/clone-worker/showcase.ts`, `src/service/workspace/service.ts` (the showcase's options), `src/service/workspace/stores/identity.ts`, `src/storage/contract/adp/storage/v1/identity.proto` (`IdentitySnapshot.in_browser`), `src/storage/stores/identity.ts`, `src/service/backends/clone/index.ts`, `src/storage/index.ts`, `src/storage/link.ts`, `src/storage/backend.ts`, `src/client/login/login.ts`, `src/client/common/sign-in/forms.tsx`, `src/client/projects/projects.ts(x)`, `src/client/common/ide/settings.ts`; tests `test/unit/showcase-accounts.test.ts`, `test/e2e/showcase-clone.mjs`.

## Amendment 2: workspaces in the showcase (FR-039 to FR-047, SC-009)

The showcase's program gets a data folder of its own in the browser, so that the workspaces of spec 101 (a person's folders in the data folder, listed, made, renamed and deleted by `Projects.*Workspace`) serve the showcase as they serve the program with a data folder (research R15). The administration portal keeps its own example data folder, as before.

- **Default** (FR-042): the first workspace of every user of the showcase's data folder is made with the name "Default" when the account is made; the wizard and Clone Repository put what they make there unless another workspace is chosen, as they already do with the first workspace.
- **Examples** (FR-041, FR-046): not a folder of the data folder but the browser clone. The program lists, for every account, a workspace `examples` named "Examples", whose projects are the project the showcase is started on (Atlas Platform with its linked components), the example's other projects, and Smart Charging Strategy, each from the clone. It is refused as a target of rename, delete and of new projects (research R16).
- **Projects made before** (FR-047): a project of an account whose repository lies outside the data folder, except the clone's, is shown in that account's Default (research R16).
- **Deleting** (FR-044): a new call `Projects.ReadWorkspaceLoss` answers, per project of a workspace, whether its work is all on a remote (no changes, no commits ahead of its upstream, an upstream at all); `DeleteWorkspaceRequest` gains `confirm_name`, which the program compares with the workspace's name and refuses otherwise. The page's dialog lists the projects whose work is lost for good, says so in plain words, and enables Delete only once the exact name is typed (research R17).
- **Sign-in** (FR-039): with `in_browser`, the sign-in page hides its Workspace field.
- **Per account** (FR-045): the data folder holds a user per account, as spec 101 does; nothing of one user's folders is listed for another (spec 101 FR-018, `confined`).

Source files touched: `src/client/clone-worker/showcase.ts` (the data folder, Default at account creation), `src/service/workspace/stores/projects.ts` (Examples, Default for earlier projects, `readWorkspaceLoss`, `confirm_name`), `src/storage/contract/adp/storage/v1/projects.proto`, `src/storage/stores/projects.ts`, `src/client/projects/projects.ts(x)` (the delete dialog, Examples' menu), `src/client/login/login.ts`; tests in `test/unit/clone-showcase.test.ts` and `test/e2e/showcase-clone.mjs`.

## Delivery

Each phase of `tasks.md` is one pull request into Plicea's `develop` (and one into `etalii.adp.ide.plicea.site` for its workflow), merged with a merge commit once every check of its Build passed, since Plicea's `develop` has no required checks. Tasks are ticked here in the pull request after the one they merged in. Plicea pull request 9 merges first; this plan builds on its `_example/load.ts` and dynamic backend imports.

## Complexity Tracking

| Choice | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| The program's stores in a browser worker, with shims for five Node modules | FR-001 and FR-004: the showcase gets a project and its git as the program does | Teaching the in-page server git keeps two implementations of the storage contract and of git behaviour (review finding N5) |
| SharedWorker with a Web Locks fallback | FR-024 and one writer of the browser's file system | One worker per tab writes over another tab's files |
| A relay of the project's own | A page cannot call GitHub's git service (no CORS); FR-014 to FR-017 | A public proxy is run by nobody here and allows any host |
