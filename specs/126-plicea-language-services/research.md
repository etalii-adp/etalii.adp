# Research: Language Services in Plicea (spec 126)

Made 2026-12-24 against etalii.adp.ide.plicea `develop` at `468aa9f`. The trials are those of the analysis [Language servers as Plicea tools](https://claude.ai/artifact/DaDvKRUXyFXv4D7WLdbPQg), run in a Linux cloud container; times compare the options and are no promise for a person's computer. Nothing was tried on Windows or macOS.

## R1. Speaking the protocol

- **Decision**: `ide-language` holds its own small client of the Language Server Protocol: the framing `ide-debug` already has (`DapReader`, `dapFrame`), requests by id, notifications, and types for the messages it uses. It asks only for what the editor shows: findings (pushed and pulled), hover, completion, definition, references, rename.
- **Rationale**: Plicea's framing spoke unchanged with five servers in the trial. `vscode-languageclient` is tied to Visual Studio Code, and `vscode-jsonrpc` adds a dependency for about a hundred lines.
- **Alternatives considered**: a language server SDK from the page Peter named: those are for writing a server, which Plicea does not do here.

## R2. Which program serves each language

| Language | Program | Publisher, licence | Tried | Needs | Download |
| --- | --- | --- | --- | --- | --- |
| Python | ty 1.5.0, `ty server` | Astral, MIT | first hover 0.12 s, 53 MB | nothing | release archive per system, 15 to 18 MB, with `.sha256` |
| C# | roslyn-language-server 5.13 (preview), `--stdio` | Microsoft, MIT | 3.6 s, about 360 MB | .NET 10 runtime | NuGet package per system, 63 to 67 MB; .NET from its release list, with SHA-512 |
| Rust | rust-analyzer 1.97 | Rust project, MIT or Apache-2.0 | 3.4 s, about 640 MB | cargo and the standard library's source | release file per system, 15 to 18 MB |
| TypeScript | TypeScript 7.1.2, `tsc --lsp --stdio` | Microsoft, Apache-2.0 | 0.14 s, 46 MB | nothing: the platform package runs alone | npm package per system, 11 MB, with npm's integrity |

- **Rationale**: each is made by the makers of its language or its main tools, is free, and reported a deliberate error within about a second of an edit. Pyright also worked (1.7 s, 217 MB) but needs Node.js.
- **Traps found**: the Roslyn program answers only after it is told the solution to open, and reports its use unless started with its telemetry level off. rust-analyzer and Roslyn run code a project names (build scripts, macros, analyzers), hence FR-029.

## R3. Where a language tool lives and how it is reached

- **Decision**: a language tool has no kind. Its `tool.ts` says `serves`, the endings of the files it serves, and the program answers its calls for any file of the project with such an ending, without the tool being added to an item. Its `service/service.ts` gets its calls and its agent functions from `ide-language`, handing it a description of the language (contract [language-tool.md](contracts/language-tool.md)).
- **Rationale**: calls are answered today for the tool of an item's kind or a tool a person added to the item. A file of the File System view is no item of a kind, and a language serves every folder. Putting the calls into `source-python` and its like would make each language a change of another tool, against FR-002.
- **Alternatives considered**: a slot of `ToolService` read by the core (the core would then hold the sessions, which is a tool's work); the item's kind answering (misses plain files).

## R4. The language services that are part of Plicea

- **Decision**: `vscode-json-languageservice`, `vscode-css-languageservice` and `vscode-html-languageservice`, bundled into workers and asked through the tools' workers of spec 124 (`ToolWorkers`). YAML is read with the `yaml` package Plicea has, turned into the tree the JSON service checks, and completed and described from the schemas that match a place.
- **Rationale**: bundled and compressed they are 43, 182 and 114 KB, and hold no `eval` or `new Function`, so the page policy allows them. A worker is started on the first ask and ended after five minutes without one, which is FR-005 with no new mechanism, and keeps typing and storage from waiting.
- **Alternatives considered**: `yaml-language-server` uses Ajv, which generates code: refused by the policy online. Monaco or CodeMirror as the editor: a replacement of Plicea's editor, far beyond this feature.

## R5. `.adp` files

- **Decision**: `language-adp` serves `.adp` with the schema of the tool a file names by its `kind`, taken from the `settings-schema.json` each tool has, with the common schema's definitions inlined. Files without a `kind` are matched by their name and what they lie beside, as the tools that own them say.
- **Trial**: over 90 schemas and 271 example files, all answered in about 1 s; 260 of the 264 that name a kind were clean; 4 Scribbles drawings were flagged for a pattern that other work corrects; 7 files name no kind. Completion offered the missing keys; hover showed only titles, so descriptions are added to the schemas where a key has none.
- **One definition (FR-035)**: Plicea's present check (`settings-checks.ts`, Ajv, in the program only) and this service read the same schema files. Part C compares their findings over the examples and the test set; where they are equal the service's findings replace the check's, in both places, and where they differ the difference is recorded and each finding is listed once by its place and message.

## R6. Findings in the Problems

- **Decision**: a built-in service is the `checks` of its files, which the service already runs on every change. A program's findings arrive when the program sends them, so a call is handed `found(source, findings by file)`, which replaces what that source said before; it uses the store of findings in any file that spec 124's part B adds. `Finding` gets a code, an end and its source.
- **Rationale**: both ways end in the service's Problems, which every page, the agent and a collaboration read. Reporting from the page that shows a file would miss files nobody shows.

## R7. The text a language service sees

- **Decision**: the page tells the session the text of a file as it is typed, at most every 150 ms, and the session tells the program; saved changes from anywhere reach it through the service's own notice of changed files. Every answer carries the version of the text it was asked for, and the page drops one that is older than what it shows.

## R8. Installing

- **Decision**: an installable is data in the language tool: name, publisher, version, licence, and per system an https address, its size, its SHA-256 and how it is unpacked. `ide-language` downloads to a temporary file in the data folder, checks, unpacks into `tools/<tool>/programs/<name>-<version>`, and only then answers the setting's new value. It tells its progress to the Settings dialog and can be cancelled and removed.
- **Rationale**: this is the Download and install of the .NET debugger (plicea PR 455), made general and given what it lacked: a stated version, a checksum, progress and removal.
- **Alternatives considered**: a package manager of the system (changes the computer, needs rights); the newest release each time (not reproducible, and unchecked).

## R9. Trust

- **Decision**: the program keeps, per person, the projects they trust, in its data folder and never in the project. A project made by the New Project wizard on that computer is noted as trusted when it is made. A language tool whose description says that its service runs code of a project is started only for a trusted one; the page asks once, from the first file that needs it, and the status of the language offers it again.

## R10. The editor

- **Decision**: the code editor stays a field over highlighted lines. Underlines are a third layer of the same letters; hover, completion and the list of uses are popups placed by line and column times the measured size of a letter. Keys follow JetBrains' as Plicea's others do, and are listed in the keyboard settings.
- **Alternatives considered**: replacing the editor (R4).
