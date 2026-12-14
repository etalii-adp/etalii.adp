---
id: principles-plicea
type: architecture-design
title: Plicea principles
status: draft
parent: hosts
---
<!--
Sync Impact Report
- Version: 1.2.2 → 1.3.0 (MINOR), 2026-12-13, spec 116-plicea-ide-tool-boundary (T047): principle I says that a tool reaches Plicea through the faces of the IDE's system tools on both sides (the host and public faces on the page, `service/public.ts` and `disk/public.ts` on the backend and on disk). It also says that the core imports a tool only in its composition root, as `scripts/checks.boundary.json` lists it. Paths are given as they are now (`src/core/client/common/tool/`).
- Previously, 1.2.1 → 1.2.2 (PATCH), 2026-12-09, spec 110-plicea-tool-modularity (T073): principle I says a tool is handed the page's host where the page calls it, through the contract of `src/client/common/tool/`; principle II names `examples/source/` and the tools' folders for the example data, as `src/service/backends/_example/` is gone.
- Previously, 1.2.0 → 1.2.1 (PATCH), 2026-12-09, spec 109-plicea-one-git-one-server (T058): the paths as they are now (principle I `src/client/common/tool/`, principle II `src/service/backends/_example/`, principle IV `src/git/program/run.ts`), and principle I says that every backend is the one server on files kept somewhere, as spec 109 built it; the version line of the footer is brought in line with this history.
- Previously, 1.1.0 → 1.2.0 (MINOR), 2026-12-07, spec 106-plicea-git-remote-origin (T001): principle IV lets the relay pass on a visitor's fetch and push of their own repository on a listed host with the visitor's credential, kept nowhere and logged nowhere; Plicea's own repository stays read-only.
- Previously, 1.0.2 → 1.1.0 (MINOR), 2026-12-07, spec 105-plicea-showcase-from-github (T038): Terminology says the published showcase is the program's stores in the browser on a clone of the repository; principle II names the example data's new folder (src/backend/backends/_example/); principle IV gains the relay's rules; Publication says the showcase is built with PLICEA_PUBLISH=1 and checked live after each publication.
- Previously, 1.0.1 → 1.0.2 (PATCH), 2026-12-07: Terminology describes Plicea as its start page does and names it a host, as the glossary does; it is no longer called a mockup (Peter, 2026-12-07).
- Previously, 1.0.0 → 1.0.1 (PATCH), 2026-12-07: Publishing says plicea.net is the only publication; the former showcase address forwards to it.
- Previously, template → 1.0.0, first ratification on 2026-12-06 by spec 103-plicea-website (task T001), when the hosted experiment moved from etalii.adp's hosts/_experiments/hosted into its own repository.
- Templates: plan, spec and tasks templates unchanged; no follow-ups.
-->
> These are the principles of [`etalii.adp.ide.plicea`](https://github.com/etalii-adp/etalii.adp.ide.plicea), written here on 2026-12-06 by spec [103-plicea-website](../../../specs/103-plicea-website/plicea-website.spec.md): that repository has no Spec Kit setup of its own, and its features are specified in etalii.adp. A plan whose code lands in `etalii.adp.ide.plicea` checks them beside [etalii.adp's own](../constitution.md). Amend them here, with a pull request into etalii.adp.

# Principles

## Terminology

ADP's words are defined once, in the ADP glossary, `docs/terminology.md` in etalii.adp (https://github.com/etalii-adp/etalii.adp/blob/develop/docs/terminology.md). ADP offers **tools**, each of one kind: a **diagram**, a **designer** or an **editor**. **Plicea**, "where every context unfolds", is the host of ADP that gathers a solution's knowledge (requirements, designs, decisions, code) into one hierarchy that people and agents work in, consistent everywhere, and opens each part in the specialized tool made for it. It is a host and not an IDE host. Its **showcase** is its pages in a browser on the example data; the published showcase runs the program's own stores in the visitor's browser, on a git clone of this repository at the commit the pages were built from, and keeps the visitor's commits in that browser; a **real workspace** is the same pages served by its program (`workspace/`) on a person's own computer, on the files of a git clone. The **user portal** is the pages a person signs in to; the **administration portal** is the pages at `admin/`.

## Core Principles

### I. One Set of Pages

- The showcase and a real workspace MUST be one set of pages. A page asks a storage for everything it shows, through the contract in `src/storage/contract`, and MUST NOT know which backend answers it.
- What differs between the two is a backend of that storage, never a second page. Every backend is the one server of the storage on files kept somewhere (in memory, in the browser, in a folder on disk or at a host), with git run only by `src/git/`; there is no second implementation of git or of a store for one backend.
- A tool reaches the page only through the tool contract under `src/core/client/common/tool/` and the host the page hands it where it calls it, each of whose faces is one of the IDE's system tools (`src/tools/ide/ide-*/`). Its backend and its form on disk reach Plicea only through the public faces of the same system tools (`service/public.ts`, `disk/public.ts`), never the core. The core imports a tool only in its composition root, as `scripts/checks.boundary.json` lists it with its reasons. `checks.mjs` refuses any other import, and that check MUST stay part of `npm run check`.

Rationale: two sets of pages drift apart, and the showcase then promises what the program does not do.

### II. Example Data Is Data

- Every name, number and text of the example data MUST be in the YAML files of `examples/source/`, the files under `examples/`, or the folder of the tool it belongs to, and nowhere in the shared code.
- The examples under `examples/` MUST be projects as `project-format.md` has them, which the program opens as it opens any clone.

Rationale: an example written into code cannot be read by the program, and a change to it then needs a programmer.

### III. Specified in etalii.adp

- A change of what Plicea does starts as a feature in etalii.adp's `specs/`. The specifications of the experiment, `specs/096-hosted-*` to `specs/102-hosted-*` and `103-plicea-website`, stay there, and the code here MUST NOT restate them as its own.
- Where code and its specification disagree, the difference MUST be raised in etalii.adp and recorded in the feature's `record.md`, never settled silently here.
- Two tests read etalii.adp's documents to hold the code to them; they read them from a clone beside this one, and the Build workflow checks etalii.adp's `develop` out for them.

Rationale: an experiment that specifies itself in its own code cannot be compared with what it was asked to be.

### IV. Safe on a Person's Computer (NON-NEGOTIABLE)

- The program MUST listen on the loopback unless a person names another address, MUST refuse a request whose host or origin it does not trust, and MUST serve its pages with a content security policy that runs no script it did not write.
- No call MUST answer a password, a token, a key or a sign-in. git MUST be started from the one table of actions in `src/git/program/run.ts`, without a shell, with a path held inside the project's root folder.
- One account MUST NOT reach another account's workspaces in a data folder.
- The relay between the showcase and the hosting services (`relay/`) MUST only read this repository: for it, it passes on the requests of a clone or a fetch and nothing else, carries no credential either way, and the showcase MUST send nothing to it; a visitor's commits on the examples stay in their browser.
- For a visitor's own repository on a hosting service the relay lists, the relay MAY pass on a fetch and a push with the credential the visitor gives for it. It MUST keep nothing of such a request, log no header or body of it, and pass on only the headers its contract names. A remembered credential MUST stay in the visitor's browser and never be written into a repository.
- Either way the relay MUST answer only Plicea's own pages and limit what one caller asks.

Rationale: the program runs on the computer of the person who started it, with that person's git credentials; a mistake there is theirs to pay for.

### V. Simplicity

Start with the smallest change that does what a specification asks, and grow by specification. A dependency MUST be justified by a current requirement, and its licence MUST be compatible with Apache-2.0. Plain functions and plain data, and comments that say why.

Rationale: an experiment is read more often than it is written, by people who want to know whether its idea holds.

## Publication and Technology Constraints

- The published showcase is built with `PLICEA_PUBLISH=1`, from a clean checkout of the commit it names, and carries no example data; after each publication a live check opens it and fails the publication's run when Atlas does not open.
- The pages are built by `npm run check` into `dist/`, and the program into `dist-workspace/adp-workspace.mjs`. Every page is a folder with an `index.html`, and links between pages are relative, so the same build works at any address.
- The repository publishes nothing itself. plicea.net is published by `etalii.adp.ide.plicea.site` from this repository's `develop`, which the `publish` job of this repository's Build starts once a change to `develop` passed every check. The former showcase address, `etalii.net/adp/experiment/hosting/`, only forwards to plicea.net, so nothing else needs to be dispatched.
- The Build workflow runs the checks and every test, cut into parts that run at once, on every pull request and on `develop`.
- The repository is public and in English only, under the Apache License 2.0.

## Development Workflow

- Work follows GitHub Spec Kit: constitution, specify, (clarify), plan, tasks, implement, with the features specified in etalii.adp under `specs/`.
- Each feature is developed on its own branch, `features/<number>-<name>`, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature reaches `develop`, the integration branch, only through a pull request merged with a merge commit once every check of the Build workflow has passed. Nothing is pushed to `develop` directly. When the pull request is merged or closed, the branch is deleted locally and on `origin`, and the worktree removed.
- Every plan MUST include a Constitution Check against these principles; any deviation MUST be recorded with its justification in the plan's complexity-tracking section.
- A bug that is found leaves a test behind that failed before its fix.

## Governance

These principles supersede other practices in this repository. Amendments are made through `/speckit-constitution`, recorded in version control, and versioned semantically: MAJOR for removing or redefining a principle, MINOR for adding a principle or materially expanding guidance, PATCH for clarifications. Reviews of plans and changes MUST verify compliance with the principles above; runtime guidance for agents lives in the repository's `CLAUDE.md`.

**Version**: 1.3.0 | **Ratified**: 2026-12-06 | **Last Amended**: 2026-12-13
