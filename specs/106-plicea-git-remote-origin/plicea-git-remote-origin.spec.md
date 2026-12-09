# Feature Specification: New Projects in Plicea Get a Remote Origin, and a Repository Without One Says So

**Feature Branch**: `claude/project-thread-wzkho7` (a cloud session's branch; the feature's name is `106-plicea-git-remote-origin`)

**Created**: 2026-12-07

**Status**: Completed (2026-12-07). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-07 (decision card "Approve spec 106 (remote origin for new projects) as written?", option "Approve as written")

**Input**: Peter, 2026-12-07 (thread "Show Plicea examples from GitHub", to follow spec 105): new projects push the user to configure a remote git origin, with a quick set-up for GitHub, Azure DevOps and the like; a repository without a remote shows a constant warning in the status bar; origins can be configured again later, as IntelliJ (and Rebased, its open fork) does it; this holds both for the showcase in the cloud (the visitor's own repositories) and for the program on a person's computer; and these new projects may commit and push.

## Context

Plicea makes new projects with its New Project wizard. On a person's computer (spec 096) the wizard writes the project into a folder and, where the folder is in no repository, starts one there (`git init`); nothing is committed and no remote is set. In the showcase on a clone (spec 105) a project the wizard made is a repository of its own in the visitor's browser, also with no remote. In both, the person's work then lives in one place only, and nothing in Plicea says so or offers to change it. Plicea has no way today to add, change or remove a repository's remotes: the program reads them (`git remote`, `git remote get-url`) and pushes to the one a branch follows.

In IntelliJ a repository's remotes are managed in one dialog, **Git › Manage Remotes…**: a list of each remote's name and address, with add, edit and remove. A push from a branch with nowhere to go offers **Define remote** in the push dialog itself. This feature brings the same to Plicea, adds a quick set-up for the common hosting services, and makes a repository with no remote visible at all times.

In the showcase, spec 105 keeps every visit away from GitHub: the relay reads only Plicea's own repository, and Push sends nothing. That stays true for the clone of the examples. What changes is that a visitor's own new projects may be given a remote of the visitor's choosing and pushed there, which needs the relay to carry a push for the visitor to a hosting service, with the visitor's own credential. Plicea's principles (version 1.1.0, principle IV) say the relay MUST only read; this feature needs that principle amended, which it asks for in FR-024.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | New projects push the user to configure a remote origin | FR-001 to FR-004 |
| C2 | Quick set-up for GitHub, Azure DevOps and the like | FR-005 to FR-009 |
| C3 | A repository without a remote shows a constant warning in the status bar | FR-010 to FR-012 |
| C4 | Origins can be configured again, as IntelliJ / Rebased do | FR-013 to FR-017 |
| C5 | Both in the showcase (the visitor's own repositories) and in the program | FR-018 to FR-020 |
| C6 | These new projects may commit and push | FR-021 to FR-026 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A new project asks where its repository lives (Priority: P1)

A person makes a new project with the wizard. Before the project opens, the wizard's last step asks where the repository will be kept: GitHub, Azure DevOps, GitLab, Bitbucket, another address, or "Not now". Choosing a service asks only what that service needs (an owner or organization and a repository name, prefilled from the project's name) and shows the address it makes. The project opens with that remote as `origin`.

**Why this priority**: It is the moment a person decides, and the cheapest place to get it right.

**Independent Test**: Make a project in the program with each choice of the step, and check the repository's remotes with the computer's git afterwards.

**Acceptance Scenarios**:

1. **Given** the wizard's last step, **When** the person chooses GitHub and types an owner, **Then** the address shown is `https://github.com/<owner>/<project-name>.git`, the name can be changed, and after "Create Project" the repository has `origin` at that address.
2. **Given** the same step, **When** the person chooses Azure DevOps and types an organization and a project, **Then** the address shown is `https://dev.azure.com/<organization>/<project>/_git/<repository>`.
3. **Given** the same step, **When** the person chooses "Not now", **Then** the project is made with no remote, and the status bar warns (User Story 3).
4. **Given** a project made into a folder that is already in a repository with a remote, **Then** the step says which remote the project will use and asks nothing.

---

### User Story 2 - A person sets up the repository on the service quickly (Priority: P1)

Having chosen a service, the person may not have made the repository there yet. The step offers "Create it on GitHub" (and the like for each service), which opens the service's own page for a new repository in a new tab, filled in as far as the service allows. Back in Plicea, the person finishes the step; nothing in Plicea depends on whether the repository already exists.

**Why this priority**: Most new projects have no repository on the service yet; without this the person leaves Plicea to find the right page.

**Independent Test**: For each service, check the address the link opens against the service's documented address for a new repository.

**Acceptance Scenarios**:

1. **Given** GitHub chosen with an owner and a name, **When** the person presses "Create it on GitHub", **Then** a new tab opens GitHub's page for a new repository with the name filled in.
2. **Given** a service that takes no name in its address, **Then** the link opens its page for a new repository and Plicea shows the name to type there.

---

### User Story 3 - A repository without a remote is never silently local (Priority: P1)

While a project whose repository has no remote is open, the status bar shows a warning that stays: "No remote: commits stay on this computer" (in the showcase: "in this browser"). Pressing it opens the remote's set-up for that repository.

**Why this priority**: Work that exists in one place only can be lost; the person must always see it.

**Independent Test**: Open a project with no remote, check the warning shows and stays through every view; add a remote by any means (also by the computer's git in a terminal) and check it goes within two seconds.

**Acceptance Scenarios**:

1. **Given** a project whose repository has no remote, **When** the IDE opens it, **Then** the status bar shows the warning and keeps it until a remote exists.
2. **Given** the warning, **When** the person presses it, **Then** the remote's set-up opens for that repository.
3. **Given** the warning, **When** a remote is added in a terminal, **Then** the warning goes within two seconds.
4. **Given** a project with links into other repositories, **When** one of those has no remote, **Then** the warning names that repository too.

---

### User Story 4 - Remotes are managed later, as in IntelliJ (Priority: P2)

A person opens **Git › Manage Remotes…** and sees each remote of the repository with its name and address. They add one (with the same quick set-up as the wizard), change a name or an address, or remove one. A push from a branch that has nowhere to go offers "Define remote" in the push itself.

**Why this priority**: Addresses change and repositories move; the first choice must not be the last.

**Independent Test**: Add, rename, change and remove remotes through the dialog and compare with the computer's git after each step.

**Acceptance Scenarios**:

1. **Given** Manage Remotes, **When** the person adds `upstream` with an address, **Then** the repository has it and the log and branches show its branches after a fetch.
2. **Given** a remote, **When** its address is changed, **Then** the next fetch and push use the new one.
3. **Given** a remote that branches follow, **When** it is removed, **Then** Plicea first says which branches follow it, and after removal those branches follow nothing.
4. **Given** a branch with no remote, **When** the person pushes, **Then** the push offers "Define remote", and after defining one it pushes there and the branch follows it.
5. **Given** an address that is not a git address Plicea can use, **Then** it is refused with the reason, and nothing changes.

---

### User Story 5 - A visitor of the showcase pushes their own new project (Priority: P2)

A visitor of the showcase makes a new project, gives it a GitHub remote of their own, commits, and pushes. Plicea asks for a credential the service accepts for a push (a personal access token), with a link to the service's page that makes one, and whether to remember it in this browser. The push reaches the visitor's repository. The examples' clone still sends nothing anywhere.

**Why this priority**: Peter asks that these projects may push, in the showcase too; it is the larger change, since the showcase sends nothing anywhere today.

**Independent Test**: Against a local stand-in of a hosting service behind the relay, make a project in the showcase, set its remote, commit and push, and check what arrived; check that a push of the examples' clone is still refused and that the relay refuses every repository the visitor did not name.

**Acceptance Scenarios**:

1. **Given** a visitor's new project with a remote on GitHub, **When** they push and give a token, **Then** the commits arrive in that repository, and the branch follows the remote.
2. **Given** the token was not to be remembered, **When** the visitor pushes again after a reload, **Then** Plicea asks again.
3. **Given** the examples' clone, **When** the visitor pushes, **Then** it still says the showcase keeps those commits in this browser, and sends nothing (spec 105, FR-019).
4. **Given** a token the service refuses, **Then** the push says so in the service's words, nothing is kept of the token, and the commits stay.

---

### User Story 6 - The program pushes with what the computer has (Priority: P2)

On a person's computer a new project pushes with the computer's git and its credentials, as every repository of the program does: Plicea asks for no token and keeps none.

**Why this priority**: The program must not handle secrets it does not need (principle IV).

**Independent Test**: Push a new project with a remote to a local bare repository and to a stand-in that needs credentials; check that the program starts git as for any other push and stores nothing.

**Acceptance Scenarios**:

1. **Given** a new project in the program with `origin` set, **When** the person pushes, **Then** git pushes it with the computer's credential helper, as for a cloned repository.
2. **Given** git asks for credentials it does not have, **Then** the push fails with git's words, and the program asks for none itself.

### Edge Cases

- A project made into a folder of an existing repository: the step uses that repository's remotes and never adds a second `origin`.
- A name that the service does not allow (spaces, characters): the step shows the name the service will make of it, or refuses it with the reason.
- A remote named `origin` already exists and the person adds another `origin`: refused with the reason.
- The relay or the service cannot be reached in the showcase: the push says so and the commits stay; trying again later works.
- A visitor's browser storage is cleared: remembered tokens and the visitor's projects are gone together; nothing was kept elsewhere.
- Several tabs of the showcase: a remote added in one shows in the others, as every change does (spec 105).
- An address with a user name and password in it: refused, with the advice to use a credential instead, so no secret is written into the repository's configuration.

## Requirements *(mandatory)*

### Functional Requirements

**New projects (C1)**

- **FR-001**: The New Project wizard MUST ask, as part of making a project, where its repository is kept: a hosting service of FR-005, another address, or "Not now".
- **FR-002**: "Not now" MUST make the project with no remote; the wizard MUST NOT require a remote.
- **FR-003**: A project made into a folder of a repository that has a remote MUST use that repository's remotes, and the step MUST say which one, asking nothing.
- **FR-004**: The remote the step sets MUST be named `origin` and the branch the wizard names MUST follow it once it is first pushed.

**Quick set-up (C2)**

- **FR-005**: The set-up MUST offer at least GitHub, Azure DevOps, GitLab and Bitbucket, each asking only what its address needs, plus "Another address", which takes any address of FR-016.
- **FR-006**: The set-up MUST show the full address it will write before it writes it, and the person MUST be able to change it.
- **FR-007**: The repository's name MUST be prefilled from the project's name, made into a name the service accepts.
- **FR-008**: For each service the set-up MUST offer a link that opens that service's own page for a new repository in a new tab, filled in as far as the service's address allows.
- **FR-009**: Plicea MUST NOT call a service's API to create or read a repository, and MUST NOT need an account at the service to set a remote.

**The warning (C3)**

- **FR-010**: While a project is open whose repository, or a linked repository, has no remote, the status bar MUST show a warning that stays, saying where the commits are kept (this computer or this browser).
- **FR-011**: Pressing the warning MUST open the remote's set-up for that repository.
- **FR-012**: The warning MUST go within two seconds of a remote being added, by Plicea or by anything else, and come back when the last remote is removed.

**Managing remotes (C4)**

- **FR-013**: Git › Manage Remotes… MUST list each remote of the repository with its name and address, and MUST add, rename, change the address of and remove one, each as one step that the log, the branches and the warning reflect.
- **FR-014**: Removing a remote that branches follow MUST say which before it is done.
- **FR-015**: A push from a branch that follows nothing MUST offer to define a remote in the push itself, and push there once defined.
- **FR-016**: Plicea MUST accept `https://` addresses everywhere and, in the program, also `ssh` and `git@host:path` addresses and local paths; the showcase MUST accept only `https://` addresses of FR-023's hosts. An address that holds a password MUST be refused.
- **FR-017**: A remote MUST be changed only through the program's table of git actions (principle IV), with no shell and nothing typed by the person passed to git as an option.

**Both forms (C5)**

- **FR-018**: Everything of C1 to C4 MUST work the same in the program and in the showcase, but for what FR-016, FR-022 and FR-023 limit.
- **FR-019**: In the showcase, the clone of Plicea's examples MUST keep its read-only origin, MUST NOT be offered Manage Remotes changes, and MUST show no warning.
- **FR-020**: In the showcase, the remotes of a visitor's own repositories MUST be kept in the visitor's browser only.

**Commit and push (C6)**

- **FR-021**: A project the wizard made MUST be able to commit, as every project can, in both forms.
- **FR-022**: In the program, a push MUST use the computer's git and its credentials, and the program MUST NOT ask for, receive or keep a credential.
- **FR-023**: In the showcase, a push of a visitor's own repository MUST go through the project's relay to the remote's host, which MUST be one of a list of hosting services the relay names (at least those of FR-005), over `https://`, with a credential the visitor gives for that push.
- **FR-024**: The relay's rules MUST be amended (Plicea's principles, principle IV) so that it may pass on a push and its credential to a listed host for a visitor, while it still keeps nothing, logs no credential, answers only Plicea's own pages, limits each visitor, and still passes on only reads for Plicea's own repository.
- **FR-025**: The visitor's credential MUST be kept only if the visitor asks for it, only in this browser, and MUST be forgotten by "Forget credentials" and by File › Start Over; it MUST never be written into a repository.
- **FR-026**: A push the service refuses MUST say so in the service's words, and the commits MUST stay.

### Key Entities

- **Remote**: a name and an address (and, where they differ, a push address) of a repository, as git keeps it in the repository's configuration.
- **Hosting service**: a kind of address with a pattern for the remote's address and for its page that makes a new repository (GitHub, Azure DevOps, GitLab, Bitbucket).
- **Visitor credential** (showcase only): a token for one host, given for a push and kept only on the visitor's request, in the browser.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person makes a project with a GitHub remote in under one minute from opening the wizard, without leaving Plicea but to make the repository on the service.
- **SC-002**: Every open project whose repository has no remote shows the warning, in 100% of the views tested, and the warning goes within 2 seconds of a remote being added.
- **SC-003**: Each operation of Manage Remotes, checked against the computer's git, leaves the repository's configuration as `git remote` would.
- **SC-004**: In the showcase, a visitor pushes a new project to a stand-in of each listed host through the relay, and across all tests no request carries a credential to a host that was not named, and none is written to the relay's logs.
- **SC-005**: The examples' clone in the showcase still sends nothing to GitHub (spec 105, SC-005).

## Assumptions

- "New projects" means projects the New Project wizard makes; a cloned repository already has its origin. The warning (C3) holds for every repository with no remote, however it was made.
- "Quick set-up" means filling in the remote's address and opening the service's page for a new repository; creating the repository through a service's API, signing in to a service, and OAuth are out of scope (FR-009).
- In the showcase, pushing needs a token the visitor makes at the service; that is the only credential that works from a browser through a relay without Plicea registering as an application at each service.
- The relay's change of rules (FR-024) is accepted as part of approving this specification; the constitution's amendment goes through `/speckit-constitution` in the plan's tasks.
- IntelliJ's and Rebased's behaviour is the model for Manage Remotes and "Define remote"; Plicea follows their concepts, not their layout to the pixel.
