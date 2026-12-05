# Contract: What the Program Answers the Administration Portal

Two parts: how the program is started and what it listens with, and the Admin service of the storage contract (`hosts/_experiments/hosted/src/storage/contract/adp/storage/v1/admin.proto`). Every other service the administration portal calls (Catalogue, Projects, Solution, Levels, Content, Status, History, Git, Workbench) is the one the user portal calls, answered for the data folder.

## 1. Starting

```text
node adp-workspace.mjs [folder] [--root <folder>] [--port <number>] [--admin-port <number>] [--no-open]
```

- `--admin-port` names the port of the administration portal. It **MUST** differ from `--port`. Without it the administration portal is on the user portal's port.
- Not set up, the program writes:

  ```text
  ADP workspace
    Set up      http://127.0.0.1:4850/admin/
    Start code  7K4M-2QXD   (asked for when the portal is set up, an account is made or a password is set)
    The user portal opens once the administration portal is set up.
    Stop with Ctrl+C
  ```

  and opens `admin/#code=<start code>`. Started on a project, it says that project in a `Project` line under `Set up`, as it does under `Open` once set up.
- Set up, it writes `Open` with the user portal's address, `Admin` with the administration portal's, the project and the start code, and opens the user portal as today.
- A password, a sign-in and a file's content are never written to its output.
- The one commit the program makes by itself is "Set up the data folder", of the files it wrote when the data folder was made and of what the computer had before, in the administrator's name: `git -c user.name=<name> -c user.email=<name>@administration.invalid -c commit.gpgsign=false commit --quiet -F <file> --only -- <paths>`, a row of the program's table of git like every other. Every later change of the data folder is committed by the administrator in the administration portal.

## 2. Listening

| | User portal | Administration portal |
| --- | --- | --- |
| Pages | Every page but `admin/…` | `admin/…`, and what its pages load |
| Storage | `/storage` | `/admin/storage` |
| Not set up | Every page is `offline/index.html` with status 503; every call is refused with `not-set-up` | The set-up |
| On two ports | `admin/…` and `/admin/storage` are not there | Everything but its own is not there |

Both listen on `127.0.0.1` alone, answer a request only for their own host, and let a WebSocket in only from their own origin. A sign-in of one portal is refused at the other.

## 3. The Admin service

The administrator signs in, signs out and sets a new password through the Identity service of the storage contract, as a user does at the user portal, answered here by the administrator's own account and by nothing of a user's: `Identity.SignIn` takes the administrator's name where a user's takes an email, `Identity.ResetPassword` takes the start code, and `Identity.CreateAccount` is refused with `not-offered`. A call before the administrator signed in is answered only for `Admin.Read`, `Admin.SetUp`, `Identity.Read`, `Identity.SignIn` and `Identity.ResetPassword`.

| Call | Asks | Answers | Refused |
| --- | --- | --- | --- |
| `Read` | | `state` (`set-up`, `folder` or `ready`), the user portal's address, and, to the administrator once signed in or while the portal is not set up, the folder that is offered; signed in, the data folder and why a chosen folder cannot be used | |
| `SetUp` | name, password, start code, folder | a sign-in | `code` (wrong or no start code), `incomplete`, `folder` with why in words, `done` where it is set up already |
| `ChooseFolder` | start code, folder | | as `SetUp`; only in the state `folder` |
| `ReadUsers` | | per user id: last sign-in, open sign-ins, workspaces, repositories | |
| `AddUser` | name, email, password | the new item's id | `incomplete`, `taken` |
| `SetAccount` | user id, and any of name, email, state | | `taken`, `unknown` |
| `SetUserPassword` | user id, password | | `incomplete`, `unknown` |
| `EndSignIns` | user id | how many ended | `unknown` |
| `DeleteUser` | user id, whether its data goes too | | `unknown` |
| `DeleteData` | the id of a workspace, a repository or a former user | | `unknown`, `in-use` where it is a user's last workspace |
| `ReadRepository` | repository id | remotes (name, fetch and push address), what is checked out, last commit (author, date, subject), ahead, behind, changed files, branches; or that the folder holds no repository | `unknown` |
| `CalculateSize` | the id of a repository or a workspace | | `unknown`, `outside` |
| `StopSize` | the same | | |
| `ReadSizes` | | every size that is known | |

`AddUser`, `SetAccount` and `DeleteUser` with the data kept are commands of the data folder's history: they are undone with History's `Undo`, and what they wrote shows as changes of git. `DeleteUser` with the data, `DeleteData` and `SetUserPassword` cannot be undone.

Events: `UsersChanged` (what `ReadUsers` answers, for the users it changed) and `SizeChanged` (one size: its state, how far it is, and the result).

## 4. What is never answered

No answer and no event of the administration portal's storage holds a password, what is kept of one, a sign-in or its hash, a token, a key, or what git keeps to authenticate. An address of a remote is answered without a user name, a password or a token in it. `Content.Read` and `Content.ReadFile` answer the `.adp` files of the data folder and refuse a path below a repository's folder with `outside`.
