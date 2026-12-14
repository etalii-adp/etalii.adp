---
id: constitution
type: architecture-design
title: Constitution / Principles
status: draft
parent: adp
---
<!--
Sync Impact Report
- Version: 1.14.0 → 1.15.0 (MINOR), 2026-12-13, spec 116-plicea-ide-tool-boundary (T047)
- Modified: principle VIII adds `ide-symbols`, `ide-settings`, `ide-io` and `ide-administration` to the list of the IDE's system tools. It now says that a tool's backend and its form on disk also reach Plicea only through the public faces of those system tools, never the core. It also says that a loaded version of a tool is refused before its code runs if what it imports or needs is not offered.
- Rationale for MINOR: materially expanded guidance; no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Previously, 1.13.2 → 1.14.0 (MINOR), 2026-12-13
- Modified: the preamble describes ADP as its three sites now do and ties them together: the thinking behind ADP at etalii.net/adp (`etalii.adp.site`), Akmeon at akmeon.net, where the specialized tools are made and documented (`etalii.adp.ide.akmeon`, published by `etalii.adp.ide.akmeon.site`), and Plicea at plicea.net, where they are brought together into one hierarchy so that structural complexity is reduced (`etalii.adp.ide.plicea`, website `etalii.adp.ide.plicea.site`). The wording follows the principles page (`principles/principles/index.html` of `etalii.adp.site`), the splash at etalii.net/adp, Akmeon's About page and Plicea's README. The preamble no longer says that standalone is changed outside this repository's Spec Kit features, which stopped being true on 2026-10-31.
- Added: principle VII, TypeScript Code, and principle VIII, Tools That Can Be Taken Away, Asked and Checked, beside principle VI on C#. Both are taken from the TypeScript in use in `etalii.adp.ide.plicea` (its README "How the code is written", `scripts/checks.mjs`, `.oxlintrc.json`, `tsconfig.json`, `test/tools/removable.mjs`, `test/unit/agent-meta.test.ts`, `test/unit/menu-labels.test.ts`, `test/unit/tool-interface.test.ts`) and from the standing rules for tools (tool parity, the Problems panel, validation, menu labels). Development Workflow: a pull request is queued for auto-merge with a merge commit as soon as it is opened.
- Not yet enforced everywhere: the rules of VIII on agent parameters (nested values and bounds), the Problems panel instead of notifications, and the service-side check of every tool's own file format are adopted ahead of the work in `etalii.adp.ide.plicea` that brings every tool in line and adds the checks that refuse a new deviation; until it is merged, a deviation that work lists is known, not new.
- Rationale for MINOR: two principles added and materially expanded guidance; no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged; a plan whose code is TypeScript now checks VII and, for a tool of Plicea, VIII in its Constitution Check.
- Previously, 1.13.1 → 1.13.2 (PATCH), 2026-12-07
- Modified: the preamble names Plicea as a host that is not an IDE, as the glossary does since 2026-12-07, and describes it as its start page does, "where every context unfolds", instead of as a mockup (Peter, 2026-12-07).
- Rationale for PATCH: a correction of a description; no principle added, removed or redefined.
- Previously, 1.13.0 → 1.13.1 (PATCH)
- Modified: Structure and Naming gives the `$id` of FBL and ATD at akmeon.net, where every schema has been named since spec 104-akmeon-website (T025); the former address under `https://etalii.net/adp/` still serves them.
- Rationale for PATCH: a correction to match the schemas; no principle added, removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Previously, 1.12.0 → 1.13.0 (MINOR)
- Modified: the preamble names Akmeon, the website that documents ADP's tools and languages at akmeon.net, with its two repositories: `etalii.adp.ide.akmeon`, its source, which moved there from `etalii.adp.site` with its history on 2026-12-06, and `etalii.adp.ide.akmeon.site`, which publishes it; `etalii.adp.site` publishes etalii.net, with the principles page of ADP. Structure and Naming lists the new principles files.
- Added: `.specify/memory/repositories/etalii.adp.ide.akmeon.md` (2.0.0, the site's principles moved from `etalii.adp.site.md`) and `etalii.adp.ide.akmeon.site.md` (1.0.0); `etalii.adp.site.md` rewritten at 2.0.0.
- Rationale for MINOR: repositories and principles files a plan can be checked against (spec 104-akmeon-website, task T004); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Previously, 1.11.0 → 1.12.0 (MINOR)
- Modified: the preamble names Plicea, the hosted experiment of ADP (an experiment, not a host), with its two repositories: `etalii.adp.ide.plicea`, its code, which moved there from this repository's `hosts/_experiments/hosted` with its history on 2026-12-06, and `etalii.adp.ide.plicea.site`, its website at plicea.net. Structure and Naming lists both among the repositories with principles of their own.
- Added or removed sections: none. Added `.specify/memory/repositories/etalii.adp.ide.plicea.md` and `.specify/memory/repositories/etalii.adp.ide.plicea.site.md`, both at 1.0.0.
- Rationale for MINOR: two repositories and two principles files a plan can be checked against (spec 103-plicea-website, task T003); no principle removed or redefined. The version line below said 1.10.0 after the amendment to 1.11.0 and is corrected.
- Templates: plan, spec and tasks templates unchanged.
- Previously, 1.10.0 → 1.11.0 (MINOR): Structure and Naming: `specs/` holds `etalii.adp.ide.standalone`'s features too, since it stopped planning with spec-workflow on 2026-10-31, and `.specify/memory/repositories/etalii.adp.ide.standalone.md` holds its principles.
- Before that, 1.9.0 → 1.10.0 (MINOR): the preamble names ThinkRail (JetBrains ThinkRail) as a sixth IDE host, with its repository `etalii.adp.ide.thinkrail`; no principles file yet, `etalii.adp.ide.thinkrail` gets `.specify/memory/repositories/etalii.adp.ide.thinkrail.md` with its first feature.
- Rationale for MINOR: an eighth host (the repository was created on 2026-10-25, Peter chose "An IDE host" on a card); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Earlier: 1.8.0 → 1.9.0 (MINOR)
- Modified: the preamble names Claude as a host that is not an IDE, beside Notion, with its repository `etalii.adp.ide.claude`.
- Added or removed sections: none. No principles file yet: `etalii.adp.ide.claude` holds no code, and gets `.specify/memory/repositories/etalii.adp.ide.claude.md` with its first feature.
- Rationale for MINOR: a seventh host (the repository was created on 2026-10-24); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Earlier: 1.7.0 → 1.8.0 (MINOR)
- Modified: Structure and Naming gains a rule for a language whose authored form is text rather than JSON (its grammar in `grammar/` beside its schema, a schema that describes its parsed tree, its version key as its first construct) and lists `specifications/atd/`, ATD, the ADP tool language, beside FBL as a language that serves every kind. Principle II's "machine-readable schema for every format" is kept: for such a language it is the schema of its parsed tree.
- Added or removed sections: none.
- Rationale for MINOR: materially expanded guidance on where a specification's files live (spec 035-adp-tool-language, task T003, research R23, 2026-10-23); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged.
- Earlier: 1.6.0 → 1.7.0 (MINOR)
- Modified: the preamble names the desktop host among the IDE hosts, with its repository `etalii.adp.ide.desktop`; Structure and Naming lists `etalii.adp.ide.desktop` among the repositories with principles of their own.
- Added or removed sections: none. Added `.specify/memory/repositories/etalii.adp.ide.desktop.md`, the principles of the desktop host repository, at 1.0.0.
- Rationale for MINOR: a sixth host and a fifth principles file a plan can be checked against (spec 030-desktop-native-rust, tasks T003 and T005, 2026-10-20); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged; a plan whose code lands in `etalii.adp.ide.desktop` now checks that repository's principles in its Constitution Check.
- Earlier: 1.5.0 → 1.6.0 (MINOR)
- Modified: the preamble names Notion as a host beside the four IDE hosts, with its repository `etalii.adp.ide.notion`; Structure and Naming lists `etalii.adp.ide.notion` among the repositories with principles of their own.
- Added or removed sections: none. Added `.specify/memory/repositories/etalii.adp.ide.notion.md`, the principles of the Notion host repository, at 1.0.0.
- Rationale for MINOR: a fifth host and a fourth principles file a plan can be checked against (spec 011-notion-repository, 2026-10-07); no principle removed or redefined.
- Templates: plan, spec and tasks templates unchanged; a plan whose code lands in `etalii.adp.ide.notion` now checks that repository's principles in its Constitution Check. In the same change, the site's principles go to 1.2.0.
-->
# Constitution / Principles

ADP ("A Different Perspective") is an effort to deal with the ever-increasing complexity of today's world of information, in which knowledge workers, technical and non-technical alike, cope with an exponential growth of data, information and knowledge. It approaches that shift with simplicity, known practices and pragmatism, along four lines of thought: specialization instead of generalization, so that each task gets a tool of its own, a diagram, a designer or an editor, that people can create, share and improve; understanding the structure, so that knowledge is not scattered over solutions and data silos and no one is locked in; keeping it simple, by distilling existing methods and experience into tools with as little friction as possible; and two worlds combined, pictures for people and text for agents and software, on the same model. The tools serve, among other things, (constructive) technology assessment, collaboration between humans and agents, and bringing clarity to textual data.

ADP's work runs in two streams, grounded in that one line of thinking, and each has a place of its own:

- **etalii.net/adp**, published from `etalii.adp.site`, keeps the thinking behind ADP: its splash and its principles page, which back both streams.
- **Akmeon**, at akmeon.net, is where the specialized tools are made: each tool type is specified once, in a specification language, and shaped for its one task until it fits that task better than a general-purpose diagram or plain text would. Akmeon documents the tools, the languages in which a tool engineer specifies a new one, the reference of every specification and schema, and the research behind each tool. Its source is `etalii.adp.ide.akmeon`, and `etalii.adp.ide.akmeon.site` publishes it.
- **Plicea**, at plicea.net, "where every context unfolds", is where the tools are brought together, so that structural complexity is reduced as well. It gathers a solution's knowledge (requirements, designs, decisions, code) into one hierarchy that people and agents work in, consistent everywhere, and opens each part in the specialized tool made for it, so that a whole solution, from a small application to a platform, is designed and developed as one hierarchy: online in the browser, and as a program on a person's own computer. Its code is in `etalii.adp.ide.plicea`, and its website is published from `etalii.adp.ide.plicea.site`.

A tool type specified once runs in every host, each in its own repository: six IDE hosts (`etalii.adp.ide.standalone`, `etalii.adp.ide.desktop`, `etalii.adp.ide.intellij`, `etalii.adp.ide.vscode`, `etalii.adp.ide.eclipse`, `etalii.adp.ide.thinkrail`) and three hosts that are not IDEs: Notion (`etalii.adp.ide.notion`), Claude (`etalii.adp.ide.claude`) and Plicea, the one host built around the tools rather than around a place where people already work.

This repository holds what those hosts share: the specifications of the formats and languages a tool is built from, the language Akmeon documents and Plicea runs. It also holds the Spec Kit features through which every repository of the organization is changed. Its readers are the developers of the ADP hosts, who implement the specifications; tool engineers, who write specifications and definitions in these formats; and agents working in any ADP repository, who need one place to read what a format means. The words used here (tool, diagram, designer, editor, tool engineer, specification, definition, runtime) are defined in [docs/terminology.md](../../docs/terminology.md).

## Core Principles

### I. One Source of Truth

A specification in this repository is the single source of truth for its format. Every host MUST implement it rather than define its own variant. A need a host discovers MUST come back here as a change to the specification before hosts diverge on it.

Rationale: four hosts that each define a format are four formats.

### II. Implementable from the Document Alone

Every specification MUST deliver three things together:

- a normative document from which an implementer can build a conforming validator, generator or runtime;
- a machine-readable schema for every format the document defines;
- worked examples, each valid against that schema.

A change to one of the three MUST update the other two in the same pull request.

Rationale: a document without a schema is argued over, and a schema without examples is never checked.

### III. Precise Normative Language

- Prose is Markdown. Normative statements MUST use the RFC 2119 and RFC 8174 key words in bold capitals; informative sections are marked *(informative)*.
- Schemas are JSON Schema, draft 2020-12, one schema file per specification, with `$defs` for each top-level structure.
- Wherever a specification needs computed values or conditions, it MUST use CEL, the Common Expression Language (https://cel.dev), rather than inventing an expression syntax.
- Examples are documents in the specification's own format.

Rationale: implementers in four languages need to read the same obligation the same way.

### IV. Versioned Specifications

A specification states its version and status (for example *0.1, Working Draft*) at the top of its document. Constructs MAY change freely before 1.0. From 1.0 on, a change that invalidates existing documents MUST come with a new major version.

Rationale: hosts and tool engineers must be able to tell whether their specifications and definitions still conform.

### V. Simplicity

A construct, format or dependency MUST be justified by a current tool's need, not an anticipated one. Prefer an existing standard (JSON Schema, CEL) over a new mechanism.

### VI. No JetBrains Rider Warnings in C#

This principle holds for every C# project in every etalii-adp repository, `etalii.adp.ide.standalone` included.

- C# code MUST carry no JetBrains Rider warning. Every finding that Rider's code inspection reports at severity Warning or higher MUST be corrected in the code. The same inspection runs without the IDE as `jb inspectcode` (JetBrains.ReSharper.GlobalTools), and its report is the one that counts.
- A change MUST NOT add a warning, and a C# project is not finished while it reports one.
- Where an inspection does not fit the code, it MAY be switched off or downgraded only where the rule lives: the repository's shared `.DotSettings` or `.editorconfig`, with a note stating why. A warning MUST NOT be left reported, and MUST NOT be silenced at the place it occurs merely to make it disappear.
- An inspection run only counts when it could see the code: a run that reports unresolved symbols, or that inspected no files, proves nothing.

Rationale: developers work in Rider, and a list of warnings nobody corrects is the list in which the next real defect goes unread.

### VII. TypeScript Code

This principle holds for the TypeScript of `etalii.adp.ide.plicea`, the largest TypeScript code of the organization, and is the model for the TypeScript of every other repository as it adopts the same tools; until then such a repository keeps the checks its own principles name.

- Types MUST be checked strictly: `tsc --noEmit` with `strict` on, over every project of the code (pages, tests, program, service, relay, worker), and a change MUST NOT leave a type error.
- The linter holds what the types cannot. Oxlint, type-aware, MUST refuse a floating or misused promise, a `switch` over a union that does not name every member or say what the others do, an import cycle, an empty block, `debugger` and loose equality; a promise is awaited, handed to `.catch`, or let go by name with `void`.
- Layout is the formatter's: Prettier lays out every script, template and style sheet, and the check refuses a file laid out otherwise.
- There is one logger. Every record is made through `src/core/log.ts` (`debug`, `info`, `warn`, `error`, with where it was made, a few words and what it is about), and nothing else writes to the console. A record MUST NOT hold a password, a sign-in or the content of a file.
- All git goes through `src/core/git/`: its port, the program's git and the browser's git. A row of git is run, and its output read, in one place only; no other module starts git or parses what it writes.
- The architecture is held by checks, not by review: `scripts/checks.mjs` refuses an import across a boundary (the storage, the program, the tool contract, the layers of `checks.layers.json`), and an exception listed beside it carries its reason and only ever shrinks. These checks MUST stay part of `npm run check`.
- A comment says what something is for or why it is as it is, not what the next line does; names are whole words that say what a thing is where it is used.

Rationale: a rule that a check refuses holds in every change; a rule left to review holds until the first busy day.

### VIII. Tools That Can Be Taken Away, Asked and Checked

This principle holds for every tool of Plicea, and for what a tool's change brings with it in any host that has the same parts.

- A tool is a self-contained folder, `src/tools/<set>/<tool>/`: what the page reads in `client/`, what the service reads in `service/`, its kind (`kind.ts`) and the JSON Schema of its settings (`settings-schema.json`) at its root, and its tests in `tests/`. Every tool that is not a system tool MUST be removable by deleting its folder: what is left still builds, passes its checks and opens every example and every new project without an error or a warning. Code that is no one tool's MUST NOT name a tool that can be taken away.
- A tool reaches the IDE only through the IDE's system tools (`ide-shell`, `ide-hierarchy`, `ide-properties`, `ide-toolbox`, `ide-problems`, `ide-agent`, `ide-git`, `ide-commit`, `ide-collaboration`, `ide-symbols`, `ide-settings`, `ide-io`, `ide-administration`). On the page it goes through the tool contract and the host the page hands it, each of whose faces is one of these tools. Its backend and its form on disk go through the public faces of the same tools, and MUST NOT import the core. A tool names in its needs, with the range of versions that fits, the system tools and libraries it uses, and imports of another tool only that tool's public face. A loaded version of a tool whose code imports what Plicea does not lend, or that needs a version that is not there, is refused before its code runs.
- Tool parity: a change to a tool MUST keep what agents can do with it and its collaboration in step with what a person can do. Every function a tool offers an agent MUST carry its meta, a title and its effect (reads, adds, changes or removes), and a check refuses one without.
- Agent parameters MUST be asserted and properly typed: every argument is checked against its parameter's schema, nested values and bounds included, before the function runs, and a structured value is a typed parameter (an object or a list), never a JSON text in a string.
- Every error or warning a person should act on MUST be shown in the Problems panel, through the one mechanism the host offers for it (`ide-problems`), never as a notification or in any other way. A refusal of a single input and a pure confirmation are the exceptions.
- Every tool with a file format of its own MUST have its file checked by the service whenever the file changes, and what the check finds reported in the Problems panel; a document that newly fails is shown as a problem, never refused. Where a language exists for the content, it is parsed with its Lark grammar through `@etalii/lark`; the structure of a JSON file is checked against its schema.
- A menu item MUST NOT end in "..." or "…", in a context menu, a gear menu, a menu of the title bar or the application menu; a test refuses a label that does.

Rationale: a tool that can be taken away can be replaced, and one that agents can use, that reports in one place and whose files are checked where they are kept is one a person and an agent can both trust.

## Structure and Naming

- `specifications/<name>/` holds one specification: its document `<NAME>-specification.md`, its schema `<name>.schema.json`, and its examples beside them. DISL, the Diagram Specification Language, in `specifications/disl/` (`DISL-specification.md`, `disl.schema.json`, examples `*.dis`), is the model.
- Each kind of tool has one specification language and one definition language, and all six follow the model's pattern: DISL and DID (the Diagram Definition Language) for diagrams, DESL and DED for designers, EDSL and EDD for editors, in `specifications/disl/`, `did/`, `desl/`, `ded/`, `edsl/` and `edd/`. For each, `<name>` is the acronym in lowercase and is used alike for the folder, the schema, its `$id` (`https://etalii.net/adp/<name>/schema/<version>/<name>.schema.json`), the version key (`"<name>": "<version>"`) and the file extension (`.<name>`). A language without content yet is a placeholder document with status *Placeholder*, stating its purpose and extension and nothing normative.
- A language that serves every kind of tool rather than one kind sits beside the six under the same rules. The first is FBL, the Format Binding Language, in `specifications/fbl/` (`FBL-specification.md`, `fbl.schema.json`, `$id` `https://akmeon.net/fbl/schema/<version>/fbl.schema.json`, version key `"fbl"`, extension `.fbl`), which declares how a tool reads and writes a model that lives in another tool's file.
- `specs/` holds the Spec Kit features of every etalii-adp repository, `etalii.adp.ide.standalone` included since 2026-10-31, when it stopped planning with spec-workflow. A feature is `specs/<number>-<name>/`, numbered in one sequence for the organization. Features specified in another repository before they moved here (2026-10-05) are kept under `specs/<repository>/<number>-<name>/` with the numbers they had there.
- `.specify/memory/repositories/<repository>.md` holds the principles of each repository whose code a feature here can land in and that has principles of its own: `etalii.adp.ide.standalone`, `etalii.adp.ide.desktop`, `etalii.adp.ide.intellij`, `etalii.adp.ide.vscode`, `etalii.adp.ide.notion`, `etalii.adp.ide.plicea`, `etalii.adp.ide.plicea.site`, `etalii.adp.ide.akmeon`, `etalii.adp.ide.akmeon.site` and `etalii.adp.site`.
- `docs/` holds documentation about the organization and its repositories rather than a format, such as `new-repository.md`.
- The organization is 'EtAlii' in prose and `etalii-adp` on GitHub; the product is 'ADP', 'A Different Perspective'.
- A language whose authored form is text rather than JSON carries its grammar in its folder beside its schema, in `specifications/<name>/grammar/`; its schema (`<name>.schema.json`, as for every format) describes the tree its text parses into; and its version key is the first construct of every file (`<name> <major>.<minor>`), so that a reader selects the grammar before it parses anything else. The first is ATD, the ADP tool language, in `specifications/atd/` (`ATD-specification.md`, `atd.schema.json`, `$id` `https://akmeon.net/atd/schema/<version>/atd.schema.json`, version key `atd 0.1` as the first construct, extension `.atd`), which, like FBL, serves every kind of tool: a tool type of any kind is described in it as a tool description.
- Every specification document, placeholders included, states the repository's licence as the last row of its header table: `` | Licence | [Apache License 2.0](https://github.com/etalii-adp/etalii.adp/blob/develop/LICENSE) (`Apache-2.0`) | ``. The repository keeps exactly one licence file of its own, `LICENSE` at its root, carrying the Apache License 2.0 and the line `Copyright © Peter Vrenken 2026`, and none beside it at the root or under `specifications/`.
- A specification folder is the format's short name in lowercase (`disl`); its document takes the name in capitals (`DISL-specification.md`). A file extension a specification defines is lowercase and short (`.dis`).
- A change that renames or moves a specification's files MUST update every reference to them in the same pull request.

## Development Workflow

- Work follows GitHub Spec Kit: constitution, specify, (clarify), plan, tasks, implement. Specifications of changes state *what* and *why*; plans state *how*. One Spec Kit feature per change to a specification.
- Each feature is developed on its own branch, `features/<number>-<name>`, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature reaches `develop`, the integration branch, only through a pull request merged with a merge commit. A pull request opens ready for review and is queued for auto-merge with a merge commit (or the repository's merge queue) as soon as it is opened; it MUST NOT be merged while a check is pending or failing. Nothing is merged locally into `develop` or pushed to it directly. When the pull request is merged or closed, the branch is deleted locally and on `origin`, and the worktree removed.
- A feature is specified here whichever repository its code lands in. Its tasks name files with their repository as prefix (`etalii.adp.ide.intellij/core/...`), and each repository it touches gets its own branch, named as the feature's, and its own pull request; spec 001-ci-and-badges is the model. A feature kept under `specs/<repository>/` is continued with the companion's `--feature-dir` pointing at its folder.
- Every plan MUST include a Constitution Check against these principles; any deviation MUST be recorded with its justification in the plan's complexity-tracking section. A plan whose code lands in another repository MUST also check that repository's principles in `.specify/memory/repositories/`, where it has them.
- The Build workflow, `.github/workflows/build.yml`, runs on every pull request into `develop` and on every change to `develop`. It MUST at least validate every example against its schema, and its badge heads the readme (spec 001-ci-and-badges). It also checks the licence file and each specification's licence statement (spec 003-specification-licence).

## Governance

This constitution supersedes other practices in this repository. Amendments are made through `/speckit-constitution`, recorded in version control, and versioned semantically: MAJOR for removing or redefining a principle, MINOR for adding a principle or materially expanding guidance, PATCH for clarifications. Reviews of plans and changes MUST verify compliance with the principles above; runtime guidance for agents lives in `CLAUDE.md`.

**Version**: 1.15.0 | **Ratified**: 2026-09-26 | **Last Amended**: 2026-12-13
