# Implementation Plan: Language Services in Plicea

**Branch**: `claude/project-thread-ip92fz` (a cloud session's branch; the feature's name is `126-plicea-language-services`) | **Date**: 2026-12-24 | **Spec**: [plicea-language-services.spec.md](plicea-language-services.spec.md)

**Input**: The feature specification, approved by Peter on a card (2026-12-24, 14:58 UTC, "Approve, plan and build it all"), which also approved this plan and its tasks being written and built. Made against etalii.adp.ide.plicea `develop` at `468aa9f`.

## Summary

A new system tool, `ide-language`, keeps one session per project and language, speaks the Language Server Protocol with a program or asks a worker for a language service that is part of Plicea, and gives every language the same calls, the same agent functions and the same help in the code editor. It names no language. Each language is a tool without a kind that says the files it serves and how its language service is started; a core addition lets such a tool answer for any file it serves without being added to an item. Findings reach the Problems through the service, so that the agent, a collaboration and files nobody has open are covered. What a language tool needs and Plicea cannot hold is an installable: a stated version from its publisher, checked and placed in the program's data folder by a press in the settings.

The work is nine parts, each a pull request of its own into etalii.adp.ide.plicea:

| Part | What it does | Spec |
| --- | --- | --- |
| A | The shared part: tools that serve files by their endings, sessions, the protocol, findings told by a service, the state of a language, its settings ([language-tool.md](contracts/language-tool.md), [language-calls.md](contracts/language-calls.md)) | FR-001 to FR-011, FR-018 to FR-020, FR-032, FR-033 |
| B | Installables: a stated version, its checksum, progress, cancelling and removing, in the settings ([installable.md](contracts/installable.md)); `language-python` as the first language | FR-022 to FR-028, FR-031, FR-039 (Python), US1, US2 |
| C | `library-language-data` and `language-adp`: the JSON and YAML services in a worker, every `.adp` format from its tool's schema | FR-034, FR-035, US3 |
| D | Help in the code editor: underlines, hover, completion, definition, uses, keys and the context menu ([page-language.md](contracts/page-language.md)) | FR-012 to FR-016, FR-018, FR-019, FR-021, US4 |
| E | The JSON, YAML and CSS editor tools, and the service of the HTML editor | FR-036 to FR-038, US5 |
| F | Trust, and the language tools of C#, Rust and TypeScript with their installables | FR-029, FR-030, FR-039, US6 |
| G | ADP's own languages: DISL, DID, DESL, DED and FBL from their schemas, ATD by the language service of spec 035 | FR-040, US7 |
| H | Renaming in every file with one Undo | FR-017, US8 |
| I | The agent's functions over all of it, guests, the documentation, the catalogue, plicea.net and `record.md` with SC-001 to SC-012 | FR-041 to FR-044, US9 |

A comes first. B and C need A. D needs A and is tried with B and C. E needs C and D, F needs B and D, G needs C and D, H needs D. The agent's functions of a part are made in that part (constitution VIII, parity); I gathers what is left and measures. After C the online version does something new; after D a person sees it while typing.

## Technical Context

**Language/Version**: TypeScript 7 for Plicea's own code (`tsc --noEmit`, strict), ES modules, Node 24 for the program and the scripts, as CI.

**Primary Dependencies**: As today, `yaml` 2.9.1 among them. New, each bundled into the worker of one tool alone: `vscode-json-languageservice`, `vscode-css-languageservice`, `vscode-html-languageservice` and their `vscode-languageserver-types` and `vscode-languageserver-textdocument` (all MIT). No package for the protocol itself: its framing is the one `ide-debug` has, and the few messages used are typed in `ide-language`. Research R1, R4.

**Storage**: No new stored form of a project. In the program's data folder: the installed programs (`tools/<tool>/programs`), and per person what they trust. Settings: `toolOwn.<language>.<key>` for a program's location, `toolSettings.<language>.on` and `toolOwn.language.idle`.

**Testing**: `npm run check`; unit tests for the protocol client against a small server written for the tests, for sessions (start, idle, restart, two projects), for installables against a local file server with good and bad checksums, for each built-in service against a test set of good and broken files, for the words rule; `npm run test:tools`; page walks for typing, hover, completion and navigation online with `.adp` and JSON, and in the program with the test server. Walks with real third-party programs run where those are installed (`LANGUAGE_PROGRAMS=1`) and not in CI, as those of `ide-debug` do. Each bug found leaves a test. Full runs on the Mac mini or in a pull request's checks, never in the cloud container.

**Target Platform**: The pages in the browser, the program on Node, the hostable download and the desktop app, on Windows, macOS and Linux.

**Project Type**: Web pages plus a local program, one repository.

**Performance Goals**: SC-002: 2 s from an edit to a listed finding; measured for five programs on 24 December 2026 at about 1 s (research R2). SC-003: 1 s for a hover. SC-004: no key waits for an answer. SC-006: nothing more is downloaded until a served file is opened; the built-in services are 43 to 182 KB compressed.

**Constraints**: Plicea principle IV: no program starts without a declared command and no shell; a language service that can run code of a project starts only in a trusted project; nothing is downloaded without a person's press; the content security policy stays as it is, so no library that generates code runs online (research R4).

**Scale/Scope**: One system tool, one library tool, about twelve small language tools, three new editor tools; three general additions to the core (tools that serve files, findings told by a service, what a download tells while it runs) and one to the code editor.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

| Principle | How the plan holds it | Result |
| --- | --- | --- |
| Constitution V, simplicity | One client of the protocol, one session, one set of calls for every language; a language tool is data plus what only it knows | Pass |
| Constitution VII, TypeScript | Strict types and the checks of `checks.mjs`; no local exception | Pass |
| Constitution VIII, tools taken away | `ide-language` names no language, held by a test that reads its words; each language tool is one folder that names what it needs; libraries are tools (Peter, 2026-12-14) | Pass |
| Constitution VIII, parity, Problems, checks | Each part makes the agent's functions with it, with meta and typed parameters; findings only in the Problems; the service finds them on every change | Pass |
| Plicea I, one set of pages | The page asks the same calls in both places; where the language service runs is behind the session | Pass |
| Plicea II, example data is data | No example is named in code; the test sets are files of the tools' `tests/` | Pass |
| Plicea III, specified here | Differences found while building go to `record.md` | Pass |
| Plicea IV, safe on a computer | Commands are declared in `io.commands` and started without a shell; locations are held inside the project or the data folder; trust before code of a project runs; telemetry switched off by the language tool; downloads only by a person, from a stated address, checked by SHA-256 before use; no answer carries a secret | Pass |
| Plicea V, simplicity | Three runtime dependencies, each MIT and needed by a requirement; alternatives in research | Pass |
| Spec Kit process | Peter approved plan, tasks and build on the card; tasks are ticked only once their pull request merged | Pass |

Re-checked after Phase 1: the contracts add no import of the core from a tool, no stored form of a project, and no call that answers a secret. Pass.

## Project Structure

### Documentation (this feature)

```text
specs/126-plicea-language-services/
├── plicea-language-services.spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── language-tool.md
│   ├── language-calls.md
│   ├── installable.md
│   ├── page-language.md
│   └── agent.md
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code (etalii.adp.ide.plicea)

```text
src/core/
├── platform/kind.ts                       # ToolShared.serves (A)
├── platform/service/statement.ts          # Finding: code, end, source (A)
├── platform/service/tool-service.ts       # host.found, host.madeHere; ToolFetchable told and removes (A, B, F)
├── service/workspace/tool-calls.ts        # a serving tool answers unasked; fetch told as it comes (A, B)
├── service/workspace/project.ts           # findings told by a service, by file (A)
├── client/common/tool/contract.ts         # PageLanguage (D)
├── client/common/ide/tools/code.ts(x)     # asks the language part; draws underlines and popups (D)
└── client/common/ide/tools/code-help.ts(x) # new: hover, completion, uses (D)
src/tools/ide/ide-language/0.0.1/          # new (A): tool.ts, public.ts, lsp.ts, sessions.ts, served.ts, calls.ts,
│                                          # functions.ts, install.ts (B), trust.ts (F), client/, docs/, tests/
src/tools/ide/ide-settings/                # the button's progress, Cancel and Remove (B)
src/tools/libraries/library-language-data/0.0.1/   # new (C): json.ts, yaml.ts, worker/, tests/
src/tools/languages/                       # new set: one folder per language
├── language-python/0.0.1/                 # (B)
├── language-adp/0.0.1/                    # (C)
├── language-json/, language-yaml/, language-css/, language-html/   # (E)
├── language-csharp/, language-rust/, language-tscript/             # (F)
└── language-adp-specifications/, language-atd/                     # (G)
src/tools/adp-users/source-json/, source-yaml/, source-css/         # new editor tools (E)
docs/tools.md, docs/system-tools.md, docs/architecture.md (each part); etalii.adp.ide.plicea.site/docs and akmeon's catalogue (I)
```

**Structure Decision**: what every language shares is the system tool; what one language knows is its own folder in a set of its own, `src/tools/languages/`; what two built-in services share is a library tool; the core gets only what any tool could use.

## Risks

- **Spec 124, part B** (plicea PR 470, open) adds findings in any file of an item. Part A's findings told by a service are the same store; A is built on it once it merged, and until then on a copy of its change that is dropped at the merge.
- **The code editor is a field over highlighted lines.** Underlines and popups are layers over it, placed by measuring a letter. A text of mixed widths or a wrapped line would break that; the editor does not wrap and uses one fixed-width font, and a page walk holds both.
- **Third-party programs change.** Each language tool names one version and its checksums; a newer one is a change of that tool. The Roslyn language service exists as a preview only, and Plicea says so in its row.
- **Windows and macOS** were not tried in the analysis. Part I tries every installable on both, on Peter's computers, before SC-007 is called met.
- **ATD's language service** lives in etalii.adp.ide.desktop, which this session cannot read. Part G uses its published build where there is one and otherwise asks Peter for access; the other ADP languages do not wait for it.
- **The Rust tools' own installer** changes a person's home folder by default. It gets a button only if it installs cleanly into Plicea's folder (FR-026); otherwise FR-028's line.
- **Guests** today get the Toolbox and the Properties. What FR-044 gives them depends on spec 124's part F; the difference, if any is left, goes to `record.md`.

## Complexity Tracking

| Deviation | Why needed | Simpler alternative rejected because |
| --- | --- | --- |
| A tool without a kind answers calls for files it serves without being added to an item | FR-002, FR-005: a language serves every file of its endings, in any folder, also files that are no items | Adding the language tool to every item by hand, or putting its calls into each file kind's tool, which ties every language to another tool |
| A set of its own, `src/tools/languages/` | About twelve tools of one sort | Spreading them over `external/` and `adp-users/` hides that they are one mechanism |
| Three language service libraries | FR-034, FR-036 online, under a policy that runs no generated code | One language server for YAML and JSON as a program works only on a person's computer |
