# Research: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

Feature: [plicea-showcase-from-github.spec.md](plicea-showcase-from-github.spec.md). Read against Plicea at `develop` `7550fd3` and Plicea pull request 9 (head of branch `claude/project-thread-emkuk6` on 2026-12-07), on which this feature builds.

## R1. Which git runs in the browser

- **Decision**: `isomorphic-git` (MIT, 1.45.3 on 2026-12-06; about 270 KB minified), with its HTTP client for the browser.
- **Rationale**: it is the one maintained implementation of git in JavaScript that keeps git's own objects and refs (FR-009), clones and fetches over git's smart HTTP protocol with a `corsProxy` and a `depth` (FR-008), and has `statusMatrix`, `commit`, `log`, `branch`, `checkout`, `merge` (with conflicts), `abortMerge`, `cherryPick`, `stash`, `readBlob`, `walk`, `resetIndex`, `listBranches`, `listTags`, `isIgnored`, `findMergeBase`. Its licence (MIT) is compatible with Apache-2.0 (Plicea principle V).
- **Alternatives considered**: `wasm-git` (libgit2 in WebAssembly, GPL-2.0 with linking exception, about 1.5 MB, a file system of Emscripten's own: larger and harder to keep in the browser's database); a git of Plicea's own (a second implementation of git's semantics, refused for the same reason the first review refused one in the program).
- **What it lacks** against the program's table of git actions (`workspace/git/run.ts`, 53 rows): `rebase`, `revert`, `blame`, `merge-tree` (a preview of a merge), `describe`, `worktree`, `clone --bare` and anything that pushes. Lines that differ (`diff`) are computed by the runner from the two blobs, with a line diff of the worker's own written in the unified form `git diff` prints, so the program's reader of differences is unchanged. Each missing row is answered as "not available in the showcase" (FR-004); [contracts/browser-git.md](contracts/browser-git.md) lists every row.

## R2. Run the program's stores in the browser, or teach the in-page server git

- **Decision**: run the program's own service (`workspace/service.ts` and `workspace/stores/`) in a worker of the page, on a file system kept in the browser's database, with a git runner that answers the program's table of git actions with isomorphic-git. The page reaches it through the storage contract's existing wire (`src/storage/backends/common/wire/`), carried over the worker's message port instead of a WebSocket. A new backend, `clone`, starts the worker and speaks to it.
- **Rationale**: FR-001 and FR-004 ask that the showcase obtain a project "in the same way a page of the program obtains a real project" and show git's real state "with the same concepts as the program". The program already has both, behind two seams made for this: `useGitRunner` (one function that runs a row of the table of git actions) and `serveOn(socket)` (the service over any socket). Running it in the browser gives the showcase the program's real behaviour, and makes the second implementation of the storage contract (review finding N5) the in-page server of the tests only, instead of something visitors depend on.
- **Alternatives considered**: replace the in-page server's simulated git (`common/server/git.ts`, 901 lines) and its seed with isomorphic-git and files read from the clone. Smaller at first, but it doubles the git behaviour the review asked to have once, and the showcase would still differ from the program in everything the in-page server simulates.
- **What the program needs of Node, and the browser's answer** (counted in `workspace/`, 13,391 lines):

| Node module | Where | In the browser |
| --- | --- | --- |
| `node:fs/promises` (24 files), `node:fs` types | files of projects, settings, journal | the file system of R3, which has the same promise interface |
| `node:path` (28 files) | everywhere | `path` as POSIX (the browser file system is POSIX) |
| `node:crypto` | `createHash` (`text.ts`, `links.ts`, `accounts.ts`), `randomUUID` (`write.ts`), `scrypt` and `randomBytes` (`accounts.ts`), `createHmac` (`deployment.ts`) | `@noble/hashes` (MIT, by the author of `@noble/secp256k1`, which the page already has) for SHA-256, HMAC and scrypt; `crypto.randomUUID` and `crypto.getRandomValues` |
| `node:os` | `homedir`, `hostname` in `main.ts`, `projects.ts` | fixed values of the showcase |
| `node:fs` `watch` | `watch.ts`, `git/status.ts` | not needed: only the program writes the browser's files, and it tells what it wrote; the watcher is replaced by a watcher that hears the file system's own writes |
| `node:child_process` | `git/run.ts` only | not used: the git runner of R1 replaces it |
| `node:http`, `node:net`, `node:stream`, `ws` | `http.ts`, `main.ts` | not used: the worker serves one socket over its message port |
| `node:zlib` `inflateSync` | `where.ts` (reading a `.git` folder) | `pako`, which isomorphic-git already brings |

  The worker is built from the program's sources with these modules replaced at build time (esbuild `alias`), not with a second copy of the code: what the program does and what the showcase does stay one code (Plicea principle I).
- **Accounts**: the showcase has no sign-in. The worker starts the program with one account of its own, made at the first visit and kept in the browser, which a visitor never sees; no password is asked or kept (FR-023).

## R3. The file system in the browser's database

- **Decision**: `@isomorphic-git/lightning-fs` (MIT, 4.10.5), one file system per site in IndexedDB, holding the clone (`/plicea`), the program's settings folder and its workspace.
- **Rationale**: it is the file system isomorphic-git is made for; it keeps everything in IndexedDB (the "local database" Peter named), survives reloads (FR-020) and is per site. It offers `fs.promises` with the calls the program uses (`readFile`, `writeFile`, `mkdir`, `readdir`, `stat`, `lstat`, `unlink`, `rmdir`, `rename`, `symlink`, `readlink`); `rm` with `recursive` and `cp` are added by a thin layer of the worker.
- **Alternatives considered**: the Origin Private File System (faster for large files, but not yet usable by isomorphic-git without an adapter, and `.git/config` writes are being restricted there, as isomorphic-git's documentation warns); keeping files in memory (loses FR-020).

## R4. Fetching exactly the published version

- **Decision**: the page knows the commit it was published from (R9). The worker clones with `depth: 1` and `singleBranch` at that commit; GitHub serves any commit reachable from a branch by its id over the smart HTTP protocol, and isomorphic-git asks for it when `ref` is an id. A later visit of the same version fetches nothing (FR-007); a visit after a new publication fetches the new commit with `depth: 1` relative to what is held, so only new objects come. The log deepens on demand: when a visitor scrolls the log past the oldest commit held, the worker fetches deeper (an absolute `depth` from the commit shown, see below), page by page (FR-008).
- **Rationale**: a depth-1 clone of Plicea at `7550fd3` is the tree of 9.3 MB, about 2.1 MB compressed, within SC-003's 10 MB. The whole history (451 commits from the move on) is not needed for a first view.
- **To verify first** (task T003): that isomorphic-git fetches a commit by its id from GitHub through the relay. **Fallback**: the `publish` job of Plicea's Build makes a tag `published/<short id>` before it starts plicea.net's Publish, and the page fetches that tag; tags are made by the Build's own token on GitHub, not by a cloud session.
- **Verified (T003, 2026-12-07)**: isomorphic-git 1.45.3 clones a commit that is not the tip of a branch by its id with `depth: 1` in two requests, fetches a newer commit by its id, and deepens the log to a depth counted from the commit shown, through `relay/handler.ts` in front of `git http-backend` (`test/unit/clone-by-commit.test.ts`). GitHub itself hands out such a commit by its id over protocol version 0, the one isomorphic-git speaks (`git -c protocol.version=0 fetch --depth 1 https://github.com/etalii-adp/etalii.adp.ide.plicea.git <id of develop~3>`). The fallback is not needed, and no task was added for it. The log is deepened with an absolute `depth`, not with `relative`: git 2.56's server (GitHub's runners) answers a relative deepening of a history with two shallow ends differently from git 2.43's, and GitHub's own version is not known; an absolute depth was checked against GitHub too.
- **Changed on 2026-12-31** (FR-008, SC-003; Peter's choice "Fetch only the examples" on the decision card "Shall I make plicea.net fetch only the examples on a first visit?"): the repository grew to 8,422 files, of which 1,577 are the examples, so a first visit fetched 53 MB and showed Atlas after 35 seconds on a local copy. The clone is now a partial clone with a sparse checkout, as git has them. A first request brings the published commit with every folder's tree and no file (`filter blob:none`, 0.4 MB), a second one the files of `examples/` by their ids. isomorphic-git speaks protocol version 0 only, which takes no filter and no id of a file, so these two requests are Plicea's own code in protocol version 2 (`src/core/git/browser/repository/part.ts`); GitHub answers both, and the relay passes them on as it is. The commit keeps its published id (FR-009, FR-010). A file outside `examples/` is in the index with git's skip-worktree mark: it is not on the disk, is never a change, and git's own `fsck` finds the clone valid. The clones made for linked components hold the examples alone too. The clone of a returning visitor is brought to the same state with the visitor's own work kept; the pack it already had stays until they start over. A first visit fetches 5 MB and shows Atlas after 7 seconds on the same local copy. The program on a computer uses none of this (FR-005).

## R5. The relay

- **Decision**: a Cloudflare Worker, `relay/` in Plicea's repository, named `plicea-git`, at its `workers.dev` address (a name under `plicea.net` can follow if plicea.net's DNS moves to Cloudflare). Like the Notion add-ons' service, all its logic is in a platform-free `handler.ts` (request and configuration in, response out) and `worker.ts` only binds it.
- **What it passes on** ([contracts/relay.md](contracts/relay.md)): `GET /etalii-adp/etalii.adp.ide.plicea.git/info/refs?service=git-upload-pack` and `POST /etalii-adp/etalii.adp.ide.plicea.git/git-upload-pack`, to `https://github.com` with the same path, and nothing else: no other repository, no `git-receive-pack` (push), no other host, no other method (FR-015). It sends no credential and keeps none (FR-017).
- **Who it answers**: requests whose `Origin` is `https://plicea.net`, the preview addresses of `etalii.adp.ide.plicea.site`, or `http://localhost:<port>` (FR-016); it answers CORS preflights for those only, and adds `Access-Control-Allow-Origin` to GitHub's answer.
- **Its limit**: the Workers rate limiting binding, keyed by the caller's address, 60 requests per minute (a clone is 2 to 3 requests, a deepening of the log 2); beyond it, 429 with a plain reason the page shows (FR-027). A request body over 1 MB (an upload-pack request lists wants and haves, a few KB) is refused.
- **Alternatives considered**: `@isomorphic-git/cors-proxy` as it is (a Node server, allows any host and push by default); `cors.isomorphic-git.org` (a public proxy nobody here runs, with a 4 MB pack limit noted in its documentation); a Cloudflare Pages Function (ties the relay to a Pages site the project does not use).

## R6. Deploying the relay

- **Decision**: a `relay` job in Plicea's Build, on a push to `develop`, runs `wrangler deploy --config relay/wrangler.toml` with the secret `CLOUDFLARE_API_TOKEN` and the account id that the Notion add-ons' service uses, as `etalii.adp.ide.notion`'s `service` job does (FR-018). The relay has no secrets of its own.
- **What Peter does in Cloudflare** (only when the relay is ready to deploy, task T040, the steps in [quickstart.md](quickstart.md)): make an API token with "Workers Scripts: Edit" on the account (or reuse the one the Notion service uses), add it to Plicea's repository as `CLOUDFLARE_API_TOKEN`, and run the Build once; then check that `plicea-git.<subdomain>.workers.dev` answers.
- **Cloud sessions** cannot reach `workers.dev` (the egress proxy refuses it, checked 2026-12-07), so they test against the local stand-in only; the live check runs on GitHub's runners (R10).

## R7. Tabs

- **Decision**: one worker for all tabs of the site: a `SharedWorker` where the browser has one (Chromium, Firefox, Safari 16 and later); elsewhere, each tab runs its own worker, and the tabs elect one with the Web Locks API, the others speaking to it through a `BroadcastChannel`. The program then tells every window what changed, as it does for two windows today (FR-024).
- **Rationale**: two programs on one IndexedDB file system would write over each other; the program is made to be one process serving many windows.

## R8. A new publication over a visitor's work

- **Decision**: the visitor works on a branch of their own, made from the published commit at the first visit (`showcase`), which the IDE shows as the current branch. When a newer published commit is fetched, the worker replays the visitor's commits on it with `cherryPick` one by one onto a new `showcase` branch; uncommitted changes are stashed before and applied after. If a step conflicts, it is undone, the visitor's branch stays where it was, and the page says that the visitor's work differs from the published version and offers to start over (FR-022). Nothing is ever lost without the visitor's yes.
- **Changed on 2026-12-29** (FR-022): the replay above took minutes for a publication a few days newer (3 min 46 s from a version with 4 examples to one with 24, since isomorphic-git writes the whole index again for each file), a browser closed meanwhile left it half done, and one conflict kept the whole clone at its old version. The versions are now compared by the ids of their files: what only one side changed is taken, what both changed is merged, and where that conflicts the file stays the visitor's. The visitor's commits are made again on the new version, the index is written once, and the record says while it is going on. The same update takes 8 seconds in a browser.
- **Alternatives considered**: `merge` of the new commit into the visitor's branch (keeps a merge commit that is not the visitor's own work in their history); discarding local work on a new publication (refused by FR-022).

## R9. How a page knows its published version

- **Decision**: the build writes the commit it is built from into the pages (`PLICEA_COMMIT`, read from `git rev-parse HEAD`, or from `GITHUB_SHA` in a workflow). plicea.site's Publish builds Plicea from a checkout of a commit of `develop`, so that commit is on GitHub. A build that cannot name a commit, or whose working tree differs from it (`git status --porcelain` not empty), writes none, and the `clone` backend then refuses to start with a message; plicea.site's Publish fails on that (FR-028).

## R10. Tests without GitHub and a live check

- **Decision**: a stand-in of GitHub for the tests: `git http-backend` (part of git, which the tests already need) behind a small Node server, serving a bare copy of the test's own repository, reached through the relay's `handler.ts` run in Node. The `clone` backend is pointed at it by the same parameter the collaboration tests use for their relay (`?git-relay=<url>`). The showcase walk (`test/e2e/diff.mjs` against `test/golden/`) runs once with `clone`, allowing the differences of FR-003 as lines of `test/golden/allowed.json`.
- **The live check** (FR-031): a job of plicea.site's Publish, after it published, opens `https://plicea.net/ide/` in Chromium through the deployed relay and waits for Atlas's first level; it fails the run with the relay's or GitHub's answer when it does not show.

## R11. What the published website weighs

- The worker bundle is the program without its server and pages (about 1 MB minified, measured from the program's own bundle: `yaml`, protobuf, `parse5`, the stores, git) plus isomorphic-git and lightning-fs (about 300 KB). The examples it replaces were about 1.8 MB of files, 1.4 MB of which are in pages today. SC-002 asks that the website be smaller by at least the example content; whether the worker's own weight keeps that true is measured at T050, and recorded in `record.md` if not (Plicea principle III).

## R12. Identity in the showcase (amendment 1)

- **Decision**: the workspace takes a `showcase` option. With it, `createAccount` needs no start code (FR-032), `resetPassword` is refused as not offered (FR-037), and `Identity.read` answers `in_browser: true`, from which the sign-in page leaves out the start code field and the reset link and says that accounts are kept in this browser only. Passwords are kept as the program keeps them (scrypt, the program's cost); the visitor's lower cost of FR-023 goes, since a person now types one.
- **Alternatives considered**: a start code shown on the page (a code everybody reads protects nothing); a separate identity store for the showcase (a second implementation of the contract, review finding N5).

## R13. Sign-in fetches nothing (FR-006 with amendment 1)

- **Decision**: the worker makes the program in two steps. The accounts and Identity are served at once, on the browser's file system, without the clone; the clone is brought up, and the project that opens set, at the first call of a connection that is not Identity's. The control port says `preparing` only from then on, so the sign-in page shows no clone state.
- **Alternatives considered**: cloning at the first connection, as before (the sign-in page would fetch the repository, against FR-006).

## R14. The former visitor's work (FR-038)

- **Decision**: the first account created in a browser whose `visitor.json` names a session of the former visitor's account takes that account over with `Accounts.change` and `Accounts.setPasswordOf`: its id stays, so its projects, windows, changelists and settings stay its own without being moved; the old session is signed out and `visitor.json` removed. A browser without `visitor.json` makes new accounts only.
- **Alternatives considered**: moving the visitor's files to a new account's folders (copies every file kept per account, and misses any added later).

## R15. Where the showcase's workspaces live (amendment 2)

- **Decision**: the worker gives the showcase's program a data folder in the browser (`<settings>/data-folder`), with a user per account, as the program on a computer has one (spec 101). Its workspaces, their names and their folders are then spec 101's, served by the calls the projects page already makes; the administration portal's example data folder stays separate.
- **Alternatives considered**: workspaces kept as a list per account in the account's settings (a second implementation of what spec 101 already does, review finding N5).

## R16. Examples and the projects made before (amendment 2)

- **Decision**: "Examples" is listed by the program with the fixed id `examples` for every account of a program that is started on a clone; its projects are those the clone holds. It is never a folder of the data folder, so rename, delete and new projects in it are refused with words. A project whose repository is outside the data folder and is not the clone's is listed in the account's Default, which is how the projects made before amendment 2 (in the browser's `~/git`) keep showing (FR-047); they are not moved.
- **Alternatives considered**: copying the examples into each account's folder (one clone per account, against FR-046); moving earlier projects into Default's folder (moves repositories whose links may name their folder).

## R17. Knowing what a delete loses (amendment 2)

- **Decision**: `ReadWorkspaceLoss` runs, per repository of the workspace, what the Commit tool window and the status bar already read (status, the upstream and how far ahead of it the branch is) and answers each project with one of: safe (all on a remote), no remote, commits not pushed (how many), changes not committed. The delete itself is refused by the program unless `confirm_name` equals the workspace's name, so that the typed confirmation does not rest on the page alone.

