# Research: Remote Origin for New Projects

## R1. How IntelliJ and Rebased manage remotes

Decision: one dialog, **Git › Manage Remotes…**, listing each remote's name and address, with add, edit (name and address in one form) and remove; and a "Define remote" link inside the push dialog when the branch has nowhere to go.
Rationale: Peter names IntelliJ and Rebased as the model; in Rebased (`plugins/git4idea/src/git4idea/remote/GitConfigureRemotesDialog.kt`, `GitDefineRemoteDialog.kt`) a change is `git remote add`, `git remote rename` plus `git remote set-url`, and `git remote remove`, each as its own git start, and the dialog reads remotes again after each.
Alternatives: a settings page per project (rejected: remotes belong to a repository, and a project may have several roots).

## R2. The hosting services' addresses

Decision: patterns kept as data (`hosting.yaml`):

| Service | Asks | Remote address | Page for a new repository |
| --- | --- | --- | --- |
| GitHub | owner, name | `https://github.com/{owner}/{name}.git` | `https://github.com/new?name={name}&owner={owner}` |
| Azure DevOps | organization, project, name | `https://dev.azure.com/{organization}/{project}/_git/{name}` | `https://dev.azure.com/{organization}/{project}/_git` (the name is shown to type, US2 AS2) |
| GitLab | namespace, name | `https://gitlab.com/{namespace}/{name}.git` | `https://gitlab.com/projects/new#blank_project` (the name is shown to type) |
| Bitbucket | workspace, name | `https://bitbucket.org/{workspace}/{name}.git` | `https://bitbucket.org/repo/create?workspace={workspace}` (the name is shown to type) |

A name is made of the project's name by keeping letters, digits, `-`, `_` and `.`, with spaces as `-` (each service accepts that set).
Rationale: no API, no account (FR-009); the addresses are those each service documents for HTTPS clones.

## R3. Where the wizard asks

Decision: a last step "Repository" after "Name and location". `CreateProjectRequest` gains `remote` (an address or empty); the backend runs `remoteAdd origin <address>` right after `init`, so `origin` exists before the first commit; the branch follows it on its first push (`pushNew`, already `--set-upstream`). Where the folder is in a repository with remotes, the step shows them and sends nothing (FR-003).

## R4. When the warning shows

Decision: the git snapshot already carries every root; each `GitRoot` gains its remotes. The page shows the warning while any root that is not read-only has none. The program reads remotes with `git remote -v` in the same read as the refs, only when `.git/config` changed (the `Kept` reading of spec 096's git starts: `config` is already one of the files whose change makes refs be read again), so the warning costs no extra git start and follows a change in a terminal within the watcher's time (SC-002).

## R5. The visitor's token in the showcase

Decision: asked in the push dialog (a password field, with the service's page that makes a token, and "Remember in this browser"); kept, when asked, in IndexedDB of the clone worker under the host's name, never in a repository or `.git/config`; "Forget credentials" (Git menu) and File › Start Over remove them. isomorphic-git's `push` takes it through `onAuth` as `{ username: 'x-access-token' | per service, password: token }`; a refusal (`onAuthFailure`) forgets it and says so in the service's words (FR-026).
Usernames: GitHub `x-access-token`, Azure DevOps any non-empty name, GitLab `oauth2`, Bitbucket `x-token-auth`.

## R6. The relay's push passage

Decision: a second passage, `/{host}/{path}.git/info/refs?service=git-receive-pack|git-upload-pack` and `/{host}/{path}.git/git-receive-pack|git-upload-pack`, only for hosts in `HOSTS` (github.com, dev.azure.com, gitlab.com, bitbucket.org), only for Plicea's origins, under the same per-caller limit, with the `Authorization` header passed on and nothing else of the visitor's; no body or header is logged. The existing passage for Plicea's repository stays as it is, read-only and without credentials. Upload-pack on the second passage lets a visitor fetch their own remote (US4 AS1). Details in contracts/relay-push.md.
Alternatives: one generic proxy (rejected: any host would be reachable); pushing with an OAuth app (rejected, out of scope).

## R7. Addresses the forms take

Decision: `address()` in `workspace/git/run.ts` accepts `https://host/path`, and in the program also `ssh://`, `git@host:path` and an absolute local path; it refuses a value that starts with `-`, holds a newline, or holds a password (`https://user:secret@…`). The showcase accepts only `https://` on a listed host, since nothing else can pass the relay.
