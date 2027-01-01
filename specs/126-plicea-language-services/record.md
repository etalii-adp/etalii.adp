# Record: Plicea language services (spec 126)

What the build of this feature found and decided along the way: where it differs from the plan and the contracts, what was measured for each success criterion, and what was not tried. The tasks were taken from etalii.adp at `9a3c7348a2d849a9c038253e708fa6afede4f595`.

## Differences from the plan and the contracts

### The shared part and the first language (parts A and B)

- A language tool names the endings it serves in `serves` of its `named` (`tool.ts`), not in a statement of its own.
- A session has a seventh state, `resting`: started once, ended after its idle time, and started again when asked.
- A session follows the files of the project through `follows(changed, closed)` of the service's host, and its tool's settings: asked how it is, one that is switched off or whose program is gone is ended.
- A serving tool answers a call that names no `file` for the project. The calls the agent may make are functions on the project that take a file and no `item`.
- The page's part (T012) arrived with part B and not with part A. `PageLanguage.shown` has no `hidden`: a file that no longer shows is told as closed after five minutes.
- An install goes through `ToolFetching.put`, which writes the fetched files into a folder of the tool's own programs, and archives are unpacked by Plicea itself. ty is fetched from its wheels on PyPI.
- The "one line" of T017 is the entry of the language in the status bar, with the way to the tool's settings in its menu.
- `language-python` has no `settings-schema.json`: its settings are its statement's. A language tool's `needs` is `ide-language` alone, plus a library whose code it imports.
- New on the page's reach: `onSettings`. `merged()` of the tools' sets now carries a setting's `found`.

### The `.adp` language (part C)

- The tool is named `adplang`, because the build refuses a tool name the shared code writes as a word.
- An `.adp` that names no kind gets no help. A `.user.adp` is held to the schema of the wrapper alone.
- A key with a `$ref` and keys beside it is rewritten as an `allOf`, its own part first, so the description of the key is the tool's; the pattern of ids is left out of what is offered.
- For the agent a file that is not open is read from disk. New on the service's host: `settingsSchemas`.
- `LanguageSaid.builtIn` is `{ tool, offers, asked(...) }`, and `asked` may be asynchronous.

### Help in the editor (part D)

- Underlines and help exist in the code editor only, also where it shows the text of another tool's item.
- The walks are `test/e2e/language-adp.mjs` and `test/e2e/language-python.mjs`. The check of SC-004 measures that a key is drawn in the same turn as it is typed, whatever the language service does.
- New fields: `readable` on a finding, and the editor narrows what is offered to what begins as typed.

### JSON, YAML, CSS and HTML (part E)

- New on the service's host: `text(address)`. `LanguageAsking` is what a built-in language is handed of it.
- The kinds are `jsonfile`, `yamlfile` and `cssfile`, each offered at every level; the Atlas example's Documentation level lists them in `accepts`.
- The key `$schema` is never reported as not allowed. `tsconfig*.json`, `jsconfig*.json`, `.vscode/*.json` and `.eslintrc.json` are read leniently, with comments and trailing commas.
- The HTML library finds nothing wrong in a text, so `language-html` finds unmatched tags itself. Styles and scripts inside a page are not checked.
- A schema fetched from the internet is kept for 10 minutes, and a failed fetch for 1 minute.
- `docs/tools.md` has no row per language tool: they are described in the paragraph on `ide-language`.

### Trust, TypeScript, Rust and C# (part F)

- Trust is kept per project folder and account in the data folder (`trust/<account>.json`), reached through `ToolServiceHost.trust`. A project the wizard just made is trusted. The question is a notice with **Trust Project** and **Not Now**, and the answer can be changed from the status bar's menu.
- `LanguageProgram.find` may answer an environment; an `InstallFile` may state a SHA-512 and no size; a program's version may be read from a file beside it; `ready` is handed `list(folder)` and `uri(file)`.
- The Roslyn language server is told `solution/open` or `project/open`, and its findings are asked by the names it registers. It is started with its reports of use switched off.
- A missing Rust toolchain is said in one line with where to get it, and no button.
- The tools are named `tscriptlang`, `rustlang` and `csharplang`. `language-csharp` carries the tag `preview`.
- The walks with the real programs are unit tests on small projects, run with `LANGUAGE_PROGRAMS=1`, and not part of every build.

### ADP's own languages (part G)

- `language-adp-specifications` (`adpspeclang`, "ADP languages") serves `.dis`, `.did`, `.des`, `.ded` and `.fbl`. A file is held to the schema of its ending, whatever version its `$schema` names. The schemas are handed over by the tool's own worker when the first such file is shown.
- `language-atd` (`atdlang`, "ADP tool language") ships the released WebAssembly build of ADP's language service for ATD, release `atd-v0.3.0`, named with its SHA-256 in a lock file and fetched at install, never kept in the repository. This choice was made by the project's coordinator on the thread's recommendation, not by the owner.
- The release's glue is written for Node.js, so the fetch rewrites it into a module a worker loads. The service hands the worker, for each question, the descriptions the file is read with and the files they name, 300 files and 8 MB at most; the worker keeps one file open, because the language service rechecks every open file.
- A check of a description with a grammar file takes about 2 seconds, which is the language service's own time; others take 50 to 700 ms.
- New on the service's host: `names(folder)`. `asked` of a built-in language is handed the file's `uri` and the rest of a request.

### Rename (part H)

- One call, `rename`, with a required `apply`, serves the page and the agent; its answer is the files with the count of changes in each, and whether they were applied.
- New on the service's host: `rewrite(label, texts)`, which writes several files as one step of the history.
- The command is **Rename in Code** (Shift+F6), in the editor's context menu and the Navigate menu, with two dialogs: the name, then the files.
- A rename that touches a file outside the project, or makes, moves or removes a file, is refused, as is one of more than 2,000 files.

### The agent, the online version and guests (part I)

- Where a language service does not run, `describe`, `definition`, `uses` and `rename` say why to the agent. For that a call's words for the agent may be made with what the call ran with (`saidWith`).
- In the online version the status bar says of a file whose language needs a program that it needs Plicea on your own computer. New on the page's reach: `servingElsewhere`.
- Guests (FR-044), on what spec 124's part F sends of the host's checks: what a language service finds in a shared document is in a guest's Problems, and leaves when it is put right (`test/e2e/language-collaborate.mjs`). A finding sent to a guest now says who found it, a field `by` of at most 64 characters beside `code`; the contract of spec 102 names it. A guest's page that is older than this field drops the whole `findings` message, as it drops any it cannot read.
- Left open of FR-044: a guest's editor gets no help from the language services that are part of Plicea. A guest's page is given the Toolbox, the Properties and the Problems alone, and a call of a tool does not travel from a guest to the host, so a guest's page has nothing to ask. A language service also checks a document only while the host shows it as its text; a document the host has closed tells a guest nothing.

### Findings as in a JetBrains IDE, and context actions (part J)

Story 10 was added on 25 December 2026, on the owner's report of the C# language service after the first build.

- The language service ended by itself because every key told it the whole text of the file with no place. The Roslyn language server takes changes as pieces and ends itself on such a change. A session now reads how its language service takes changes and, where it takes pieces, tells the piece that changed.
- A using that was needed was called unnecessary because the page asked every question for the project's root. A file of an application a link brings was then named by a path nothing is at, and the language service read it as a file of no project. A question about a file is now asked for the file's own item; a file of the File System view, which is no item, is asked for through the item it belongs to. The Roslyn language server is also asked for findings only once it said that it read the project, or after 90 seconds.
- "Only one warning at a time" had no single cause in the code. Every finding of a place now shows with its rule where the pointer rests, and a finding the language service says under two names is listed once.
- A finding has a look: a wave for an error, a warning and a remark, a short dotted line for a hint, faded text for what is not needed, struck-through text for what should not be used any more.
- The calls are `fixes` and `fix`, both functions of the agent. A way that is only a command of the language service's own, or that is disabled, is not listed. A language tool says how its language service groups ways and makes the change of one (`LanguageProgram.fixes`); `language-csharp` does so for Roslyn's nested and fix-all actions.
- The command is **Show Context Actions** (Alt+Enter), the first line of the editor's context menu and in the Navigate menu; Alt+Shift+Enter applies the first way.
- Where a language service ended by itself or could not be started, the Problems name the last line it wrote that names an error, not the last line of a stack.

### The catalogue (T044)

The tool catalogue of akmeon.net lists three of the tools of this specification, each with an image of Plicea: the JSON editor, the YAML editor and the CSS editor. The language services themselves, the HTML language (whose editor the catalogue had already) and the languages of ADP have no row of their own: they are no tools a person opens, and the catalogue leaves out the tools of the IDE and the libraries.

### Findings of the other open files

After the trial of part J the owner saw that a change of one file did not check the files that use it again. A language service that is asked for its findings says nothing of a file it is not asked of, and only the file that was typed in was asked. Since then the other open files are asked again once typing rests. Files that are not open are not asked.

## The success criteria

| Criterion | Result |
| --- | --- |
| SC-001 | Not timed with a person. The walk `test/e2e/language-python.mjs` goes from the example to the finding, the install included, in under a minute. |
| SC-002 | Held by the walks of each language, which wait for the finding after an edit; the built-in languages answer in well under a second, a check of an ATD description with a grammar file takes about 2 seconds. Not timed for C#, Rust and TypeScript on the examples. |
| SC-003 | Not timed. The walks wait for the hover with their usual limit. |
| SC-004 | Held by a walk: a key is drawn in the same turn as it is typed with a language service that never answers. |
| SC-005 | Held by the unit tests of `language-adp` and `language-adp-specifications`, which read every example of Plicea and etalii.adp and each broken file of their sets. |
| SC-006 | The libraries of the built-in languages are loaded when the first file of a language is shown, so a project with none loads nothing more. The first wait was not timed on a broadband connection. |
| SC-007 | Linux: ty was installed, used and removed by its walk with the real download, and the release file of rust-analyzer was fetched; the Roslyn language server was used from its package, and the .NET runtime's download could not be reached from where this was built. Windows: the Roslyn language server that Plicea had installed there was used by the tests; no install or removal was tried. macOS: not tried (T045). |
| SC-008 | Held by the walks and the unit tests of trust: nothing starts before the answer or a press. Not watched from outside the program. |
| SC-009 | The Roslyn language server is started with its reports of use off. No connection was watched from outside (T045). |
| SC-010 | Held by `tests/words.test.ts` of `ide-language` and the test that removes each tool folder. |
| SC-011 | Held by the rename walk and unit test: one Undo brings every file back. |
| SC-012 | Held by a unit test with a short idle time; not watched for an hour. |
| SC-013 | With the real Roslyn language server on Linux a file was typed letter by letter and the language service stayed, and the example's findings were those of its build. Not an hour. On Windows (Fractal, 25 December 2026) the same test with the real Roslyn language server 5.11.0 that Plicea itself had installed passed six runs of six and the language service never ended by itself; the walks of the code languages are left out on Windows, so the editor's part was tried by hand: on 26 December 2026 the owner used the C# editor in Plicea's window on Fractal and reported that the language service works (T051). How long he typed was not measured. |

## What was not tried

- The install and the removal of every installable on Windows, and anything at all on macOS (T045).
- The walks `language-code.mjs` and `language-python.mjs` on Windows: the language servers they stand in are shell scripts, so their main walks are left out there.
- The install of the .NET runtime, on any system.
- The times of SC-001, SC-003 and SC-006 with a person and a real connection.
- A guest's editor with the help of the built-in languages, which FR-044 asks for and the build leaves open, as said above.
