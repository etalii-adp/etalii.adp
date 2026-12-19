# Feature Specification: The Jupyter Notebook Editor, a Tool That Shows, Edits, Checks and Runs Jupyter Notebooks in Plicea

**Feature Branch**: `features/123-plicea-jupyter-notebook` (written on a cloud session's branch, `claude/project-thread-8ifqt8`)

**Created**: 2026-12-19

**Status**: Approved by Peter on a card (2026-12-19, 23:19 UTC, "Approve as written"), with `analysis-notebook` replaced ("Replace it") and the agent running cells only behind a setting that is off ("Only behind a setting, off"). FR-034 amended by his card of 23:22 UTC ("Yes, one step per run").

**Input**: Peter, 2026-12-19 22:56 UTC: "in the same line of the math tools, add a tool to view or edit "Jupyter Notebook" files with. Make sure to validate to the schema. Also for this one think about how to best work with the execute part. And for all three tools add an example to the atlas showcase." Peter, 22:57 UTC: "the jupyter notebook tool should have id "science-computation-jupyter-notebook"".

## Context

A Jupyter notebook (`.ipynb`) is a JSON document of cells: Markdown cells of prose and math, code cells with the outputs their last run produced (text, tables, images, errors), and raw cells passed through untouched. Its shape is fixed by nbformat, whose JSON Schemas (`nbformat.v4.0` to `nbformat.v4.5.schema.json`, BSD-3-Clause) say what a valid notebook is. Notebooks are where data science, research and teaching keep code, results and the reasoning between them, and they are kept in git beside the code and data they work on, which is exactly what Plicea gathers.

Plicea already opens `.ipynb` files with a small editor, `analysis-notebook`, that shows the file's code highlighted. It neither draws cells and outputs, nor checks the schema, nor runs anything. This feature brings a full notebook tool: the **Jupyter Notebook Editor**, `science-computation-jupyter-notebook`, an editor by ADP's terminology (typing code and prose in cells is its core interaction), in the same line as the two math tools specified beside it, `science-math-mathml` (spec 121) and `science-math-openmath` (spec 122), and drawing its math through their shared library tool, `library-math`.

### How other notebook editors present and edit cells (desk research, 2026-12-19)

| Editor | Cells and outputs | Editing | Running |
| --- | --- | --- | --- |
| JupyterLab / Notebook 7 | One column of cells, an input prompt `[n]` at the left, outputs under each code cell, collapsible inputs and outputs | Command mode and edit mode (Esc / Enter); keys A, B insert, D D delete, M, Y, R change type, Shift+Enter run and advance, drag to reorder | A kernel over the Jupyter messaging protocol, through a Jupyter server's REST and WebSocket API |
| VS Code | The same column, a cell toolbar on hover, a status bar per cell with run time | The same two modes and keys, its own undo of cell structure | A kernel picker: a local Python environment, a Jupyter server by address, or a kernel extension |
| Google Colab | The same column, a table of contents of the Markdown headings | Hover toolbar, text cells edited beside a preview | A remote runtime the service owns |
| Deepnote | Blocks of more kinds (SQL, charts, inputs) | Collaboration by default, comments on blocks | A remote machine per project |
| marimo | A reactive notebook kept as a Python file, not `.ipynb` | Cells re-run when what they read changes | A local Python process or Pyodide in the browser |
| JupyterLite | JupyterLab served as static files | As JupyterLab | A kernel in the browser: Pyodide (CPython built for WebAssembly, Pyodide 314 runs Python 3.14) or xeus-python, packages installed at run time from wheels |

What every one of them shares, and what a person expects: one column of cells in order; a clear difference between choosing a cell and typing in it; the Jupyter keys; outputs that stay with the cell and are saved with the notebook; running as an explicit act of the person, never on opening.

### Running a notebook in Plicea's three hosts (the execute part)

Plicea runs as a program on a person's own computer (the desktop app or the program started from the command line), as a self-hosted service that other people reach, and as the online version in a browser, where the service runs in the page. Code in a notebook is code: running it does whatever it says, with the rights of wherever it runs. The options studied:

| Option | What it is | Program on one's own computer | Self-hosted service | Online version |
| --- | --- | --- | --- | --- |
| A. Stored outputs only | Show the outputs saved in the file; run nothing | Always | Always | Always |
| B. Python in the page | A kernel in a worker of the page, as JupyterLite does (Pyodide); packages from wheels; files of the project read on request | Yes, no install | Yes: runs in each visitor's own browser, not on the server | Yes, no install |
| C. Jupyter on this computer | The program starts the person's own Jupyter (its kernels, environments and packages) on the loopback, and talks to it over the Jupyter protocol | Yes, when Jupyter is installed | No: it would run visitors' code on the server | No |
| D. A Jupyter server by address | The page talks to a Jupyter server or JupyterHub the person names (with its token), over its REST and WebSocket API | Yes | Yes | Yes, when that server lets the page's origin in |

Recommendation, which this specification takes:

- **Every host shows stored outputs (A)**, and opening a notebook runs nothing.
- **The program on a person's own computer** offers C first when a Jupyter is found, as it is what the person's notebooks were written for (their environments, their packages, languages other than Python), and B when none is found, so that a person with no Jupyter still runs a Python notebook without an install. D is offered for a remote machine.
- **A self-hosted service** never starts a kernel on its own server (its processes are off for tools unless its operator turns them on); it offers B, which runs in each visitor's browser, and D, a Jupyter server or JupyterHub its operator or the person names.
- **The online version** offers B, and D for a person who names a server of their own.
- Where a notebook is written for a language B cannot run (its kernel is not Python), B is not offered, and the notebook stays readable with its stored outputs and a line that says which kernel it needs and how to reach one.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A tool to view and edit Jupyter Notebook files, id `science-computation-jupyter-notebook`, in the line of the math tools | FR-001 to FR-008, FR-020 to FR-035 |
| C2 | Validation against the schema | FR-009 to FR-019 |
| C3 | A considered way to run a notebook | FR-036 to FR-052 |
| C4 | An Atlas Platform example for the notebook tool and for both math tools | FR-064 to FR-068 |
| C5 | Everything a tool of Plicea does (Problems, backend checks, Toolbox, Properties, undo, agent, collaboration, links, dependencies, shared look, documentation) | FR-053 to FR-063, FR-069 to FR-072 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person reads a notebook with its results (Priority: P1)

A person opens the Atlas Platform example and, under Science, opens "Charging load analysis". The editor shows the notebook as one column of cells: headings, prose and formulas of the Markdown cells drawn as text, code cells with their code coloured and their `[n]` count, and under each code cell its saved outputs: printed text, a table, a chart as an image, and one error with its traceback in colour. Nothing runs. A table of contents at the side lists the Markdown headings, and clicking one scrolls to it.

**Why this priority**: most notebooks in a repository are read far more than they are run, and reading needs nothing installed.

**Independent Test**: open each example notebook in the online version, with no kernel, and compare what shows with JupyterLab's rendering of the same file.

**Acceptance Scenarios**:

1. **Given** a valid notebook, **When** it opens, **Then** every cell shows in order, Markdown drawn (headings, lists, tables, links, images in the notebook's attachments, inline and display math), code coloured by the notebook's language, raw cells as plain text, and every saved output under its cell.
2. **Given** outputs of the kinds of FR-024, **When** they show, **Then** each is drawn as JupyterLab draws it, choosing the richest kind of a bundle that Plicea draws.
3. **Given** an output of HTML or of a kind that runs script (JavaScript, widgets), **When** it shows, **Then** its HTML is drawn in a closed frame that runs no script and reaches nothing of the page, a script is not run, and a widget shows its plain-text form with one line that says it needs a running kernel.
4. **Given** a long notebook, **When** the person scrolls, **Then** only cells in view are drawn, and the first cells show within the time SC-002 sets.

---

### User Story 2 - A person is told what is wrong with a notebook (Priority: P1)

The person opens a notebook that a script wrote by hand: two cells share an id, one output lacks its `output_type`, and the notebook says `nbformat_minor: 5` but its cells have no ids. The Problems panel lists each finding with the cell and the JSON path where it is, and the editor marks the cells concerned. A quick fix in the Problems gives the cells without an id a new one; another upgrades an older notebook to nbformat 4.5.

**Why this priority**: Peter asked explicitly for validation against the schema, and a notebook that Jupyter refuses is worse than none.

**Independent Test**: open each file of a test set of invalid notebooks (FR-018) and compare the Problems with what `nbformat.validate` of the official package reports.

**Acceptance Scenarios**:

1. **Given** a notebook, **When** it is opened and whenever its file changes, **Then** the backend checks it against the nbformat JSON Schema of its own `nbformat` and `nbformat_minor` and lists every finding in the Problems, with the cell's number and id, the JSON path, the line and column in the file, and the schema's words made readable.
2. **Given** a file that is not JSON, **When** it opens, **Then** the Problems names the place of the first error, the editor says in one line that the notebook cannot be read, and the text view stays editable.
3. **Given** an edit in the editor, **When** it is made, **Then** the notebook it writes is valid against its schema, or the edit is not made.

---

### User Story 3 - A person edits a notebook (Priority: P1)

The person selects a code cell and presses B: a new code cell appears below it. They type code, press Esc, press M to make it a Markdown cell, Enter to edit it, and type a heading and a formula. From the Toolbox they drag a raw cell between two others. They drag a cell to a new place by its handle, select three cells with Shift and move them up. In the Properties of a cell they add the tag `parameters` and hide its input. Each step is one Undo. The text view of the file shows the JSON changed only where they edited.

**Why this priority**: editing is what Peter asked for beside viewing.

**Independent Test**: make each kind of edit of FR-026 to FR-033 on an example, open the result in JupyterLab and in `nbformat.validate`, and compare the file's bytes outside the edit with the original.

**Acceptance Scenarios**:

1. **Given** a chosen cell, **When** the person uses the Jupyter keys of FR-028, **Then** they do what they do in JupyterLab, through Plicea's one keyboard mechanism.
2. **Given** an edit, **When** it is written, **Then** the file keeps the layout Jupyter writes (FR-012) and everything the edit did not touch, byte for byte.
3. **Given** any edit of the notebook's structure or text, **When** the person presses Undo, **Then** it is taken back as one step, and Redo makes it again.

---

### User Story 4 - A person runs a notebook (Priority: P2)

On the online version, the person opens a Python notebook and presses Run All. The toolbar asks nothing: Python in the page is the one way offered, and it starts, with a status of starting, then idle. Each cell runs in turn, its count shows `[*]` while it runs, its output arrives as it is printed, and a chart appears. They interrupt a long cell, then restart the kernel. On their own computer, in the program, the same notebook offers their own Jupyter and its kernels in the toolbar's kernel picker, and runs there with their installed packages.

**Why this priority**: running is what makes a notebook more than a document, but reading and editing come first, and a host can be useful without it.

**Independent Test**: run the example notebooks with each way of FR-039 in each host that offers it, and compare the outputs with those JupyterLab produces for the same kernel.

**Acceptance Scenarios**:

1. **Given** a notebook, **When** it opens, **Then** no cell runs and no kernel starts until the person runs a cell or starts a kernel.
2. **Given** the kernel picker, **When** it opens, **Then** it lists the ways this host offers (FR-039) and, within each, the kernels found, and marks the one that fits the notebook's kernel.
3. **Given** a running cell, **When** its kernel sends output, **Then** it shows under the cell as it arrives, and when the cell finishes its count and run time show.
4. **Given** a running kernel, **When** the person interrupts, restarts, or restarts and runs all, **Then** the kernel does so and the status shows it.
5. **Given** a notebook whose kernel no offered way can run, **When** it opens, **Then** it shows with its stored outputs, Run is disabled, and one line says which kernel it needs and how to reach one.

---

### User Story 5 - A person or the agent works on the same notebook (Priority: P2)

The person asks the agent to "add a cell that plots the weekly load and explain the peak in a Markdown cell above it". The agent reads the notebook's cells, adds both, and they show at once and can be undone. Later a colleague joins a collaboration; they edit different cells at once and each sees the other's typing. When the person runs a cell, the colleague sees its output arrive.

**Why this priority**: the agent and collaboration are part of every Plicea tool and must stay in step with what the tool can do.

**Independent Test**: run every agent function on an example and check the file; edit and run one notebook in two windows of a collaboration and compare.

**Acceptance Scenarios**:

1. **Given** the agent a person set, **When** it is asked about a notebook, **Then** it can read the cells, their sources, their outputs as text and the notebook's metadata, and make every edit the editor makes, through functions with titles, effects and typed parameters (FR-057).
2. **Given** two participants, **When** both type in different cells, **Then** both edits land, and outputs of a run by one show for both.

---

### User Story 6 - A person new to Plicea opens a notebook (Priority: P2)

A person opens the online version of Plicea for the first time, opens the Atlas Platform example, finds Science, opens the notebook, reads it, changes a number in a cell and runs it. Nothing asks them to install, sign in or set anything.

**Why this priority**: a tool that needs help to start with fails its first user.

**Independent Test**: a person who has never used Plicea does this without help, and the Problems stays empty.

**Acceptance Scenarios**:

1. **Given** the online version, **When** a person opens the example notebook, changes a cell and runs it, **Then** it runs with no install, no setting and no problem in the Problems.

### Edge Cases

- A notebook of nbformat 3 or older: shown read-only, with a warning in the Problems and a quick fix that upgrades it to 4.5 as `nbformat` itself upgrades it.
- A notebook of a newer nbformat minor than Plicea knows: read and checked against the newest schema Plicea knows, with a warning that says so; fields it does not know are kept.
- Cells and metadata Plicea does not know (extensions' metadata, unknown cell or output types): kept byte for byte and never dropped.
- A notebook of hundreds of megabytes of outputs: opened with its outputs drawn as they come into view, and an output over a size the plan sets is shown cut, with the rest offered on request.
- Source kept as a single string or as a list of lines: both read; an edited cell is written in the form it had.
- The same file open as text and in the editor: an edit in either shows in the other at once.
- A file changed on disk while open (git pull, another program): reloaded, checked again, and merged with what is open as every Plicea document is.
- The kernel dies while running: the status says so, the cell's output keeps what arrived, and the person can restart.
- A stream output that rewrites its line (`\r`, progress bars) or uses ANSI colours: drawn as a terminal would.
- A notebook signed as trusted by Jupyter: the signature is kept; Plicea's closed frame for HTML (User Story 1, scenario 3) holds whether or not it is signed.

## Requirements *(mandatory)*

### Functional Requirements

**The tool**

- **FR-001**: Plicea **MUST** offer an editor, the Jupyter Notebook Editor, of the kind `adp/science-computation-jupyter-notebook`, in the family Science beside the math tools (specs 121 and 122), with its own icon and icon colour.
- **FR-002**: A document of it **MUST** be one `.ipynb` file, kept as Jupyter keeps it.
- **FR-003**: It **MUST** be offered wherever documents are offered (Toolbox, New menu), and an `.ipynb` file **MUST** open in it.
- **FR-004**: The existing `analysis-notebook` tool **MUST** be replaced by it: its documents open in the new tool, the example notebook it showed moves to the new kind, and `analysis-notebook` is removed, with its kind still read as the new one where a project names it.
- **FR-005**: The file **MUST** be shown as text, in the row of views beside the editor, as JSON with its syntax coloured.
- **FR-006**: `disk/starter.ts` **MUST** offer a new example notebook (a Markdown cell and a Python code cell, nbformat 4.5, with a Python 3 kernelspec) when a person adds one, and an empty notebook (no cells) when the agent adds one; both valid against the schema.
- **FR-007**: The editor **MUST** show the notebook's kernel and language, its status, and a table of contents of its Markdown headings that scrolls to a heading on a click.
- **FR-008**: The tool's documentation **MUST** say what it shows, edits and checks, and how and where a notebook runs.

**Validation against the schema**

- **FR-009**: A notebook **MUST** be checked against the official nbformat JSON Schema that matches its own `nbformat` and `nbformat_minor` (4.0 to 4.5 at least), taken unchanged from the nbformat project with its licence and the version it came from recorded beside it.
- **FR-010**: Beyond the schema, the checks **MUST** include what `nbformat.validate` checks besides it: cell ids unique within the notebook and present from 4.5 on, and the JSON readable.
- **FR-011**: The checks **MUST** run on the backend whenever the file changes, from any source (the editor, the text view, the agent, git, another program), and in the page on every edit, as the tool's checks, and their findings **MUST** go to the Problems panel, with severity, cell number and id, JSON path, and line and column.
- **FR-012**: Writing **MUST** produce the layout Jupyter writes (one space of indent, keys sorted, non-ASCII characters kept, a final newline), and **MUST** leave every part the edit did not touch byte for byte as it was; reading and writing a notebook without an edit **MUST** give it back unchanged.
- **FR-013**: An edit **MUST NOT** write a notebook that its schema refuses; an edit that would **MUST** be refused with the reason in the Problems.
- **FR-014**: The Problems **MUST** offer quick fixes where the fix is certain: give cells without an id a new one, give duplicate ids new ones, upgrade a notebook of nbformat older than 4.5 to 4.5.
- **FR-015**: A notebook the schema refuses **MUST** still open as far as it can be read, its invalid parts marked in the editor; editing of a part whose own structure is invalid is refused until it is fixed, other cells stay editable.
- **FR-016**: The schema files and the checker **MUST** be part of the tool and offered to other tools as its public code, under the rules for tool dependencies (FR-061).
- **FR-017**: Fields the schema allows and Plicea does not use (any metadata) **MUST** be kept unchanged.
- **FR-018**: A test set of invalid notebooks, one per kind of finding, **MUST** be checked by automated tests against what the official `nbformat.validate` reports for the same files.
- **FR-019**: The schema's messages **MUST** be turned into sentences a person reads (which cell, which field, what is expected), with the schema's own words kept in the finding's details.

**Showing cells and outputs**

- **FR-020**: Cells **MUST** show in one column, in order, each with its type, a gutter with the execution count of a code cell, and a toolbar on hover or choice with at least Run, Move Up, Move Down, Change Type and Delete.
- **FR-021**: Code **MUST** be coloured by the notebook's language (`language_info` or kernelspec), with Python, R, Julia, JavaScript, TypeScript, SQL, Bash and C# known at least, and plain text for any other.
- **FR-022**: Markdown cells **MUST** be drawn through Plicea's shared Markdown tool, with the notebook's attachments (`attachment:` images) shown.
- **FR-023**: Math in Markdown cells (`$...$`, `$$...$$`, `\begin{...}` environments) and `text/latex` and MathML outputs **MUST** be drawn through the math tools' shared library tool, `library-math` (spec 121), declared as a dependency.
- **FR-024**: Outputs **MUST** be drawn for at least: stream (stdout and stderr, ANSI colours, `\r` rewriting); error (name, value and traceback with ANSI colours); `execute_result` and `display_data` of `text/plain`, `text/markdown`, `text/html`, `text/latex`, `image/png`, `image/jpeg`, `image/gif`, `image/svg+xml`, `application/json`; a bundle shows its richest kind Plicea draws, and the person can switch to another kind it holds.
- **FR-025**: Saved outputs **MUST** never run: HTML **MUST** be drawn in a closed frame that runs no script and reaches nothing of the page or the network; SVG **MUST** be drawn as an image; `application/javascript` and widget outputs **MUST** show their plain-text form with one line that says why.
- **FR-026**: A cell's input and outputs **MUST** collapse and expand, honouring and writing the notebook's own fields for that (`jupyter.source_hidden`, `jupyter.outputs_hidden`, `collapsed`, `scrolled`).

**Editing**

- **FR-027**: The editor **MUST** have Jupyter's two modes: choosing cells (command mode) and typing in one (edit mode), shown clearly, with Enter and Esc moving between them and a click into a cell's text entering it.
- **FR-028**: In command mode the keys **MUST** be at least: A and B insert a code cell above and below; D D delete; Z take back the last deletion of cells; M, Y and R make the cell Markdown, code or raw; Up, Down, J and K move the choice; Shift+Up and Shift+Down extend it; X, C and V cut, copy and paste cells; Shift+M merge; Shift+Enter run and choose the next, Ctrl+Enter run, Alt+Enter run and insert below; I I interrupt and 0 0 restart. In edit mode: Ctrl+Shift+- split the cell at the cursor, and Shift+Enter, Ctrl+Enter and Alt+Enter as above. All through Plicea's one keyboard-shortcut mechanism, shown in its keyboard settings.
- **FR-029**: Cells **MUST** be reordered by dragging their handle, alone or as a selection, and by Move Up and Move Down.
- **FR-030**: The Toolbox **MUST** offer a code cell, a Markdown cell and a raw cell, placed by dragging between cells or by choosing one and clicking a place.
- **FR-031**: The Properties **MUST** show the fields of the selection, with Plicea's shared editors: for a cell, its type, id, tags, whether input and outputs are hidden, its attachments and its other metadata as a tree; for a code cell also its execution count and output count, with Clear Outputs; for the notebook, its kernelspec, language, nbformat version, title and authors, and its other metadata as a tree.
- **FR-032**: The context menu of a selection of cells **MUST** offer at least Run, Run Above, Run Below, Insert Above, Insert Below, Change Type, Split, Merge, Clear Outputs, Copy Link and Delete; of the notebook, Run All, Restart Kernel, Restart and Run All, Clear All Outputs and Upgrade Notebook; none ends in "..." or "…".
- **FR-033**: Every edit of the notebook's cells, text, order, types, metadata or outputs made by the person or the agent **MUST** be one command, undone by one Undo and written to the file at once; typing in a cell **MUST** be undone as typing is in Plicea's text editors.
- **FR-034**: Outputs that a run produces **MUST** be written to the file and shared in a collaboration, and each run of a cell **MUST** be one step of Undo, named for the cell it ran, as every change in Plicea is a step of its one history (amended 2026-12-19 by Peter's card "Yes, one step per run"; it asked that outputs not be steps of Undo, as in JupyterLab and VS Code); Clear Outputs **MUST** be one step of Undo.
- **FR-035**: A new cell **MUST** get an id valid for the schema, unique in the notebook.

**Running**

- **FR-036**: Opening a notebook **MUST NOT** run any of it or start a kernel; running is always the person's act, or the agent's under FR-058.
- **FR-037**: A run **MUST** speak the Jupyter messaging protocol to its kernel, so that any Jupyter kernel and any Jupyter server can be used, and the in-page Python of FR-039 **MUST** be such a kernel too.
- **FR-038**: The editor **MUST** show the kernel's status (none, starting, idle, busy, dead), `[*]` on a cell waiting or running, output as it arrives, the execution count and run time when a cell ends, and offer Interrupt, Restart and Shut Down.
- **FR-039**: The ways of running offered **MUST** be, per host:

  | Way | Program on one's own computer | Self-hosted service | Online version |
  | --- | --- | --- | --- |
  | Python in the page, with no install | Offered | Offered (runs in the visitor's browser) | Offered |
  | Jupyter on this computer | Offered when a Jupyter is found | Not offered | Not offered |
  | A Jupyter server by address | Offered | Offered | Offered |

- **FR-040**: The kernel picker **MUST** list the ways the host offers and, within each, the kernels found there, and **MUST** choose by default, for a notebook not yet run in this session: Jupyter on this computer with the kernel the notebook names, when there is one; else Python in the page when the notebook's language is Python; else none, with the line of User Story 4, scenario 5.
- **FR-041**: The chosen way and kernel **MUST** be remembered per notebook for the person, in Plicea's settings and never in the notebook, beyond the kernelspec the notebook itself keeps.
- **FR-042**: Python in the page **MUST** run in a worker, never on the page's own thread, and **MUST** need no install, no server and no account; its runtime and packages **MUST** be held as a library tool the notebook tool declares, under licences compatible with Apache-2.0.
- **FR-043**: Python in the page **MUST** offer at least the packages the examples use (numpy, pandas, matplotlib), drawing matplotlib's figures as image outputs, and **MUST** let a cell install pure-Python and WebAssembly wheels at run time (`%pip install`) from the package indexes the tool declares.
- **FR-044**: Python in the page **MUST** read the files of the project the notebook is in, as files beside the notebook (a notebook that opens `data/load.csv` relative to itself finds it), and **MUST** write files only where the person allows, the written files becoming changes of the project like any other.
- **FR-045**: Jupyter on this computer **MUST** be found and started by the program through the IDE's input and output (`ide-io`), with the command the tool declares, listening on the loopback alone with a token the program makes and keeps from every page and log, and **MUST** be stopped when the program stops or no notebook uses it.
- **FR-046**: Jupyter on this computer **MUST** start its kernels in the notebook's folder, so relative paths work as they do when the person runs Jupyter there.
- **FR-047**: A Jupyter server by address **MUST** be reached over https or the loopback with the token or sign-in the person gives; the token **MUST** be kept only in the person's own settings store on that computer or browser, never in a project, a repository, a log or a collaboration; when the server refuses the page's origin, the line in the editor **MUST** say which setting of the server lets it in.
- **FR-048**: A self-hosted service **MUST NOT** run notebook code on its own server, unless its operator turned tool processes on, in which case it offers Jupyter on that server as the program does.
- **FR-049**: The ways a host offers **MUST** be told by the IDE's input and output, so that one tool serves every host.
- **FR-050**: A notebook running in a collaboration **MUST** run only with the kernel of the participant who ran it; others see its outputs and status, and never run code on another participant's computer.
- **FR-051**: Run All, Run Above and Run Below **MUST** run cells in order and stop at the first error.
- **FR-052**: Each run's outputs **MUST** replace the cell's earlier outputs and set its execution count, as Jupyter does.

**Plicea's rules**

- **FR-053**: Every error and warning of the tool (schema findings, unreadable files, kernel failures, refused edits) **MUST** go to the Problems panel and nowhere else, never as a notification.
- **FR-054**: Tabs, dropdowns and menus **MUST** be Plicea's shared ones; no menu item ends in "..." or "…".
- **FR-055**: Each cell **MUST** be an item that can be linked from other documents by its cell id (Copy Link, the Link dialog), and a link **MUST** open the notebook scrolled to that cell and choose it.
- **FR-056**: In a collaboration the notebook **MUST** be shared as its file, and edits of two participants to different cells, or in one cell's text, **MUST** both land; collaboration **MUST** change with the tool.
- **FR-057**: The agent a person set **MUST** be able to list the cells with their ids, types and first lines; read a cell's source and its outputs as text; read and change the notebook's metadata fields of FR-031; add, change, move, split, merge and remove cells; change a cell's type and tags; and clear outputs, through functions that each carry a title and an effect, with typed, checked parameters (a cell by id or number, a cell type from a list, a source as text), never a JSON string to be parsed and never a parameter named `item`; the functions **MUST** change with the tool.
- **FR-058**: The agent **MUST** be able to run cells only when the person turned on a setting for it, off by default; with it off, its functions say that running is the person's to do.
- **FR-059**: The canvas of the editor **MUST** follow Plicea's light and dark appearance, and outputs whose images have a transparent background **MUST** stay readable in both.
- **FR-060**: All of the tool's code **MUST** be in its tool folder; no code of it elsewhere under `src/tools` and no generated gatherer.
- **FR-061**: What it uses of shared or external libraries (the schemas and their checker, Markdown, math, the in-page Python runtime, the Jupyter protocol client) **MUST** come from tools it declares as dependencies, each packaged as a Plicea tool, under licences compatible with Apache-2.0.
- **FR-062**: The online version of Plicea **MUST** offer the tool and its example in full, running included.
- **FR-063**: A person new to Plicea **MUST** be able to open the example notebook, change a cell and run it without help, an install, a setting or a problem.

**The examples**

- **FR-064**: The Atlas Platform example **MUST** hold a new area, Science, with at least one notebook that shows what the tool does: Markdown with headings and math, Python code, printed text, a table, a chart, and a cell that raises an error, with outputs saved from a real run.
- **FR-065**: The example notebook's data **MUST** be data of the Atlas Platform's own story or published data under a licence that permits it (public domain, CC0, CC BY; never share-alike), with its licence and source recorded beside it.
- **FR-066**: The example notebook **MUST** run in the online version with Python in the page and give the same outputs it has saved, apart from times and addresses.
- **FR-067**: The Science area **MUST** also hold at least one example document of the MathML tool (spec 121) and one of the OpenMath tool (spec 122), as Peter asked for all three tools; each math tool's own specification says what its example shows, and the notebook's example **MUST** link to at least one of them.
- **FR-068**: The existing example notebook of `analysis-notebook` (`data-analysis/notebooks/`) **MUST** be kept, opened by the new tool, and made valid against nbformat 4.5.

**Documentation and catalogue**

- **FR-069**: The tool **MUST** have a documentation page and a screenshot in its tool folder, taken by Plicea's screenshot procedure from the example.
- **FR-070**: The tool **MUST** be listed in the ADP catalogue on akmeon.net with that screenshot and a page of documentation there; the documentation of a tool **MUST NOT** be placed on plicea.net.
- **FR-071**: The documentation **MUST NOT** refer to commits, and screenshots **MUST** only illustrate the tool.
- **FR-072**: The documentation **MUST** say, per host, how a notebook runs, what a person must have for each way (nothing, a Jupyter, a server's address and token), and what the closed frame of saved HTML does not show.

### Key Entities

- **Notebook**: one `.ipynb` file: its nbformat version, its metadata (kernelspec, language_info, title, authors, others), and its cells in order.
- **Cell**: a code, Markdown or raw cell: id, source, metadata (tags, hidden flags, others), attachments; a code cell also has its execution count and outputs.
- **Output**: a stream, an error, an execute result or a display data, the latter two a bundle of representations by MIME type with metadata.
- **Finding**: one result of checking a notebook: severity, sentence, cell, JSON path, place in the file, the schema's own words, and a quick fix where there is one.
- **Way of running**: one of Python in the page, Jupyter on this computer, a Jupyter server by address, as a host offers them.
- **Kernel**: a running kernel of a way, with its name, language, status, and the notebook it serves.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every notebook of the example and of a test set of 50 public notebooks of different sources and nbformat versions opens with every cell and output in place; reading and writing each without an edit gives it back byte for byte.
- **SC-002**: A notebook of 500 cells and 20 MB of outputs shows its first cells within 2 seconds of opening on the reference machine the plan names, and scrolls without a frame drop a person notices.
- **SC-003**: For every file of the invalid test set (FR-018) the Problems lists the same findings that `nbformat.validate` reports, and for every valid file none.
- **SC-004**: Every edit of FR-027 to FR-035 leaves a notebook that `nbformat.validate` accepts and JupyterLab opens unchanged.
- **SC-005**: A person new to Plicea opens the example in the online version, changes a cell and runs it in under two minutes, without help.
- **SC-006**: The example notebook runs to the end with Python in the page in the online version within 30 seconds of the first Run on the reference machine, packages loaded included, and in under 5 seconds on a second run in the same session.
- **SC-007**: No saved output of any notebook of SC-001 runs a script or reaches the network, checked by an automated test with a notebook built to try.
- **SC-008**: Every agent function of FR-057 is exercised by an automated test, and every function carries its title and effect.

## Assumptions

- nbformat 4 (minors 0 to 5) is what notebooks are written in today; nbformat 3 and older are read only to be upgraded.
- The in-page Python is Pyodide, as JupyterLite uses it, or a runtime of equal reach; the plan chooses, within FR-042.
- Interactive widgets (ipywidgets) and outputs that need a live front-end extension (Plotly's and Bokeh's script outputs, Vega) are drawn by their fallback representations in this feature; drawing them live is a later feature.
- Debugging a kernel, variable inspectors and a console beside the notebook are out of scope.
- marimo's and other non-`.ipynb` notebook formats are out of scope; a Python file with `# %%` cells is not opened as a notebook.
- Exporting to HTML, PDF or a Python file (nbconvert) is out of scope.
- The two math tools' specifications (121 and 122) say what their own Atlas examples show; this feature only makes the Science area and links them.
- The analysis tools' family keeps its other tools; only `analysis-notebook` is replaced (FR-004).
