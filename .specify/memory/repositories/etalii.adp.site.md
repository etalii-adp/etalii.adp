---
id: principles-site
type: architecture-design
title: etalii.net publisher principles
status: draft
parent: site
---
<!--
Sync Impact Report
- Version: 1.3.0 → 2.0.0 (MAJOR, 2026-12-06, spec 104-akmeon-website, task T003)
- The documentation site and its principles moved to etalii.adp.ide.akmeon (its principles are `etalii.adp.ide.akmeon.md` since, at 2.0.0). This repository only publishes etalii.net now; every principle is new.
- Templates: plan, spec and tasks templates unchanged; no follow-ups.
-->
> These are the principles of [`etalii.adp.site`](https://github.com/etalii-adp/etalii.adp.site), which publishes etalii.net since spec [104-akmeon-website](../../../specs/104-akmeon-website/akmeon-website.spec.md) moved the documentation site to Akmeon at akmeon.net. A plan whose code lands in `etalii.adp.site` checks them beside [etalii.adp's own](../constitution.md). Amend them here, with a pull request into etalii.adp.

# Principles

## Terminology

ADP's words are defined once, in the ADP glossary, `docs/terminology.md` in etalii.adp (https://github.com/etalii-adp/etalii.adp/blob/develop/docs/terminology.md). The **principles page** is the page at `https://etalii.net/adp/` that keeps the thinking behind ADP. A **publication** is one deployment of etalii.net.

## Core Principles

### I. One Page of Its Own

- The principles page is the only page this repository writes. It keeps the thinking behind ADP, and points to akmeon.net, where the specialized tools are developed and documented, and to plicea.net, where they are tied together.
- It MUST use ADP's words as the glossary defines them, MUST NOT refer to commits, and MUST read well in both colour themes and at phone width.

### II. Generated, Never Kept

- Every other address under `/adp/` that served a page of the documentation site MUST lead to its page at akmeon.net, and every schema MUST be served at its former address. Both MUST be generated from the build of `etalii.adp.ide.akmeon`'s `develop` at publication, never kept here as a list or a copy.
- The Notion add-ons of `etalii.adp.ide.notion` are published at `/adp-notion/` and Plicea's showcase from `etalii.adp.ide.plicea` at `/adp/experiment/hosting/`, each built by its own repository's build.

Rationale: a list of addresses kept by hand goes stale the day a page is added.

### III. Simplicity

Hosting is GitHub Pages, deployed from an Actions workflow, and nothing else. A dependency or a service MUST be justified by a current requirement.

## Publication and Technology Constraints

- etalii.net is served by GitHub Pages from this repository, with the domain verified for the organization and HTTPS enforced; the root of the domain leads to `/adp/`.
- The deploy workflow publishes on a change to `develop`, by hand (`etalii.adp.ide.notion` starts it after a change of its add-ons), and every 15 minutes when `etalii.adp.ide.akmeon`'s or `etalii.adp.ide.plicea`'s `develop` moved since the last publication. A run that fails publishes nothing, and the site stays as it was.
- No file of the repository MUST hold a secret.
- The repository is public and in English only, under the Apache License 2.0.

## Development Workflow

- Work follows GitHub Spec Kit: constitution, specify, (clarify), plan, tasks, implement, with the features specified in etalii.adp under `specs/`.
- Each feature is developed on its own branch, `features/<number>-<name>`, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature reaches `develop`, the integration branch, only through a pull request merged with a merge commit once every check of the Build workflow has passed. Nothing is pushed to `develop` directly, because what is on `develop` is published. When the pull request is merged or closed, the branch is deleted locally and on `origin`, and the worktree removed.
- Every plan MUST include a Constitution Check against these principles; any deviation MUST be recorded with its justification in the plan's complexity-tracking section.

## Governance

These principles supersede other practices in this repository. Amendments are made through `/speckit-constitution`, recorded in version control, and versioned semantically: MAJOR for removing or redefining a principle, MINOR for adding a principle or materially expanding guidance, PATCH for clarifications. Reviews of plans and changes MUST verify compliance with the principles above; runtime guidance for agents lives in the repository's `CLAUDE.md`.

**Version**: 2.0.0 | **Ratified**: 2026-09-26 | **Last Amended**: 2026-12-06
