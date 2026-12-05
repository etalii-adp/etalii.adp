# Data Model: An Administration Portal of the Solution IDE Concept

What the things are, where each is kept, and what may change them. The form of the files is [contracts/data-folder.md](contracts/data-folder.md).

## Administrator

| Field | Holds | Kept in |
| --- | --- | --- |
| name | What the administrator signs in with | `admin/accounts.yaml`, system data folder |
| what is kept of the password | scrypt, salt and parameters, as for a user | the same |
| sign-ins | SHA-256 of each kept sign-in | `admin/sessions.yaml`, system data folder |

One per program. Made by the set-up, with the start code. Its password is set anew with the start code. Never in the data folder, never among the users.

## Program settings

| Field | Holds | Kept in |
| --- | --- | --- |
| dataFolder | The folder the administrator chose, as the computer names it | `admin.yaml`, system data folder |

The program is **set up** when an administrator exists and `dataFolder` names a data folder that can be read and written. Until then the user portal is offline.

## Data folder

A project in the form of `project-format.md` whose root is of kind `adp/admin-portal`, and a git repository. Holds `users/` and, once a user was deleted with its data kept, `former/`.

## User (`adp/admin-user`)

| Field | Holds | Kept in |
| --- | --- | --- |
| id | A ShortGuid that stays; the account's id | the user's `.adp` |
| name | The person's name | the user's `.adp` |
| account.email | What the user signs in with; one user per email, whatever its case | the user's `.adp` |
| account.state | `active` or `locked`; a user under `former/` is neither and cannot sign in | the user's `.adp` |
| account.created | When the account was made | the user's `.adp` |
| settings | The user's settings that belong to no project | the user's `.adp` |
| what is kept of the password | As for the administrator | `accounts.yaml`, system data folder |
| lastSignIn, openSignIns | When it last signed in, how many sign-ins are open | memory and `sessions.yaml`; `seen.yaml` in the system data folder for the last sign-in |

States: made (`active`) → `locked` ⇄ `active`; deleted with its data kept (its folder under `former/`, no account); deleted with its data (gone).

A user has at least one workspace. Its folder's name is made of its name when it is made and stays when the name changes.

## Workspace (`adp/admin-workspace`)

| Field | Holds | Kept in |
| --- | --- | --- |
| id, name | An id that stays, and the name the user gave | the workspace's `.adp` |
| repositories | Its children | its `.adp`, and the repository files beside it |

Made with the user ("Default"), and by the user at the user portal. Renamed and deleted by its user; deleted by the administrator.

## Repository (`adp/admin-repository`)

| Field | Holds | Kept in |
| --- | --- | --- |
| id, name | An id that stays, and the name of its folder when it was added | `<name>.adp` in the workspace |
| folder | The name of the clone's folder in the workspace | the same |
| outside | In place of `folder`: the path of a clone outside the data folder (R8) | the same |
| added | When it was added | the same |
| git details | Remotes, what is checked out, the last commit, ahead and behind, changed files, branches | not kept: asked of git when shown |
| size | Bytes on disk, files, when counted | memory, until the program stops |

Made when a user clones or makes a project in a workspace, or when the program finds a folder with a `.git` in a workspace that no file names. Deleted by its user (the project's "Delete") or the administrator.

## Size

`{ bytes, files, at, state }` with state `counting`, `done` or `stopped`, and while counting how far it is. By the id of a repository or a workspace. Never in a file.

## Administration kinds

| Kind | Is | Kept as | Opens as |
| --- | --- | --- | --- |
| `adp/admin-portal` | The root | Level | Table of what it holds; Text |
| `adp/admin-users` | "Users", "Without a user" | Level | Table of users; Text |
| `adp/admin-user` | A user | Level | Form of the account; Table of workspaces; Text |
| `adp/admin-workspace` | A workspace | Level | Table of repositories; Text |
| `adp/admin-repository` | A repository | One file `<name>.adp` | Form of the git details and the size; Text |
