# Implementation Plan: An Administration Portal of the Solution IDE Concept, Built From Its Own Tools

**Branch**: `claude/project-thread-on2bnr` (the cloud session's harness names it; in place of `features/101-hosted-admin-portal`) | **Date**: 2026-12-05 | **Spec**: [hosted-admin-portal.spec.md](hosted-admin-portal.spec.md)

**Input**: the specification, approved by Peter on 2026-12-05 (decision card "Approve the admin portal specification (spec 101), so that I plan and build it?", option "Approve as written").

## Summary

The program gets a second portal at `admin`. Before it is set up, with the start code of the console, the user portal answers one page that says so. The set-up makes the administrator and the data folder.

The data folder is a project in the concept's own form: users, their workspaces and their repositories are its elements, of five kinds `adp/admin-*`, and it is a git repository that tracks their `.adp` files and nothing of a user's clones. So the administration portal is the IDE of the user portal opened on that project: the Explorer with its two views, a document as Text, the Problems, Undo, the Commit and the Git tool windows are the same code, served by the same stores of the program through a second `Workspace` object. What is built is what an administrator has and a user has not: the set-up and its gate, the five tools, the commands on users, the details of git without what authenticates, and the sizes.

It is delivered in seven pull requests, each leaving the concept working.

## Technical Context

- **Language**: TypeScript, as the concept. The pages run in a browser and draw through Preact templates; the program runs on Node.js 22 or newer.
- **Dependencies**: none new.
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else.
- **Storage**: the data folder the administrator chose ([contracts/data-folder.md](contracts/data-folder.md)), and the system's data folder for what authenticates and for which folder the data folder is ([research.md](research.md), R3).
- **What changes in the concept**:
  - `workspace/main.ts`, `workspace/http.ts`: `--admin-port`, portals as a list a listener serves, the banner and the address of a program that is not set up, the offline page (R5, R6).
  - `workspace/accounts.ts`: what a sign-in name must look like is given; a state `locked`; the last sign-in; ending the sign-ins of an account and telling its connections.
  - `workspace/admin/` (new): `setup.ts` (the administrator, `admin.yaml`, the set-up), `data-folder.ts` (makes, checks and reads a data folder; takes the accounts in), `users.ts` (the users of the data folder and the accounts held together), `repository.ts` (the details of git, with addresses cleaned), `sizes.ts`, `service.ts` (the second `Workspace` and the Admin service).
  - `workspace/project.ts`, `workspace/hierarchy.ts`: a root of kind `adp/admin-portal`; a repository file and its folder; nothing below a repository's folder is read.
  - `workspace/stores/projects.ts`, `workspace/stores/identity.ts`: workspaces of who is signed in; a clone and a new project go into a workspace; an account that is made gets its folder; settings are read from and written to the user's `.adp`.
  - `src/storage/contract/adp/storage/v1/admin.proto` (new) and `projects.proto` ([contracts/admin-service.md](contracts/admin-service.md)); `src/storage/stores/admin.ts` (new); the in-page `Server` answers both from a seed.
  - `src/storage/disk/settings.ts`: the lines `account` and `settings` of a user's `.adp`; `src/storage/disk/repository.ts` (new): a repository's file, read through `document.ts`.
  - `src/ide/` → `src/common/ide/` (everything but `index.html` and `main.ts`), with `src/common/ide/portal.ts` (new) for what a page says of itself (R10); `src/login/` → `src/common/sign-in/` for the forms both sign-ins use.
  - `src/admin/` (new): `index.html`, `main.ts`, `setup.ts` and `setup.tsx`, `actions.ts` (the administrator's commands and their dialogs), and `tools/` with one folder per kind (`admin-portal`, `admin-users`, `admin-user`, `admin-workspace`, `admin-repository`) and the gathering modules.
  - `src/offline/` (new): the page of a portal that is not set up.
  - `src/projects/`: the projects grouped by workspace, and the commands on a workspace.
  - `examples/administration/` (new) and `src/storage/backends/_example/admin.yaml` (new): the example of the showcase.
  - `build.mjs`, `checks.mjs`: the pages `admin` and `offline`; the check that no file of `src/admin/` repeats one of the user portal (SC-008).
  - `test/`: unit tests of the set-up, the data folder, the users, the cleaning of addresses and the sizes; `test/e2e/first-run.mjs`, `test/e2e/admin.mjs` (on a program), the administration steps of `test/e2e/run.mjs` (the showcase); `test/safety/admin-secrets.mjs`; `test/support/set-up.mjs`, through which every existing test starts a program that is set up.
  - `README.md`, `architecture.md`, `kinds.md`, `project-format.md` (a root of kind `adp/admin-portal`; the section of the data folder).
- **What does not change**: the form of a project of the user portal; every tool of the user portal; how a user signs in; the checks of host and origin; where what authenticates is kept.
- **Tests**: written first and seen failing, as in spec 096 (its research R20). The checks are the concept's own, `npm run check` and `npm test`; the full suite runs on Peter's Mac mini or on Fractal, and the Build workflow runs it on Linux.
- **Target platform**: Linux, macOS and Windows, as spec 096.
- **Performance**: a lock-out ends the sign-ins within two seconds (SC-002); the size of ten thousand files within ten seconds while the portal answers within half a second (SC-004); a change shows in the Commit tool window within two seconds (SC-005).
- **Constraints**: nothing that authenticates in the data folder, in an answer or in an event (FR-034); nothing of a user's repository in the data folder's git (FR-045); no code of the user portal twice (FR-041); the user portal of the showcase as it was but for what is listed (FR-051).
- **Unknowns**: none left open. What had to be decided is in [research.md](research.md).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of the data folder is one contract, [contracts/data-folder.md](contracts/data-folder.md), from which a section of `project-format.md` is written. No ADP specification is changed. |
| II. Implementable from the document alone | The contracts give the folder file by file and the service call by call, with their errors; the example data folder is the contract's example, held to it by a unit test. |
| III. Precise normative language | The contracts use the RFC 2119 key words. |
| IV. Versioned specifications | Every kind has its version in its file (`adp/admin-user@0.0.1`). |
| V. Simplicity | The administration portal is a project opened in the shell there is; one second `Workspace` object in place of a second set of stores; no dependency is added. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept's own rules, from its readme, are held: what one tool is, is in that tool's folder; a page imports only the storage's modules; a template holds no state; no page says of itself that it is a mockup; a tool has no bar of its own.

No gate is failed.

## Project Structure

```text
specs/101-hosted-admin-portal/
├── hosted-admin-portal.spec.md
├── plan.md, research.md, data-model.md, quickstart.md
├── contracts/data-folder.md, contracts/admin-service.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── workspace/admin/{setup,data-folder,users,repository,sizes,service}.ts   (new)
├── workspace/{main,http,accounts,project,hierarchy}.ts
├── workspace/stores/{projects,identity}.ts
├── src/storage/contract/adp/storage/v1/{admin,projects}.proto
├── src/storage/stores/admin.ts, src/storage/disk/repository.ts             (new)
├── src/common/ide/                                                          the shell, moved from src/ide/
├── src/common/sign-in/                                                      the forms, moved from src/login/
├── src/admin/{index.html,main.ts,setup.ts,setup.tsx,actions.ts}             (new)
├── src/admin/tools/admin-{portal,users,user,workspace,repository}/          (new)
├── src/offline/                                                             (new)
├── examples/administration/                                                 (new)
└── test/{unit,e2e,safety,support}/
```

**Structure decision**: the concept's own folder. What is of the administration portal alone is under `src/admin/` and `workspace/admin/`; what both portals use is under `src/common/`.

## How it is delivered

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The set-up and the gate | The administrator, `admin.yaml`, `--admin-port`, portals of a listener, the offline page, the Admin service's `Read`, `SetUp`, `ChooseFolder`, `SignIn`, `SignOut`, `SetPassword`; the page `admin` with the set-up and the sign-in, and after them a page that says the user portal is open; the forms in `src/common/sign-in/`; every test on a program that is set up | 1, 5 | A new program asks to be set up, the user portal is offline until then, and both run on one port or two |
| 2. The data folder | Its contract in `project-format.md`; the five kinds and their schemas; the set-up makes it, with its git and a first commit; the accounts are taken in; an account that is made gets its folder; the settings in the user's `.adp`; the accounts follow the user's `.adp` | 1 | The data folder has a folder and an `.adp` per user, and git tracks them |
| 3. Workspaces at the user portal | The Projects service with workspaces; a clone and a new project go into one; a repository file per clone; the projects page by workspace | 3 | A user makes workspaces and clones into them |
| 4. The shell, and the data folder in it | `src/ide/` moved to `src/common/ide/`, a pull request of its own; then `portal.ts`, the page `admin` on the shell, the second `Workspace`, the Explorer's two views, Text, the Commit and the Git tool windows on the data folder | 4 | The administrator walks the data folder as a project and commits |
| 5. The users | The tools `admin-users` and `admin-user`; lock out, unlock, name, email, new user, set password, end sign-ins, delete with and without the data; "Without a user" | 2 | The administrator manages the users |
| 6. Workspaces, repositories, sizes | The tools `admin-workspace` and `admin-repository`; the details of git with cleaned addresses; the sizes; deleting a workspace and a repository; the search for what authenticates | 3 | The administrator sees what each user has and how large it is |
| 7. The showcase and the record | The example data folder and the administration portal in the showcase; the README, `architecture.md`, `kinds.md`; the first-run walk; the record of every requirement and success criterion; the run on Windows | 6 | SC-001 to SC-008 are each shown by a test or a run that is written down |

Step 4's move is agreed in time with the thread "Create a user interface mockup", which works in `src/ide/`, and is merged when that thread has no pull request open.

## What changes for people who use the concept today

- **A program that ran before asks to be set up once.** Its accounts, their passwords and their projects are as they were afterwards (R8). The README says so where it says how a workspace is started.
- **The projects page has the workspace of each project**, as a header over its projects, in the showcase too. That and the page `admin` are the differences of the showcase, listed in `test/golden/allowed.json`.
- **"Workspace" names a user's folder of repositories.** The README calls the program "the program" from step 1 on.

## Complexity

One thing is moved and one is added beside the administration portal itself. The shell moves to `src/common/ide/` because two pages use it (FR-041). The Projects service gets workspaces because the data folder groups a user's repositories by them (FR-016, FR-017). A second service of the contract, Admin, is added for what no project has: the set-up, the accounts, sizes and the details of git. No gate is failed.
