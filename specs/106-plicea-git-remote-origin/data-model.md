# Data Model: Remote Origin for New Projects

## Remote

| Field | Meaning |
| --- | --- |
| name | git's name of the remote (`origin`, `upstream`); a ref name by git's rules |
| address | the fetch address |
| push_address | the push address, only where it differs |
| followed_by | the branches of the repository that follow it, read from `.git/config` |

Kept by git in the repository's `.git/config`, in both forms; Plicea keeps no copy. Read into every `GitRoot` of the git snapshot.

## Hosting service

| Field | Meaning |
| --- | --- |
| id, name | `github`, "GitHub" and so on |
| asks | the fields the set-up asks (owner, organization, project, namespace, workspace, name) |
| address | the pattern of the remote's address (research R2) |
| new_page | the pattern of the service's page for a new repository |
| token_page | the service's page that makes a token (showcase only) |
| username | the user name a token goes with (research R5) |

Data in `hosting.yaml`, read by the catalogue and offered to the wizard and Manage Remotes.

## Visitor credential (showcase only)

| Field | Meaning |
| --- | --- |
| host | the host it is for |
| token | what the visitor gave |
| remembered | whether it outlives the push |

States: given for one push → forgotten after it; or remembered → kept in the clone worker's IndexedDB until "Forget credentials", Start Over, or a refusal by the service.

## The warning

Derived, not kept: shown while the open project has a root that is not read-only and has no remote; names the roots without one.
