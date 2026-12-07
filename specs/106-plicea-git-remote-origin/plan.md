# Implementation Plan: New Projects in Plicea Get a Remote Origin, and a Repository Without One Says So

**Branch**: `claude/project-thread-wzkho7` (etalii.adp); code in `etalii.adp.ide.plicea` on a branch of its own | **Date**: 2026-12-07 | **Spec**: [plicea-git-remote-origin.spec.md](plicea-git-remote-origin.spec.md)

**Input**: Feature specification from `specs/106-plicea-git-remote-origin/plicea-git-remote-origin.spec.md`, approved by Peter on 2026-12-07.

## Summary

Remotes become something Plicea can change, not only read. Four rows join the program's table of git actions (`remote add`, `remote rename`, `remote set-url`, `remote remove`), and the storage contract gains a `Remotes` part of the git snapshot and four calls that use them. The New Project wizard gets a last step, "Repository", that fills in a remote from a hosting service's pattern (GitHub, Azure DevOps, GitLab, Bitbucket, another address) or "Not now", and sets it as `origin` when it makes the project. The status bar shows a warning that stays while any root of the open project has no remote, and pressing it opens **Git › Manage Remotes…**, a dialog that lists, adds, renames, re-addresses and removes remotes. A push from a branch with nowhere to go offers "Define remote" in its own dialog.

In the program everything goes through the computer's git; no credential is touched. In the showcase on a clone, the browser runner answers the same rows with isomorphic-git, and a push of a visitor's own repository goes through the relay to a listed host, with a token the visitor gives for that push and keeps in the browser only when asked. The relay gains a second, separate passage for that, and Plicea's principle IV is amended to allow it.

## Technical Context

**Language/Version**: TypeScript 5 (as Plicea), built with esbuild; the relay on Cloudflare Workers
**Primary Dependencies**: none new. isomorphic-git (already in the clone worker) has `addRemote`, `deleteRemote`, `listRemotes`, `push` with `onAuth`; renaming and changing an address are written to `.git/config` with its `setConfig`
**Storage**: the repository's own `.git/config` for remotes (both forms); for the showcase, the visitor's remembered tokens in IndexedDB of the clone worker's origin, apart from any repository (R5)
**Testing**: `node test/unit/run.mjs` (rows against real git, the browser runner against the same, the relay's push passage against a stand-in that requires a token), `test/e2e/` in Chromium (the wizard step, the warning, Manage Remotes, Define remote, a showcase push to a stand-in through the relay's handler)
**Target Platform**: as Plicea; the relay on Cloudflare Workers
**Project Type**: web pages, a program on a person's computer, a worker in the browser, a Cloudflare Worker
**Performance Goals**: SC-002 (the warning goes within 2 s of a remote being added, also from a terminal)
**Constraints**: principle IV (no shell, nothing a person types as an option to git, no credential answered by any call); the relay keeps nothing and logs no credential; tests never reach a real hosting service
**Scale/Scope**: four rows, four calls, one wizard step, one dialog, one status-bar item, one relay passage, four hosting services

## Constitution Check

*Against etalii.adp's constitution and Plicea's principles (`.specify/memory/repositories/etalii.adp.ide.plicea.md`, 1.1.0).*

| Principle | Check | Result |
| --- | --- | --- |
| Plicea I, One Set of Pages | The wizard step, the dialog and the warning are the same pages on every backend; what differs is the backend (program, clone worker, in-page). The in-page backends keep remotes in their state, so the tests of the walk see them too | Pass |
| Plicea I, tool contract | No tool changes | Pass |
| Plicea II, Example Data Is Data | The hosting services' patterns are data of their own (`hosting.yaml` of the catalogue), not example data; no example changes but Atlas's clone keeps its remote | Pass |
| Plicea III, Specified in etalii.adp | This feature; deviations go to `record.md` | Pass |
| Plicea IV, Safe on a Person's Computer | The four rows go through `workspace/git/run.ts` with `remote()` and a new `address()` check (no option-like value, no password in an address); the program never asks for or keeps a credential. **The relay changes**: a push passage for a visitor's own repository on a listed host, with the visitor's credential passed through and never kept or logged. Principle IV says the relay MUST only read; FR-024 asks for its amendment, done by T001 through `/speckit-constitution` (MINOR, 1.2.0) before any relay code | Pass after T001 |
| Plicea V, Simplicity | No dependency; the dialog follows IntelliJ's single list | Pass |

Re-checked after Phase 1 design: unchanged.

## Project Structure

### Documentation (this feature)

```text
specs/106-plicea-git-remote-origin/
├── plicea-git-remote-origin.spec.md
├── plan.md              # this file
├── research.md          # R1 to R7
├── data-model.md        # remote, hosting service, visitor credential, the warning's state
├── quickstart.md        # trying it in the program and in the showcase against stand-ins
├── contracts/
│   ├── git-remotes.md   # the four rows, the four calls and the snapshot's remotes
│   └── relay-push.md    # the relay's push passage
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code

```text
etalii.adp.ide.plicea/
├── src/storage/contract/adp/storage/v1/git.proto   # Remote, GitRoot.remotes, AddRemote/RenameRemote/SetRemoteAddress/RemoveRemote, PushRequest.define
├── src/storage/contract/adp/storage/v1/projects.proto  # CreateProjectRequest.remote
├── workspace/git/run.ts            # rows remoteAdd, remoteRename, remoteSetUrl, remoteRemove; address() check
├── workspace/git/remotes.ts        # new: reads remotes into the snapshot, the calls
├── workspace/stores/git/           # the calls wired into the git store; the wizard's create sets origin
├── src/backend/backends/common/server/  # the same calls on the in-page state (tests, walk)
├── src/backend/backends/_example/hosting.yaml  # the hosting services' patterns (R2)
├── src/clone-worker/runner.ts      # the four rows; push to a visitor's remote with onAuth
├── src/clone-worker/credentials.ts # new: the visitor's tokens, asked, remembered or forgotten
├── src/wizard/                     # the step "Repository"
├── src/common/ide/remotes.ts(x)    # new: Manage Remotes and Define remote
├── src/common/ide/titlebar.ts      # the warning in the status bar
├── relay/handler.ts                # the push passage (contracts/relay-push.md)
├── relay/wrangler.toml             # HOSTS
└── test/unit, test/e2e             # as Testing says
```

**Structure Decision**: Everything lands in `etalii.adp.ide.plicea`; nothing else changes but Plicea's principles in etalii.adp (T001).

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| The relay carries a visitor's credential to a host | Peter asks that the showcase's new projects may push (C6); a browser cannot reach a hosting service's git endpoints without a relay | Pushing from the browser straight to the service is refused by the services' CORS; registering an OAuth application per service is out of scope (spec, Assumptions) |
