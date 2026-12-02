# Quickstart: checking real files and real git in the solution IDE concept

How to see that the feature works, end to end, once its tasks are done. Each scenario names the success criteria it shows. The commands are for PowerShell on Windows, in a clone of etalii.adp at `C:\git\adp\etalii.adp`; on macOS and Linux only the paths differ. The forms and the calls are in [contracts/](contracts/) and are not repeated here.

## What is needed

- Node.js 22 or newer, and git 2.38 or newer, on the `PATH`.
- A clone of etalii.adp.

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm ci
npm run check
```

## 1. The showcase is what it was (SC-001, SC-002)

```powershell
npm test
node test/e2e/record.mjs dist test/out/after.json
node test/e2e/diff.mjs test/golden/stable.json.br test/out/after.json
```

- `npm test` passes: the unit tests and the walk of the pages on every backend.
- `diff.mjs` reports no difference but the ones the plan lists: the commits and branches of the git views, what the Properties say of the four linked components, and the text of an `.adp` or `.user.adp` file.
- `git status` shows that the build wrote nothing into `examples/`.

## 2. The Atlas example opens from a clone (SC-003, SC-011)

```powershell
npm run workspace -- examples\atlas-platform
```

- The browser opens. On a computer that never ran it, the sign-in page asks to make an account; the start code is already filled in.
- After signing in, Atlas Platform is open with its hierarchy, each item under the name, kind and icon the showcase gives it.
- A document opens as text. A level opens as its canvas, with its layout and notes.
- `git status` in the clone shows no change: opening wrote nothing.
- A stopwatch from `npm run workspace` to the open project, account included, stays under five minutes.

## 3. A change outside the IDE shows (SC-006)

With the project open and `data` expanded, in a second terminal:

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted\examples\atlas-platform\data
Set-Content -Path scratch.sql -Value "select 1;"
Rename-Item scratch.sql scratch-2.sql
Remove-Item scratch-2.sql
```

- Each step shows in the Explorer within two seconds, with no reload.
- A file changed in an editor while it is open in the IDE shows its new text, or, when the IDE holds unsaved text for it, says that the file changed and loses neither text.

## 4. A change in the IDE is a clean change on disk (SC-004, SC-005, SC-012)

- Open a text file, change one word, save. `git diff` shows that word's line and nothing else, in a file with Windows line endings as in one without.
- Open a text file and save it unchanged: `git status` shows nothing.
- Add an item, rename it, move it to another level, delete it. After each, `git status` shows the file and the `.adp` lines that belong to it, and Undo takes each back.
- `git status` never shows `.user.adp`, the window's state, an account or a setting.

## 5. Two people add to one folder (SC-007)

```powershell
node test/merge/two-clones.mjs
```

- The script makes two clones of a test repository, adds a different item to the same folder in each through the program, commits, and merges one into the other with git itself, ten times.
- All ten merges end without a conflict, and the merged folder shows both items.

## 6. Errors (SC-009)

```powershell
node test/errors/make.mjs C:\temp\adp-errors
npm run workspace -- C:\temp\adp-errors
```

- The script writes a project with one of each error of [contracts/project-on-disk.md](contracts/project-on-disk.md) section 9.
- Each is a row in the error panel, with its files. Each of those files is shown and cannot be changed by its tool.
- Repairing a file in a text editor takes its row away within two seconds, and the file can be changed again.

## 7. Git (SC-008, SC-013)

On a clone of a test repository with a remote (`node test/git/make.mjs C:\temp\adp-git` makes both: the clone is `with-remote\clone`, with somebody else's clone of its remote in `with-remote\other`, and the repository whose branch `features/theirs` conflicts with `main` is `conflicting\clone`):

- Commit with two changelists and an unversioned file ticked; amend; shelve and unshelve; create a branch, check it out, merge it, rebase it, rename it, delete it; update with merge and with rebase; push, and push again after the remote moved; cherry-pick, revert and reset from the log; roll a file back; resolve a conflict in the three panes.
- After each, `git status`, `git branch -vv` and `git log --oneline -5` in a terminal say what the IDE shows.
- A commit made in a terminal shows in the IDE's log and changes without a reload.
- `node test/git/large.mjs C:\temp\adp-large` makes a repository with ten thousand commits and a folder with ten thousand files; the first screen of the log and of the Explorer shows within two seconds.

## 8. A link (SC-003)

- In the Atlas example the four linked components show their content, read-only, and say which repository, ref and folder they come from.
- In the git views each is a root of its own.
- A link whose `root` is changed by hand to a folder that does not exist becomes an error, and nothing shows under it.

## 9. Safety (SC-010)

```powershell
node test/safety/probe.mjs
```

The script starts a program of its own, with accounts and folders of its own, and tries, and each is refused:

- a WebSocket from a page of another origin, and a request with another `Host`;
- a call of the storage before signing in;
- a file outside the project (`..`, an absolute path, a link in the file system that leads out);
- a ref and a path made to read as git options.

From a second computer on the same network, `http://<this computer>:4850/` does not answer.

## 10. Signing in (SC-014, SC-015, SC-016)

- A wrong email and a wrong password get the same message, and the second wrong try takes longer than the first.
- A page of the IDE opened by its address without a sign-in shows the sign-in page.
- "Forgot your password?" with the start code from the program's output sets a new one in under two minutes; the old one no longer signs in; the projects and settings are as they were.
- Signing out in one window shows the sign-in page in the other.
- `node test/safety/find-passwords.mjs` searches the system's folders, the program's output and the repositories for every password the tests used, and finds none.

## 11. What is the person's own (SC-012)

- Set the theme and open two projects. Start the program again and open it in another browser: after signing in, the theme and the two projects are there.
- The system's folders hold them, at the places research R16 names for this system.
