# Feature Specification: Plicea, the Hosted Experiment as Its Own Website at plicea.net

**Feature Branch**: `features/103-plicea-website`

**Created**: 2026-12-06

**Status**: Completed (2026-12-06). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-06 (decision card "Approve spec 103, and where should Plicea's source live?", option "Approve, move source to plicea"), with the amendment that the hosted experiment's source moves to `etalii.adp.ide.plicea` (FR-018 to FR-023). Amended the same day after Peter named the repositories (project chat, 2026-12-06 18:12 UTC): the code lives in `etalii.adp.ide.plicea`, the website is hosted from `etalii.adp.ide.plicea.site`.

**Input**: Peter, 2026-12-06 (thread "Name the hosted IDE host"): "I have the domain name plicea.net and want to project it onto a github pages. Can this website also be hosted in a subfolder of etalii.adp.ide.plicea?", then: "spec it, but I already created the repo: etalii.adp.ide.plicea. Make a build action for the hosted website page. simple structure should be: / => splashscreen eyecatcher as per current splashscreen, /login, /docs, /admin, /ide".

## Context

The hosted experiment (`hosts/_experiments/hosted/` in etalii.adp, the solution IDE concept of specs 096 to 102) is named **Plicea** since 2026-12-06 (Peter's decision card in that thread), with the tagline "where every context unfolds". Today it is published only as part of the ADP website, at `https://etalii.net/adp/experiment/hosting/`, by the deploy of `etalii.adp.site`. Peter registered the domain `plicea.net` and created the repository `etalii-adp/etalii.adp.ide.plicea` for it.

This feature gives Plicea a repository and a website of its own: the hosted experiment's source moves to `etalii.adp.ide.plicea`, and the repository `etalii.adp.ide.plicea.site` builds Plicea's pages from it, adds the documentation and publishes both at `https://plicea.net`, with five addresses at the top: the splash page, sign-in, documentation, administration portal and IDE.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | plicea.net serves a website published from the repository `etalii.adp.ide.plicea.site` (Peter, 2026-12-06 18:12 UTC) | FR-001 to FR-004 |
| C2 | A build action in that repository builds and publishes the website | FR-005 to FR-009 |
| C3 | `/` shows the splash screen eye-catcher as the current splash page does | FR-010 |
| C4 | `/login`, `/admin` and `/ide` are the sign-in page, the administration portal and the IDE | FR-011 to FR-013 |
| C5 | `/docs` is documentation | FR-014 to FR-017 |
| C6 | Plicea's source lives in `etalii.adp.ide.plicea` (Peter's card, 2026-12-06) | FR-018 to FR-023 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A visitor opens plicea.net and lands on the splash page (Priority: P1)

A visitor types `plicea.net` in a browser. The page that opens is Plicea's splash page, the eye-catcher the hosted experiment's start page shows today, carrying the name Plicea and its tagline, over a secure connection. From it the visitor can go on to sign in or to read the documentation.

**Why this priority**: Without the domain serving the website, nothing else of this feature is visible.

**Independent Test**: Open `https://plicea.net/` and `http://plicea.net/` in a fresh browser; both end on the splash page over HTTPS, with no certificate warning.

**Acceptance Scenarios**:

1. **Given** the website is published, **When** a visitor opens `https://plicea.net/`, **Then** the splash page shows, looking and moving as the current splash page does, under the name Plicea.
2. **Given** the website is published, **When** a visitor opens `http://plicea.net/` or `https://www.plicea.net/`, **Then** the browser ends on `https://plicea.net/`.
3. **Given** the splash page is open, **When** the visitor follows its way on to sign in, **Then** `https://plicea.net/login/` opens.

---

### User Story 2 - A visitor tries the IDE and the administration portal (Priority: P1)

A visitor goes from the splash page to sign-in and on into the IDE, works in the example project as the showcase allows today, and opens the administration portal at `/admin`. Everything works at the plicea.net addresses as it does at the current publication.

**Why this priority**: The IDE and the administration portal are what Plicea is; a website that only shows a splash page shows nothing of it.

**Independent Test**: From `https://plicea.net/`, sign in, open the example project in `/ide`, open a document in a tool, and open `/admin`; no page fails to load and no link leads to the old address.

**Acceptance Scenarios**:

1. **Given** the website is published, **When** a visitor opens `https://plicea.net/login/`, `https://plicea.net/ide/` and `https://plicea.net/admin/`, **Then** each shows the page the hosted experiment builds for that address.
2. **Given** a visitor moves between the pages (splash, sign-in, projects, wizard, IDE, administration, collaborate), **When** a page links to another, **Then** the link stays on plicea.net.
3. **Given** a person opens a link of a collaboration started on plicea.net, **When** it opens, **Then** it opens the collaborate page on plicea.net.

---

### User Story 3 - A visitor reads the documentation at /docs (Priority: P2)

A visitor who wants to know what Plicea is opens `/docs` and finds a short documentation of Plicea for its users: what it is for, how to get started, the tools it offers and how to work in the IDE and the administration portal.

**Why this priority**: The splash page and the IDE show Plicea; the documentation explains it. It follows once the website exists.

**Independent Test**: Open `https://plicea.net/docs/`, follow every link in it, and check that every page opens and every link inside plicea.net works.

**Acceptance Scenarios**:

1. **Given** the website is published, **When** a visitor opens `https://plicea.net/docs/`, **Then** a documentation start page shows, with the Plicea name and a way to every documentation page.
2. **Given** a documentation page is open, **When** the visitor follows a link to the IDE, sign-in or the splash page, **Then** that page of plicea.net opens.

---

### User Story 4 - A change to Plicea reaches plicea.net by itself (Priority: P2)

A thread merges a change to Plicea into `develop` of `etalii.adp.ide.plicea`. Without anybody starting anything by hand, plicea.net shows the change shortly after. Peter can also start a publication by hand at any time.

**Why this priority**: Today a change reaches the current publication only when somebody remembers to start the site's deploy; a website that falls behind its source misleads visitors.

**Independent Test**: Merge a visible change to the hosted experiment, wait, and check plicea.net shows it; start the build action in `etalii.adp.ide.plicea.site` by hand and check it publishes.

**Acceptance Scenarios**:

1. **Given** a change merges into `develop` of `etalii.adp.ide.plicea`, **When** at most 30 minutes have passed, **Then** plicea.net shows that change.
2. **Given** the build of the hosted experiment fails, **When** the build action runs, **Then** nothing is published, plicea.net keeps showing the last good publication, and the failed run is visible in the Actions of `etalii.adp.ide.plicea.site`.
3. **Given** Peter starts the build action by hand, **When** it ends, **Then** plicea.net shows what `develop` of `etalii.adp.ide.plicea` and of `etalii.adp.ide.plicea.site` hold at that moment.

### Edge Cases

- An address that does not exist on plicea.net (such as `/nothing`) shows a page that names Plicea and leads back to the splash page, not GitHub's default.
- The administration portal on the published website has no program behind it; it opens as it does at the current publication (the showcase, pre-signed-in, with example data) and never asks for or shows a real credential.
- A visitor who opens an address of the old publication (`https://etalii.net/adp/experiment/hosting/...`) still gets that publication; this feature neither moves nor removes it.
- A page reloaded at a deep address (such as `/ide/` with a project open) opens that page again rather than a "not found" page.
- The certificate of plicea.net is not yet issued right after the domain is set up; the website is reachable over HTTP until it is, and HTTPS is enforced as soon as it is issued.

## Requirements *(mandatory)*

### Functional Requirements

**The repository and the domain**

- **FR-001**: The website **MUST** be published from the repository `etalii-adp/etalii.adp.ide.plicea.site` and served at `https://plicea.net/`; Plicea's code **MUST NOT** be kept in that repository, only what the website adds to it.
- **FR-002**: `http://plicea.net/` and `https://www.plicea.net/` **MUST** end on `https://plicea.net/`, and HTTPS **MUST** be enforced once the certificate is issued.
- **FR-003**: The domain `plicea.net` **MUST** be verified for the etalii-adp organization, so that no other account can serve a website at it.
- **FR-004**: Both repositories, `etalii.adp.ide.plicea` and `etalii.adp.ide.plicea.site`, **MUST** be set up as etalii.adp's `docs/new-repository.md` asks of every repository in the organization (its `develop` branch, delivery by pull request with merge commits, its licence, its `CLAUDE.md`, its Build workflow and access for Claude), and it **MUST** be listed with this project's repositories, so its principles are in etalii.adp's `.specify/memory/repositories/` like every host's.

**The build action**

- **FR-005**: A build action in `etalii.adp.ide.plicea.site` **MUST** build Plicea's pages from `develop` of `etalii.adp.ide.plicea`, with Plicea's own checks, and publish them with the documentation as the website, naming in each publication the commits of both repositories it was built from.
- **FR-006**: The build action **MUST** publish a change that reaches `develop` of `etalii.adp.ide.plicea` or of `etalii.adp.ide.plicea.site` within 30 minutes without anybody starting it, and **MUST** run when started by hand.
- **FR-007**: When any step of the build action fails, it **MUST** publish nothing, so plicea.net keeps the last publication.
- **FR-008**: The build action **MUST** check, before it publishes, that each of `/`, `/login/`, `/docs/`, `/admin/` and `/ide/` has its page in what it is about to publish.
- **FR-009**: On a pull request into `develop` of `etalii.adp.ide.plicea.site`, the same build **MUST** run as a check, without publishing.

**The addresses**

- **FR-010**: `/` **MUST** show the splash page as the hosted experiment builds it, under the name Plicea, with its way on to sign-in and a way to `/docs`.
- **FR-011**: `/login/` **MUST** be the hosted experiment's sign-in page.
- **FR-012**: `/admin/` **MUST** be the hosted experiment's administration portal (spec 101), as it opens on the current publication.
- **FR-013**: `/ide/` **MUST** be the hosted experiment's IDE. Every other page the hosted experiment builds (`/projects/`, `/wizard/`, `/collaborate/`, `/offline/`) **MUST** be published at its address too, and every link between the pages **MUST** stay on plicea.net.

**The documentation**

- **FR-014**: `/docs/` **MUST** be a documentation start page that links every documentation page.
- **FR-015**: The documentation **MUST** say, for a person who uses Plicea: what Plicea is, how to get started (splash, sign-in, opening a project), the tools it offers, how to work in the IDE, how the administration portal is used, and that the website shows example data that lives in the browser.
- **FR-016**: The documentation **MUST** follow the rules of ADP's web documentation: ADP's words as the terminology defines them, no references to commits, and screenshots only as illustration, never as evidence.
- **FR-017**: The documentation **MUST** have one source, kept in `etalii.adp.ide.plicea.site` as part of the website; a change to Plicea that changes what the documentation says **MUST** be followed by the documentation change in that repository.

**The move of the source**

- **FR-018**: Everything under etalii.adp's `hosts/_experiments/hosted/` (pages, program, tests, example data, documents) **MUST** move to `etalii.adp.ide.plicea`, with the history of its files kept, so `git log` of a moved file shows the commits made to it in etalii.adp.
- **FR-019**: After the move, `etalii.adp.ide.plicea`'s Build workflow **MUST** run every check of the hosted experiment that etalii.adp's Build workflow runs today (its `hosted-experiment` and `hosted-large` jobs), on every pull request into its `develop`.
- **FR-020**: After the move, etalii.adp **MUST** no longer hold the hosted experiment's source or run its checks; the folder **MUST** be left with only a README that names the new repository, and every link in etalii.adp that pointed into the folder **MUST** point to the new repository.
- **FR-021**: The specifications of the hosted experiment (specs 096 to 103) **MUST** stay in etalii.adp, and their file paths in plans and tasks still to be done **MUST** be read as `etalii.adp.ide.plicea/...`, as for every host repository.
- **FR-022**: The current publication at `https://etalii.net/adp/experiment/hosting/` and the start page at `https://etalii.net/adp/` **MUST** keep working after the move, built from `etalii.adp.ide.plicea` in place of etalii.adp.
- **FR-023**: No open work on the hosted experiment **MUST** be lost by the move: a pull request open against etalii.adp's folder at the moment of the move **MUST** either merge before it or be carried to the new repository.

### Key Entities

- **The website**: what is published at plicea.net: the hosted experiment's pages and the documentation, built together by one run of the build action from named commits of `etalii.adp.ide.plicea` and of `etalii.adp.ide.plicea.site`.
- **A publication**: one successful run of the build action; plicea.net always shows the last one.
- **The documentation**: the pages under `/docs/`, written for people who use Plicea.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A visitor who opens plicea.net sees the splash page over HTTPS within 3 seconds on an ordinary connection.
- **SC-002**: All five addresses (`/`, `/login/`, `/docs/`, `/admin/`, `/ide/`) open their page on the first try, and no link on any published page leads off plicea.net to the old publication.
- **SC-003**: A change merged into the hosted experiment is visible on plicea.net within 30 minutes, with no step done by hand.
- **SC-004**: A failed build leaves plicea.net unchanged in 100% of cases.
- **SC-005**: A new visitor can get from the splash page into the example project in the IDE in under one minute without reading anything, and finds in `/docs` how to do it in under two minutes (the project's onboarding check).
- **SC-006**: After the move, every check of the hosted experiment that passed in etalii.adp passes in `etalii.adp.ide.plicea` on its first pull request, and every moved file shows its earlier commits in its history.

## Assumptions

- The hosted experiment's source moves to `etalii.adp.ide.plicea` (Peter's card, 2026-12-06); its folder in that repository is the repository's root, unless the plan finds a reason for a subfolder.
- The threads working on the hosted experiment when the move happens are told beforehand, so their work lands before the move or is carried over.
- The published website runs, like the current publication, with the experiment's in-browser example data (the showcase); it has no program or accounts behind it.
- The current publication at `https://etalii.net/adp/experiment/hosting/` and the experiment's start page at `https://etalii.net/adp/` keep their addresses; whether they later point to plicea.net is a separate decision. Decided since by spec 104 (Peter, 2026-12-06): `https://etalii.net/adp/` is ADP's principles page, and `https://etalii.net/adp/experiment/hosting/` forwards to plicea.net.
- The rename of what the pages show to Plicea is done by its own change (thread "Create a user interface mockup") and is not part of this feature; this feature relies on it.
- Peter does the steps only an owner can do: the DNS records at the registrar, the domain verification for the organization, and any setting a repository owner must change by hand. The plan lists them for him.
- The repository is public, as every repository of the organization is, so GitHub Pages and its build minutes are free.
