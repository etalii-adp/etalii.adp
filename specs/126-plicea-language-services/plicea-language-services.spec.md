# Feature Specification: Language Services in Plicea

**Feature Branch**: `features/126-plicea-language-services` (written on a cloud session's branch, `claude/project-thread-ip92fz`)

**Created**: 2026-12-24

**Status**: Approved by Peter on a card (2026-12-24, 14:58 UTC, "Approve, plan and build it all")

**Input**: Peter, 2026-12-24: "Could we incorporate these LSP backends in our solution? As tools?", answered by the analysis [Language servers as Plicea tools](https://claude.ai/artifact/DaDvKRUXyFXv4D7WLdbPQg). On it he added: "Add these as well as editor tools + LSP services. And of course add LSP support for all .ADP formats." (about JSON, YAML, HTML and CSS), and "for each of the LSP service tools that depends on a third-party runtime that cannot be embedded: on the settings panel add a Download + Install button". Then: "Can you create a specification for this?"

## Context

Plicea opens code and text files in an editor that colours keywords and nothing more. It does not know what a name means, so a person who misspells a function, passes the wrong argument or breaks the form of a settings file finds out later: from a build, from a test, or from Plicea refusing the file. Nothing completes what they type, explains a name under the pointer or leads to where it is defined.

Other development environments get this knowledge from a **language server**: a separate program that knows one language and answers questions about a project's text through the Language Server Protocol. Hundreds exist, most of them free and made by the people who make the language. For some languages the same knowledge comes as a library small enough to be part of Plicea itself. This specification calls either one a **language service**: what answers questions about the text of one language.

The analysis tried five language servers against Plicea's own examples on 24 December 2026 and found that Plicea can already start such a program, talk to it and list what it reports. What is missing is one shared part that does this for every language, a small tool per language, and an editor that shows the answers.

| Language or format | Where its language service comes from | Online version | Plicea on one's own computer |
| --- | --- | --- | --- |
| Every `.adp` format | Part of Plicea | Yes | Yes |
| JSON, YAML, HTML, CSS | Part of Plicea | Yes | Yes |
| DISL, DID, DESL, DED, FBL | Part of Plicea, from their published schemas | Yes | Yes |
| ATD | The language service of spec 035 | Yes | Yes |
| Python | A program by a third party | No | Yes, with Download and install |
| C# | A program by a third party, on a runtime by a third party | No | Yes, with Download and install for both |
| Rust | A program by a third party, on the Rust tools | No | Yes, with Download and install |
| TypeScript | A program by a third party | No (spec 124 checks types there) | Yes, with Download and install |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person sees what is wrong in a Python file while typing (Priority: P1)

A person using Plicea on their own computer opens a Python file of a project and calls a function with one argument too many. Within a moment the place is underlined, and the Problems lists the error with its file, line and column. They correct it and the error goes. They started nothing: Plicea started the language service when the file was opened, and stops it when it has not been used for a while.

**Why this priority**: it is the smallest thing that proves the shared part with a real third-party program, in a language Plicea has tools for and whose program needs nothing else installed.

**Independent Test**: on a computer with the Python language service installed, make and correct one error in the Reading collector example and follow the Problems.

**Acceptance Scenarios**:

1. **Given** a Python project without errors, **When** one of its files is opened, **Then** the Problems lists no finding of the language service, and the status of the language says that it runs.
2. **Given** an open file, **When** a change makes it wrong, in itself or in another file that uses it, **Then** each error is listed in the Problems at its file, line and column, also when the change is not saved yet.
3. **Given** a listed finding, **When** the code is corrected, by the person, the agent, a collaborator, git or another program, **Then** the finding is no longer listed.
4. **Given** a language service nobody used for the time the settings give, **When** that time passed, **Then** its program has ended, and it starts again when a file of its language is used.
5. **Given** the online version, **When** a Python file is opened, **Then** it opens as it does today, with one line that says its language service needs Plicea on one's own computer.

---

### User Story 2 - A person installs a language service with one press (Priority: P1)

A person opens a Python file on a computer where the language service is not installed. One line says so and leads to the settings of the Python tools. There, beside the setting for the program's location, a button says Download and install, with the name of the program, its publisher, version, licence and size. They press it, see the progress, and a moment later the open file is checked. Nothing on their computer changed outside Plicea's own folder.

**Why this priority**: without it the first story works only for those who know which program to get and where to put it. Peter asked for it for every language service that cannot be part of Plicea.

**Independent Test**: on a computer without the program, press the button, and check the open file and the folder it was installed in.

**Acceptance Scenarios**:

1. **Given** a language tool whose program is not found, **When** the person opens its settings, **Then** a Download and install button is shown beside the program's setting, naming the program, its publisher, version, licence and download size.
2. **Given** that button, **When** the person presses it, **Then** the stated version is downloaded from its publisher, checked, placed in Plicea's own folder, and used from then on, with no restart of Plicea.
3. **Given** a download that fails, is cancelled or does not pass its check, **When** it ends, **Then** nothing of it is used or left behind, and the reason is in the Problems.
4. **Given** a program a person installed themselves, **When** they give its location in the setting, **Then** that one is used and no button is shown.
5. **Given** a language service that needs a runtime the computer lacks, **When** the person opens the settings, **Then** the runtime has a setting and a button of its own, and the language's status names what is still missing.

---

### User Story 3 - A person sees what is wrong in an `.adp` file (Priority: P1)

A person opens the `.adp` file of a mind map as text, in the online version, and gives a setting a value it cannot have. The value is underlined and the Problems lists it, with the values that are allowed. While they type a key, the keys that the tool knows are offered, and the pointer on a key shows what it is for. This works for the `.adp` file of every tool of Plicea, with nothing installed.

**Why this priority**: `.adp` files are Plicea's own format and every project is made of them. Their language service is part of Plicea, so it works everywhere and for everyone.

**Independent Test**: in the online version, open an example's `.adp` file as text, break and correct a value, and ask for the keys that can be added.

**Acceptance Scenarios**:

1. **Given** any example project of Plicea, **When** each of its `.adp` files is checked, **Then** none has a finding.
2. **Given** an `.adp` file, **When** a value is given a wrong type, a value that is not allowed or a key the tool does not know, **Then** the place is underlined and listed in the Problems.
3. **Given** an `.adp` file open as text, **When** the person asks for completion, **Then** the keys and the allowed values that its tool defines for that place are offered.
4. **Given** a key the tool describes, **When** the pointer rests on it, **Then** its description is shown.
5. **Given** an `.adp` file that names no tool, as the companion files of some tools do, **When** it is opened, **Then** it is recognised by what it belongs to and served the same.

---

### User Story 4 - A person gets help in the editor for any language that has a service (Priority: P2)

A person working in a Python file rests the pointer on a name and reads its type and its documentation. They type the start of a name and choose from what is offered. They go from a call to the place where the function is defined, in another file, and ask where else it is used. Findings are underlined where they are. All of this is the same in every language that has a language service, and what one service does not offer is not shown for its language.

**Why this priority**: findings alone help; the rest is what makes writing code in Plicea comparable to other development environments. It is built once and serves every language.

**Independent Test**: in the Python example, hover, complete, go to a definition in another file and list the uses of one name.

**Acceptance Scenarios**:

1. **Given** a file with findings, **When** it is open, **Then** each finding is underlined at its place, in the colour of its severity, and the pointer on it shows its message.
2. **Given** a name, **When** the pointer rests on it, **Then** what the language service says about it is shown.
3. **Given** a place where the person types, **When** completion is asked for, or the language's own characters ask for it, **Then** the offered texts are listed and the chosen one is put in.
4. **Given** a name defined elsewhere, **When** the person goes to its definition, **Then** that file opens at that place, and Back returns to where they were.
5. **Given** a name, **When** the person asks for its uses, **Then** every use in the project is listed with its file and line, and choosing one opens it.
6. **Given** a language service that is slow or has stopped, **When** the person types, **Then** typing is not delayed.

---

### User Story 5 - A person edits JSON, YAML, CSS and HTML files with help (Priority: P2)

A person adds a JSON file from the New menu and opens it in the JSON editor, in the online version. A missing comma is underlined at once. The file names a schema that is in the project, so a wrong value is found too and the keys of the schema are offered. The YAML editor and the CSS editor do the same for their files, and the HTML editor Plicea already has gets the same help.

**Why this priority**: Peter added these to the scope. Almost every project holds such files, Plicea has no tool for three of them, and their language services are small enough to be part of Plicea.

**Independent Test**: in the online version, make one file of each of the four languages, break each and correct it, and ask each for completion.

**Acceptance Scenarios**:

1. **Given** a project, **When** a person looks in the Toolbox and the New menu, **Then** a JSON file, a YAML file and a CSS file can be added, each opened by an editor of its own.
2. **Given** a file of one of the four languages, **When** its text breaks the rules of the language, **Then** the place is underlined and listed in the Problems.
3. **Given** a JSON or YAML file that names a schema found in the project or one that comes with Plicea, **When** it is edited, **Then** it is checked against that schema, its keys and values are offered and its descriptions are shown.
4. **Given** a CSS or HTML file, **When** the person types, **Then** the properties, values, elements and attributes of the language are offered and described.
5. **Given** a JSON or YAML file that another tool of Plicea opens in a form of its own, such as a workflow, **When** it is opened, **Then** that tool still opens it, and the person can open it in the text editor instead.

---

### User Story 6 - A person works in C#, Rust and TypeScript with the same help (Priority: P3)

A person opens the .NET example on their own computer. Plicea asks once whether they trust this project, because the language service of C# runs code the project names. They say yes, press Download and install for the language service and for the runtime it needs, and get findings, hover, completion and navigation in C#. The Rust example and a Node.js project work the same way with their own language services.

**Why this priority**: these languages have tools in Plicea and good language services, but each brings something the first stories do not: a runtime, a larger download, or code of the project that is run.

**Independent Test**: on a computer with nothing installed for it, open each example, install what its status names, and hover, complete and navigate in one file.

**Acceptance Scenarios**:

1. **Given** a project that is not trusted, **When** a file is opened whose language service can run code of the project, **Then** that service is not started, and one question asks whether the project is trusted, saying what trusting allows.
2. **Given** that question, **When** the person declines, **Then** the file opens as it does today, the status says why its language service is off, and the person can trust the project later from there.
3. **Given** a trusted project, **When** a C#, Rust or TypeScript file is opened, **Then** the stories 1, 2 and 4 hold for it.
4. **Given** a C# or TypeScript project that Plicea also builds or checks, **When** both report the same error, **Then** the Problems lists it once.

---

### User Story 7 - A tool engineer gets help in ADP's own languages (Priority: P3)

A tool engineer opens a tool description in ATD, or a specification in DISL, DESL or FBL, in Plicea. What breaks the language is underlined and listed, and the words of the language are offered and described, in the online version too.

**Why this priority**: ADP's languages are what Plicea's tools are made with, and their rules already exist as schemas and as the language service of spec 035. It comes after the shared part and the JSON service it leans on.

**Independent Test**: open one example of each language from etalii.adp, break it and correct it.

**Acceptance Scenarios**:

1. **Given** an example of DISL, DID, DESL, DED or FBL from etalii.adp, **When** it is opened, **Then** it has no finding, and a broken one has the findings its schema gives.
2. **Given** a tool description in ATD, **When** it is opened, **Then** its findings, completion and descriptions are those of the language service of spec 035.

---

### User Story 8 - A person renames something everywhere at once (Priority: P3)

A person renames a function. Every file that uses it changes with it, the list of files that will change is shown first, and one Undo takes all of it back.

**Why this priority**: it is the one feature that changes many files in one act, which Plicea's editor cannot do today. It is valuable, and safe only when the rest is in place.

**Independent Test**: rename a function used in three files of the Python example, undo it, and compare the files.

**Acceptance Scenarios**:

1. **Given** a name used in several files, **When** the person renames it, **Then** the files that will change are listed before anything changes, and nothing changes when they cancel.
2. **Given** a rename that was applied, **When** the person chooses Undo once, **Then** every file is as it was.
3. **Given** a file among them that cannot be changed, such as one linked at a fixed version, **When** the rename is asked for, **Then** nothing is changed and the reason is given.

---

### User Story 9 - The agent and a collaborator use the same knowledge (Priority: P2)

The person asks the agent to add a parameter to a function. The agent asks where the function is used, changes each place, asks for the findings, corrects the one it caused, and reports that none is left. A colleague in the same collaboration sees the same findings come and go.

**Why this priority**: every change to Plicea's tools keeps the agent and collaboration in step with what a person can do, and an agent that can ask a language service makes fewer mistakes than one that searches text.

**Independent Test**: have the agent repair a file with a known error; compare the Problems of two people in one collaboration.

**Acceptance Scenarios**:

1. **Given** a file with findings, **When** the agent asks for them, **Then** it gets each with its file, line, column, severity, code and message.
2. **Given** a name, **When** the agent asks what it is, where it is defined or where it is used, **Then** it gets the answer a person would see.
3. **Given** a collaboration, **When** one participant's edit causes a finding, **Then** every participant sees it in the Problems.
4. **Given** a language service that is not installed, **When** the agent asks it something, **Then** the answer says that it is not installed, and the agent cannot install it.

### User Story 10 - A person reads findings as in a JetBrains IDE and puts them right from a menu (Priority: P2)

Added on 25 December 2026, after the owner worked in C# files with the first build: the language service ended by itself while he typed, the underlines did not look as in IntelliJ IDEA and Rider, only one warning showed at a time, a using that was needed was called unnecessary, and nothing offered to put a finding right.

A person types in a C# file. The language service keeps running. An error has a red wave under it, a warning a yellow one, and a using that nothing uses is faded. The person rests the pointer on a place with two findings and reads both, each with its rule. With the cursor on an unused variable the person presses Alt+Enter, sees the ways to put it right, chooses "Remove unused variable", and the line is gone; Undo brings it back.

**Why this priority**: a language service that ends while a person types, or that reports what is not so, is worse than none, and a finding a person must put right by hand each time costs what the help was meant to save.

**Independent Test**: type in a file of a solution, of a linked application too, and see the language service stay; compare the marks with a JetBrains IDE on the same file; apply a fix from the menu and take it back.

**Acceptance Scenarios**:

1. **Given** a language service that runs, **When** the person types, deletes and pastes in a file, **Then** it keeps running and what it finds follows the text.
2. **Given** a file of a project that was loaded, in the project itself or in an application a link brings, **When** it is checked, **Then** nothing is reported that a build of the project would not find, and a using that is needed is not called unnecessary.
3. **Given** findings of each severity, **When** the file shows, **Then** an error, a warning and a remark each have a wave of their own colour, a hint a short dotted line, what is not needed is faded and what should not be used any more is struck through.
4. **Given** a place with several findings, **When** the pointer rests on it, **Then** each is shown with its rule, and the Problems list each once.
5. **Given** a finding its language service can put right, **When** the person opens the context actions with the keyboard or the right-click menu, **Then** the ways are listed, a way with several forms as a submenu, and the chosen one is applied as one step that one Undo takes back.
6. **Given** a language service that ended by itself, **When** the Problems say so, **Then** they name the error it gave.

### Edge Cases

- **A language service that ends by itself**: it is started again, at most a few times in a short while; after that the status says that it stopped, the Problems says why, and the person can start it again.
- **A language service that does not answer**: the question is given up after a time, the editor shows nothing for it, and typing goes on.
- **A very large project**: the status shows that the language service is still reading it, what it already knows is used, and its memory use is shown.
- **Two projects open with the same language**: each has a language service of its own, and neither sees the other's files.
- **A file outside any project of its language**, such as a single Python file in a folder of notes: it is served on its own where its language service can, and otherwise opens as today.
- **A file that changes on disk** while it is open: the language service is told, as after an edit.
- **A file a person may not change**, such as one linked at a fixed version: it is checked and can be read with hover and navigation; nothing is offered that would change it.
- **A language tool switched off or removed**: its language service ends, its findings leave the Problems, and its files open as before this feature.
- **A download on a computer without a connection, or behind a proxy that refuses it**: the button's failure says so, and the setting for a program installed by hand stays.
- **A system the publisher has no program for**: no button is shown, and one line says so.
- **A newer version of a downloaded program**: the version is the one its language tool names, and it changes only with a newer version of that tool.
- **A schema named by a JSON or YAML file that is on the internet**: it is not fetched unless the person switched that on; switched off, the file is checked for its form only and one line says why.
- **A guest in a collaboration**: they see the findings; the help in the editor is theirs for the language services that are part of Plicea, and not for the programs on the host's computer.
- **Findings of a file that is not open**: they are listed where the language service gives them for a whole project, and say which language service gave them.

## Requirements *(mandatory)*

### Functional Requirements

**One shared part, one tool per language**

- **FR-001**: Plicea **MUST** get one shared part for language services that knows no language: nothing in it names a language, a file extension or a program.
- **FR-002**: Each language **MUST** be a tool of its own that says which files it serves, where its language service comes from and where it can run. Adding, switching off or removing one **MUST NOT** change the shared part or another language's tool.
- **FR-003**: A language tool **MUST** be able to bring a language service that is a separate program, on a person's own computer only, or one that is part of Plicea, which also works in the online version.
- **FR-004**: A third party **MUST** be able to add a language by writing such a tool, with the documentation of Plicea's tools saying how.

**Starting and stopping**

- **FR-005**: A language service **MUST** start only when a file of its language is opened or asked about, never when a project is merely opened, and **MUST** end when it was not used for a time a person can set, and when its project is closed.
- **FR-006**: Each project **MUST** have its own language service per language, which reads no file outside that project and what the project depends on.
- **FR-007**: A person **MUST** be able to see, for each language of the open project, whether its language service is not installed, off, starting, running or stopped, with its version and its use of memory, and **MUST** be able to restart it.
- **FR-008**: A person **MUST** be able to switch a language service off, for a project or for every project, in the settings of its tool. Switched off, its findings leave the Problems.
- **FR-009**: A language service that ends by itself **MUST** be started again a limited number of times, and after that be reported in the Problems, never as a notification.

**What a language service gives**

- **FR-010**: Every finding of a language service **MUST** be listed in the Problems with its file, line, column, severity, code, message and the name of the language service, and choosing it **MUST** open the file at that place.
- **FR-011**: A language service **MUST** see the text as it is in the editor, saved or not, and every change to a file of its project, whoever made it.
- **FR-012**: The editor **MUST** underline each finding at its place and show its message there.
- **FR-013**: The editor **MUST** show what a language service says about the name under the pointer.
- **FR-014**: The editor **MUST** offer completion while typing and on request, and put the chosen text in as one step of Undo.
- **FR-015**: A person **MUST** be able to go to the definition of a name, in any file of the project, and to return.
- **FR-016**: A person **MUST** be able to list the uses of a name in the project and open each.
- **FR-017**: A person **MUST** be able to rename a name in every file that uses it: the files are listed first, all change or none, and one Undo takes it back.
- **FR-018**: What a language service does not offer **MUST NOT** be shown for its language, and what it offers **MUST** look and behave the same in every language.
- **FR-019**: Typing **MUST NEVER** wait for a language service, and an answer that arrives after the text changed **MUST** be dropped.
- **FR-020**: Where Plicea also builds or checks a project, a finding that both report **MUST** be listed once.
- **FR-021**: Every command this feature adds **MUST** be reachable from the editor's context menu and by a key that the keyboard settings list.

**Download and install**

- **FR-022**: For every language service that is a program, and for every runtime such a program needs, that cannot be part of Plicea, the settings of its tool **MUST** show where it was found and its version, a setting for a location a person gives, and, where it was not found, a Download and install button.
- **FR-023**: The button **MUST** name the program, its publisher, its version, its licence and the size of the download before it is pressed.
- **FR-024**: A download **MUST** start only by a person pressing that button: not by opening a project or a file, not by the agent and not by a guest of a collaboration.
- **FR-025**: The version **MUST** be the one the language tool names, taken from its publisher's own place of publication, and **MUST** be checked against the checksum the publisher gives before any of it is used. Where a publisher gives none, the button says so.
- **FR-026**: What is downloaded **MUST** be placed only in Plicea's own folder for the person, need no administrator rights, and change no setting of the computer. A person **MUST** be able to remove it from the same settings.
- **FR-027**: The progress **MUST** be shown, the download **MUST** be cancellable, and a failed, cancelled or refused download **MUST** leave nothing in use and be reported in the Problems.
- **FR-028**: Where the publisher has no download for the person's system, or one that cannot be installed that way, no button is shown and one line says what to install and where it is found.

**Safety**

- **FR-029**: A language service that can run code of the project it opens **MUST** start only in a project the person trusts. Plicea asks once per project, says what trusting allows, remembers the answer on that computer only, and lets the person change it.
- **FR-030**: A project a person made in Plicea on that computer is trusted; one that was cloned, opened from a folder or received is not until the person says so.
- **FR-031**: A language service **MUST NOT** send anything about the person, the project or its use to anyone. A program that reports its use is run with that switched off, and one that cannot be silenced is not offered.
- **FR-032**: A language tool **MUST** name the program it starts and how; no text of a project, a setting of a project or an answer of a language service can make Plicea start another program.
- **FR-033**: A language service **MUST** change a file only as the answer to a person's or the agent's act, and through Plicea, so that the change is undone, shared and stored like any other edit.

**Languages and formats**

- **FR-034**: Every `.adp` format that a tool of Plicea defines **MUST** have findings, completion and descriptions from that tool's own definition of it, in the online version and on a person's own computer, with nothing installed. Files that name no tool **MUST** be recognised by what they belong to.
- **FR-035**: These findings **MUST** be the same as those of the check Plicea already makes of the file when it changes, from one definition, and each **MUST** be listed once.
- **FR-036**: Plicea **MUST** get an editor tool for JSON files, one for YAML files and one for CSS files, each in the Toolbox and the New menu, and the HTML editor it has **MUST** get the same help. Their language services are part of Plicea and work in the online version.
- **FR-037**: A JSON or YAML file **MUST** be checked against the schema it names when that schema is in the project or comes with Plicea. A schema on the internet is fetched only when the person switched that on, off by default.
- **FR-038**: A file another tool of Plicea opens in a form of its own **MUST** stay with that tool, and the person **MUST** be able to open it in the text editor of its language.
- **FR-039**: Python, C#, Rust and TypeScript **MUST** each get a language tool with a language service on a person's own computer, covering the files of Plicea's tools for those languages.
- **FR-040**: DISL, DID, DESL, DED and FBL files **MUST** be served from their published schemas, and ATD tool descriptions by the language service of spec 035; no second definition of an ADP language is written.
- **FR-041**: The catalogue of tools and the documentation **MUST** say, for each language, what its language service is, who publishes it, under which licence, what it needs, where it runs and what it does not do.

**Reading findings and putting them right** (added 25 December 2026)

- **FR-045**: A language service **MUST NOT** end because of what a person types, and the text it checks **MUST** be the text the person sees.
- **FR-046**: A file **MUST** be named to its language service by the place it has on the computer, also where it belongs to an application a link brings, and a language service that reads a project first **MUST NOT** be asked for findings before it has.
- **FR-047**: Findings **MUST** be marked in the text as a JetBrains IDE marks them: a wave for an error, a warning and a remark, each in its own colour, a short dotted line for a hint, faded text for what is not needed and struck-through text for what should not be used any more.
- **FR-048**: Every finding of a place **MUST** be shown with the rule that found it where the pointer rests on it, and a finding **MUST** be listed once in the Problems.
- **FR-049**: The person **MUST** be able to list what a language service offers to do at the cursor, from the keyboard and as the first line of the right-click menu of the text, with a way that has several forms as a submenu, and to apply one as one step of the history. Only what a language service offers is offered.
- **FR-050**: The agent **MUST** be able to list the same ways for a place and to apply one, with the same result as a person's choice.
- **FR-051**: Where a language service ended by itself or could not be started, the Problems **MUST** name the error it gave.

**Agent and collaboration**

- **FR-042**: The agent **MUST** be able to read the findings of a file or a folder, to ask what a name is, where it is defined and where it is used, and to rename it, through functions with a title, an effect and typed, validated parameters.
- **FR-043**: The agent **MUST** be able to see the state of a language service, and **MUST NOT** be able to install one, to trust a project or to switch off FR-031.
- **FR-044**: The findings of language services **MUST** be shared with everyone in a collaboration. A guest gets the help in the editor from the language services that are part of Plicea.

### Key Entities

- **Language service**: what answers questions about the text of one language, as a program or as a part of Plicea; it has a name, a publisher, a version, a licence and a state.
- **Language tool**: the tool of Plicea that brings one language: the files it serves, its language service, where it runs, and what must be installed for it.
- **Finding**: one error, warning or remark, with its file, line, column, severity, code, message and the language service that gave it.
- **Installable**: a program or runtime a language tool needs and Plicea can download: its publisher, version, licence, size, checksum and the systems it exists for.
- **Trust**: a person's answer, for one project on one computer, to whether language services may run code that project names.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On a computer with nothing installed for it, a person who has never used Plicea gets from opening the Python example to seeing a deliberate error in the Problems within three minutes, without help.
- **SC-002**: After an edit in an example, its finding is listed and underlined within 2 seconds, in each of the languages of this feature.
- **SC-003**: The pointer on a name shows what it is within 1 second in the examples, once the language service has read the project.
- **SC-004**: Typing in a file of 2,000 lines shows no noticeable delay while its language service works, also when that service does not answer at all.
- **SC-005**: Every `.adp`, DISL, DID, DESL, DED and FBL file among Plicea's and etalii.adp's examples has no finding, and each deliberately broken file of a test set has the findings expected of it, none missing and none added.
- **SC-006**: In the online version, a person who opens a project and no file of a language with a language service downloads nothing more than before this feature, and one who opens a JSON, YAML, HTML, CSS or `.adp` file waits no more than 1 second longer for it the first time on a common broadband connection.
- **SC-007**: Download and install succeeds with one press on Windows, macOS and Linux for every language service that has a download for that system, and after removing it nothing of it is left on the computer.
- **SC-008**: No program is started and nothing is downloaded by opening any example project and every file in it, before the person answered the trust question or pressed a button.
- **SC-009**: While any language service of this feature runs, no connection is made from the computer other than those a person asked for.
- **SC-010**: A language added as a new tool needs no change to the shared part: the test that removes each tool folder still passes, and the shared part holds no name of a language.
- **SC-011**: A rename across the files of an example is taken back completely by one Undo.
- **SC-012**: An hour after the last use of a language, none of its programs is still running.
- **SC-013**: An hour of typing in a C# file of an example ends its language service not once, and the example's files show no finding its build does not report.

## Assumptions

- "LSP backends" on the page Peter named are libraries for writing a language server. What can be a tool of Plicea is a finished language server, from the list beside it; the analysis says so and this specification follows it.
- The languages are those Plicea has tools for and those Peter named. Others, such as Go, Java or SQL, can follow as tools of their own (FR-004) and are no part of this feature.
- Which program serves each language is a choice of the plan. The analysis tried one for each and found them usable; it tried them on Linux only, so Windows and macOS are to be tried in this feature.
- Programs by third parties are not part of Plicea's packages: they are downloaded on a person's press, from their publishers. Only programs whose licence allows this use are offered.
- A runtime that a language service needs and that a person's tools already need, such as the .NET SDK for the .NET tools or the Rust tools for the Rust tools, gets its button here where its publisher offers a download that fits FR-026.
- The help in the editor covers findings, hover, completion, going to a definition, listing uses, renaming and, since 25 December 2026, the ways a language service offers to put a finding right. Formatting, colouring by meaning, an outline of a file and searching names across a project are left for later features.
- Spec 124 stays as it is: the TypeScript component is type-checked by Plicea's own compiler, online too. The TypeScript language service of this feature adds the help in the editor on a person's own computer, and FR-020 keeps their findings from doubling.
- A guest's help in the editor for programs on the host's computer is left out, as it would let a guest question programs on another person's computer.
- The mismatch between the Scribbles schema and its example drawings, found by the analysis, is corrected by other work that Peter asked for separately; SC-005 counts on it.
- This is a large feature. Its stories are ordered so that each can be delivered and used on its own: the shared part with Python and `.adp` first, then the editor and the JSON, YAML, CSS and HTML services, then C#, Rust and TypeScript, then ADP's own languages, then renaming.
- A specification only: the plan and the tasks follow after Peter's approval.
