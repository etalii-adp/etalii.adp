# Quickstart: Trying the Administration Portal

How each user story is tried by hand once its step has merged. The paths are in `hosts/_experiments/hosted/`. The commands are PowerShell on Windows; they are the same in a shell on macOS and Linux.

## Before

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm install
npm run check
```

To try the first start again, give the program folders of its own, so that the accounts of the computer stay as they are:

```powershell
$env:LOCALAPPDATA = "$env:TEMP\adp-try\local"
$env:APPDATA = "$env:TEMP\adp-try\roaming"
```

## 1. The first start (user story 1)

```powershell
npm run workspace -- examples/atlas-platform
```

- The console says `Set up` with the address of `admin/` and the start code, and the browser opens the set-up with the code filled in.
- In a second tab, open the address without `admin/`: one page says the portal is not set up yet.
- Fill in a name, a password twice and leave the folder that is offered. "Set up" opens the administration portal, and the second tab opens the sign-in of the user portal after a reload.
- Stop the program with Ctrl+C and start it again: the console says `Open` and `Admin`, and `admin/` asks for the name and the password.

## 2. Two ports (user story 5)

```powershell
npm run workspace -- examples/atlas-platform --port 4850 --admin-port 4851
```

- `http://127.0.0.1:4851/admin/` is the administration portal; `http://127.0.0.1:4850/admin/` is no page.

## 3. Users (user story 2)

- Make two accounts at the user portal ("Create your account"), sign in with one in a second browser.
- In the administration portal, open "Users": both show. Lock the signed-in one out: its window goes to the sign-in, and signing in says the account is locked out. Unlock it.
- "New User…" in the Toolbox of "Users"; "Set Password…" and "Delete…" in the menu of a user.

## 4. One user (user story 3)

- As a user, "Clone Repository" into the workspace "Default".
- In the administration portal, open the user, the workspace and the repository: the remotes, the branch, the last commit. "Calculate Size" on the repository and on the workspace.

## 5. Files and commits (user story 4)

- Switch "Users" to File System in its menu (View As): the folders of the data folder.
- Lock a user out: the Commit tool window lists the user's `.adp`. Commit, and see the commit in the Git tool window.
- In a terminal: `git -C <data folder> log --oneline` and `git -C <data folder> ls-files`.

## 6. The showcase (user story 6)

```powershell
npm start
```

- `http://localhost:8080/admin/` opens the administration portal on the example, with no set-up and no sign-in.

## The checks

```powershell
npm run check
npm test
```
