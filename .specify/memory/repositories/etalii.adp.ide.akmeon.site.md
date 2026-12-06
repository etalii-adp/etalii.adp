---
id: principles-akmeon-site
type: architecture-design
title: Akmeon website principles
status: draft
parent: site
---
<!--
Sync Impact Report
- Version: template → 1.0.0, first ratification on 2026-12-06 by spec 104-akmeon-website (task T002), on the model of etalii.adp.ide.plicea.site.
- Templates: plan, spec and tasks templates unchanged; no follow-ups.
-->
> These are the principles of [`etalii.adp.ide.akmeon.site`](https://github.com/etalii-adp/etalii.adp.ide.akmeon.site), which publishes Akmeon at akmeon.net, written here on 2026-12-06 by spec [104-akmeon-website](../../../specs/104-akmeon-website/akmeon-website.spec.md): that repository has no Spec Kit setup of its own, and its features are specified in etalii.adp. A plan whose code lands in `etalii.adp.ide.akmeon.site` checks them beside [etalii.adp's own](../constitution.md). Amend them here, with a pull request into etalii.adp.

# Principles

## Terminology

ADP's words are defined once, in the ADP glossary, `docs/terminology.md` in etalii.adp (https://github.com/etalii-adp/etalii.adp/blob/develop/docs/terminology.md). **Akmeon** is the website that documents ADP's tools and languages, whose source is `etalii.adp.ide.akmeon`. A **publication** is one deployment of akmeon.net, of one commit of each of the two repositories.

## Core Principles

### I. No Page Here

- The publication MUST take every page from the build of `etalii.adp.ide.akmeon`'s `develop`, and MUST NOT hold a copy, a fork or a patch of one. What this repository adds is the domain (`CNAME`), `version.json` and what puts a publication together.

Rationale: a page kept in two repositories is two pages, and the one a visitor sees is the one nobody changed.

### II. Every Address Answers

- A publication MUST answer the start page, the documentation, the tool catalogue, the reference of every language, every language's schema, and any other address with the site's not-found page. A run that cannot show all of them MUST publish nothing.
- `/version.json` MUST name the commits of both repositories the publication was built from.

Rationale: akmeon.net is the address people and programs are given; an address that answers nothing cannot be put right after the fact.

### III. Simplicity

Hosting is GitHub Pages, deployed from an Actions workflow, and nothing else. The publication runs the site's own build; the site's page checks run on its own pull requests. A dependency or a service MUST be justified by a current requirement.

## Publication and Technology Constraints

- akmeon.net is served by GitHub Pages from this repository, with the custom domain set in the repository's Pages settings and HTTPS enforced; `www.akmeon.net` redirects to `akmeon.net`.
- The Publish workflow publishes on a change to `develop`, by hand, and every 15 minutes when `etalii.adp.ide.akmeon`'s `develop` moved since the last publication, so a change is live within 30 minutes of its merge. A run that fails publishes nothing, and the site stays as it was.
- The Build workflow puts the publication together as Publish does, without publishing, on every pull request and on `develop`.
- No file of the repository MUST hold a secret.
- The repository is public and in English only, under the Apache License 2.0.

## Development Workflow

- Work follows GitHub Spec Kit: constitution, specify, (clarify), plan, tasks, implement, with the features specified in etalii.adp under `specs/`.
- Each feature is developed on its own branch, `features/<number>-<name>`, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature reaches `develop`, the integration branch, only through a pull request merged with a merge commit once every check of the Build workflow has passed. Nothing is pushed to `develop` directly, because what is on `develop` is published. When the pull request is merged or closed, the branch is deleted locally and on `origin`, and the worktree removed.
- Every plan MUST include a Constitution Check against these principles; any deviation MUST be recorded with its justification in the plan's complexity-tracking section.

## Governance

These principles supersede other practices in this repository. Amendments are made through `/speckit-constitution`, recorded in version control, and versioned semantically: MAJOR for removing or redefining a principle, MINOR for adding a principle or materially expanding guidance, PATCH for clarifications. Reviews of plans and changes MUST verify compliance with the principles above; runtime guidance for agents lives in the repository's `CLAUDE.md`.

**Version**: 1.0.0 | **Ratified**: 2026-12-06 | **Last Amended**: 2026-12-06
