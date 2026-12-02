# Research: Real Files and Real Git Repositories in the Solution IDE Concept

Decisions the plan rests on. Each says what was chosen, why, and what else was weighed. What is said of today's concept was read from its code on 2026-12-01 (`hosts/_experiments/hosted/` at `a66738b8`, the commit the branch `stable/hosted-concept` and the tag `hosted-concept-stable-2026-12-01` mark). Nothing was built or measured for this document; where a decision has to be measured, it says by which task.

Peter's answers on the decision cards of 2026-12-01 are decisions R1 (a local program), R2 (TypeScript on Node), R3 (in the concept's folder) and R17 (the sign-in page kept).

## R1. The first real workspace is a program on the person's own computer

- **Decision**: one program, started in or on a clone, serves the pages and the storage contract from an address on the computer itself. Peter chose "A local program" on 2026-12-01.
- **Why**: it gives real git with the person's own credentials, works offline, and needs no hosting.
- **Weighed**: a hosted service (left to a later feature); the browser alone with its file access and a git library in the page (Chromium only, git slow and partial).

## R2. The program is TypeScript on Node

- **Decision**: TypeScript, run by Node.js 22 or newer, built by the esbuild the pages are built with. Peter chose "TypeScript on Node" on 2026-12-01.
- **Why**: the code of the contract, the rules of the hierarchy (`rules.ts`), the wire (`backends/common/wire/`) and `@etalii/lark` are TypeScript already, and `test/e2e/service.mjs` already runs the wire's `serve()` behind a real WebSocket on Node.
- **Weighed**: .NET, as the standalone host's backend; Rust, as the desktop host. Both would write the contract, the rules and the wire a second time.

## R3. It lives in the concept's folder

- **Decision**: everything of this feature is under `hosts/_experiments/hosted/`: the program in `workspace/`, the examples in `examples/`, what the pages and the program share in `src/storage/disk/`. Peter chose "In the concept's folder" on 2026-12-01.
- **Why**: the site's deploy checks out that one folder and builds it; a new repository needs the host's name, which is still open in its own thread, and needs Peter to create it.
- **Weighed**: a repository of its own from the start, which the plan document leaned to. It is the better home once this is more than a concept, and the move is one folder.

## R4. One contract for the showcase and a real workspace

- **Decision**: the pages keep speaking one storage contract. Every change this feature makes to the contract is answered by the storage in the page as well as by the program, and the one suite of contract tests runs against both.
- **Why**: FR-002 and FR-005 are then held by the tests that exist: the walk of the pages runs the changed stores against the storage in the page, and a difference shows as a failing step. Two contracts would be two IDEs.
- **Weighed**: leaving the storage in the page on the old calls and giving the pages a second code path for a real workspace. It keeps the showcase untouched in the short run and lets the two drift for good.
- **What follows**: the version of the envelope goes from 1 to 2, since messages change; a page and a program of different versions close the connection with words, as the envelope already says.

## R5. The hierarchy is read a level at a time

- **Decision**: `Solution/Read` answers the root and its children. `Solution/Expand` answers the children of one item and starts the events for that level for the connection that asked; `Solution/Collapse` ends them for that item and everything below it. An item says how many children it has without sending them. `Solution/Reveal` answers the levels from the root down to one item, for an item another store names (a problem, a change, a link in a tool). `Solution/Find` answers the items of given kinds, each with its trail, for the tools that offer every item of a kind to choose from.
- **Why**: FR-013 to FR-015, in Peter's words: "Send the hierarchy updates in an event-driven way. for example when a treeview item is collapsed/expanded".
- **Who expands**: the Explorer for a row that is opened, the document area for the level it shows, which is a level a canvas draws the children of, and the content store for the models whose entity types it reads. All go through the solution store, which counts who holds a level open and collapses it at the backend when nobody does. `ide/levels.ts` holds the Explorer's and the document area's levels to what is drawn.
- **What reads the whole hierarchy today** (nine places, found with a search for `solution.all()`): the git store and the levels store, which mark every item they know; they mark the items the store holds and are asked again for a level that arrives. Four tools and `model.ts`, which offer every item of a kind; they ask `Find`. One count per place is in the tasks.
- **Events per connection**: an event of the solution store goes to every connection, with the items of the levels that connection holds open and no others. A change that is in none of them arrives without items, so the revisions a connection counts have no gap and it never reads everything again for a change it does not show. Of what is gone only the top is named. The filter is `backends/common/server/open-levels.ts`, used by `backends/common/wire/service.ts` and by the storage in the page alike.
- **An item somebody names** (a problem, a change of git, a message of the agent, a tab, the selection, what is run): the store that names it asks the solution store, which answers the item where it is here and asks `Reveal` where it is not. What is named while one answer is on its way goes into one call beside it, not after it, and an id the backend does not have is not asked for again until somebody names it again. The stores that put something on items (git, levels, status) put it on the items that arrive later as well.
- **A search** (`Find`): the solution store keeps what each search found, asks it again when the hierarchy changes for as long as somebody reads it, and tells the page when what a part of it asked for is here.
- **Opening a project**: the hierarchy, the window's state and the search for the models are asked at once; then, at once again, the other stores, the levels the window had open and the items it names (`Reveal` and `Expand` in one round, applied from the top down), and the content. A storage that takes 600 ms to answer opens in five rounds of calls.
- **Drawing again**: a part of the page that drew without something it asked for is drawn again when that is here, and no other part is, because drawing a part again takes away what is only in it (the width a page is looked at in, the field somebody is in). `ide/repaint.ts` knows which part is being drawn, and `ide/model.ts` says when a lookup did not have its answer.
- **Further places found** (T021): the Explorer's search, which searches every item; the Run menu and the run targets, which list the releases and the test suites; the Git tool window's linked repositories; a reference to a model by its name; the "Leads to" lists of the knowledge designer and of the sheets, which offer every item; the agent store, which names the items a message is about; the cards of a canvas and the counts of the Contents view, which showed how many children an item has and now read `child_count`; and the dialog of "Move…", which offers every level that takes the item.
- **Weighed**: sending the whole hierarchy to the showcase and levels only to a real workspace (two code paths, R4); paging the children of one level (not needed: a level is one folder, and SC-013 asks for ten thousand files in one folder, which is one message of about a megabyte; whether the Explorer draws ten thousand rows fast enough is measured by the task for SC-013, and rows are drawn as they scroll into view if it does not).
- **Measured for SC-013** (T047, `hosted/test/e2e/many-files.mjs`): drawing ten thousand rows took four to five seconds, so a tree of more than 500 rows is drawn as the rows in view and 40 beyond them on either side, and drawn again as it is scrolled; a smaller tree is drawn whole, as the showcase's always was. The keys and "Select Opened File" go by the rows of the tree, drawn or not. Reading the folder took 4.5 seconds at first: the reader of a `.adp` looked every element up in a list, which is now a map, and the files are looked at 32 at a time, each opened once. That left 1.4 seconds for looking at ten thousand files, so a project of more than 2,000 elements shows when its levels are read and is told what is wrong in its files when they were looked at. With that the project opens in 1.3 seconds and the folder in 60 ms, on Linux.

## R6. A project on disk: every folder has its `.adp`, and a file's identity is in its folder's `.adp`

The complete form is [contracts/project-on-disk.md](contracts/project-on-disk.md). The decisions in it:

- **A folder element** (a level, and every kind kept as a folder or as the files of a folder) is a folder with its own `.adp`, which holds its id, name, kind, icon, view, what it takes, the order of its children, and its canvas. This is what the concept draws today, and what `tools-settings-schema.json` of each kind already describes.
- **A file element** (a kind kept as one file) has no file of its own for its settings. Its line is in the `.adp` of the folder it is in: its id, its file's name, its name, its kind, and its icon when it has one. Today the drawn `.adp` lists children by id alone; a real one ties each id to a file (FR-007).
- **One line per thing, and nothing that changes by itself**: everything a level lists is one line in flow style: a child, and on the canvas a place, an arrow and a note, whose Markdown is one text between quotes. The lists keep the order the person gave them; a key is written only when it differs from what it starts as; the file is written with LF and ends with one newline.
- **Merging** (FR-021, SC-007): two people who each add an item to one folder each add one line at the end of the same list, which git reports as a conflict unless told otherwise. The project's `.gitattributes` gives `.adp` files git's own `union` merge, which keeps the lines of both sides. What such a merge can leave behind is read as written in the form: a list twice is one list, a line is read by what it holds wherever it stands, the same line twice is one, and what cannot be told apart is an error in the error panel (FR-026).
- **Measured** (T010, git 2.43, `hosted/test/merge/two-clones.mjs`): the first form of the plan kept a canvas as `layout`, `flows` and `notes` below `canvas`, with a note as a block of lines. It merged when each person added one element, and not when each also changed something within three lines of it: git joins two changes that are three lines or fewer apart into one and writes both sides whole, so a child's line landed below `layout` and the file was no longer YAML. A note as a block had the same weakness within itself, since two notes share lines. With everything on one line, and a reader that takes a list twice and a line under the other list, thirty of thirty merges ended without a conflict and read as both people meant, across five pairs of changes (an element each; an element and its place each; a folder, an arrow and a note each; an element, a place and a note each; one adds while the other renames the level), with one clone set up as Git for Windows does (`core.autocrlf=true`). The same rounds without `merge=union` ended in a conflict every time. Peter was asked by card on 2026-12-01 whether to take this form.
- **Weighed for a file's identity**: a settings file beside every file (`notes.md.adp`): it never conflicts, and it would be a `*.adp` file beside a document, which is exactly what FBL calls a registration and reads in another form (FR-008, "Not yet."). An id inside the file itself: impossible for text that is shown as it is (FR-018). No identity for files: fails FR-009.
- **Weighed for merging**: children sorted by id (fewer conflicts, never none: a folder with one child conflicts every second time); a merge of the settings file by the program (holds only for a merge made in the IDE, or needs a setting in every clone, and SC-007 is measured with git itself); a note as a Markdown file of its own beside `.adp` (readable as it is, and it undoes Peter's earlier rule that the notes of a canvas are kept in `.adp`).
- **A file nobody entered** (added in an editor, by a pull, by a copy): it is shown as an item of the kind its ending gives it where exactly one kind the folder takes has that ending, and as a file beside the items otherwise. Its id until it is entered is made from its path. It is entered, with a new id, the next time the IDE writes that folder's `.adp` for any change, never by a read (FR-012 and the edge case of the specification).
- **An item kept inside another's file** (an entity type in its model): addressed as `<file>#<name>`, as `rules.ts` already does. In a real workspace such items do not show until the tool of that file is enabled for real files (R8); in the examples they are in the document as the showcase's tool reads it.
- **What git ignores**: the project's `.gitignore` names `.user.adp` and `preview.cache`.
- **A link** is a folder element of a kind of its own (R12).

## R7. Identity through a rename and a move

- **Decision**: a rename or a move made in the IDE renames the file or folder on disk and changes the lines that name it; the id stays. Nothing is copied and deleted, so git sees one rename with the content unchanged. A folder element moved outside the IDE carries its `.adp` and with it its identity. A file element moved outside the IDE leaves its line behind: the line names a file that is gone, which is an error in the error panel with the action to remove the line, and the file shows where it is now as a file nobody entered.
- **Why**: FR-009 says an identity survives a rename and a move "in the IDE and in git". It is read as: a move made through the IDE keeps the identity, and git's history follows the file through it; the identity is the same in every clone after a pull or a merge.
- **Weighed**: finding a moved file again by its content and re-attaching its identity. It guesses, and a wrong guess gives one item another's identity without anyone seeing it.

## R8. Text as text: which tool opens a real file

- **Decision**: the catalogue a real workspace serves is the catalogue of the tools with one change: every kind that keeps a document opens in the code editor, as text, unless its tool is on the list of tools enabled for real files. The list starts with the code editor alone. A kind kept as the files of a folder opens as the contents of that folder, and each of its files opens as text. A level opens as it does today: its canvas, layout and notes are the project's own settings files.
- **Why**: FR-010, in Peter's words: "if it is text it is visualized as text. tools for other formats will become enabled later on." A later feature enables a tool by adding it to the list, with the reader and writer of its format.
- **Where**: the list is a field of the kind (`tools-kind.ts`, `files: true`), so that enabling a tool for real files is a change in that tool's own folder.
- **What a real workspace leaves out**: a kind that is kept inside the file of another, such as an entity type in its model's file, since nothing reads that file's format until its tool is enabled; and what a link brings, until the step that follows links, before which a link is an item of the kind `adp/structure-link` with the branch or tag it follows.
- **What is text**: a file that decodes as UTF-8, with or without a byte order mark, or as UTF-16 with one, and holds no NUL character. Anything else is listed and not opened (FR-011). At most 2 MB is opened in the editor; a larger text file is listed and says why it is not opened.

## R9. Saving text changes only what was edited

- **Decision**: the program reads a file's bytes and remembers its encoding, its byte order mark, and the ending of each line. The page gets the text with `\n`. A save sends the whole text; the program compares it line by line with what it sent, writes unchanged lines with the ending they had, and gives new lines the ending most lines of the file have. The last line keeps or lacks its newline as the editor has it, which starts as the file had it.
- **Why**: FR-018 and SC-004; a browser's text field turns every line ending into `\n`.
- **Versions**: a document's version is the SHA-256 of its file's bytes. A save names the version it read and is refused with `conflict` when the file's is another (FR-020); the page keeps the text and offers the difference. The numbered `revision` of the contract stays for the storage in the page, which derives the same field from its text.
- **Writing**: to a temporary file in the same folder, then renamed over the file, so a reader never sees half a file.

## R10. Changes are prepared, then carried out, and can be taken back

- **Decision**: a command that changes more than one file (add, rename, move, delete, FR-019) first works out every write and rename, checks each against the disk, and only then carries them out in a fixed order. Before each step it records what was there in a journal kept in the system's data folder (R16). A step that fails takes back the steps before it from the journal. A journal that is found unfinished when the project is next opened is taken back the same way, and the error panel says so.
- **Undo** (FR-022): the journal of this session is what Undo reads. A step is taken back only when every file it touched still has the version the step left; otherwise Undo is refused with the file that changed.
- **Weighed**: git's index as the journal (`git stash create`): it would tie Undo to tracked files and to a repository state the person did not ask to change.

## R11. Watching the folder

- **Decision**: Node's own `fs.watch` with `recursive: true` on the project's root folder and on the repository's `.git` folder. An event is only a hint: 100 ms after the last hint the program reads the folders that were named again, compares them with what it knew, and sends what differs as the events the stores already have (`SolutionChanges`, `ContentChanges`, `GitChanges`), each only to the connections that hold that level open. Changes to `.git` (HEAD, the index, the refs) read the git state again, 200 ms after the last one.
- **Why**: FR-014 to FR-016 and SC-006 (two seconds). It needs no dependency; recursive watching is native on Windows and macOS and built into Node on Linux from version 20.
- **When watching fails** (a network drive, too many folders): the program reads the open levels again every two seconds and says so once in its own output.
- **Measured** (T042): on Linux a change made in a terminal is told 113 to 115 ms after it was made (`hosted/test/unit/watch.test.ts`), and shows in a browser after about 180 ms, in ten of ten tries each of a file made, renamed, changed and deleted (`hosted/test/e2e/clone.mjs`, which the Build workflow runs). Windows and macOS are measured by hand with the steps of the quickstart; no numbers of them are here yet.
- **The program stopped and started again**: a page says in its status bar that the storage is offline, keeps what it shows, and when the program is back reads the hierarchy again and holds the levels it shows open again. A sign-in that was kept for the browser is still good then; a sign-in for the tab is gone with the program, and the page shows the sign-in page. Unsaved text is kept through it once text is typed, which is the step that writes.
- **A change from the remote** reaches the computer by a fetch or an update, the person's own or a terminal's, and then shows as the change to `.git` and to the files that it is. The program does not fetch by itself, as a JetBrains IDE does not.
- **Weighed**: the `chokidar` package (a dependency for what Node has); asking git for the status on a timer (misses ignored and unentered files, and costs a process each time).

## R12. A link is an `.adp` file of a kind of its own

- **Decision**: the new kind `adp/structure-link@0.0.1`. A link is a folder element whose `.adp` holds, beside what every element holds, `link: { repository, ref, root }`: the repository's address or `.` for the project's own repository, a branch or a tag, and a root folder in it. It has no children of its own: what shows under it is read from the `.adp` in that root folder at that branch or tag (FR-038, FR-039). Peter: "A new .adp kind is introduced which allows to define the link to the other repository + branch/tag. From there it takes the content of the other .adp in the root there."
- **Today** the concept draws a link as a `link:` key on an item of any kind. The four links of the Atlas example are `.adp` files of the new kind, each pointing into the project's own repository at the folder of its component example, on the branch `develop` (FR-003).
- **How a link shows**: as the element the `.adp` in its root folder is. It is of that element's kind, takes what it takes, and holds its elements, its files and its canvas; its id, its name and an icon chosen for it are the link's own. So the linked outage map is a TypeScript component in the hierarchy, in the icon picker and for a page that uses it, as it was, and only its own `.adp` says that it is a link. Making it an item of the link's kind in the hierarchy was tried and broke the page designer's own components and what a level takes.
- **What the showcase says of a link** follows from where it leads: "This repository" for `.`, the root folder, the branch, and the project's own branches and tags to follow. The path it shows is the way from the project's folder (`../components/outage-map`), as a clone beside the project was drawn before (`../shared/outage-map`).
- **Where another repository is kept**: as a clone the program makes in the system's data folder, one per repository address, with one work tree per branch or tag that is linked. A link into the project's own repository with no `ref` reads the folder as it is checked out and needs no clone.
- **Read-only** (FR-040): every write to an item under a link is refused, and the item says which repository, ref and folder it comes from.
- **A link that cannot be followed**, and a link that leads back to its own project, are errors (FR-026); nothing shows under it.
- **Weighed**: git submodules (git then owns the link, a ref cannot be a branch that is followed, and a root folder cannot be given); a clone beside the project as the concept's paths draw it (`../shared/<name>`), which writes outside the folders the program was given (FR-047).

## R13. Git is the installed git, asked through a fixed table

- **Decision**: the program runs the `git` that is on the computer, with `execFile` and never a shell, and reads its machine forms (`status --porcelain=v2 -z`, `log -z --format=…`, `for-each-ref --format=…`, `diff --no-ext-diff --no-textconv`, `blame --porcelain`). Every git action the IDE offers is one row of a table in [contracts/workspace-service.md](contracts/workspace-service.md): the subcommand and its fixed options. What a page sends is only ever a value after `--`, and is checked first: a path against the project's root (R15), a ref with `git check-ref-format`, a hash against the repository.
- **Why**: FR-028 (a terminal sees the same state), FR-037 (the person's own credentials: git's credential helper and the SSH agent do what they do in a terminal; the program sets `GIT_TERMINAL_PROMPT=0` and offers no prompt of its own) and FR-048.
- **Hooks**: a command that only reads runs with `core.fsmonitor=false`, so that opening and browsing run nothing of the repository. A commit, a checkout, a merge and a push run the hooks git runs for them, as in a terminal and in a JetBrains IDE.
- **Git too old or missing**: the program needs git 2.38 or newer (`merge-tree --write-tree` for the preview of a merge, `--porcelain=v2`); without it the project opens, the git views say what is missing, and files can still be changed.
- **Weighed**: a git library in JavaScript (`isomorphic-git`): no credential helpers, no hooks, slow on large repositories, and a second implementation whose state can differ from the terminal's.

## R14. The git concepts are a JetBrains IDE's

- **Decision**: [contracts/git-concepts.md](contracts/git-concepts.md) lists every concept with its name, its place in the window, what it does, and the git commands behind it: the Commit tool window with changelists and unversioned files, amend, Commit and Push; the Shelf; Update Project with merge or rebase; the Push dialog; the Branches popup; the Log with its branches, graph and a commit's files; Rollback; the difference of a file; History for a file and Annotate; the three panes for a conflict; one root per repository.
- **Changelists and the shelf are the IDE's own**, as in a JetBrains IDE: git knows neither. A changelist is a name with paths, and a shelved change is a patch (`git diff --binary`), both kept per person and project in the system's data folder (R16), never in the repository. Unshelving applies the patch with `git apply --3way`.
- **Source**: the table is written from knowledge of the git integration every JetBrains IDE shares. Peter named an application on his computer to look at; this session could not open it. Each row is compared with that IDE before its view is built, and what differs is changed in the contract first (FR-027). The tasks name that comparison per view.
- **Weighed**: `git stash` for the shelf (one stack for the whole repository, visible to the terminal as something the person did not do there).

## R15. Safety: the computer itself, its own pages, its own folders

- **Decision** (FR-046 to FR-048):
  - The program listens on `127.0.0.1` only, on port 4850 or the next free one.
  - It answers a request only when its `Host` is its own address, and upgrades to a WebSocket only when the `Origin` is its own. A page of another site, and a name that was pointed at the computer, are refused before anything is read.
  - Every path a page names is an item's id, or an owner's id with a path in its folder. The program makes it absolute, resolves links in the file system, and refuses it unless the result is inside the project's root folder, a linked folder, or its own system folders. A link in the file system that leads out is listed and never followed.
  - It runs nothing but the rows of R13's table.
- **A start code**: at its start the program makes a code and shows it in its own output, and opens the browser on an address that carries it after the `#`, which a browser sends to nobody. Making an account and setting a new password need that code (R17). Signing in does not.
- **Why a start code although there is a sign-in**: the program reads files with the rights of whoever started it. Without the code, anyone who can reach the address on a shared computer could make an account and open that person's folders.
- **Weighed**: the code for every connection (the plan document's first thought): with a sign-in it guards the same door twice.

## R16. What is outside any repository is in the system's folders

- **Decision** (FR-042 to FR-044), in Peter's words: "Store those in the corresponding system specific folders".

  | | Data | Settings |
  | --- | --- | --- |
  | Windows | `%LOCALAPPDATA%\EtAlii\ADP` | `%APPDATA%\EtAlii\ADP` |
  | macOS | `~/Library/Application Support/EtAlii/ADP` | `~/Library/Preferences/EtAlii/ADP` |
  | Linux | `$XDG_DATA_HOME/etalii-adp`, else `~/.local/share/etalii-adp` | `$XDG_CONFIG_HOME/etalii-adp`, else `~/.config/etalii-adp` |

  Data holds the accounts, the sign-ins that are kept, each account's list of projects, and per account and project the window's state, the changelists, the shelf and the journal, and the clones of linked repositories. Settings holds each account's settings that belong to no project: theme, sizes, animation. The files are YAML, readable only by the user where the system has such a right.
- **In every browser** (FR-044): the page reads its settings from the storage after signing in. `storage/local.ts` keeps a copy in the browser only so that the theme is right before the first paint, and the storage's copy wins.
- **Weighed**: the `env-paths` package (a dependency for about ten lines); a `.adp` folder in the home folder (a folder of the concept's own invention, which FR-043 refuses).

## R17. Signing in to a real workspace

Peter chose "Keep the sign-in page locally" on 2026-12-01 (FR-050 to FR-057).

- **The page** is the concept's sign-in page. The backend says which ways of signing in it offers, as it already says which git providers it knows; a real workspace offers email and password only, so single sign-on and the git providers do not show there (FR-056). The Workspace field shows the computer's name and cannot be changed.
- **An account** is made on the sign-in page: with no account on the computer the page opens on "Create your account"; otherwise it is a link under the form. Both ask for the start code (R15), which the address already carries when the program opened the browser.
- **The password** is never kept. What is kept is what `scrypt` (Node's own `crypto`) makes of it with a salt of the account's own, with the parameters beside it so that they can be raised later; a check compares in constant time. It is in the accounts file in the data folder (FR-053).
- **Wrong tries** (FR-052): one message for a wrong email and a wrong password alike. After each wrong try for an account the next answer waits twice as long, from half a second to thirty seconds at most, and a right password ends the wait; nothing is locked.
- **A sign-in** is a random token the page holds: in the browser's session storage, or in its local storage when "Keep me signed in on this computer" is ticked (FR-055). The program keeps only the token's SHA-256, in memory, and in the data folder for a kept sign-in, for thirty days. The page sends the token in the envelope's hello; a connection without a good token is answered only by the calls of signing in. Signing out, and setting a new password, end the account's sign-ins and tell every connection of them at once.
- **A forgotten password** (FR-054): "Forgot your password?" on the sign-in page asks for the email, the start code and a new password. The start code is what needs the computer itself: it is only in the output of the program the person started. No email is sent.
- **Apart from git** (FR-057): no call of the git store takes an account or its password, and R13 holds for every account alike.
- **Weighed**: a cookie for the sign-in (a browser sends a cookie of `127.0.0.1` to every port of it, so to every other program serving there); the operating system's own accounts (not what Peter chose, and three systems to implement).

## R18. The examples on disk, and the showcase built from them

- **Decision** (FR-003, FR-004):
  - `examples/atlas-platform/` is the Atlas Platform project in the form of R6, `examples/smart-charging-strategy/` the knowledge management example, and `examples/components/<name>/` one project per component the Atlas example links (R12).
  - Each document is a file with the ending its kind names and the content the showcase's tool reads today (the specification's assumption): what a tool reads as JSON is written over several lines, so a change is a change of a few lines; a text document is its HTML and code is its text; the file of an ontology model also names its entity types, which are items kept inside it. A kind kept as the files of a folder keeps its document in the first of them. `src/storage/backends/_example/kept.ts` is both directions. A file can so bear the ending of an ADP format and not hold that format: a causal loop diagram is `*.cld` and holds the tool's JSON, with the places of what it draws, which the text form of `.cld` has no words for. The repository's check of the `.cld` grammar (`.github/scripts/cld-grammar-check.py`) therefore leaves `hosts/_experiments/hosted/examples` out, until the concept's tool reads the text form.
  - `example.mjs`, which read YAML into the module the storage in the page starts from, reads the text of every file of these folders as well, and the storage in the page reads them with the reader every program uses (`src/storage/disk/project.ts`, built on `level.ts`). The YAML that held what is of a project is deleted in the same change: `solution.yaml`, `ontology.yaml`, `graphs.yaml`, `geo.yaml`, the items of every file per tool, and the documents of `knowledge/`.
  - What a document says of the project around it is still read from the project as it is at that moment, as before: an item that is gone is no longer named, a section of a page that is a component is called what that component is called, and a page lists the components there are. What was written from a name once, as the text of a runbook, is now the text of its file and no longer follows a rename.
  - The files per tool keep what an item nobody wrote yet starts with: a new item, and an item a linked repository brings. That is no example of a project and no copy of one.
  - What git ignores (`bin/`, `obj/`, `dist/`, `node_modules/`, `.venv/`, `.env`) is in no repository, so the showcase draws it: `workspace.yaml` names it per item, and `files.yaml` has its text.
  - A note's moment in a file is a moment of the day the files are of (`workspace.yaml`, `examples.asOf`); the showcase shows it as many days before today, so a note added the day before is added yesterday on every visit.
  - The files beside the elements show in the order they are entered, and the ones nobody entered after them by name. Two folders of the examples enter their files to keep the order they showed in.
  - What the showcase draws around a project and is in no project stays as YAML beside the code, as it is no example of a project: the workspace and its user, the other projects in the list, the git log it draws, what validation and the runs report, the window as it first opens, and the agent's past conversations. A real workspace gets each of these from where it really is: the system's folders, the repository, or nowhere.
- **How the folders are first written**: by the program's own writer (`writeProject`), from the storage in the page as it was: every item, document, file, layout and note. That ran once. What stays is `test/unit/project-of.ts`, which makes the same files from a world, and the tests that hold that an example read and written again is the same bytes, and that the world the showcase starts from is written as the files of its example.
- **How "the same" is held** (SC-001, SC-002): `test/e2e/record.mjs` writes what a walk saw, and `diff.mjs` compares two. The recording of the stable state (the tag) is compared with the recording after each change; the only differences allowed are listed in the plan, and each is an entry of `test/golden/allowed.json` that names the texts that stand in each other's place and says why.
- **Ids**: an item's id is today made from its place in the hierarchy on every load; from this change on it is the id in its `.adp`. The export writes the ids the showcase has today, so a recording does not differ in them.

## R19. What a real workspace does not have

- **The agent, validation's other findings, and the runs** are left out by the specification. In a real workspace the status store reports the errors of the project's files (FR-024) and nothing else, starts nothing, and a prompt to the agent is refused with the words that no agent is connected. No page says of itself that it is a mockup (FR-049): these are the words any IDE has for something that is not set up.
- **The New Project wizard** writes the hierarchy it makes today as real folders into an empty folder the person names, and runs `git init` there when it is in no repository.

## R20. The tests

- **One suite of contract tests** runs every call against the storage in the page and against the program on a temporary folder, with the same expectations where the two must agree (the hierarchy, the documents, the levels) and each its own where they must differ (git, the projects, signing in).
- **Real repositories** are made per test in a temporary folder: one with a bare remote for fetch, update and push, one made to conflict, one with ten thousand commits and one folder with ten thousand files for SC-013 (made by a script, not kept in the repository).
- **The walk of the pages** keeps running on the storage in the page, in the browser, across the wire in the page and at a service on localhost. A shorter walk runs against the program on a clone of the Atlas example: open, expand, edit a text, add, rename, move, delete, commit, and the same from a terminal.
- **Every test for a requirement is seen failing first**, against the code before the change or against the change taken out.
- **Where the long runs go**: the unit tests and the walks run in about ten minutes in the Build workflow's `hosted-experiment` job. The ten-thousand runs of SC-013 are a job of their own that a pull request starts only when it changes the program.
