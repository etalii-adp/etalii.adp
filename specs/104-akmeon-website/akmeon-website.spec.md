# Feature Specification: Akmeon, the ADP Documentation as Its Own Website at akmeon.net

**Feature Branch**: `features/104-akmeon-website`

**Created**: 2026-12-06

**Status**: Draft, awaiting Peter's approval. Peter answered the three decision cards of the thread "Move ADP documentation to akmeon.net" on 2026-12-06: card 1 "The whole documentation site" (19:16 UTC), card 3 "Akmeon, documenting ADP" (19:16 UTC), and card 2 "Other", followed by his message of 19:39 UTC: the address `https://etalii.net/adp` becomes a new page with the basic thinking of ADP (FR-027 to FR-032). Amended the same day (Peter, 19:49 UTC: "json schemas also need to be moved."): the JSON Schemas move to akmeon.net too (FR-033 to FR-038). Approved by Peter on 2026-12-06 (decision card "Approve spec 104", 19:49 UTC) before that amendment.

**Input**: Peter, 2026-12-06 19:11 UTC: "now also move the documentation that lives in https://etalii.net/adp/about/ and the corresponding git repositories to akmeon.net and the etalii.adp.ide.akmeon repo. with a github page publish in etalii.adp.ide.akmeon.site. Same publish as with the plicea."

## Context

ADP's documentation site is published at `https://etalii.net/adp/` by the repository `etalii-adp/etalii.adp.site`. Since 2026-11-27 its start page is `https://etalii.net/adp/about/`, because `/adp/` shows the start page of the hosted experiment, now Plicea. Behind that start page is one site with one sidebar: the About page, the documentation (`/adp/docs/`, with the research articles), the tool catalogue (`/adp/tools/`) and the reference of the specification and definition languages (`/adp/disl/`, `/adp/did/` and the others), with the refresh procedures that copy the catalogue, the screenshots and the host states into it. The same deployment also serves, from that repository, the Notion add-ons at `https://etalii.net/adp-notion/` and Plicea's showcase at `https://etalii.net/adp/experiment/hosting/`, and the JSON Schemas of the languages at the addresses their `$id` names (`https://etalii.net/adp/<language>/schema/<version>/...`), which hundreds of files across the organization's repositories refer to.

Peter registered `akmeon.net` and created the repositories `etalii-adp/etalii.adp.ide.akmeon` and `etalii-adp/etalii.adp.ide.akmeon.site`. Akmeon was reserved on 2026-12-06 for the place where tool engineers make tool types, with the tagline "where every tool is forged for its task"; the documentation of ADP's tools and languages is the first thing published under that name.

This feature does for the documentation what spec 103 did for Plicea: the site's source moves, with its history, to `etalii.adp.ide.akmeon`, and `etalii.adp.ide.akmeon.site` builds it from there and publishes it at `https://akmeon.net`.

What Peter asks, and where it is required:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The documentation of etalii.net/adp/about moves to akmeon.net (card 1: the whole documentation site) | FR-010 to FR-015 |
| C2 | Its git repository moves to `etalii.adp.ide.akmeon` | FR-016 to FR-021 |
| C3 | A GitHub Pages publication from `etalii.adp.ide.akmeon.site`, the same as Plicea's | FR-001 to FR-009 |
| C4 | What the old addresses at etalii.net do (card 2 and Peter's message: the start address shows ADP's thinking, a moved page's address leads to its page) | FR-022 to FR-026 |
| C5 | What the site is called (card 3: Akmeon, documenting ADP) | FR-012, FR-013 |
| C7 | The JSON Schemas move to akmeon.net as well (Peter, 2026-12-06 19:49 UTC) | FR-033 to FR-038 |
| C6 | etalii.net/adp becomes a new page with the basic thinking of ADP, pointing to akmeon.net for the specialized tools and plicea.net for tying them together (Peter, 2026-12-06 19:39 UTC) | FR-027 to FR-032 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A visitor opens akmeon.net and finds ADP's documentation (Priority: P1)

A visitor types `akmeon.net` in a browser. The page that opens is the start page the documentation site shows today at `etalii.net/adp/about/`, under the name Akmeon, over a secure connection. From it the visitor reaches the documentation, the research articles, the tool catalogue and the language reference, all on akmeon.net.

**Why this priority**: Without the domain serving the site, nothing else of this feature is visible.

**Independent Test**: Open `https://akmeon.net/` and `http://www.akmeon.net/` in a fresh browser; both end on the start page over HTTPS. Follow the start page's ways on to the documentation and the tools, then open a language reference page; every page opens on akmeon.net.

**Acceptance Scenarios**:

1. **Given** the site is published, **When** a visitor opens `https://akmeon.net/`, **Then** the start page shows, with the content the start page at `etalii.net/adp/about/` shows today, under the name Akmeon.
2. **Given** the site is published, **When** a visitor opens `http://akmeon.net/` or `https://www.akmeon.net/`, **Then** the browser ends on `https://akmeon.net/`.
3. **Given** any page of the site is open, **When** the visitor follows a link to another page of the documentation, the catalogue or the reference, **Then** the page opens on akmeon.net, not on etalii.net.

---

### User Story 2 - A visitor follows an old link (Priority: P1)

A visitor follows a bookmark, a search result or a link in a README to a page of the old site, such as `https://etalii.net/adp/docs/terminology/` or `https://etalii.net/adp/tools/`. They end on the same page at akmeon.net. A program that reads a JSON Schema by an old etalii.net address still gets the schema.

**Why this priority**: Every repository of the organization, the extension listings and the published articles link to etalii.net/adp; breaking those links breaks the way people find ADP, and breaking the schemas breaks the tools.

**Independent Test**: Open ten old addresses of different kinds (start page, a documentation page, a research article, the catalogue with a filter, a tool's page, a reference page) and check each ends on the matching akmeon.net page; fetch three schemas at their old etalii.net addresses and check each is the schema itself.

**Acceptance Scenarios**:

1. **Given** the move is done, **When** a visitor opens an address of a moved page under `https://etalii.net/adp/`, **Then** the browser ends on the same page at akmeon.net, with its query kept.
2. **Given** the move is done, **When** a program fetches a schema at its old address under `https://etalii.net/adp/`, **Then** it gets that schema itself, not a redirect page.
3. **Given** the move is done, **When** a visitor opens `https://etalii.net/adp-notion/`, **Then** they get the Notion add-ons as today; **When** they open `https://etalii.net/adp/experiment/hosting/` or a page below it, **Then** they arrive at the same page of Plicea at `https://plicea.net/`; `https://etalii.net/adp/` itself shows the principles page (User Story 5).

---

### User Story 3 - A change to the documentation reaches akmeon.net by itself (Priority: P2)

A thread merges a change to the documentation, or a refresh procedure merges a new catalogue, into `develop` of `etalii.adp.ide.akmeon`. Without anybody starting anything by hand, akmeon.net shows the change shortly after. Peter can also start a publication by hand at any time.

**Why this priority**: The site is kept current by refresh procedures that merge by themselves; a publication that waits for a person falls behind them.

**Independent Test**: Merge a visible change into `etalii.adp.ide.akmeon`, wait, and check akmeon.net shows it; start the publish workflow of `etalii.adp.ide.akmeon.site` by hand and check it publishes.

**Acceptance Scenarios**:

1. **Given** a change merges into `develop` of `etalii.adp.ide.akmeon`, **When** at most 30 minutes have passed, **Then** akmeon.net shows that change.
2. **Given** the site's build or one of its checks fails, **When** the publish workflow runs, **Then** nothing is published, akmeon.net keeps the last good publication, and the failed run is visible in the Actions of `etalii.adp.ide.akmeon.site`.
3. **Given** Peter starts the publish workflow by hand, **When** it ends, **Then** akmeon.net shows what `develop` of both repositories holds at that moment.

---

### User Story 4 - Work on the documentation goes on in its new repository (Priority: P2)

A thread that adds a research article, refreshes the tool catalogue or changes a reference page works in `etalii.adp.ide.akmeon` exactly as it worked in `etalii.adp.site`: the same commands, the same checks on its pull request, the same refresh procedures, which open and merge their pull requests by themselves.

**Why this priority**: The move is only finished when nobody needs the old repository for documentation work.

**Independent Test**: Run each refresh procedure once against `etalii.adp.ide.akmeon` and see its pull request open, pass its checks and merge; open a pull request with a one-word change to a documentation page and see the same checks run as in `etalii.adp.site` today.

**Acceptance Scenarios**:

1. **Given** the move is done, **When** a refresh procedure runs, **Then** it opens its pull request in `etalii.adp.ide.akmeon` and that pull request merges once its checks pass.
2. **Given** a moved file, **When** a person reads its history in `etalii.adp.ide.akmeon`, **Then** it shows the commits made to it in `etalii.adp.site`.

### User Story 5 - A visitor opens etalii.net/adp and learns what ADP is for (Priority: P1)

A visitor opens `https://etalii.net/adp/`. Instead of a tool or a documentation index, they find one page that says why ADP exists and the thinking behind it: the growth of information that knowledge workers face, ADP's answer of simplicity, known practices and pragmatism, and its principles. The page tells them where each stream lives: the specialized tools are made on akmeon.net, and they are tied together on plicea.net.

**Why this priority**: etalii.net/adp is the address ADP has been known by; after the move it is where the thinking behind both streams is kept, and the first thing many visitors see.

**Independent Test**: Open `https://etalii.net/adp/` in a fresh browser; read the page; follow its links to akmeon.net and plicea.net.

**Acceptance Scenarios**:

1. **Given** the move is done, **When** a visitor opens `https://etalii.net/adp/` or `https://etalii.net/`, **Then** the principles page shows, over HTTPS.
2. **Given** the principles page is open, **When** the visitor reads it, **Then** it says why ADP exists, its approach and its principles, and that the specialized tools are developed on akmeon.net and are tied together on plicea.net, with a link to each.
3. **Given** the principles page is open, **When** the visitor follows the link to akmeon.net or plicea.net, **Then** that site's start page opens.

### Edge Cases

- An address that does not exist on akmeon.net shows the site's own not-found page, which names Akmeon and leads back to the start page.
- An old address of a page that the site already redirected before the move (a retired catalogue facet, a renamed tool) ends on the current page at akmeon.net in one hop of the visitor's eye, not on a page that no longer exists.
- The certificate of akmeon.net is not issued right after the domain is set up; the site is reachable over HTTP until it is, and HTTPS is enforced as soon as it is issued.
- A pull request open in `etalii.adp.site` at the moment of the move, including one opened by a refresh procedure, is merged before it or carried to `etalii.adp.ide.akmeon`; none is lost.
- A refresh procedure that runs during the move writes to one repository only, never to both.

## Requirements *(mandatory)*

### Functional Requirements

**The repositories and the domain**

- **FR-001**: The site **MUST** be published from the repository `etalii-adp/etalii.adp.ide.akmeon.site` and served at `https://akmeon.net/`; the site's source **MUST NOT** be kept in that repository, only what the publication adds to it.
- **FR-002**: `http://akmeon.net/` and `https://www.akmeon.net/` **MUST** end on `https://akmeon.net/`, and HTTPS **MUST** be enforced once the certificate is issued.
- **FR-003**: The domain `akmeon.net` **MUST** be verified for the etalii-adp organization, so that no other account can serve a website at it.
- **FR-004**: Both repositories **MUST** be set up as etalii.adp's `docs/new-repository.md` asks of every repository in the organization, and each **MUST** have its principles in etalii.adp's `.specify/memory/repositories/`.

**The publication**

- **FR-005**: A publish workflow in `etalii.adp.ide.akmeon.site` **MUST** build the site from `develop` of `etalii.adp.ide.akmeon` with the site's own build and checks, and publish it, naming in each publication the commits of both repositories it was built from.
- **FR-006**: The publish workflow **MUST** publish a change that reaches `develop` of either repository within 30 minutes without anybody starting it, and **MUST** run when started by hand. It **MUST NOT** need a token that writes to another repository.
- **FR-007**: When any step of the publish workflow fails, it **MUST** publish nothing, so akmeon.net keeps the last publication.
- **FR-008**: Before it publishes, the publish workflow **MUST** check that the start page, the documentation start page, the tool catalogue, the reference start page of every language and the not-found page are in what it is about to publish.
- **FR-009**: On a pull request into `develop` of `etalii.adp.ide.akmeon.site`, the same build **MUST** run as a check, without publishing.

**The site at akmeon.net**

- **FR-010**: akmeon.net **MUST** publish every page the site publishes today under `https://etalii.net/adp/`, apart from those of Plicea, at the same path without the leading `/adp` (`/adp/docs/terminology/` becomes `/docs/terminology/`).
- **FR-011**: The start page at `https://akmeon.net/` **MUST** be the page published today at `https://etalii.net/adp/about/`; `/about/` on akmeon.net **MUST** end on `/`.
- **FR-012** *(card 3)*: The site's title, header, browser tab and sharing card **MUST** name Akmeon, with its tagline "where every tool is forged for its task"; where a page means the family of tools, the languages or the project, it **MUST** keep saying ADP, as Plicea's pages do.
- **FR-013** *(card 3)*: The start page **MUST** say in its first lines that Akmeon is where ADP's tools and languages are documented, so a visitor who arrives from an old ADP link sees at once that they are in the right place.
- **FR-014**: Every link between pages of the site **MUST** stay on akmeon.net; a link to Plicea, to the Notion add-ons or to a schema **MUST** use its own address.
- **FR-015**: The site **MUST** follow the rules of ADP's web documentation: ADP's words as the terminology defines them, no references to commits, and screenshots only as illustration, never as evidence.

**The move of the source**

- **FR-016** *(card 1)*: The source of the documentation site in `etalii.adp.site` (the pages, the content, the catalogue, the reference, the refresh procedures and their sources, the scripts, the tests and the checks) **MUST** move to `etalii.adp.ide.akmeon`, with the history of its files kept, in one cut-over.
- **FR-017**: After the move, `etalii.adp.ide.akmeon`'s Build workflow **MUST** run every check that `etalii.adp.site`'s Build runs on the site today, on every pull request into its `develop`, and `develop` **MUST** require them before a pull request merges, as `etalii.adp.site`'s `develop` does today.
- **FR-018**: After the move, the refresh procedures **MUST** run from `etalii.adp.ide.akmeon`, open their pull requests there and merge them by themselves as they do today; the procedures' own documents **MUST** name the new repository.
- **FR-019**: After the move, `etalii.adp.site` **MUST** no longer hold the documentation site's source; it **MUST** keep only what publishes etalii.net (FR-022 to FR-026), and its README and `CLAUDE.md` **MUST** name `etalii.adp.ide.akmeon` as the home of the documentation.
- **FR-020**: The specifications of the site (etalii.adp's `specs/etalii.adp.site/` and the features since) **MUST** stay in etalii.adp; file paths in plans and tasks still to be done **MUST** be read as `etalii.adp.ide.akmeon/...`, and the site's principles in `.specify/memory/repositories/etalii.adp.site.md` **MUST** move to the principles of `etalii.adp.ide.akmeon`.
- **FR-021**: The content the site takes from other repositories (etalii.adp's specifications, research and terminology, the hosts' tool lists and screenshots, the Notion "Tools" database) **MUST** keep its source where it is; only the site that reads it moves.

**The old addresses at etalii.net**

- **FR-022** *(card 2)*: Every address under `https://etalii.net/adp/` of a page that moved **MUST** end on the same page at akmeon.net (FR-010), with its query kept, including the addresses the site already redirects today.
- **FR-023**: Every JSON Schema the site serves today under `https://etalii.net/adp/` **MUST** stay served at that address as the schema itself, not a redirect page, so a document or program that names the old address keeps working (FR-036).
- **FR-024**: `https://etalii.net/adp-notion/` (the Notion add-ons) **MUST** keep working as it does today, published by `etalii.adp.site`; `https://etalii.net/adp/experiment/hosting/` and every page below it (Plicea's former showcase) **MUST** lead to the same page at `https://plicea.net/`, with its query and fragment; the root of `https://etalii.net/` **MUST** lead to the principles page (FR-027).
- **FR-025**: A change that reaches the Notion add-ons or Plicea **MUST** still reach etalii.net as it does today.
- **FR-026**: Links to pages of the documentation in the `README.md`, `CLAUDE.md` and documentation of the organization's repositories **MUST** name the akmeon.net address; a schema address is changed as FR-034 says.

**The principles page at etalii.net/adp**

- **FR-027** *(card 2, Peter's message)*: `https://etalii.net/adp/` **MUST** show a new page with the basic thinking of ADP, in place of Plicea's start page, published by `etalii.adp.site`.
- **FR-028**: The page **MUST** say, following Peter's guidance (Appendix A): why ADP exists (the ever-growing amount of data, information and knowledge that knowledge workers, technical and non-technical, must cope with, far beyond what was predicted a decade ago for the internet of things); that ADP meets it with simplicity, known practices and pragmatism; and its principles: specialization instead of generalization, with tools that people create and share and that the community selects and evolves; understanding of the structure is key, against silos and vendor lock-in; keep it simple, by distilling existing methodologies, experience and understanding with as little friction as possible; and that people understand visual data best while AI, agents and software work best with text, so ADP combines both worlds to the benefit of each.
- **FR-029**: The page **MUST** say that the specialized tools (diagrams, designers and editors) are developed on `https://akmeon.net`, that they are tied together on `https://plicea.net` so that structural complexity is reduced, and that the thinking behind both is kept on `https://etalii.net/adp`; it **MUST** link both sites.
- **FR-030**: The page **MUST** use ADP's words as the terminology defines them, **MUST NOT** refer to commits, and **MUST** read well in both colour themes and at phone width.
- **FR-031**: The page **MUST** have one source, kept in `etalii.adp.site`, and changing its text **MUST** be a change to that one file.
- **FR-032**: Plicea's start page **MUST** be reached at `https://plicea.net/` (and through the forward of FR-024); a link that pointed to `https://etalii.net/adp/` or `https://etalii.net/adp/experiment/hosting/` for Plicea **MUST** be changed to `https://plicea.net/`.

**The JSON Schemas**

- **FR-033** *(Peter, 19:49 UTC)*: Every JSON Schema of ADP's languages (ATD, DISL, DID, DESL, DED, EDSL, EDD, and FBL, and the retired format that moved into DISL and DID) **MUST** be published at akmeon.net, at the address of FR-010 (`https://akmeon.net/<language>/schema/<version>/<file>`), and each schema's `$id` **MUST** name that address.
- **FR-034**: Every reference to a schema's etalii.net address in the organization's repositories (the specifications, their examples and fixtures, the definitions, the copies the hosts keep of them, and the documentation) **MUST** name the akmeon.net address after the move, so a new document names akmeon.net. A copy a host keeps of etalii.adp's files **MUST** change by refreshing it from etalii.adp, not by hand.
- **FR-035**: Moving a schema's address **MUST NOT** change what the schema accepts or refuses: apart from its own address and the addresses of the schemas it refers to, each schema **MUST** be the same as before, and its version **MUST** stay the same.
- **FR-036**: A document that names a schema by its old etalii.net address **MUST** stay valid and **MUST** open, validate and save in every host exactly as a document that names the akmeon.net address; a host **MUST NOT** rewrite that address when it saves a document the user did not change there.
- **FR-037**: Each language's specification **MUST** state that its schemas are published at akmeon.net and that the etalii.net address is an older name of the same schema.
- **FR-038**: Every check that validates examples, fixtures or definitions against the schemas **MUST** pass after the move in every repository, as it passes before.

### Key Entities

- **The site**: what is published at akmeon.net: the start page, the documentation with its research articles, the tool catalogue and the language reference, built by one run of the publish workflow from named commits of `etalii.adp.ide.akmeon` and of `etalii.adp.ide.akmeon.site`.
- **A publication**: one successful run of the publish workflow; akmeon.net always shows the last one.
- **An old address**: an address under `https://etalii.net/adp/` that served a page of the site before the move, and now ends on its page at akmeon.net.
- **The principles page**: the one page at `https://etalii.net/adp/` that keeps the thinking behind ADP and points to akmeon.net and plicea.net.
- **A schema address**: the address a schema's `$id` names, at akmeon.net after the move; its former address under `https://etalii.net/adp/` keeps serving the same schema.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A visitor who opens akmeon.net sees the start page over HTTPS within 3 seconds on an ordinary connection.
- **SC-002**: Every page published at etalii.net/adp before the move, apart from Plicea's, is reachable at akmeon.net, and no link on a published page of akmeon.net leads to an etalii.net/adp page of the site.
- **SC-003**: 100% of a sample of 50 old addresses, drawn from the site's page list before the move, end on their page at akmeon.net; 100% of the schemas answer at their akmeon.net address and at their old etalii.net address with the schema itself.
- **SC-004**: A change merged into `etalii.adp.ide.akmeon` is visible on akmeon.net within 30 minutes, with no step done by hand, and a failed build leaves akmeon.net unchanged in 100% of cases.
- **SC-005**: Each refresh procedure runs once from `etalii.adp.ide.akmeon` and its pull request merges by itself; every moved file shows its earlier commits in its history.
- **SC-006**: A new visitor arriving from an old ADP link understands within 10 seconds that they are on ADP's documentation (the project's onboarding check).
- **SC-007**: A visitor who opens `https://etalii.net/adp/` can say after one read why ADP exists, name its principles, and reach akmeon.net and plicea.net in one click each.

- **SC-008**: After the move no file in the organization's repositories names a schema by its etalii.net address, apart from documents kept on purpose to show that the old address still works, and every validation check passes.
## Assumptions

- Card 1 (Peter, 2026-12-06): the start page, the documentation with the research articles, the catalogue and the reference move together, because they are one site with one sidebar and shared procedures.
- Peter, 2026-12-06 22:38 UTC ("The old experimental website is still active on: https://etalii.net/adp/experiment/hosting/"): Plicea's former showcase at etalii.net is retired and forwards to plicea.net (FR-024, FR-032, amended).
- Card 2 (Peter, 2026-12-06, "Other" and his message): the address `https://etalii.net/adp/` becomes the principles page. Read with it: the other addresses of moved pages still lead to their page on akmeon.net, so links into the documentation keep working, and the schemas, Plicea's showcase and the Notion add-ons stay at etalii.net; no full copy of the site is kept there.
- Card 3 (Peter, 2026-12-06): "Akmeon, documenting ADP".
- The text of the principles page is written from Peter's guidance and in his order; its wording is settled with him in the pull request that builds it.
- Akmeon's later role as a workbench for tool engineers is not part of this feature; the site leaves room for it but promises nothing of it.
- The move of the source is a move of the whole `etalii.adp.site` repository's history into `etalii.adp.ide.akmeon`, since the site is that repository; what stays in `etalii.adp.site` is a new, smaller publication of etalii.net. The plan says how.
- The schema addresses move to akmeon.net (Peter, 19:49 UTC). About 3,300 files in six repositories name an etalii.net schema address today, most of them examples, fixtures and copies; the plan orders the change so etalii.adp moves first and the hosts follow by refreshing their copies, with the old address accepted throughout (FR-036).
- GitHub Pages cannot answer an old address with an HTTP redirect, so a redirect is a page that sends the browser on; that is how the site redirects today.
- The threads and routines that work on the site (the refresh procedures, the nightly documentation check, the catalogue sync, the upkeep routine) are told before the cut-over, and their briefs name the new repository afterwards.
- Peter does the steps only an owner can do: the repositories' settings and `develop` ruleset, the GitHub App of the refresh procedures and its secrets in the new repository, the Pages source, the DNS records at the registrar, the domain verification for the organization, the custom domain and HTTPS. The plan lists them for him.
- Both repositories are public, as every repository of the organization is, so GitHub Pages and its build minutes are free.

## Appendix A - Peter's guidance for the principles page (2026-12-06 19:39 UTC, verbatim)

> Approximately a decade ago the thinking arose that the world would be overwhelmed with an avalanche of information, created by the enormous increase of sensory data provided by the internet of things era.
> In retrospect, and with the current rise of AI and the digital content it can produce, this legacy prediction seems like a small joke.
>
> The ADP initiative is an effort that attempts to solve the ever increasing complexity that is happening in today's world of information. Knowledge workers, both technical and non-technical all feel the pressure that comes with the need to cope with exponential increases in data, information and knowledge.
>
> In stark contrast with similar solutions and endeavors, ADP aims to approach this paradigm shift with simplicity, known practices and pragmatism.
>
> For this, it strictly applies the three distinct concepts below:
>
> * Specialization instead of generalization => We all know standards and generic visualizations, however a potential better approach is to make specialized visualizations that are easier to use and apply for people working on same and similar concepts. And additionally make it possible for people to create and share their specialized tools like diagrams, designers and editors in a way that the community selects and evolves the best tool for the job.
>
> * Understanding of the structure is key => We all know tool landscapes where it is difficult to work on data, information and knowledge because it is shattered across different solution or data silos. Many of nowadays solutions demand full vendor lock-in, whilst not completely facilitating all dimensions needed to maintain the right level of understanding.
>
> * Keep it Simple => No need for even more complex solutions, rather we should distill the essence of already existing methodologies, experience and understanding, and make that available in an as friction-free way as possible.
>
> * People are better at interpreting and understanding visual data. AI, agents and general software systems accelerate with textual (and binary) data. These two worlds need to be combined in a way that both benefit.
>
> For the above, the intent is to have the specialized tool development happening on **https://akmeon.net**, and to tie everything together in a way that also the structural complexity can be reduced new tools will be developed on **https://plicea.net**.
> The principle thinking that backs both streams will be maintained on **https://etalii.net/adp**.
