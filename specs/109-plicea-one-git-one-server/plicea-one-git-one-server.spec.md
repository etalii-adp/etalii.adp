# Feature Specification: One git, One Server and a Window That Follows Its State in Plicea

**Feature Branch**: `claude/project-thread-tp3j8y` (a cloud session's branch; the feature's name is `109-plicea-one-git-one-server`)

**Created**: 2026-12-08

**Status**: Approved by Peter on 2026-12-08 (12:13 Berlin), on a decision card asking "Approve spec 109 so that its plan and tasks can be made?", where he chose "Approve as written". Built on 9 December 2026: every task is done and its pull requests are merged (record.md section 1).

**Input**: Peter, 2026-12-07, on the architecture analysis of Plicea: "fix the below findings and recommendations: [...] Recommendations: 1, 2, 3 [...], 4, 5, 7, 8." On 2026-12-08, on a decision card asking how far recommendations 4 and 5 go now, he chose "Seam now, spec for the rest": git's text is kept inside `src/git/program` now, and a specification is written for typed browser git answers and for moving the development backends and the page tests onto the real stores, for his approval.

## Context

Plicea does three things in more than one way, and each second way has to be kept equal to the first by hand and by tests. The architecture analysis of 7 December 2026 named them (findings 3 and 7; recommendations 4, 5 and 8), and the parts that needed no decision are done: every git and every difference of texts is in `src/git/`, git is run and its text read in the folders of git alone, and the longest functions of the Git tool window and of the git store are split.

What is left changes contracts that earlier specifications chose on purpose, so it is specified here before anything is built:

- **git in the browser answers in git's own text.** The showcase runs the program in a worker of the page, on a clone in the browser, where no git can be started (spec 105). There, each of the 65 rows of the program's git table is answered with a git library and then printed exactly as git prints it, so that the program's readers of git's text read it again (spec 105, `contracts/browser-git.md`). Everything is therefore worked out, written as text and read back, and each way git prints something exists twice: in git and in the browser's imitation of it.
- **A second server stands beside the real one.** Since spec 105 the published showcase runs the real program. The backends a developer asks for by name (`memory`, `browser`, `loopback`, `slow`, `empty`, `hosted`) and most tests still run on a simulated server: about 3,500 lines that answer every call of the storage contract from example data in memory, with about 1,200 lines of a repository that is drawn rather than kept. A change to what a call does is made twice, and a test that passes on the simulated server says nothing certain of the program.
- **The window is drawn by hand.** The IDE page keeps what it remembers (the selection, the tabs, what is expanded, the docks, the filters of the log) in one object, and whatever changes it names the parts of the page that are to be drawn again. A part that is not named shows what was, and a part that is named needlessly loses what is only in it, such as a field somebody is typing in.

This feature leaves one of each: one reading of what git answers, one server, and a window whose parts follow the state they show.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | git in the browser answers with what it found, not with git's text | FR-001 to FR-007 |
| C2 | Every backend and every test runs on the one server; the simulated one is gone | FR-008 to FR-016 |
| C3 | A part of the window shows a change of the state it reads without being told | FR-017 to FR-022 |
| C4 | Nothing a person sees or keeps changes, and each step is delivered on its own | FR-023 to FR-026 |

## User Scenarios & Testing *(mandatory)*

The people this feature serves are those who change Plicea, a person or an agent, and through them everyone who uses it: a behaviour that exists once cannot differ between the showcase, the program and the tests.

### User Story 1 - git in the browser is asked a question and answers it (Priority: P1)

Someone changes what the Git tool window shows of a repository, such as a new fact about a commit. Today they change how the program asks git, how it reads git's answer, and how the browser prints that answer in git's way. After this feature they change what is asked and what is answered, once for the git on a computer and once for the git in the browser, and nothing is printed to be read again.

**Why this priority**: It is the largest duplication that is left (the browser's git is the longest function of the code base, and most of it prints), it is where the showcase and the program can differ without a test noticing, and the seam it needs is in place.

**Independent Test**: The tests of the browser's git and the walk of the showcase on a clone pass, with the same steps refused for the same reasons as before, while no test and no code of the browser's git compares or produces a line of git's output.

**Acceptance Scenarios**:

1. **Given** the showcase on a clone, **When** a visitor opens the Git tool window, commits, makes a branch, checks it out, merges with a conflict and resolves it, **Then** everything shows and behaves as before this feature.
2. **Given** a question the program asks git (the changes, the log, the branches, a file at a commit), **When** it is asked in the browser, **Then** the answer is the same facts the git on a computer gives for the same repository, as the tests of both show on one set of repositories.
3. **Given** something the browser's git cannot do, **When** it is asked, **Then** it is refused in the same words as before, and nothing is sent to a repository that was not sent before.
4. **Given** the program on a person's computer, **When** it runs git, **Then** git is started exactly as before: every action is one row of the table, and what is not a row cannot be run.

---

### User Story 2 - one server answers every page and every test (Priority: P2)

Someone changes what a call of the storage does, such as what moving an element refuses. Today they change it in the program and in the simulated server, and tests of both keep the two equal. After this feature there is one server: the backends a developer asks for by name and the tests run the same stores as the program and the showcase, on example projects that are kept as files.

**Why this priority**: It removes the most code and the largest source of double work, and it depends on the first story for the backends that run in a page, which have no git to start.

**Independent Test**: Every backend name still opens the pages; the walk of the pages passes on each; the simulated server's folder and its drawn repository are gone from the code; and a search of the code finds one implementation of each call of the storage contract.

**Acceptance Scenarios**:

1. **Given** a page opened with any of the backend names it takes today, **When** it loads, **Then** it shows the example projects as before, read from the examples as files, and every step of the walk works on it.
2. **Given** the `slow` backend with a delay, offline or read-only, **When** a page uses it, **Then** it behaves as it does today: calls take that long, are refused as away, or are refused as read-only.
3. **Given** a test that today asks the simulated server something, **When** this feature is done, **Then** it asks the one server, or it is gone because another test already asks the same of that server.
4. **Given** a change to what a call does, **When** it is made, **Then** it is made in one place, and no test exists whose only purpose is to hold two servers equal.
5. **Given** the build and the tests, **When** they run, **Then** they take no longer than 10% more than before this feature on the same machine.

---

### User Story 3 - a part of the window shows what the window remembers (Priority: P3)

Someone adds something the window remembers, or a part that shows it. Today they find every place that changes it and name there the parts to draw. After this feature a part reads what it shows, and is drawn again when that changes and at no other time.

**Why this priority**: It prevents a class of mistakes (a part that shows what was; a field that loses what is typed) but removes less code than the other two, and it can be delivered part by part.

**Independent Test**: With the list of parts to draw removed from what changes the state, the walk of the pages and the tests of the look of the pages pass, and a test shows that a change of one remembered thing draws the parts that read it and no other.

**Acceptance Scenarios**:

1. **Given** the IDE page, **When** the selection changes, **Then** every part that shows the selection shows the new one, and a part that does not read it is not drawn again.
2. **Given** somebody typing in a field of the Properties, **When** something they do not see there changes, by themselves, by another window or by a file on disk, **Then** the field keeps what they typed and where the caret is.
3. **Given** a change of something the window remembers, **When** it is made, **Then** it is handed to what keeps the window's state without the code that made it asking for that.
4. **Given** a tool, **When** it asks the page to draw its view or its sheet again, **Then** it does so as today, through the contract between the page and the tools, which does not change.

---

### Edge Cases

- A repository in the browser that is in the middle of a merge, a cherry-pick or a revert answers what it is in the middle of, as today.
- A row whose answer is bytes (a file at a commit) answers bytes, not text.
- A question that is asked while a change of the repository is under way waits for it, as today.
- An example project on a backend in a page is changed, committed and reloaded: what was changed is there after the reload on the backends that keep it in the browser, and gone on the one that keeps it in memory, as today.
- A page asks a backend that the published showcase does not have: it gets the clone, as today.
- Two parts read the same remembered thing: both are drawn, each once.
- Something the window remembers changes several times in one action: each part that reads it is drawn once, after the action.
- A part that asked the storage for something that is not here yet is drawn again when it arrives, and only that part.

## Requirements *(mandatory)*

### Functional Requirements

**git in the browser (C1)**

- **FR-001**: Whatever asks something of git MUST ask it as a question with a typed answer (the changes of a repository, a part of its log, its branches and tags, a commit, a file at a commit, a difference, and each action that changes a repository), and MUST NOT read git's text itself. The questions are those the program asks today.
- **FR-002**: On a person's computer each question MUST be answered by running git as today: through the table of spec 096, one row an action, with the same arguments, the same checks of what a page sends and the same refusals. git's text is read there and nowhere else.
- **FR-003**: In the browser each question MUST be answered from the clone directly, with the same facts the git on a computer answers for the same repository. Nothing there prints an answer as git would for it to be read again.
- **FR-004**: The answers of both MUST be held equal by one set of tests that asks both the same questions of the same repositories, covering every question the showcase can ask.
- **FR-005**: What the browser cannot do MUST be refused in the words it is refused in today, and the browser MUST still send nothing to a repository but a visitor's own push to their own hosting service (spec 106).
- **FR-006**: `contracts/browser-git.md` of spec 105 MUST be amended to say that the browser answers the questions rather than the rows' text, and the list of steps the walk on a clone refuses (`test/golden/clone-refused.json`) MUST be unchanged unless Peter accepts a change to it.
- **FR-007**: The git of a person's computer MUST stay the reference: where the two answer differently, the browser's answer is the one that is wrong.

**One server (C2)**

- **FR-008**: Every call of the storage contract MUST have one implementation: the stores the program and the showcase run today.
- **FR-009**: Every backend name a page takes today MUST still open the pages, and MUST be served by those stores on example projects kept as files, in memory or in the browser as the name says today.
- **FR-010**: The `slow` backend MUST keep its delay, its offline mode and its read-only mode, and the `empty` backend MUST still start with no project.
- **FR-011**: The backends that run in a page MUST have git as the showcase has it: the browser's git of this feature, on the example projects as repositories.
- **FR-012**: The example projects MUST be the files under `examples/` that the showcase reads; what the simulated server alone read of them (generated copies of the examples in code) MUST be gone, unless the build still needs a part of it for another reason, which the plan names.
- **FR-013**: The simulated server and the repository it draws MUST be removed from the code, together with every test whose only subject is the simulated server; a test that says something of the storage's behaviour MUST be kept, and ask the one server.
- **FR-014**: The agent of the example, which answers from the project in words, and the New Project wizard's recipes MUST work as today on every backend.
- **FR-015**: What a walk of the pages shows on a backend MUST be what it shows today, apart from differences that come from the simulated server having behaved differently from the program; each such difference MUST be listed in the feature's record and accepted by Peter.
- **FR-016**: The time of the build and of the tests MUST each stay within 10% of what they are before this feature, measured on the same machine; what a page of the showcase loads and how soon it is drawn is held by SC-007. (Amended with SC-007 on 8 December 2026.) Where the code checked or tested grew with later specifications, that growth is not this feature's: on 9 December 2026 the owner accepted the longer `npm run check` and unit tests measured by T040 as the work of specifications 110 to 112 and of the guards against frozen tests, and asked that the tests in a browser are shortened by walking every backend once per Build instead of in each of its parts (decision card in the project thread, "Shorten page tests, accept rest"; record.md section 2).

**A window that follows its state (C3)**

- **FR-017**: A part of the IDE page (the Explorer, the document area, the Properties, the status bar, the title bar, the Problems, the Commit, Git and Agent tool windows) MUST be drawn again when something it shows changed, and MUST NOT be drawn again when nothing it shows changed.
- **FR-018**: Code that changes what the window remembers MUST NOT name the parts that show it.
- **FR-019**: What the window remembers MUST be handed to what keeps the window's state whenever it changed, without the code that changed it asking for that.
- **FR-020**: A field somebody is typing in MUST keep its text, its caret and its selection when a part around it is drawn again for a change they did not make there.
- **FR-021**: What the window remembers MUST have a value before anything reads it; reading it before the project is open MUST be an error that says so.
- **FR-022**: The contract between the page and the tools (`src/client/common/tool/contract.ts` of etalii.adp.ide.plicea) MUST NOT change.

**For everything (C4)**

- **FR-023**: Nothing a person sees, keeps in a project or keeps in a browser MUST change, apart from the differences FR-015 lists.
- **FR-024**: Each of the three parts MUST be delivered in pull requests of its own that each leave `develop` working, in the order of their priorities; the second waits for the first, the third waits for neither.
- **FR-025**: The documentation of Plicea (`architecture.md`, `docs/where-things-are.md`, `docs/program.md`) MUST say what is there after each part.
- **FR-026**: The checks of the build MUST refuse what this feature takes away: git's text read outside the place that runs git, a second implementation of a call of the storage contract, and code outside a part that names parts to draw.

### Key Entities

- **Question of git**: something the program wants to know of a repository or wants done to it, with what it needs and the shape of its answer; answered by the git on a computer or by the git in the browser.
- **Row**: one action the git on a computer is started for, as the table of spec 096 has it; how a question is answered there.
- **Backend**: what a page's storage talks to, by a name; after this feature every backend is the one server, on files that are kept somewhere.
- **Example project**: a project under `examples/`, as files; what a backend that starts from the examples opens.
- **Part**: a region of the IDE page that is drawn from what the window remembers and what the storage holds.
- **Window state**: what the IDE page remembers while it is open and hands to the storage to keep.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A change to what the Git tool window shows of a repository is made in at most two places that differ (the git on a computer, the git in the browser), down from three.
- **SC-002**: None of the code that answers git in the browser formats text for a reader of git's output, and it is split by subject, no file of it longer than 400 lines. (Amended on 8 December 2026 by the owner's ruling in the project thread: the first form asked for 30% fewer lines, which the text formatting, under a hundred of 1,830 lines, could not give.)
- **SC-003**: Each call of the storage contract has exactly one implementation, and the code base is at least 4,000 lines shorter by what the simulated server and its tests were.
- **SC-004**: Every step of the walk of the pages that works today works on every backend name, and the walk on a clone refuses exactly the steps it refuses today.
- **SC-005**: No place that changes what the window remembers names a part to draw, down from about 60 places.
- **SC-006**: In a test that types in a field of the Properties while changes arrive from another window, no typed character and no caret position is lost in 100 runs.
- **SC-007**: The build, the unit tests and the tests in a browser each take at most 10% longer than before, as FR-016 as amended counts it. The IDE page of the showcase is drawn within a second of its address, and within a second and a half the first time a browser keeps the examples; beside what it loaded before, it loads the worker and the example archive. (Amended on 8 December 2026 by the owner's ruling in the project thread, "Accept, amend SC-007": the first form asked that a page loads at most 10% more before it shows. The program now serves the examples from a worker, which reads the whole project before the page is drawn: about 0.8 s where it was 0.45 s.)

## Assumptions

- The questions the program asks of git today are the right ones: this feature changes how they are answered in the browser, not what is asked.
- The example projects are fully described by the files under `examples/`; where the simulated server made something up that no file holds (a history of commits, incoming changes of an update, runs and problems of the status), the plan says where it comes from: a repository made from the examples when a backend starts, or example data of the store that owns it.
- The backend names stay because pages, tests and documentation use them; a name whose behaviour becomes the same as another's may be kept as another word for it.
- "The one server" is the stores of the program as the showcase runs them in a worker of the page (spec 105); running them on files in memory is possible because the showcase already runs them on a file system in the browser.
- How the window follows its state (which mechanism) is for the plan; this specification asks only for what a person and a developer can observe.
- RichText and the knowledge designer's table, which the analysis also named as long functions, are not part of this feature.

## Dependencies

- Spec 096 (the program and its git table), spec 105 (the showcase on a clone, the browser's git and its contract) and spec 106 (a visitor's push).
- The seam that is in place in etalii.adp.ide.plicea since 8 December 2026: `src/git/` holds every git, and git's text is read there alone.

## Out of Scope

- New things git can do in Plicea, in the program or in the browser.
- A change of the storage contract or of the contract between the page and the tools.
- The hosted service (`hosted`, `workspace`, `admin` backends that talk to a program over the network), which already is the one server.
- Splitting other long functions, renaming, and the other findings of the analysis.
