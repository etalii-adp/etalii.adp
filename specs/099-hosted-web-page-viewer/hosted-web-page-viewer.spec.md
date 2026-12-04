# Feature Specification: Web Pages in a Real Workspace of the Solution IDE Concept, Shown Read-Only From Their HTML and CSS

**Feature Branch**: `features/099-hosted-web-page-viewer`

**Created**: 2026-12-04

**Status**: Implemented on 2026-12-04, in etalii.adp #980, #983 and #984. [record.md](record.md) has what was run on Linux and on Windows and what shows each requirement: on Windows every scenario of a page passed, and `npm test` as a whole ran into waits of the unit tests and of the Git tool window on a busy computer, and into one test of this feature that a font from the network misled, which is repaired and passes there. Approved: Peter chose its reading on 2026-12-04 (decision card "Choose what the HTML and CSS viewers open in a real workspace", option "Web pages of the project (recommended)") and approved it the same day (decision card "Approve the specification for the read-only web pages (spec 099)?", option "Approve as written (recommended)")

**Input**: Peter, 2026-12-04: "also implement the viewers for the HTML and CSS documents - as read-only but with a document.adp for the meta data. Make them align with the hosted version"

## Context

The solution IDE concept (`hosts/_experiments/hosted/`) has web pages, its kind `adp/web-page`: the five pages of the portal of the Atlas Platform example, and the sign-in page of the identity component. Spec 096 calls the concept on the example data in the page **the showcase**, which is the hosted version, and the concept on a project in a repository on the person's computer **a real workspace**.

In the showcase a web page opens as the page will look: its sections one under the other, at the width of a desktop, a tablet or a phone. A section that is clicked is marked and shows in the Properties: its name, where its component is from, its place on the page, what its data is bound to and how often it is read again. A section that is a component of the project opens that component on a double click.

On disk a web page is a folder with four files: its `.adp`, `page.ded`, `page.html` and `page.css`. Two things hold for it today:

- `page.html` and `page.css` hold three lines that say they are the stored form of the page. Everything of the page, what a section shows included, is in `page.ded`, as what the showcase's tool reads.
- In a real workspace a web page opens as text, as every document does until its tool is enabled for real files (spec 096, FR-010).

This feature is what Peter asks of them:

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | The HTML and CSS documents of a real workspace open in a viewer | FR-001 to FR-005 |
| C2 | Read-only | FR-006 to FR-008 |
| C3 | An `.adp` for the metadata | FR-009 to FR-012 |
| C4 | Aligned with the hosted version | FR-013 to FR-015 |
| C5 | Safe, and everything else as it is | FR-016 to FR-020 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A web page of a clone opens as the page, as in the showcase (Priority: P1)

A person has a clone with the Atlas Platform example open in a real workspace. They open "Home" under Portal, Pages. It opens as the page will look, with its header, its hero, its cards and its footer, and not as text. They choose Tablet and Phone at the right of the breadcrumbs and the page gets narrower. They click the hero: it is marked, and the Properties show its name, where its component is from, its place, its binding and its refresh. It looks as "Home" looks in the showcase.

**Why this priority**: it is what Peter asked, and without it a web page of a real project is a page of text.

**Independent Test**: open each web page of the examples in a real workspace on a clone and in the showcase, and compare what the document area draws and what the Properties show of each section.

**Acceptance Scenarios**:

1. **Given** a real workspace on a clone, **When** the person opens a web page, **Then** it opens with the page tool and shows its sections as its `page.html` and `page.css` give them.
2. **Given** an open page, **When** the person chooses another width, **Then** the page is as wide as that device, and the choice is of the window alone.
3. **Given** an open page, **When** the person clicks a section, **Then** it is marked and the Properties show what the page's `.adp` says of it.
4. **Given** a section that is a component of the project, **When** the person double-clicks it, **Then** that component opens.
5. **Given** the same page in the showcase and in a real workspace, **When** both are open, **Then** they draw the same sections with the same look.

---

### User Story 2 - The HTML and the CSS are real, and the page follows them (Priority: P1)

The person opens `page.html` of "Home" in another program. It is HTML that a browser shows as the page: a header, a hero, cards and a footer, each a part of its own. `page.css` is the CSS that gives them their look. They change the heading of the hero in `page.html` in a terminal, and the open page shows the new heading within two seconds. They change a colour in `page.css`, and the page shows it.

**Why this priority**: a viewer of a placeholder shows nothing; the files have to hold the page.

**Independent Test**: read `page.html` and `page.css` of each example page as a browser does, and change each on disk while the page is open.

**Acceptance Scenarios**:

1. **Given** a web page of the examples, **When** its `page.html` and `page.css` are read, **Then** they are HTML and CSS that hold what the page shows and how it looks, and no line says it is a stored form.
2. **Given** an open page, **When** its `page.html` or `page.css` changes on disk, **Then** the page shows the change within two seconds.
3. **Given** the Files view of the page's folder, **When** the person opens `page.html` or `page.css` there, **Then** it opens as its text.

---

### User Story 3 - Nothing changes a page (Priority: P1)

The person looks at "Home" in a real workspace. The Toolbox offers nothing to add to the page, the fields of a section in the Properties cannot be changed, and where the IDE says why a document cannot be changed it says that a web page is shown and not changed here. After an hour of looking at pages, git reports no change.

**Why this priority**: Peter asked for viewers; a page that could be changed here would write HTML that nobody reviewed.

**Independent Test**: open every page, click every section, choose every width, and ask git what changed.

**Acceptance Scenarios**:

1. **Given** an open page of a real workspace, **When** the person looks at the Toolbox and the Properties, **Then** nothing is offered that adds to the page or changes it, and the reason is said.
2. **Given** pages that were opened and looked at, **When** git is asked, **Then** no file of the project changed.
3. **Given** a page, **When** it is renamed, moved or deleted in the Explorer, **Then** that works as spec 096 holds for every element: what is read-only is what the page shows.

---

### User Story 4 - A page that cannot be shown is an error (Priority: P2)

A colleague's merge left `page.html` cut short. The page's row is in the error panel with what is wrong, the page tool says it cannot read the file and draws nothing of it, and "Open as Text" opens the file. Once it is repaired, the page shows again.

**Why this priority**: spec 096 holds it for every file; a page drawn from half a file would look like a page that lost its content.

**Independent Test**: break each of the three files of a page on disk in each way of the edge cases, and repair it.

**Acceptance Scenarios**:

1. **Given** a page whose `page.html` or `page.css` is gone, empty or cannot be read, **When** the project is read, **Then** the error panel names the file and what is wrong, and the page tool draws no page from a part of it.
2. **Given** such an error, **When** the file is repaired as text, **Then** the error is gone and the page shows.

---

### Edge Cases

- `page.html` that holds a script, a frame, a form that sends, or something that is loaded from the network: none of it runs, sends or is loaded, and the page shows without it.
- `page.css` that names something outside the page, as an imported style sheet or a picture from the network: it is not loaded. A rule of `page.css` gives its look to the page alone and to nothing of the IDE around it.
- A section of `page.html` that the `.adp` says nothing of: it shows, and the Properties show its name as the HTML has it and nothing else. A section the `.adp` names that `page.html` does not hold: an error that names it.
- A section whose component is an item that is gone: it shows, and the Properties say that the component is not found.
- A page under a link: it shows, as every linked content does.
- A page with a hundred sections: it opens and scrolls without the IDE failing to answer.
- A file `page.ded` that a real project still holds: a file beside the page's own, shown as text.

## Requirements *(mandatory)*

### Functional Requirements

**The viewer**

- **FR-001** (C1): In a real workspace a web page **MUST** open with the page tool and show the page as it will look, from its `page.html` and its `page.css`. For this kind this amends spec 096's FR-010.
- **FR-002** (C1): The page **MUST** show at the width of a desktop, a tablet or a phone, chosen at the right of the breadcrumbs as in the showcase. The choice is of the window and **MUST NOT** be written to a file.
- **FR-003** (C1): A section that is clicked **MUST** be marked and show in the Properties with its name, where its component is from, its place among the sections, its binding and its refresh. A section that is a component of the project **MUST** open that component on a double click.
- **FR-004** (C1): A change to `page.html` or `page.css` made outside the IDE **MUST** show in the open page within two seconds, as spec 096 holds for every file (its FR-016).
- **FR-005** (C1): `page.html` and `page.css` **MUST** each open as their text from the Files view, as any file of a project does.

**Read-only**

- **FR-006** (C2): Nothing in the IDE **MUST** change `page.html`, `page.css` or what the page's `.adp` says of its sections through the page tool: the Toolbox offers nothing for a page of a real workspace, and the Properties of a section show its values without a way to change them.
- **FR-007** (C2): Where the IDE says why a document cannot be changed, it **MUST** say for a web page of a real workspace that it is shown here and not changed.
- **FR-008** (C2): Opening and looking at a page **MUST NOT** change any file of the project. Renaming, moving and deleting a page, and giving it an icon, **MUST** work as spec 096 holds for every element (its FR-019).

**The `.adp` for the metadata**

- **FR-009** (C3): The `.adp` of a page's folder **MUST** hold the page's metadata: what identifies it (its id, name, kind and icon), and for each section what the page tool shows of it beside the HTML: its name, the kind of section it is, the component it is where that is an item of the project, its binding, its refresh, and whether it lacks a binding it needs. It **MUST** also hold where the page's components come from.
- **FR-010** (C3): What the `.adp` holds of a page **MUST** be YAML as `project-format.md` has every `.adp`, with every section on a line of its own, so that git merges it line by line (spec 096, FR-021).
- **FR-011** (C3): What a section shows **MUST** be in `page.html` and nowhere else, how it looks in `page.css` and nowhere else, and a section of the `.adp` **MUST** name its part of `page.html` in a way that stays when the part is moved. `page.ded` **MUST NOT** be a file of a web page any longer.
- **FR-012** (C3): The web pages of the examples **MUST** be kept in this form, and the form of a project on disk (`project-format.md`) **MUST** say what the `.adp` of a web page holds and what its two files are.

**Aligned with the hosted version**

- **FR-013** (C4): A page of a real workspace **MUST** look as the same page looks in the showcase: the same sections in the same order, with the same fonts, colours and spacing, in the light and in the dark theme, at each of the three widths.
- **FR-014** (C4): The showcase **MUST** show its pages from the same three files, so that there is one form of a page. In the showcase a page **MUST** look and work as it does before this feature, the Toolbox and the changes of a page included (spec 096, FR-002).
- **FR-015** (C4): The page tool **MUST** have nothing in a real workspace that the showcase does not have: no bar, no switch and no panel of its own.

**Safe, and the rest**

- **FR-016** (C5): What a page shows comes from a file of a repository, so the IDE **MUST NOT** run a script of it, send a form of it, follow a link of it, or load anything it names from the network or from the person's computer, and **MUST NOT** let its HTML or CSS change, cover or read anything of the IDE outside the page it is shown in.
- **FR-017** (C5): A page whose `page.html` or `page.css` is gone, is empty or cannot be read, and a page whose `.adp` names a section that `page.html` does not hold, **MUST** be an error as spec 096 FR-024 to FR-026 hold: in the error panel with what is wrong, no page drawn from a part of it, repaired as text, and gone when repaired.
- **FR-018** (C5): A page **MUST** show while its files are read again, and **MUST NOT** flicker to an empty page in between.
- **FR-019** (C5): Every other kind **MUST** stay as it is: a document whose tool is not enabled for real files opens as text, and a loose `.html` or `.css` file of a project that is no file of a web page opens as text.
- **FR-020** (C5): Every existing check of the showcase and of a real workspace **MUST** keep passing, or be changed for the web page alone.

### Key Entities

- **Web page**: an element of the kind `adp/web-page`. A folder with its `.adp`, `page.html` and `page.css`.
- **Section**: a part of a page: a header, a hero, cards, a map, a chart, a form, a table, a title, a footer. What it shows is a part of `page.html`; what it is called, which component it is, and what its data is bound to are a line of the page's `.adp`.
- **Component**: what a section is an instance of: one of the project's own items, or one that comes from where the page's components come from.
- **The page's `.adp`**: the metadata of the page: what identifies it, where its components come from, and a line for each section.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Each of the six web pages of the examples opens with the page tool in a real workspace and draws what it draws in the showcase, section for section, at each of the three widths.
- **SC-002**: `page.html` and `page.css` of each example page hold the page: a browser that opens `page.html` shows every section of it, and neither file holds a line that says it is a stored form.
- **SC-003**: After every page was opened, every section clicked and every width chosen in a real workspace, git reports no change.
- **SC-004**: A change to `page.html` or `page.css` on disk shows in the open page within two seconds in at least 9 of 10 tries, and always within five.
- **SC-005**: A page whose `page.html` holds a script, a frame, a form and a picture from the network opens without any of them running, sending or loading: a test that counts the requests and the scripts finds none.
- **SC-006**: A broken file of a page is in the error panel within two seconds, and gone within two seconds of its repair.
- **SC-007**: Every existing check of the showcase and of a real workspace passes after this feature, on Linux and on Windows.

## Out of Scope

- Changing a page in a real workspace: adding, moving and removing a section, and changing a binding. The showcase keeps what it has.
- A viewer for a loose `.html` or `.css` file that is no file of a web page, and for the styles of a component (`component.css`). They stay text.
- The theme of the portal (`adp/web-theme`), which is kept as `.theme.json` and shown as a form, and the components themselves (`adp/component-web`).
- Running a page: its scripts, its data and its links. The viewer shows what the page looks like.
- The registration FBL calls an `.adp`, and DED's form of a page.

## Assumptions

- "The HTML and CSS documents" are read as the two documents a web page of the concept is made of, `page.html` and `page.css`, which are the only HTML and CSS documents the hosted version has a tool for. Peter chose this reading on the card, over a viewer for any `.html` and `.css` file and over both.
- "A document.adp for the meta data" is read as the `.adp` of the page's folder, which identifies the page today and gets what the page tool shows of each section beside the HTML. A page stays a folder, as a page has more than one file.
- "As read-only" is read of what the page shows: nothing of `page.html`, `page.css` and the sections is changed in a real workspace. The page as an element is renamed, moved and deleted as every element.
- "Make them align with the hosted version" is read both ways: a page of a real workspace looks as it looks in the showcase, and the showcase shows its pages from the same files.
- The two-second number follows spec 096's; nothing has been measured for a page yet.
