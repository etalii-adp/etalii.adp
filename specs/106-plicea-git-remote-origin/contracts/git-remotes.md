# Contract: Remotes in the Program's Git and the Storage Contract

## Rows of `workspace/git/run.ts`

| Row | git | Checks |
| --- | --- | --- |
| `remotesWithAddresses()` | `git remote -v` | read |
| `remoteAdd(name, address)` | `git remote add <name> <address>` | `ref(name)`, `address(address)`, name not taken |
| `remoteRename(from, to)` | `git remote rename <from> <to>` | `remote(from)`, `ref(to)` |
| `remoteSetUrl(name, address)` | `git remote set-url <name> <address>` | `remote(name)`, `address(address)` |
| `remoteRemove(name)` | `git remote remove <name>` | `remote(name)` |

The browser runner answers each with isomorphic-git and prints git's own output; `remoteRename` and `remoteSetUrl` write `.git/config` with `setConfig`, moving the `branch.<b>.remote` entries on a rename as git does.

## Storage contract (`git.proto`)

- `message Remote { string name = 1; string address = 2; string push_address = 3; repeated string followed_by = 4; }`
- `GitRoot.remotes = 15` (repeated Remote).
- `rpc AddRemote(RemoteRequest) returns (Done)`, `rpc RenameRemote(RenameRemoteRequest) returns (Done)`, `rpc SetRemoteAddress(RemoteRequest) returns (Done)`, `rpc RemoveRemote(RemoteRef) returns (Done)`; each names `project_id` and `root`; a read-only root and the showcase's examples clone are refused (FR-019).
- `PushRequest.define = 4` (optional `Remote`): add it, then push and set the branch to follow it (FR-015).
- `PushRequest.credential = 5` (showcase only, never stored by the call): a token for this push; `remember = 6`.
- `rpc ForgetCredentials(Empty) returns (Done)` (showcase only).
- `CreateProjectRequest.remote = 9` (an address; empty for "Not now").
- `rpc ReadHosting(Empty) returns (Hosting)` or the hosting services in `ProjectWizard` (decided in the tasks; the catalogue already carries the wizard).

No call answers a credential (principle IV).
