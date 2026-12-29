# Feature Specification: Plicea's Showcase Works on a Real Git Clone of Its Repository, in the Browser

**Feature Branch**: `claude/project-thread-wzkho7` (a cloud session's branch; the feature's name is `105-plicea-showcase-from-github`)

**Created**: 2026-12-07

**Status**: Approved by Peter on 2026-12-07 (decision card "Approve spec 105 (real git clone in the browser, Cloudflare relay) as written?", option "Approve as written"). Amendment 1 (accounts in the showcase, C6, FR-023 and FR-032 to FR-038, SC-008): approved by Peter on 2026-12-07 (decision card "Approve spec 105 amendment 1 (register and sign-in in the showcase)?", option "Approve as written"). Amendment 2 (workspaces in the showcase, C7, FR-039 to FR-047, SC-009): approved by Peter on 2026-12-07 (decision card "Approve spec 105 amendment 2 (workspaces: Examples, Default, add, rename, delete)?", option "Approve as written"). FR-022 changed on 2026-12-29 after Peter's choice "Yes, fix it" (decision card "Should returning visitors of plicea.net also get newly added examples?"): "New examples appear for returning visitors, and their own work stays."

**Input**: Peter, 2026-12-07 (thread "Review the hosted experiment's architecture again", after the bundle-size analysis of finding N8): "Could the showcase content also be put behind the storage layer, just like how it would happen on a real host? And then lazy-loaded when needed?", then: "Could we also do it differently?: Implement a web client based git interoperability and then make that read only access the example in the github repo? Whats needed for that?". The answer compared real git in the browser, which needs a relay that lets a web page talk to GitHub's git service and is offered as a small Cloudflare Worker like the Notion add-ons' service, with reading plain files. Peter first chose plain files, then: "Stop. I've reconsidered.", and: "I want to do it with a real web based git implementation using the cloudflare approach. Read only on the repo for the web portal showcase, but with localdb commits."

## Context

Plicea's online showcase (the pages at `plicea.net`; the former address `etalii.net/adp/experiment/hosting/` forwards there, spec 104) shows example projects: Atlas Platform with its four linked components, Smart Charging Strategy, and the example data folder of the administration portal. Their files live in Plicea's repository, `etalii-adp/etalii.adp.ide.plicea`, under `examples/`. Today the build copies them into the pages; Plicea pull request 9 makes them one bundle per example that a page loads when needed. The showcase's in-page server holds them as data of its own and shows git (the Commit tool window, the log, branches) as a simulation over that data.

The program on a person's computer (spec 096) works on real files in real git repositories. This feature brings the showcase to the same footing, in the browser: the page makes a real git clone of Plicea's repository, at the version the website was published from, keeps it in the browser's own database, and shows the examples from that clone. The visitor works on it as on a real repository: changes, commits, the log, branches. Commits stay in the browser. Nothing is ever sent to GitHub: the showcase reads the repository and never writes to it.

A web page cannot speak to GitHub's git service on its own, because that service does not allow pages of other sites to call it. A small relay that the project runs as a Cloudflare Worker, like the service of the Notion add-ons (etalii.adp.ide.notion, `service/`), passes the page's requests to GitHub and the answers back, for this one repository and for reading only.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The showcase's content is reached through the storage layer, as on a real host | FR-001 to FR-005 |
| C2 | Lazily, when needed | FR-006 to FR-008 |
| C3 | A real, web-based git implementation, on the example in the GitHub repository | FR-009 to FR-013 |
| C4 | Through a Cloudflare relay ("the Cloudflare approach") | FR-014 to FR-018 |
| C5 | Read-only on the repository; commits kept in the browser's local database | FR-019 to FR-024 |
| C6 | (Amendment 1) A person creates an account and signs in to the showcase; everything is kept in the browser, and the examples come from GitHub, read-only | FR-023, FR-032 to FR-038 |
| C7 | (Amendment 2) A person sees and manages workspaces in the projects page, not on the sign-in page: an "Examples" workspace with the examples from GitHub, a "Default" workspace for their own work, and workspaces they add, rename and delete, a delete confirmed by typing its name and warning of what is lost for good | FR-039 to FR-047 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A visitor opens the showcase and sees Atlas from a real clone (Priority: P1)

A visitor opens Plicea's IDE in the showcase. The page clones Plicea's repository, at the published version, into the browser, and Atlas Platform opens from it: its hierarchy, documents, canvases and links look and behave as before. The Commit tool window and the log show the repository's real history at that version.

**Why this priority**: The showcase must keep working; everything else rests on the clone.

**Independent Test**: Publish the pages without any example in them, open the IDE in a fresh browser against a stand-in of GitHub that serves a copy of the repository, and compare what the walk of the showcase sees with today's (the golden walk), allowing only the differences this specification names.

**Acceptance Scenarios**:

1. **Given** the published website, **When** a visitor opens the IDE in a fresh browser, **Then** Atlas opens with the same hierarchy, documents and links as before this feature.
2. **Given** Atlas is open, **When** the visitor opens the log, **Then** it shows the repository's real commits up to the published version, with their authors, dates and messages.
3. **Given** the published website, **When** the visitor opens the New Project wizard, **Then** both examples are offered, and a new project made from one opens as before.
4. **Given** the published website, **When** the visitor opens the showcase's administration portal, **Then** it shows the example data folder as before.
5. **Given** a page of the website, **When** its files are inspected, **Then** no file of `examples/` is among them.

---

### User Story 2 - A visitor changes and commits, and the commits stay in the browser (Priority: P1)

A visitor changes a document, sees the change in the Commit tool window, commits it with a message, makes a branch, switches back, and sees the history grow, as in the program. After a reload, or on a later visit in the same browser, the changes and commits are still there. Nothing reaches GitHub, and no sign-in is asked for.

**Why this priority**: Working with git as a real host would is the point of the feature; the repository must stay untouched by visitors.

**Independent Test**: Edit, commit, branch, reload; check that all of it is still there; check that the relay and GitHub received nothing but reads.

**Acceptance Scenarios**:

1. **Given** Atlas is open, **When** a visitor edits a document, **Then** the change shows in the Commit tool window as a change of that file, as it does in the program.
2. **Given** a change, **When** the visitor commits it, **Then** the commit is in the log, and the file is no longer a change.
3. **Given** commits and a branch made in the showcase, **When** the visitor reloads the page or comes back later in the same browser, **Then** they are still there.
4. **Given** local commits, **When** the visitor chooses Push, **Then** the showcase says that it keeps commits in this browser and sends nothing to the repository, and nothing is sent.
5. **Given** a visitor with local work, **When** the visitor chooses to start over, **Then** the showcase drops the local clone and its local commits, after asking, and shows the published version again.

---

### User Story 3 - Only what is needed is fetched, once (Priority: P2)

A visitor opens the splash page, the documentation or sign-in: nothing is cloned. Opening the IDE fetches the published version once; a later visit of the same published version fetches nothing; a visit after a new publication fetches only what is new.

**Why this priority**: A clone is the largest thing the showcase fetches; it must be fetched only when it is needed, and only once.

**Independent Test**: Count the requests to the relay over a first visit, a second visit and a visit after a new publication.

**Acceptance Scenarios**:

1. **Given** a fresh browser, **When** a visitor opens a page that shows no example, **Then** no request goes to the relay.
2. **Given** a browser that cloned the published version before, **When** the visitor opens the IDE again, **Then** no request goes to the relay, and Atlas opens from the browser's own copy.
3. **Given** a browser that cloned version A, **When** the website is published from version B and the visitor opens the IDE, **Then** only what B adds to A is fetched, and the visitor's local commits are kept on top of what they were made on.

---

### User Story 4 - The relay or GitHub cannot be reached (Priority: P2)

A visitor opens the showcase where the relay or GitHub cannot be reached. The page says so in plain words and offers to try again. Where the browser already holds a clone, the showcase works from it, with a notice that it could not look for a newer version. The pages that need no example work as before.

**Why this priority**: The showcase now depends on a relay and a service it does not control; a failure must be understandable and recoverable.

**Independent Test**: Block the relay, open the IDE in a fresh browser, read the message, unblock it, try again, and see Atlas open; repeat in a browser that cloned before and see Atlas open with the notice.

**Acceptance Scenarios**:

1. **Given** the relay cannot be reached and the browser holds no clone, **When** a visitor opens the IDE, **Then** a message says that Plicea's repository could not be read, and offers to try again.
2. **Given** that message, **When** the relay can be reached again and the visitor tries again, **Then** Atlas opens without reloading the page by hand.
3. **Given** the browser holds a clone, **When** the relay cannot be reached, **Then** Atlas opens from it and a notice says that a newer version could not be looked for.

---

### User Story 5 - The program on a person's computer is unchanged (Priority: P2)

A person runs Plicea's program on their own computer. Its pages, its git, its wizard and its examples work as before, with its own git and files, and with no connection to the relay.

**Why this priority**: The program is used offline and in tests; the showcase's way of reaching git must not leak into it.

**Independent Test**: Run the program with the network cut off, open the wizard, make a project from each example, commit in it.

**Acceptance Scenarios**:

1. **Given** the program runs without network, **When** a person makes a project from each example and commits in it, **Then** everything works as before.
2. **Given** the program runs, **When** its pages are used, **Then** no request goes to the relay.

---

### User Story 6 - The relay serves only what it is for (Priority: P3)

The relay passes on requests to read Plicea's repository and nothing else: no other repository, no other host, no writing. It is limited in how much one visitor can ask, so that it cannot be used as an open relay or run up its cost.

**Why this priority**: A relay on the public internet is a service the project answers for.

**Independent Test**: Ask the relay for another repository, for a push, and for another host; each is refused. Ask beyond the limit; the relay refuses with a message the showcase shows.

**Acceptance Scenarios**:

1. **Given** the relay, **When** it is asked to read any repository other than Plicea's, **Then** it refuses.
2. **Given** the relay, **When** it is asked to push or to write in any way, **Then** it refuses.
3. **Given** the relay, **When** it is asked for any address that is not GitHub's git service, **Then** it refuses.
4. **Given** a visitor beyond the relay's limit, **When** the page asks the relay, **Then** the relay refuses with a reason, and the showcase shows it as in User Story 4.

### Edge Cases

- The relay answers slowly: the page shows that the repository is being read, with progress, and shows Atlas as soon as the published version is there.
- The browser runs out of the room it gives a site: the showcase says so, and offers to start over.
- A private window keeps nothing: every visit clones again, and the showcase works.
- Two tabs of the showcase are open in one browser: both work on the one clone, and a change or commit in one shows in the other, as two windows of the program do.
- A visitor's local commits were made on version A, and version B changes the same lines: the showcase keeps the visitor's file, takes the rest of version B, says so, and offers to start over; it never loses the visitor's work without asking.
- A browser is closed while a new version is being put under a visitor's work: the next visit finishes it.
- The repository is made private, renamed or moved: the relay's refusal shows as in User Story 4; the published website does not break otherwise.
- The repository grows: what a first visit fetches is bounded (SC-003), so the showcase is built to fetch only the published version, not the whole history of every branch.
- The showcase is opened from a link that names a project other than Atlas: that example opens from the clone.

## Requirements *(mandatory)*

### Functional Requirements

**The storage layer as a host's (C1)**

- **FR-001**: The showcase MUST obtain its example projects through its storage layer, from a git repository, in the same way a page of the program obtains a real project: no part of a page outside the storage layer may know where the repository is.
- **FR-002**: The published website MUST NOT contain the files of `examples/`, in any form.
- **FR-003**: The showcase MUST look and work as before this feature (hierarchy, documents, tools, links, the wizard's examples, the administration portal's example data folder, editing, Undo), but for the first load, the messages of FR-025 to FR-027, and git showing the repository's real state and history where it showed a simulation.
- **FR-004**: The git the showcase shows (the Commit tool window, the log, branches, what a file was in a commit) MUST be the real state and history of the clone, with the same concepts as the program shows (spec 096, contracts/git-concepts.md), as far as a browser allows; what it cannot do MUST be stated in the plan and shown as not available, never simulated.
- **FR-005**: The program on a person's computer MUST keep working on its own files and git, and keep offering its examples, without any connection to the relay.

**Lazily, when needed (C2)**

- **FR-006**: A page MUST NOT fetch anything of the repository unless it opens or offers an example; the splash page, the documentation, sign-in and a projects list without examples MUST fetch nothing.
- **FR-007**: A browser that holds the published version MUST NOT fetch it again; a new publication MUST fetch only what is new.
- **FR-008**: What a first visit fetches MUST be bounded to what the published version needs (its tree at that commit and the history the showcase shows), not every branch and its full history.

**Real git in the browser (C3)**

- **FR-009**: The showcase MUST work on a real git clone of `etalii-adp/etalii.adp.ide.plicea`, made and kept in the browser, with git's own objects and refs, so that what it holds would be a valid repository if it were written to disk.
- **FR-010**: The clone MUST be of the exact version (commit) the website was published from, never of a branch that moves; the published version MUST be what the showcase shows when a visitor has made no changes.
- **FR-011**: A visitor MUST be able to change files, see the changes, commit them with a message, make and switch branches, and see the history, in the showcase, as in the program.
- **FR-012**: Commits MUST carry an author the visitor can see and set in the showcase; without one they MUST carry a default that says it is a visitor of the showcase, never a real person's name or address.
- **FR-013**: The examples the showcase offers MUST be found in the clone as the program finds them in a folder (`examples/` and the links between them), with no list of them kept elsewhere.

**Through a Cloudflare relay (C4)**

- **FR-014**: The page MUST reach GitHub's git service only through a relay that the project runs as a Cloudflare Worker, at an address of its own.
- **FR-015**: The relay MUST pass on only requests to read `etalii-adp/etalii.adp.ide.plicea` from GitHub's git service over HTTPS, and MUST refuse every other repository, host, and every request that writes.
- **FR-016**: The relay MUST answer only pages of Plicea's own website (and the addresses the tests and local development use), and MUST limit what one visitor can ask in a period, refusing beyond it with a reason the page can show.
- **FR-017**: The relay MUST hold no credential of GitHub and send none, and MUST keep nothing of a request beyond what its limit needs.
- **FR-018**: The relay MUST be built, checked and deployed from a repository of the project by its Build, as the Notion add-ons' service is, with its secrets set on the Worker and in no file.

**Read-only on the repository; local commits (C5)**

- **FR-019**: Nothing of a visit MUST ever be written to GitHub; Push and anything else that would send to the repository MUST say that the showcase keeps its commits in this browser, and send nothing.
- **FR-020**: Local changes, commits and branches MUST be kept in the browser's own database, per site, and MUST survive a reload and a later visit in the same browser.
- **FR-021**: A visitor MUST be able to start over, after confirming, which drops the local clone with its local changes and commits and shows the published version again.
- **FR-022**: When a new version is published, a returning visitor MUST get it, with its new examples, and the visitor's local changes and commits MUST be kept on it; where the visitor and the new version changed the same part of a file, that file MUST stay the visitor's, and the showcase MUST say so and offer to start over. An update that was broken off MUST be finished at the next visit without losing anything of the visitor's.
- **FR-023** (amended by Amendment 1): Reading the repository MUST need no sign-in, token or credential, and none MUST be used for it.
- **FR-024**: Two tabs of the showcase in one browser MUST see one clone, and a change, commit or branch in one MUST show in the other.

**When the relay or GitHub cannot be reached**

- **FR-025**: Where the repository cannot be read and the browser holds no clone, the page MUST say so in plain words and offer to try again; trying again MUST NOT need a reload by hand.
- **FR-026**: Where the browser holds a clone, the showcase MUST work from it when the repository cannot be read, with a notice that it could not look for a newer version.
- **FR-027**: A refusal of the relay (its limit, a repository moved or made private) MUST show with its reason.

**Versions and checks**

- **FR-028**: A publication of the website MUST point the showcase at the version it was built from; a build that cannot name a version that is on GitHub MUST NOT publish.
- **FR-029**: The tests MUST NOT depend on GitHub or on the deployed relay: they MUST run the showcase against a local stand-in that serves a copy of the repository over git's HTTP protocol through the relay's own code, and the walk of the showcase MUST pass against it as before, but for the differences this specification allows.
- **FR-030**: The relay's refusals (FR-015, FR-016) MUST be held by tests of its own.
- **FR-031**: At least one check MUST open the published showcase through the deployed relay after a publication, and report when the repository cannot be read there.

### Key Entities

- **Example**: a project under `examples/` of Plicea's repository (Atlas Platform, Smart Charging Strategy, the components Atlas links, the administration example data folder).
- **Published version**: the commit of Plicea's repository that a publication of the website was built from; the pages and the clone they show are of this one version.
- **Browser clone**: the git repository the showcase keeps in a visitor's browser: the published version as fetched, and the visitor's own changes, commits and branches on top of it.
- **Relay**: the Cloudflare Worker that passes a page's read requests for Plicea's repository to GitHub's git service and the answers back, and refuses everything else.

## Amendment 1: accounts in the showcase

**Input**: Peter, 2026-12-07 13:33 Berlin, after using plicea.net: "I would have expected the showcase on plicea.net to still have a register + login, i.e. so that the user can create a new account and login there, but with all data stored in localdb + access to the github examples (localdb persisted, github read only)."

Until this amendment the showcase signed a visitor in by itself, to one account nobody could sign in to by hand. With it, the showcase's sign-in page works as the program's user portal does: a person creates an account and signs in with it, and everything of every account is kept in the browser.

### User Story 7 - A person creates an account in the showcase and signs in (Priority: P1)

A person opens plicea.net, presses Sign In, creates an account with a name, an email address and a password, and is signed in. Atlas Platform, read from GitHub as before, is in their projects list, and the New Project wizard offers the examples. They sign out, and sign in again with the same email address and password; their projects and settings are as they left them. A second person in the same browser creates an account of their own and has projects and settings of their own.

**Acceptance Scenarios**:

1. **Given** a browser that never visited, **When** a person opens the sign-in page, **Then** they can create an account (name, email address, password, the password twice) without a start code, and are signed in once it is made.
2. **Given** an account, **When** the person signs out and signs in with its email address and password, **Then** their projects, windows and settings are as they left them; with a wrong password they are refused in words and nothing of the account shows.
3. **Given** two accounts in one browser, **When** one makes a project, **Then** it is in that account's list and not in the other's; Atlas, read from GitHub, is in both lists.
4. **Given** a signed-in person, **When** they reload the page or come back another day in the same browser, **Then** they are still signed in where they asked to be kept signed in, and asked to sign in where they did not.

### Requirements

- **FR-032**: The showcase's sign-in page MUST offer to create an account and to sign in with an email address and a password, as the user portal of the program does, without a start code or anything from an administrator.
- **FR-033**: Every account, its password (kept as the program keeps one, never as typed), its settings and everything it makes MUST be kept in the browser's own database only, and survive reloads and later visits; nothing of an account MUST be sent to GitHub, the relay or any other server.
- **FR-034**: Every account MUST see the published examples from the browser clone: Atlas Platform in its projects list, and the examples in the New Project wizard; the repository stays read-only (FR-019).
- **FR-035**: The browser clone is one for the browser, as one folder is for the people of one computer: a commit or a branch made by one account in Atlas shows for every account of that browser, with the author that account's settings name (FR-012). Projects an account makes, its windows, changelists and settings are its own.
- **FR-036**: A person MUST be able to sign out, after which the pages of the showcase that need an account lead to the sign-in page.
- **FR-037**: As no mail can be sent from the browser, a forgotten password MUST NOT be offered as a reset by mail; the sign-in page MUST say that accounts are kept in this browser only, and File › Start Over keeps doing what FR-021 says, removing every account of the browser with the clone.
- **FR-038**: A browser that holds the work of the former visitor's account MUST keep it: the clone with its commits stays as it is, and the projects that account made are given to the first account created in that browser.

The administration portal of the showcase is unchanged by this amendment: it opens on the example data folder, signed in (Peter, 2026-12-06).

### Measurable Outcome

- **SC-008**: In the walk of the showcase against the local stand-in, two accounts are created in one browser, each signs out and in again, each sees Atlas from the clone, and a project one makes is in its list only; no request of the walk goes anywhere but the pages and the relay.

## Amendment 2: workspaces in the showcase

**Input**: Peter, 2026-12-07 13:55 Berlin: "Make it possible for users to see and manage their workspaces. Do not ask them to input them in the login dialog, but in the projects panel have a grouping of projects and assets per workspace. Then introduce the following: an "Examples" workspace. It contains all example projects and assets, with the github access we already envision. A "Default" workspace. In this the user can create new projects and assets just like before. A way that users can add/remove/rename workspaces. But deletion with a very strong confirmation (input of workspace name), and a 'permadeath' message for everything that is not backed by a remote git repository."

The program with a data folder already groups a person's projects by workspace on the projects page (spec 101); the showcase, like the program without a data folder, has had none. This amendment gives every account of the showcase workspaces of its own.

### User Story 8 - A person works in workspaces of their own (Priority: P1)

A person signs in to the showcase. The projects page shows their projects and assets grouped by workspace: "Examples", with Atlas Platform, its linked components and the other example projects, read from GitHub as before; and "Default", where the New Project wizard and Clone Repository put what they make unless another workspace is chosen. They add a workspace "Research", rename it, make a project in it, and delete it again: the page asks them to type "Research" before it deletes, and names the projects whose work is lost for good because it was never pushed to a remote.

**Acceptance Scenarios**:

1. **Given** a new account, **When** its projects page opens, **Then** it shows the workspaces "Examples" and "Default", each with its projects and assets, Examples with every example of the published version and Default empty.
2. **Given** the sign-in page of the showcase, **When** it is shown, **Then** it has no Workspace field.
3. **Given** a signed-in person, **When** they add a workspace, rename it, or make a project in it, **Then** the projects page shows it at once and after a reload, and no other account sees it.
4. **Given** a workspace with a project that has commits not on a remote, or no remote at all, **When** the person chooses to delete the workspace, **Then** the page names each such project with a warning that its work is lost for good, and deletes only once the workspace's exact name is typed.
5. **Given** the Examples workspace, **When** the person opens its menu, **Then** it cannot be renamed or deleted; Start Over (FR-021) is how its examples are taken afresh.

### Requirements

- **FR-039**: The showcase's sign-in page MUST NOT ask for a workspace.
- **FR-040**: The projects page of the showcase MUST group an account's projects and assets by workspace, as the program's projects page does with a data folder.
- **FR-041**: Every account MUST have a workspace "Examples" holding every example project and asset of the published version from the browser clone (FR-034): Atlas Platform with its linked components, the other projects of the example, and Smart Charging Strategy. Their work stays as FR-019 to FR-024 say: commits kept in the browser, nothing sent to the repository.
- **FR-042**: Every account MUST have a workspace "Default", in which the New Project wizard and Clone Repository make what they make unless the person chooses another workspace.
- **FR-043**: A person MUST be able to add a workspace and rename any of their workspaces but Examples; a name MUST be unique among the account's workspaces, and refused in words otherwise.
- **FR-044**: A person MUST be able to delete any of their workspaces but Examples, and Default only while another of their own remains. The confirmation MUST require typing the workspace's exact name, and MUST name every project of it whose work is not on a remote (no remote, or commits or changes not pushed), saying that its work is lost for good; projects whose work is all on a remote are named as safe to clone again.
- **FR-045**: Workspaces, their names and what is in them MUST be kept per account in the browser (FR-033); one account's workspaces are never shown to another.
- **FR-046**: The examples of the Examples workspace are one browser clone shared by the accounts (FR-035): a commit made in one account's Examples shows in every account's Examples.
- **FR-047**: A browser with an account made before this amendment MUST keep its projects: they are placed in that account's Default workspace.

### Measurable Outcome

- **SC-009**: In the walk of the showcase against the local stand-in, a new account sees Examples and Default, adds, renames and deletes a workspace with a project in it, the deletion is refused until the name is typed and names the project as lost for good, and a second account sees none of it.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The walk of the showcase passes against the local stand-in with no difference from today's but those this specification allows.
- **SC-002**: The published website is smaller by at least the size of the example content (about 1.8 MB of files under `examples/`), and a page that opens no example makes no request to the relay.
- **SC-003**: A first visit fetches at most 10 MB from the relay, and Atlas's first level shows within 10 seconds of opening the IDE on a connection of 10 Mbit/s; a later visit of the same published version shows it within 2 seconds and fetches nothing.
- **SC-004**: A change, a commit, a new branch and a switch of branch each show in the showcase within 1 second, and all survive a reload.
- **SC-005**: Across every test and a week of the live showcase, no request through the relay writes to GitHub, and every request for another repository, host or a push is refused.
- **SC-006**: With the relay blocked, a visitor who never visited sees the message of FR-025 within 10 seconds, and Atlas opens within 10 seconds of trying again once it can be reached.
- **SC-007**: The program, with the network cut off, passes its tests and makes and commits in a project from each example as before.

## Assumptions

- Plicea's repository stays public, so reading it needs no credential.
- The project has a Cloudflare account that runs Workers: the Notion add-ons' service is deployed there by the Build of etalii.adp.ide.notion. The relay is a second Worker of the same kind, deployed from Plicea's repository or from a repository of its own; which is a question of the plan. Its address (a `workers.dev` address or a name under `plicea.net`) is chosen in the plan; `workers.dev` addresses cannot be reached from the cloud sessions that build Plicea, so those sessions test against the local stand-in only, and the live check of FR-031 runs where it can reach the relay (the Build on GitHub's runners, or a person's computer).
- A git implementation that runs in a browser and keeps its repository in the browser's own database exists and is mature enough; choosing it is the plan's. Where it lacks something the program shows (for example a merge with conflicts, or how lines changed over time), the plan states it and the showcase shows it as not available (FR-004).
- Visitors' changes are kept today by the showcase's browser storage; with this feature they live in the browser clone instead, and the in-page server's own example data goes. Whether the in-page server keeps serving the other backends of tests (memory, slow, loopback) from the clone or from a stand-in is the plan's.
- The website at plicea.net is published from a commit of Plicea's `develop` that is on GitHub (spec 103); a publication names that commit.
- Plicea pull request 9 merges first; this feature changes where the showcase's examples come from, not how the program gets them for its wizard.
- Writing to GitHub, signing in to GitHub, pull requests and any repository other than Plicea's are out of scope; they belong to a later feature of a hosted Plicea.
