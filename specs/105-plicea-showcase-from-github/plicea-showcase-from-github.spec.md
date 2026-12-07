# Feature Specification: Plicea's Showcase Reads Its Examples from Its GitHub Repository

**Feature Branch**: `claude/project-thread-wzkho7` (a cloud session's branch; the feature's name is `105-plicea-showcase-from-github`)

**Created**: 2026-12-07

**Status**: Draft, for Peter's approval

**Input**: Peter, 2026-12-07 (thread "Review the hosted experiment's architecture again", after the bundle-size analysis of finding N8): "Could the showcase content also be put behind the storage layer, just like how it would happen on a real host? And then lazy-loaded when needed?", then: "Could we also do it differently?: Implement a web client based git interoperability and then make that read only access the example in the github repo? Whats needed for that?", and on the answer that compared jsDelivr with raw.githubusercontent.com (jsDelivr is not reachable from the cloud container, raw.githubusercontent.com is): "make it that way (raw.githubusercontent.com)".

## Context

Plicea's online showcase (the pages at `plicea.net`, and the former showcase at `etalii.net/adp/experiment/hosting/`, which spec 104 forwards there) shows example projects: Atlas Platform with its four linked components, Smart Charging Strategy, and the example data folder of the administration portal. Their files live in Plicea's repository, `etalii-adp/etalii.adp.ide.plicea`, under `examples/`. Today the build copies them into the pages themselves: Plicea pull request 9 (thread "Lazy-load Plicea examples for the new project wizard") turns them into one bundle per example that a page loads when it needs it, but every example is still part of the published website, and the showcase's in-page server holds them as data of its own.

A real host gets a project from a repository. This feature makes the showcase do the same in its simplest form: it reads the example files, read-only, from Plicea's own GitHub repository over the address that serves a repository's files as they are (`raw.githubusercontent.com`), at the version of the repository that the website was published from. The examples it shows are then exactly what the repository holds, and the website no longer carries them.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The showcase's content is reached through the storage layer, as on a real host | FR-001 to FR-004 |
| C2 | It is loaded lazily, when needed | FR-005 to FR-007 |
| C3 | It is read, read-only, from the examples in Plicea's GitHub repository | FR-008 to FR-011 |
| C4 | Over raw.githubusercontent.com (not jsDelivr, not the GitHub API) | FR-012, FR-013 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A visitor opens the showcase and sees Atlas as today (Priority: P1)

A visitor opens Plicea's IDE in the showcase. Atlas Platform opens, its hierarchy, documents, canvases and links look and behave as they do today. The example's files came from Plicea's repository on GitHub, at the version the website was published from; the visitor notices no difference but the first load.

**Why this priority**: The showcase must keep working; everything else of this feature is invisible without it.

**Independent Test**: Publish the pages without any example in them, open the IDE in a fresh browser, and compare what the walk of the showcase sees with today's (the golden walk), allowing only the differences this specification names.

**Acceptance Scenarios**:

1. **Given** the published website, **When** a visitor opens the IDE in a fresh browser, **Then** Atlas opens with the same hierarchy, documents and links as before this feature.
2. **Given** the published website, **When** the visitor opens the New Project wizard, **Then** both examples are offered, and a new project made from Smart Charging Strategy opens as before.
3. **Given** the published website, **When** the visitor opens the showcase's administration portal, **Then** it shows the example data folder as before.
4. **Given** a page of the website, **When** its files are inspected, **Then** no file of `examples/` is among them.

---

### User Story 2 - A visitor edits the showcase, and nothing reaches GitHub (Priority: P1)

A visitor changes a document, adds an item, undoes. The change is kept in the visitor's browser, as the showcase keeps changes today. Nothing is ever written to GitHub, and no sign-in to GitHub is asked for.

**Why this priority**: Editing is what the showcase is for; the repository must stay untouched by visitors.

**Independent Test**: Edit, reload, and check that the edit is still there; check that no request of the page other than reading files went to GitHub.

**Acceptance Scenarios**:

1. **Given** Atlas is open, **When** a visitor edits a document and reloads the page, **Then** the edit is still there, as today.
2. **Given** a visitor has edited, **When** the repository on GitHub is inspected, **Then** nothing of the visit is in it, and the visitor was never asked to sign in to GitHub.
3. **Given** a visitor has edited a document, **When** the visitor resets the showcase as it can be reset today, **Then** the document is again as the repository holds it.

---

### User Story 3 - GitHub cannot be reached (Priority: P2)

A visitor opens the showcase where GitHub cannot be reached: no network, a firewall, GitHub down. The page says so in plain words, names what could not be read, and offers to try again. The parts of the website that need no example (the splash page, the documentation, sign-in) work as before.

**Why this priority**: The showcase now depends on a service it does not run; a failure must be understandable and recoverable.

**Independent Test**: Block the address the files are read from, open the IDE, read the message, unblock it, choose "try again", and see Atlas open.

**Acceptance Scenarios**:

1. **Given** GitHub cannot be reached, **When** a visitor opens the IDE, **Then** a message says that the example could not be read from Plicea's repository, and offers to try again; no error of the browser's own is the only sign.
2. **Given** that message, **When** GitHub can be reached again and the visitor tries again, **Then** Atlas opens without reloading the page by hand.
3. **Given** a visitor who opened Atlas before with the same published version, **When** GitHub cannot be reached on a later visit, **Then** Atlas opens from what the browser kept.
4. **Given** one file of an example cannot be read while the others can, **When** the example opens, **Then** that file shows as an error in the Problems as an unreadable file does today, and the rest of the example works.

---

### User Story 4 - The program on a person's own computer needs no network (Priority: P2)

A person runs Plicea's program on their own computer. Its pages, its wizard and its examples work as before, from the program itself, with no connection to GitHub.

**Why this priority**: The program is used offline and in tests; the showcase's way of reading examples must not leak into it.

**Independent Test**: Run the program with the network cut off, open the wizard, make a project from each example, open it.

**Acceptance Scenarios**:

1. **Given** the program runs without network, **When** a person opens the New Project wizard, **Then** both examples are offered and each makes a project that opens without an error.
2. **Given** the program runs, **When** its pages are used, **Then** no request leaves the computer for GitHub.

---

### User Story 5 - A change to the examples reaches the showcase with the next publication (Priority: P3)

A maintainer changes an example in the repository and the change is merged. When the website is published from that version, the showcase shows the changed example; until then it keeps showing the version it was published with.

**Why this priority**: Pages and examples must never come from two different versions; otherwise a page could meet an example it cannot read.

**Independent Test**: Change an example on a branch, publish from it, and see the change; on the published website of the version before, see the old example.

**Acceptance Scenarios**:

1. **Given** the website was published from version A of the repository, **When** an example changes in version B but the website is not published again, **Then** the showcase still shows version A's example.
2. **Given** the website is published from version B, **When** a visitor opens the showcase, **Then** it shows version B's example, also for a visitor whose browser kept version A's.

### Edge Cases

- GitHub answers slowly: the page shows that the example is being read, and the hierarchy shows each level as soon as what it needs is there.
- GitHub limits how much one visitor may read: the showcase reads files only, never through GitHub's API, and reads each file at most once per published version per browser.
- The repository were made private or renamed: the showcase shows the message of User Story 3; the published website does not break otherwise.
- A file in `examples/` is large (the biggest is a document of the example): it is read only when what shows it is opened.
- The website is published from a version whose examples are not yet on GitHub (a build from a local checkout): the build refuses to publish, or names the version it reads from, so that a published website never points at files that do not exist.
- A visitor's browser keeps no data (private window): every visit reads the files again, and the showcase works.
- The showcase is opened from a link that names a project other than Atlas: that example is read, not Atlas.

## Requirements *(mandatory)*

### Functional Requirements

**The storage layer as a host's (C1)**

- **FR-001**: The showcase MUST obtain the files of the example projects through its storage layer, in the same way a page of the program obtains the files of a real project: no part of a page outside the storage layer may know where the files come from.
- **FR-002**: The published website MUST NOT contain the files of `examples/`, in any form.
- **FR-003**: The showcase MUST look and work as before this feature (hierarchy, documents, tools, links, the wizard's examples, the administration portal's example data folder, editing, Undo), but for the first load of an example and the messages of FR-014 to FR-016.
- **FR-004**: The program on a person's computer MUST keep reading its own files and offering its examples without any network connection, as Plicea pull request 9 makes it.

**Lazily, when needed (C2)**

- **FR-005**: A page MUST read the files of an example only when that example is opened or offered with what the offer shows; a page that opens no example (splash, documentation, sign-in, projects list without examples) MUST read none.
- **FR-006**: An example's files MUST be read no sooner than the part of the example that needs them is shown, as far as the example's form allows; what a level lists is read before what its documents hold.
- **FR-007**: Within one published version, a browser MUST read each file at most once, and MUST NOT read it again on a later visit while what it kept is there.

**Read-only, from Plicea's repository (C3)**

- **FR-008**: The files MUST be read from Plicea's repository, `etalii-adp/etalii.adp.ide.plicea`, folder `examples/`.
- **FR-009**: The files MUST be read at the exact version (commit) the website was published from, never at a branch that moves.
- **FR-010**: Nothing of a visit MUST be written to GitHub; changes a visitor makes MUST be kept in the visitor's browser, as the showcase keeps them today, and a reset MUST bring back the files as the repository holds them at that version.
- **FR-011**: No sign-in, token or other credential MUST be used or asked for to read the files.

**Over raw.githubusercontent.com (C4)**

- **FR-012**: The files MUST be read over `raw.githubusercontent.com`, as plain files; the showcase MUST NOT use GitHub's API, a content delivery network of a third party, or a proxy of its own for them.
- **FR-013**: What a page needs to know about an example to read it (which files make it up, where its links lead) MUST come from the example's own files or from the published website, so that no listing of the repository is asked of GitHub.

**When GitHub cannot be reached**

- **FR-014**: Where an example cannot be read, the page MUST say so in plain words, name the example, and offer to try again; trying again MUST NOT need a reload of the page by hand.
- **FR-015**: Where one file of an example cannot be read, it MUST show as an error in the Problems as an unreadable file does today, and the rest of the example MUST work.
- **FR-016**: Where a browser kept the files of the same published version, the example MUST open from them when GitHub cannot be reached.

**Versions and checks**

- **FR-017**: A publication of the website MUST point the showcase at the version it was built from, so that pages and examples are always of one version; a build that cannot name a version that is on GitHub MUST NOT publish.
- **FR-018**: The tests MUST NOT depend on GitHub: they MUST serve the same files from a local stand-in and run the showcase against it, and the walk of the showcase MUST pass against it as before, but for the differences this specification allows.
- **FR-019**: At least one check MUST open the published showcase against the real `raw.githubusercontent.com` after a publication and report when an example cannot be read there.

### Key Entities

- **Example**: a project under `examples/` of Plicea's repository (Atlas Platform, Smart Charging Strategy, the components Atlas links, the administration example data folder), made of files and of the folders its links lead into.
- **Published version**: the commit of Plicea's repository that a publication of the website was built from; the pages and the examples they read are of this one version.
- **Kept copy**: what a visitor's browser keeps of the files it read, for one published version, and the visitor's own changes beside them.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The walk of the showcase passes against the local stand-in with no difference from today's but those this specification allows.
- **SC-002**: The published website is smaller by at least the size of the example content (about 1.8 MB of files under `examples/`), and no page that opens no example reads any example file.
- **SC-003**: On a connection of 10 Mbit/s, Atlas's first level shows within 3 seconds of opening the IDE in a fresh browser, and within 1 second on a later visit of the same published version.
- **SC-004**: A second visit with the same published version reads no example file over the network.
- **SC-005**: With GitHub blocked, a visitor who never visited sees the message of FR-014 within 10 seconds, and Atlas opens within 3 seconds of trying again once GitHub is reachable.
- **SC-006**: The program, with the network cut off, passes its tests and makes a project from each example as before.
- **SC-007**: Across a showcase walk, the number of requests to GitHub is at most the number of distinct example files the walk shows, and none of them is a request to GitHub's API.

## Assumptions

- Plicea's repository stays public, and `raw.githubusercontent.com` keeps serving a public repository's files at a commit, without a sign-in, with headers that let a web page read them. It is reachable from visitors' browsers and from the cloud sessions that build and test Plicea; jsDelivr is not reachable from the cloud sessions, which is why it is not used.
- The website at plicea.net is published from a commit of Plicea's `develop` that is on GitHub (spec 103); a publication names that commit. The former showcase address forwards to plicea.net (spec 104), so it needs nothing of its own.
- Plicea pull request 9 merges first: it makes one example a unit a page loads lazily, and gives the program the examples for its wizard. This feature changes where the showcase's examples come from, not how the program gets them.
- The showcase keeps visitors' changes in the browser as it does today; how they are kept beside the files read from GitHub is a question of the plan.
- What is written about a level being read before its documents (FR-006) is bounded by the example's form on disk (spec 096): each level lists what it holds, so no listing of the repository is needed.
- Real git in the browser (cloning, log, branches, commits against the repository), writing to GitHub and signing in to GitHub are out of scope; they belong to a later feature of a hosted Plicea.
