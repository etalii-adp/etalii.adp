---
id: principles-plicea-site
type: architecture-design
title: Plicea website principles
status: draft
parent: site
---
<!--
Sync Impact Report
- Version: template → 1.0.0, first ratification on 2026-12-06 by spec 103-plicea-website (task T002).
- Templates: plan, spec and tasks templates unchanged; no follow-ups.
-->
> These are the principles of [`etalii.adp.ide.plicea.site`](https://github.com/etalii-adp/etalii.adp.ide.plicea.site), the website of Plicea at plicea.net, written here on 2026-12-06 by spec [103-plicea-website](../../../specs/103-plicea-website/plicea-website.spec.md): that repository has no Spec Kit setup of its own, and its features are specified in etalii.adp. A plan whose code lands in `etalii.adp.ide.plicea.site` checks them beside [etalii.adp's own](../constitution.md). Amend them here, with a pull request into etalii.adp.

# Principles

## Terminology

ADP's words are defined once, in the ADP glossary, `docs/terminology.md` in etalii.adp (https://github.com/etalii-adp/etalii.adp/blob/develop/docs/terminology.md). ADP offers **tools**, each of one kind: a **diagram**, a **designer** or an **editor**. **Plicea** is the hosted experiment of ADP, whose code is in `etalii.adp.ide.plicea`. A **publication** is one deployment of plicea.net, of one commit of each of the two repositories.

## Core Principles

### I. No Code of Plicea Here

- The website MUST take every page of Plicea from the build of `etalii.adp.ide.plicea`'s `develop`, and MUST NOT hold a copy, a fork or a patch of one.
- What the repository adds is the documentation under `docs/`, the not-found page `404.html`, and what puts a publication together. A file of the website MUST NOT replace a file of Plicea's build; `assemble.mjs` refuses it.

Rationale: a page kept in two repositories is two pages, and the one a visitor sees is the one nobody changed.

### II. Every Address Answers

- A publication MUST answer `/`, `/login/`, `/docs/`, `/admin/` and `/ide/`, each as a folder with an `index.html`, and any other address with the not-found page. A run that cannot show all of them MUST publish nothing.
- Every link of the documentation MUST lead to a page of the site or be an https address.
- `/version.json` MUST name the commits of both repositories the publication was built from.

Rationale: plicea.net is the address people are given; an address that answers nothing, or a page that cannot say what it was built from, cannot be put right.

### III. Truthful Documentation (NON-NEGOTIABLE)

- The documentation MUST describe Plicea as a person using it finds it, and MUST NOT claim what the published pages do not do. Planned work MAY be shown only when labelled as such.
- It MUST NOT refer to commits, and a screenshot MUST only illustrate a tool, never be presented as evidence.
- A new person MUST be able to start from the documentation without an error or a hurdle.

Rationale: a reader who meets a promise the pages do not keep does not come back.

### IV. Simplicity

Pages are plain HTML on Plicea's own colours (`/common/css/tokens.css`), in both themes, with no framework and no build step of their own. Hosting is GitHub Pages, deployed from an Actions workflow, and nothing else. A dependency or a service MUST be justified by a current requirement.

Rationale: a website that needs more than its source and Plicea's build to be published breaks on the day nobody remembers why.

## Publication and Technology Constraints

- plicea.net is served by GitHub Pages from this repository, with the custom domain set in the repository's Pages settings and HTTPS enforced; `www.plicea.net` redirects to `plicea.net`.
- The Publish workflow publishes on a change to `develop`, by hand, and every 15 minutes when `etalii.adp.ide.plicea`'s `develop` moved since the last publication, so a change to Plicea is live within 30 minutes of its merge. A run that fails publishes nothing, and the site stays as it was.
- The Build workflow puts the site together as Publish does, without publishing, on every pull request and on `develop`.
- No page and no file of the repository MUST hold a secret.
- The repository is public and in English only, under the Apache License 2.0.

## Development Workflow

- Work follows GitHub Spec Kit: constitution, specify, (clarify), plan, tasks, implement, with the features specified in etalii.adp under `specs/`.
- Each feature is developed on its own branch, `features/<number>-<name>`, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature reaches `develop`, the integration branch, only through a pull request merged with a merge commit once every check of the Build workflow has passed. Nothing is pushed to `develop` directly, because what is on `develop` is published. When the pull request is merged or closed, the branch is deleted locally and on `origin`, and the worktree removed.
- Every plan MUST include a Constitution Check against these principles; any deviation MUST be recorded with its justification in the plan's complexity-tracking section.

## Governance

These principles supersede other practices in this repository. Amendments are made through `/speckit-constitution`, recorded in version control, and versioned semantically: MAJOR for removing or redefining a principle, MINOR for adding a principle or materially expanding guidance, PATCH for clarifications. Reviews of plans and changes MUST verify compliance with the principles above; runtime guidance for agents lives in the repository's `CLAUDE.md`.

**Version**: 1.0.0 | **Ratified**: 2026-12-06 | **Last Amended**: 2026-12-06
