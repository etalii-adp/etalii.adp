# Implementation Plan: Real Files and Real Git Repositories in the Solution IDE Concept

**Branch**: `claude/project-thread-ds7a54` (the cloud session's harness names it; in place of `features/096-hosted-real-files-git`) | **Date**: 2026-12-01 | **Spec**: [hosted-real-files-git.spec.md](hosted-real-files-git.spec.md)

**Input**: the specification, approved by Peter on 2026-12-01 ("specification is approved."), with his rulings on the plan document and his choices on four decision cards of the same day: a local program, TypeScript on Node, the sign-in page kept locally, and the code in the concept's folder (research R1, R2, R17, R3).

## Summary

The pages of the concept already ask one storage for everything and send it every change. This feature gives that storage a second place to be: a small program on the person's own computer that answers the same contract from a folder in a git repository. The pages stay one set of pages.

Four things are built. First the form of a project on disk, which today is only drawn: every folder's `.adp` becomes a file that is read back, and a file's identity is a line in its folder's `.adp`. Second the examples in that form, in the concept's own folder, with the showcase built from them instead of from YAML. Third the changes to the contract that real repositories need: the hierarchy a level at a time with events, a version per document, git as a JetBrains IDE has it, accounts. Fourth the program: it reads and watches the folder, writes files so that a diff shows only what was edited, runs the installed git through a fixed table of commands, keeps what is a person's own in the system's folders, and lets in only its own pages on that computer, after signing in.

The showcase keeps running on the storage in the page through every step, and each step is delivered as its own pull request.

## Technical Context

- **Language**: TypeScript 7, as the concept. The pages run in a browser; the program runs on Node.js 22 or newer (the Build workflow uses 24).
- **Dependencies**: none new. `ws`, `yaml` and `@bufbuild/protobuf` are in the concept already, as development dependencies; the program is built to one file with them in it. Watching, hashing, `scrypt` and the HTTP server are Node's own. Git is the `git` on the computer, 2.38 or newer.
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp, and nowhere else (R3). The site's deploy builds that folder as it does now; nothing changes in etalii.adp.site.
- **What changes in the concept**:
  - `src/storage/contract/adp/storage/v1/*.proto`: as [contracts/storage-contract.md](contracts/storage-contract.md) lists, store by store; the envelope's protocol 2.
  - `src/storage/disk/` (new): the form of a project on disk, with no word of Node in it: reading and writing an `.adp` and a `.user.adp`, names on disk, a folder's listing as items, what differs between two listings, the errors of [contracts/project-on-disk.md](contracts/project-on-disk.md) section 8. The program, the build of the examples and the tests use it.
  - `src/storage/stores/`: the solution store reads levels and counts who holds one open; content takes versions; git, identity, projects and status take the new calls.
  - `src/storage/backends/common/server/`: the storage in the page answers the changed contract; which events a connection gets is written here once.
  - `src/storage/backends/workspace/` (new): the backend a page served by the program starts with: the WebSocket at its own address, the sign-in's token in the hello.
  - `src/storage/backends/_example/`: `example.mjs` reads `examples/`; the YAML of what is of a project goes; what the showcase draws around a project stays (R18).
  - `src/tools/adp/`: `structure-link/` (new kind), `files` on a kind, the settings schemas for a child's entry and a link, `tools-settings-all-schemas.json` written again, `kinds.md`.
  - `src/ide/`, `src/login/`, `src/projects/`: the Explorer expands through the store; disabled items and the error panel's files; the Commit and Git parts as [contracts/git-concepts.md](contracts/git-concepts.md) has them; the sign-in page's ways, "Create your account" and "Forgot your password?"; the projects page's "Open folder" and "Clone".
  - `workspace/` (new): the program. `main.ts` (arguments, start, the browser), `http.ts` (the pages, `Host` and `Origin`), `paths.ts` (holding a path inside its folders), `system.ts` (the system's folders), `accounts.ts` (accounts, sign-ins, the start code), `project.ts` (a project read from disk), `watch.ts`, `write.ts` (prepared changes and the journal), `text.ts` (encodings and line endings), `git/` (`run.ts` with the table, one file per group of calls), `links.ts`, and `stores/` with one file per store of the contract.
  - `examples/` (new): `atlas-platform/`, `smart-charging-strategy/`, `components/<name>/`.
  - `test/`: the contract suite on both backends; `test/git/`, `test/merge/`, `test/errors/`, `test/safety/` with the scripts [quickstart.md](quickstart.md) names; the short walk on the program; `test/golden/stable.json.br`, the recording of the stable state.
  - `README.md`, `kinds.md`, and a new `project-format.md`, which is [contracts/project-on-disk.md](contracts/project-on-disk.md) moved beside the code once it is implemented.
- **What changes in etalii.adp outside the concept**: `.github/workflows/build.yml`, where the `hosted-experiment` job installs nothing new (git is on the runner) and a job of its own runs the large-repository checks when the program changes.
- **What does not change**: the look of any page; the kinds and their tools in the showcase; `specifications/fbl/` and every other specification (FR-008).
- **Tests**: written first and seen failing (R20). The checks are the concept's own: `npm run check`, `npm test`.
- **Constraints**: reading writes nothing; the program listens on the computer itself only; no path leaves the folders it was given; no password or token of a remote is asked for; no page says it is a mockup.
- **Performance**: SC-005 (a change shows within a second in a folder of a thousand files), SC-006 (two seconds for a change from outside), SC-013 (ten thousand commits, ten thousand files, first screen within two seconds).
- **Unknowns, each closed by a named task**: whether git's union merge holds SC-007 in ten of ten real merges (R6: measured in step 1, and it holds once everything a level lists is one line); whether Node's recursive watching holds SC-006 on Windows, macOS and Linux (R11); how each git view reads in a JetBrains IDE where this session's knowledge and the IDE differ (R14); how many places of the pages read the whole hierarchy beyond the nine found (R5).

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The form of a project on disk is written once, in `project-format.md`, and read by one module that the program, the build of the showcase and the tests share. No ADP specification is changed, and FBL's `.adp` registration is left as it is. |
| II. Implementable from the document alone | The form comes with its JSON Schemas (the settings schema of each kind) and its examples (`examples/`), checked against each other by a unit test, and changed together. |
| III. Precise normative language | `project-format.md` uses the RFC 2119 key words; its schemas are JSON Schema 2020-12. It needs no expression language. |
| IV. Versioned specifications | The form states its version, 0.1, a draft; a kind in an `.adp` carries its own version, as today. |
| V. Simplicity | No new dependency; one contract for both backends; git is the installed git; a link is a file of the project and not a git submodule. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept is in etalii.adp itself and has no principles file of its own under `.specify/memory/repositories/`. Its own rules, from its readme, are held as well: a page imports only the storage's five modules; a template holds no state; no module imports in a circle; no name of the example data outside the example; what one tool is, is in that tool's folder.

No gate is failed. Two things are recorded under Complexity.

## Complexity

| What | Why it is needed | The simpler way and why not |
| --- | --- | --- |
| The program implements the stores a second time, beside the storage in the page | A folder on disk is read lazily, watched, and written file by file; the storage in the page holds a whole project in memory and takes it back whole | One implementation over a port for the files: every command of the storage in the page would become asynchronous and fallible, which changes the code the showcase runs on, against FR-002. What the two share is shared: the form on disk, the rules, the wire, which events a connection gets, and one suite of contract tests |
| `.gitattributes` gives `.adp` files a union merge, and the form says how what such a merge leaves is read | Two people adding to one folder must merge without a conflict (FR-021) | A settings file beside every file: it would be a second meaning of `*.adp` beside a document, which FBL has (FR-008) |

## Project Structure

```text
specs/096-hosted-real-files-git/
├── hosted-real-files-git.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── project-on-disk.md
│   ├── storage-contract.md
│   ├── workspace-service.md
│   └── git-concepts.md
├── tasks.md
└── checklists/requirements.md

hosts/_experiments/hosted/
├── src/storage/contract/…          the contract (changed)
├── src/storage/disk/               the form on disk (new)
├── src/storage/backends/workspace/ the backend of a page the program serves (new)
├── src/tools/adp/structure-link/   the link's kind (new)
├── workspace/                      the program (new)
├── examples/                       the examples as projects (new)
├── project-format.md               the form, beside the code (new)
└── test/                           the contract suite, git, merge, errors, safety (new beside what is there)
```

**Structure decision**: one folder, the concept's own. The program is a folder beside `src/`, because nothing of it may reach a page: `checks.mjs` refuses a page that imports from `workspace/`, as it refuses a page that reaches a network itself.

## How it is delivered

Eight steps, each its own pull request into `develop`, each leaving the showcase as it was and every check green. A step is not started before the one above it is merged, except where the tasks mark two as independent.

| Step | What is merged | Stories | Shows when done |
| --- | --- | --- | --- |
| 1. The form | `src/storage/disk/`, the schemas, `structure-link`, `project-format.md`, the merge measured | 2, 5, 7 | A folder written by a test is read back the same, and every error is found |
| 2. The examples | `examples/`, the showcase built from them, the YAML of the projects gone, the recording compared | 1 | The showcase is what it was, from files anyone can clone |
| 3. The hierarchy by events | `Expand`, `Collapse`, `Reveal`, `Find`, `Move` in the contract, the stores and the storage in the page | 1, 3 | The showcase reads a level at a time and nobody sees it |
| 4. The program and its accounts | The program: start, the pages, `Host` and `Origin`, the system's folders, accounts, signing in, the start code, a person's settings and list of projects | 8, 9, 10 | The program starts, nothing shows before signing in, and the theme follows the person to another browser |
| 5. A real folder, read | Paths held inside their folders, a project read and watched, text as text, the errors | 2, 3, 5 | The Atlas example is browsed from a clone, and a change in a terminal shows |
| 6. Writing | Saving text, add, rename, move, delete, layouts and notes, the journal and Undo, the wizard writing a folder | 4 | An edit in the IDE is a clean diff in a terminal |
| 7. Git | The git contract, the table, the Commit and Git parts, the shelf, branches, the log, conflicts | 6 | A day's work needs no terminal |
| 8. Links and the start | Links followed and read-only, a root per repository; the instructions, the safety probe, the quickstart run on Windows, macOS and Linux | 7, 9 | Someone else starts it on their own clone |

Signing in is built with the program itself, in step 4, before the program can read a project: there is no state of `develop` in which a project shows without a sign-in. No instruction for others exists before step 8.

## What differs in the showcase, and why

FR-002 allows the commits and the branches of the git views to differ. These differences follow from Peter's rulings and from making the files real, and no other is accepted. Each one a walk of the pages meets is an entry of `hosted/test/golden/allowed.json`, with the texts that stand in each other's place:

| Difference | Follows from |
| --- | --- |
| The four linked components say "This repository", a folder and the branch `develop` where they named an invented address and a tag. They offer the project's own branches and tags to follow, are resolved to another commit, and their path is `../components/<name>` where it was `../shared/<name>` | "next to repository name/uri and branch/tag there should also be a root folder … This will allow us to use examples (for the project as well as for the components) from the same git repository the code base lives in." |
| What the example says of its links names that branch and the project's tag: two problems, two answers of the agent and two commit messages | The same, and FR-002: the branches may differ |
| The `.adp` of a link, where the File System view shows it, says that it is a link and where it leads. In the hierarchy a link shows as the element it leads to, as before: its kind, its icon, what it takes and what it holds | "A new .adp kind is introduced which allows to define the link to the other repository + branch/tag. From there it takes the content of the other .adp in the root there." |
| The text of an `.adp` and a `.user.adp` file, where the File System view shows one: it is the real file, with each child, place, arrow and note on a line of its own, and its first line no longer names the folder. It differs from step 1 on, when the writer is built | FR-007: before, that text was written to be looked at and nothing read it back |
| The file a document is kept in (`pipeline.did`, a `.sql` file), where the File System view shows it: it is the document itself, where a line said that it is the stored form | FR-003: the file is real, and holds what its tool reads |
| A text that was written from the name of its item, as the heading of a runbook, is the text of its file and no longer follows a rename of the item | FR-004: the example's files are the only copy |

A link shows with the icon of what it leads to, or with the icon chosen for it, so the Explorer does not differ. The files beside the elements of a folder show in the order they showed in: where that is not the order of their names, the example enters them (project-format.md, section 4). Git gains views the showcase did not have (changelists, the shelf, branches, the difference of a file, conflicts); in the showcase they are answered by the storage in the page, as the log is today.

One check of the pages changed beside the ones that name a branch or a tag: the check of the outage map component read the first line and the kind of its `.adp`, which is now the link's own file.

## What a person sees

- **On the site**: nothing new. The start page, the sign-in, the projects and the IDE open on the Atlas Platform example as today.
- **On their own computer**: one command in a clone opens the browser. The first time, the sign-in page asks to make an account. Then the projects page lists the folder, and the IDE opens it: the Explorer shows the folder as a hierarchy, a text file opens as text, a level opens as its canvas, the Commit and Git parts show the real repository.
- **When something is wrong in the files**: a row in the error panel, with the files; those files are shown and their tools do not change them.
