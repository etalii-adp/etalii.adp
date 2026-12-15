# Feature Specification: Search Visibility of akmeon.net, etalii.net and plicea.net

**Feature Branch**: `features/118-search-visibility` (written on a cloud session's branch, `claude/project-thread-mzlv8n`)

**Created**: 2026-12-15

**Status**: Approved by Peter on 2026-12-15 (12:32 UTC): "Do indeed apply 1 to 6, but also apply the indexnow key on all sites (etalli.net/adp, plicea.net and akmeon.net)", on the proposal "Winning more search clicks for akmeon.net" (https://claude.ai/artifact/S6P3x7gr12gWttdNCPLDNp). Step 1 of that proposal (akmeon.net as a Search Console Domain property, imported into Bing) was done by Peter the same day.

**Input**: Peter, 2026-12-15: the Search Console queries of etalii.net/adp (50 queries, 127 impressions, no clicks), "Create a plan on how we can catch more clicks", then: "we want to aim for diagrams, designers, editors and the likes. We want to be specialized, able to finetune instead of generalize. We want to be able to be open, non commercial and shared, community driven", "can we also link to external pages? Maybe add that per tool as a section with at least 3 to 5 entries?", and the approval above.

## Context

The documentation of ADP moved from etalii.net/adp to akmeon.net on 2026-12-06 (spec 104). The searches that found it then earned impressions but no clicks. Most of them were for a tool that draws, designs or edits something (a dependency diagram, a causal loop diagram, a pipeline diagram, a functional decomposition) or for ADP's language names (DESL, DISL, DED). A tool page of akmeon.net is titled by the tool's bare name and described by its short purpose; the former addresses on etalii.net forward to akmeon.net but ask not to be indexed; no page carries structured data; a tool page links to few related pages; and no site but etalii.net has an IndexNow key.

The aim of the three sites in search follows Peter's three commitments: tools that are diagrams, designers, editors and the like; specialized tools, each made for one task; and open, non-commercial, shared and community driven.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | Step 2: forwarding pages of etalii.net that hand their standing to akmeon.net, in one step | FR-001 to FR-003 |
| C2 | Step 3: search titles and descriptions for the tool and reference pages of the pursued groups | FR-004 to FR-008 |
| C3 | Step 4: structured data on akmeon.net's pages | FR-009 to FR-013 |
| C4 | Step 5: related-tool and reference-to-tool links, and Further reading of 3 to 5 external links per tool | FR-014 to FR-019 |
| C5 | Step 6 and Peter's addition: an IndexNow key on etalii.net, plicea.net and akmeon.net, and a ping after each publication | FR-020 to FR-024 |
| C6 | The three commitments | FR-025 to FR-027 |

## User Scenarios & Testing

### User Story 1 - A search for a specialized tool leads to its page (Priority: P1)

A person searches for "dependency diagram tool", "causal loop diagram" or "azure pipelines stages diagram". The result for akmeon.net names the task and that the tool is open source and free, and shows where the page sits in the site.

**Acceptance Scenarios**:

1. **Given** the tool page of the Dependency graph, **When** its HTML is read, **Then** its title names the task ("Dependency diagram tool") and its description says it is open source and drawn from a text file.
2. **Given** any tool page, **When** its structured data is read, **Then** it describes a free, open source software application under the Apache-2.0 licence, with the hosts it runs in.

### User Story 2 - A former address hands its standing to the new one (Priority: P1)

A search engine revisits an address under etalii.net/adp that moved. It is forwarded to the same page on akmeon.net in one step, and nothing asks it to drop the address without following it.

**Acceptance Scenarios**:

1. **Given** a forwarding page of etalii.net, **When** it is read, **Then** it names its akmeon.net page as canonical, forwards there at once and does not say `noindex`.
2. **Given** a former address whose akmeon.net page itself forwards, **When** it is followed, **Then** it reaches the final page in one step.

### User Story 3 - A reader finds the related tools and the wider literature (Priority: P2)

A reader on a tool page sees the tools related to it, the language reference it is specified in, and three to five external pages on its method or notation.

### User Story 4 - New and changed pages are announced (Priority: P2)

After each publication of akmeon.net, plicea.net or etalii.net, the search engines that take part in IndexNow are told which pages the site has.

## Requirements

### Forwarding pages of etalii.net (C1)

- **FR-001**: A forwarding page of etalii.net **MUST** name its target as canonical and forward to it at once; it **MUST NOT** carry `noindex`.
- **FR-002**: A forwarding page **MUST** lead to the final page in one step, never to another forwarding page (already so since spec 104; kept).
- **FR-003**: The not-found page of etalii.net keeps `noindex`.

### Titles and descriptions (C2)

- **FR-004**: A tool **MAY** have a search title and a search description, kept by the site beside the catalogue's data and keyed by the tool's origin tag.
- **FR-005**: A tool page **MUST** use its search title as the document title and its search description as the page's description where they exist; the heading of the page **MUST** stay the tool's name.
- **FR-006**: The tools of the pursued groups **MUST** have a search title and description: the Dependency graph, the .NET dependency graph, the Causal loop diagram, the Functional decomposition graph, the Azure DevOps pipeline, the Databricks bundle and the RDF graph.
- **FR-007**: A search title **MUST** lead with the task or the tool, not with "ADP", and a search description **MUST** be at most 160 characters.
- **FR-008**: The start page of a language reference **MUST** say in its description what the language is, with the acronym and its expansion.

### Structured data (C3)

- **FR-009**: Every page of akmeon.net that shows a breadcrumb trail **MUST** carry the same trail as a `BreadcrumbList` in JSON-LD.
- **FR-010**: A tool page **MUST** carry a `SoftwareApplication`: name, description, category, the hosts it runs in, a free offer, the Apache-2.0 licence, its address, and its source repositories.
- **FR-011**: The start page of a language reference **MUST** carry a `DefinedTerm` for the language.
- **FR-012**: The start page **MUST** carry a `WebSite` naming Akmeon and the ADP family as "ADP (A Different Perspective)".
- **FR-013**: Structured data **MUST** state only what the page itself shows.

### Links (C4)

- **FR-014**: A tool page **MUST** list up to five related tools: those sharing a focus area with it, most shared first.
- **FR-015**: A tool page whose tool is specified in a language **MUST** link to that language's reference (already so for DISL; kept).
- **FR-016**: The start page of a language reference **MUST** list the tools of the catalogue that are specified in it, where the catalogue says so.
- **FR-017**: A tool page **MUST** have a Further reading section of external links, kept by the site per origin tag beside the catalogue's data, after the Background section.
- **FR-018**: Every tool of FR-006 **MUST** have three to five further reading links; no tool **MAY** have more than five. Each link **MUST** be an https page that exists and that is on the tool's method, notation or format.
- **FR-019**: A further reading link **MUST NOT** repeat a Background link of the same tool.

### IndexNow (C5)

- **FR-020**: etalii.net, plicea.net and akmeon.net **MUST** each serve an IndexNow key file at the root of their host.
- **FR-021**: The publication of each site **MUST** refuse to publish without its key file.
- **FR-022**: After each publication, the publishing workflow **MUST** send the addresses of the site's sitemap to IndexNow for that host.
- **FR-023**: A failed IndexNow request **MUST NOT** fail the publication; it is reported as a warning.
- **FR-024**: etalii.net **MUST** also be able to send the addresses of its forwarding pages once, when started by hand.

### The commitments (C6)

- **FR-025**: The pages that rank aim at tools that are diagrams, designers, editors and the like; no page is written for searches about monitoring products, markets or other companies.
- **FR-026**: Each search title names one task and the one tool made for it.
- **FR-027**: Search descriptions and structured data say that the tools are open source and free, and every tool page links to its source.

## Success Criteria

- **SC-001**: Every tool page of FR-006 has a title naming its task and a description of at most 160 characters (checked by the build).
- **SC-002**: Every page of akmeon.net carries valid JSON-LD with a `BreadcrumbList`; every tool page a `SoftwareApplication` (checked by the build).
- **SC-003**: No forwarding page of etalii.net says `noindex` (checked by assemble.mjs).
- **SC-004**: The three key files are served at the roots of the three hosts, and each publication's run shows the IndexNow request answered 200 or 202.
- **SC-005**: 28 days after publication, akmeon.net's Search Console property shows clicks for at least one pursued group (measured, not checked).

## Assumptions

- GitHub Pages cannot send a 301; an immediate refresh with a canonical link is the forward search engines accept from it.
- One IndexNow key per host; the key of etalii.net stays as it is.
- Further reading links for the tools outside FR-006 follow in later changes, up to five each.
- The how-to pages, the pipeline how-to and an ERD page (steps 7 to 9 of the proposal) are not part of this feature.
