# Feature Specification: Markdown and HTML Documents in Plicea, Shown as They Look and Edited in Place

**Feature Branch**: `claude/project-thread-3pcfp3` (a cloud session's branch; the feature's name is `107-plicea-html-markdown-tools`)

**Created**: 2026-12-07

**Status**: Completed (2026-12-07). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-07 (13:37 Berlin, in the thread: "approved + also add the collaboration aspects."), with Collaborate added as he asked (User Story 6, FR-034 to FR-041). On a decision card at 13:34 Berlin he chose "Yes, Document becomes Markdown": the kind Document becomes the Markdown document, rather than a second Markdown kind beside it. Where the id of a document is kept (FR-033) answers his question of 13:37 Berlin

**Input**: Peter, 2026-12-07: "Add two tools for html and markdown viewing and editing." Then: "where will the id and other information for a markdown file be stored?" and "approved + also add the collaboration aspects."

## Context

Plicea gathers a solution's knowledge into one hierarchy and opens each part in the tool made for it. Two kinds of text are everywhere in a solution and have no tool of their own yet:

- **Markdown.** Plicea has a kind "Document" (`adp/document-markdown`, kept as `.md`), but its tool only shows a document, and what its example files hold is HTML in a file that ends in `.md`, not Markdown. A README, a runbook or a decision record written in Markdown elsewhere does not show as it is meant to, and nothing can be changed but its source in the Text view.
- **HTML.** Plicea has the web page (spec 099), which is a page of the project's portal kept as the files of a folder (`page.html`, `page.css`) and shown read-only, section by section. A single HTML file, such as a report, a page of release notes, an exported document or a mail template, has no tool: it opens as a plain file.

This feature gives each its tool: a **Markdown tool** and an **HTML tool**, each of which shows a document as it looks and lets a person change it there, as well as in its source. By ADP's terminology both are editors: typing text is what a person does in them.

The web page tool of spec 099 stays as it is. The HTML tool shows HTML with the same safety: nothing a document holds runs, loads or leads anywhere.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | A tool for Markdown documents: shown as they look | FR-001 to FR-006 |
| C2 | ... and edited, in place and in the source | FR-007 to FR-012 |
| C3 | A tool for HTML documents: shown as they look, safely | FR-013 to FR-018 |
| C4 | ... and edited, in place and in the source | FR-019 to FR-023 |
| C5 | What both share: making one, the view buttons, undo, the showcase and a real workspace, examples | FR-024 to FR-032 |
| C6 | Where a document's id, name and kind are kept | FR-033 |
| C7 | Collaborate on both, as on Scribbles (added with the approval) | FR-034 to FR-041 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A Markdown document shows as it looks (Priority: P1)

A person opens the runbook "Portal outage" in the Atlas Platform example. It shows as formatted text: headings, paragraphs, a numbered list of steps, a table of who to call, a block of commands in a fixed-width font, a check list with two items ticked, and a quote. They press the Text button and see the Markdown it is kept as; they press Rich text and see it formatted again. In a real workspace they open a `README.md` that was written in another editor, with a table and a code block, and it shows the same way.

**Why this priority**: showing Markdown as it is meant to look is what every other story builds on, and it fixes the "Document" kind, whose files today are not Markdown.

**Independent Test**: open every Markdown example of the showcase, and a Markdown file of a real workspace that uses every construct of FR-002, and compare each with how a common Markdown viewer shows it.

**Acceptance Scenarios**:

1. **Given** a Markdown document, **When** a person opens it, **Then** it opens in the Rich text view and shows its headings, paragraphs, emphasis, lists, check lists, quotes, code, tables, links, images and rules formatted.
2. **Given** a Markdown document open in the Rich text view, **When** the person presses Text, **Then** the document's own Markdown shows, as it is kept, and Rich text brings the formatted view back.
3. **Given** a Markdown document that holds HTML among its Markdown, **When** it shows, **Then** that HTML is shown as the HTML tool would show it (FR-015), and nothing of it runs or loads.
4. **Given** a Markdown document with a link to another document of the project, **When** the person clicks the link with Ctrl (Cmd on a Mac) held, **Then** that document opens in Plicea; a link that leads out of the project is not followed (FR-016).

---

### User Story 2 - A person changes a Markdown document where they read it (Priority: P1)

The person clicks in the second step of the runbook and types a sentence. They select two words and press Ctrl+B, and the words are bold. They press Enter at the end of the list and a new step is numbered. With the bar above the document they turn a paragraph into a heading, add a check list item and tick it, and put a link on a word. They press Ctrl+Z and the link is gone; Ctrl+Y and it is back. In a real workspace git shows the runbook changed, and only the lines of what they changed differ: every other line of the file is as it was, to the character.

**Why this priority**: viewing without editing is half of what Peter asks for, and the first thing a person tries.

**Independent Test**: make each change of FR-008 in the Rich text view, undo and redo each, and compare the file before and after with git.

**Acceptance Scenarios**:

1. **Given** a Markdown document in the Rich text view, **When** the person clicks in its text and types, **Then** the text changes where the caret is, and the document is changed in its file within a second.
2. **Given** a selection of text, **When** the person presses a key of FR-008 or a button of the bar, **Then** the selection takes that format and the Markdown of the document says so.
3. **Given** any change made in the Rich text view, **When** the file is compared with what it was, **Then** only the lines of the blocks the person changed differ.
4. **Given** a change, **When** the person presses Undo, or Redo after it, **Then** the document is as it was before, or after, that change, in both views.
5. **Given** a Markdown document in the Text view, **When** the person types in its Markdown, **Then** the Rich text view shows the change when it is pressed.

---

### User Story 3 - An HTML document shows as it looks, and nothing in it runs (Priority: P1)

A person opens `release-notes.html` in the Atlas Platform example. It shows as the page it is, with its own colours, fonts and layout from the style it holds, in a box of its own on a sheet, with the width buttons the web page has. They open an HTML file in a real workspace that holds a script, a picture from the internet, a form and a frame: the document shows its text and layout, and nothing of the script, the picture, the form's sending or the frame happens. No request leaves the page. They press Text and see the HTML as it is kept.

**Why this priority**: an HTML file somebody else wrote can hold anything, and showing it safely comes before changing it.

**Independent Test**: open the HTML example and a harmful HTML file (scripts, event attributes, remote pictures and styles, frames, forms, links) in the showcase and in a real workspace, and check that it shows as FR-014 and FR-015 say and that the page made no request.

**Acceptance Scenarios**:

1. **Given** an HTML document, **When** a person opens it, **Then** it opens in the Designer view and shows the content of its body, styled by the style it holds, in a box that nothing of it can leave.
2. **Given** an HTML document that holds a script, an event attribute, a frame, a form, a link or anything that names something to load, **When** it shows, **Then** nothing runs, nothing is sent, nothing is loaded and no link is followed.
3. **Given** an HTML document, **When** the person presses Text, **Then** its HTML shows as it is kept, scripts and all, and Designer brings the shown document back.
4. **Given** an HTML document, **When** the person chooses another width, **Then** the document is laid out at that width, as the web page is.

---

### User Story 4 - A person changes an HTML document where they read it (Priority: P2)

In the release notes the person clicks in a paragraph and corrects a word. They add an item to a list, make a phrase bold, and turn a paragraph into a heading of the second level with the bar. They delete a paragraph. In a real workspace git shows only the lines of the elements they changed: the head, the style, a script the file holds and every element they did not touch are as they were.

**Why this priority**: HTML is more often read than written in a tool like this, so its editing follows its showing; the source in the Text view can already be changed meanwhile.

**Independent Test**: make each change of FR-019 in the Designer view of the HTML example and of the harmful file, undo and redo each, and compare the files with git.

**Acceptance Scenarios**:

1. **Given** an HTML document in the Designer view, **When** the person clicks in the text of an element and types, **Then** the text changes there and the document is changed in its file within a second.
2. **Given** a change made in the Designer view, **When** the file is compared with what it was, **Then** only the elements the person changed differ, and what the view does not show (the head, scripts, styles, comments, elements the view leaves out) is kept as it was.
3. **Given** an element the view does not show, or an attribute it leaves out, **When** the person changes something around it, **Then** that element or attribute is still in the file afterwards.
4. **Given** a change, **When** the person presses Undo or Redo, **Then** the document is as it was before or after that change.

---

### User Story 5 - Making a new Markdown or HTML document (Priority: P2)

The person opens the Toolbox on the Documentation area and drags a Markdown document onto the canvas, names it "Release checklist" and starts typing in it at once. In the New Project wizard, the documentation area of a new project offers a Markdown document, as it offered a Document before. They add an HTML document the same way; it starts as a small page with a heading and a paragraph.

**Why this priority**: the tools are reached through the hierarchy, as every tool of Plicea is; most people will start from an existing file, so this follows the stories above.

**Independent Test**: make a new document of each kind from the Toolbox, the New menu and the wizard, in the showcase and in a real workspace, and type in it at once.

**Acceptance Scenarios**:

1. **Given** a level that takes documents, **When** the person adds a Markdown document or an HTML document, **Then** it is made as one file, `<name>.md` or `<name>.html`, and opens ready to be typed in.
2. **Given** a Markdown or HTML file that was put into a project's folder outside Plicea, **When** the project is read, **Then** the file shows in the hierarchy as a document of that kind and opens in its tool.
3. **Given** a new person who has not used Plicea before, **When** they open the showcase, **Then** they find, open, change and save a Markdown document without help and without an error.

---

### User Story 6 - Two people write in one document at once (Priority: P2)

The person opens the onboarding guide and presses Collaborate, as on a Scribbles document, and sends the link to a colleague. The colleague opens it and sees the guide in the Rich text view, with the person's caret marked in their colour and name. The colleague adds a paragraph under "Who to call" while the person corrects a word in the summary: each sees the other's change within a second. Both then type in the same paragraph, at its beginning and at its end, and both sentences are there afterwards. The colleague presses Undo, and only their own last change is taken back. The person stops the collaboration, and the file holds everything both wrote, written by the person's program. The same holds for an HTML document in the Designer view, and for both kinds within an area or group that is shared as a hierarchy.

**Why this priority**: Peter added it with the approval; collaboration is how Plicea's diagrams are already worked on together, and a document is where people most often write together.

**Independent Test**: collaborate on a Markdown and an HTML document between two browsers, in the showcase and from a real workspace, type in different blocks and in one block at once, undo on each side, give one guest look-only access, and compare the file afterwards with what was typed.

**Acceptance Scenarios**:

1. **Given** a Markdown or HTML document open in Plicea, **When** the person presses Collaborate, **Then** a link is made as for a Scribbles document, and a guest who opens it sees the document in the view it opens in.
2. **Given** a host and a guest in one document, **When** either changes it in either view, **Then** the other sees the change within a second, and the host's file holds it.
3. **Given** two people typing in one block at once, at different places, **When** both stop, **Then** the block holds what both typed, and no character of either is lost.
4. **Given** a participant, **When** they place their caret or select text, **Then** the others see it marked in that participant's colour, with their name.
5. **Given** a participant, **When** they press Undo or Redo, **Then** only their own changes are taken back or done again.
6. **Given** a guest that may only look, **When** they try to type, **Then** nothing changes and they are told why.
7. **Given** an area or group shared as a hierarchy, **When** it holds Markdown or HTML documents, **Then** a guest can open and write in each of them, as in the other tools that collaborate.

### Edge Cases

- A Markdown file that holds only HTML, as the Document examples do today, shows as that HTML (FR-003) until it is changed; the examples themselves are rewritten as Markdown (FR-031).
- A Markdown construct the tool does not know (a footnote, a front matter block, a math block) shows as its text and is kept as it is; it is never lost by an edit nearby.
- An HTML document that is not well formed shows as a browser would read it; an edit in the Designer view changes only the elements it touches, and the rest of the file stays as it was, malformed parts included.
- An HTML document with no body or an empty one shows an empty sheet that can be typed in.
- A web page's `page.html` belongs to its web page (spec 099) and does not show as an HTML document.
- A document that is very large (1 MB of Markdown or HTML) opens and can be scrolled and typed in without the page stalling (SC-004).
- A document in a level that the person may not change (a linked repository, a locked item) shows in both views and cannot be changed, and says why, as every other tool does.
- A picture in Markdown or HTML that is a file of the project shows; one from the internet shows as its text (FR-015).
- Another program changes the file while it is open: the document shows the new content, as every document of a real workspace does.
- In a collaboration, one person deletes a block the other is typing in: the block is gone for both, and the one who was typing is told that what they typed there went with it; their Undo brings it back for everyone.
- In a collaboration, one person changes a document in its Text view while another types in its rich view: each change is taken as the blocks it touches, as any other change.
- A guest of an HTML document never receives a script, frame or anything else the Designer view leaves out as something that runs: what they are sent is shown as the host shows it (FR-014, FR-015).

## Requirements *(mandatory)*

### Functional Requirements

#### The Markdown tool

- **FR-001**: The kind "Document" (`adp/document-markdown`) **MUST** become a Markdown document: a document kept as one `.md` file whose content is Markdown, opened in the Markdown tool. Its label to a person is "Markdown document".
- **FR-002**: The Markdown tool **MUST** show CommonMark and the extensions people commonly use with it: tables, check lists, strikethrough and links written as bare addresses. Headings, paragraphs, emphasis, lists, quotes, code (inline and as blocks, with the language a block names shown on it), links, pictures and rules **MUST** show formatted.
- **FR-003**: HTML within a Markdown document **MUST** be shown as the HTML tool shows HTML (FR-014, FR-015).
- **FR-004**: Its view buttons **MUST** be Text and Rich text, with Rich text at the right, where a Markdown document opens.
- **FR-005**: A construct the tool does not show **MUST** show as its text and **MUST** be kept as it is.
- **FR-006**: Ctrl-click (Cmd-click on a Mac) on a link to a file of the project **MUST** open that item in Plicea; FR-016 holds for every other link.

#### Editing Markdown

- **FR-007**: A person **MUST** be able to type in the Rich text view of a Markdown document: in headings, paragraphs, list items, quotes, table cells and code blocks.
- **FR-008**: The Rich text view **MUST** offer, as a bar above the document and as keys, at least: bold (Ctrl+B), italic (Ctrl+I), inline code, strikethrough, a link (Ctrl+K), headings of levels 1 to 3, a paragraph, a bulleted, a numbered and a check list, a quote, a code block and a rule; Enter in a list **MUST** add an item, and Enter in an empty item **MUST** end the list. A check box **MUST** be ticked by a click.
- **FR-009**: A change made in the Rich text view **MUST** change only the lines of the blocks it touches; every other line of the file **MUST** stay as it was, to the character.
- **FR-010**: The Text view **MUST** show the Markdown as it is kept, highlighted as Markdown, and **MUST** let a person change it, as the Text view of every document kept as a text file does.
- **FR-011**: Each change in either view **MUST** be one step of Plicea's Undo and Redo, as a gesture is in every other tool.
- **FR-012**: The Properties of a Markdown document **MUST** show, beside what they show of every item, its headings as an outline, each of which brings its heading into sight when clicked, and how many words it holds.

#### The HTML tool

- **FR-013**: There **MUST** be a new kind "HTML document" (`adp/document-html`), kept as one `.html` file and opened in the HTML tool. A `page.html` that belongs to a web page **MUST NOT** be read as one.
- **FR-014**: The HTML tool **MUST** show the body of the document, built from the closed list of elements and attributes of spec 099's contract (`contracts/web-page-files.md`, section 5), styled by the document's own `<style>` elements, taken as that contract takes `page.css`, in a box of its own that clips what is in it and that no rule of Plicea reaches, and that reaches nothing of Plicea.
- **FR-015**: The HTML tool **MUST NOT** run a script of a document, send a form of it, follow a link of it, or load anything it names from the network or the computer; a picture **MUST** show only where it is a `data:` URL of a picture or a file of the project, and as its alternative text otherwise.
- **FR-016**: A click on a link **MUST NOT** follow it. Ctrl-click on a link to a file of the project **MUST** open that item in Plicea; Ctrl-click on an address outside the project **MUST** offer to copy it, and nothing else.
- **FR-017**: Its view buttons **MUST** be Text and Designer, with Designer at the right, where an HTML document opens; the width buttons of the web page (spec 099) **MUST** be offered as they are there.
- **FR-018**: The Properties of an HTML document **MUST** show its title (the `<title>` it holds), its headings as an outline as FR-012 has it, and what of it the tool leaves out (scripts, frames, forms, pictures it does not load), counted, so that a person knows the file holds more than shows.

#### Editing HTML

- **FR-019**: A person **MUST** be able to type in the Designer view of an HTML document, in every element of text it shows, and to use a bar and keys as FR-008 has them, as far as HTML has the same (bold, italic, code, strikethrough, link, headings 1 to 3, paragraph, lists, quote, preformatted block, rule).
- **FR-020**: A change made in the Designer view **MUST** change only the elements it touches; the head, the scripts and styles, the comments, every element and attribute the view leaves out, and every element the person did not touch **MUST** stay in the file as they were, to the character.
- **FR-021**: A link added in the Designer view **MUST** be kept with its address and **MUST NOT** be followed, as FR-016 says.
- **FR-022**: The Text view **MUST** show the HTML as it is kept, highlighted as HTML, and **MUST** let a person change it.
- **FR-023**: Each change in either view **MUST** be one step of Undo and Redo.

#### What both share

- **FR-024**: A Markdown document and an HTML document **MUST** be made from the Toolbox and the New menu on any level that takes documents, and **MUST** start with a heading of their name and a paragraph, ready to be typed in.
- **FR-025**: A `.md` or `.html` file that nobody entered **MUST** show in the hierarchy as a document of that kind where its level takes it, as a file of another kind's ending does today.
- **FR-026**: The New Project wizard **MUST** offer a Markdown document where it offered a Document, and the areas each kind is added to **MUST** be declared by the kind itself, as every tool declares them.
- **FR-027**: Each tool **MUST** declare everything of itself (its kind, its picture on a card, what the wizard offers of it, its areas, its view buttons) in its own folders, and nothing shared by every tool **MUST** name either tool, as `checks.mjs` and the tool tests hold for every tool.
- **FR-028**: Both tools **MUST** work the same in the showcase and in a real workspace, and a change in a real workspace **MUST** be in the file within a second, as a person's write that git shows.
- **FR-029**: A document in a level the person may not change **MUST** be shown in both views and **MUST NOT** be changed, and the tool **MUST** say why, as every tool of Plicea does.
- **FR-030**: Both tools **MUST** follow Plicea's themes, light and dark, in everything that is the tool's own (the bar, the outline, the frame of the box); an HTML document's own colours stay its own.
- **FR-031**: The Markdown examples of the showcase (every Document of Atlas Platform and Smart Charging Strategy) **MUST** be rewritten as Markdown that shows as they show today, and Atlas Platform **MUST** gain at least one HTML document that shows what the HTML tool does, styling included. The example data stays data (principle II).
- **FR-032**: Everything else of Plicea **MUST** stay as it is: the web page tool of spec 099, the documents whose own kinds end in `.md` (requirements, prompts and an agent's instructions), and the walk of the stable state except where `allowed.json` names the meant differences of this feature.

#### Where a document is kept

- **FR-033**: A Markdown or HTML document's id, name and kind, and its icon and colour where they were chosen, **MUST** be kept where every document kept as one file keeps them: in its entry among the `children` of the `.adp` of the folder it is in (`project-format.md`, section 4). The `.md` or `.html` file **MUST** hold only the document's own Markdown or HTML, with no front matter, comment or attribute that Plicea added, so that it shows as it is in any other program. A file nobody entered goes by an id made from its path until a program writes that `.adp` for another change, as every file element does.

#### Collaborate

- **FR-034**: A Markdown document and an HTML document **MUST** offer Collaborate as a Scribbles document does (spec 102): the same button, link, access (may change, may only look), roster, presence and end.
- **FR-035**: A change by any participant, in either view, **MUST** reach every other participant within a second, and the host's file **MUST** hold it as FR-028 says.
- **FR-036**: Changes of two participants in different blocks **MUST** both be kept. Typing of two participants in one block at once **MUST** both be kept: no character either typed is lost, and typing at one place comes in the order it reached the host.
- **FR-037**: Each participant's caret and selection **MUST** show to the others, in that participant's colour and with their name, in the Rich text and Designer views.
- **FR-038**: Undo and Redo **MUST** take back and do again a participant's own changes only, as in Scribbles.
- **FR-039**: A guest who may only look **MUST NOT** be able to change the document, and **MUST** be told why when they try.
- **FR-040**: A Markdown or HTML document in an area or group that is shared as a hierarchy **MUST** be shared with it, as the other tools that collaborate are.
- **FR-041**: Collaborating **MUST NOT** weaken FR-015: a guest's page shows a shared HTML document, and HTML within Markdown, with the same closed lists, and nothing of it runs or loads there either; the host **MUST** check every change a guest sends as it checks a change of a Scribbles document, and refuse one that is not a document of its kind.

### Key Entities

- **Markdown document**: an item of kind `adp/document-markdown`, kept as one `<name>.md` file whose content is Markdown; what it shows is read from that file alone.
- **HTML document**: an item of kind `adp/document-html`, kept as one `<name>.html` file; what it shows is its body and its own style, as the closed list allows.
- **Participant**: the host or a guest of a collaboration (spec 102), with a name, a colour, an access, and a caret or selection in the document.
- **Block**: a heading, paragraph, list, quote, table, code block or rule of a document, by the lines of its file it is written on; an edit in a rich view changes the lines of the blocks it touches and no others.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every Markdown example of the showcase, and a test document that uses every construct of FR-002, shows in the Rich text view with nothing of its Markdown left as visible markup.
- **SC-002**: For each kind of change of FR-008 and FR-019, a file compared with git before and after the change differs only in the lines of the block or element changed: zero other lines differ, in 100% of the changes tried.
- **SC-003**: A harmful HTML test document (scripts, event attributes, remote pictures and styles, frames, forms, links, `<base>` and `<meta>` redirects) and the same HTML within Markdown cause zero requests from the page and run zero scripts, while open, while edited and while switching views.
- **SC-004**: A 1 MB Markdown and a 1 MB HTML document open in under two seconds, and a key typed in them shows in under 100 ms on the computers the Build workflow runs on.
- **SC-005**: A person who has not used Plicea finds, opens, formats and saves a change in a Markdown document of the showcase in under one minute, without help and without meeting an error; the same holds for adding a new Markdown document.
- **SC-006**: In a collaboration of two browsers on one document, a change shows at the other side within one second in 95% of 200 changes, and after both type 50 characters in one paragraph at once, all 100 characters are in it.
- **SC-007**: The checks of the repository (`npm run check`, `npm test`) pass, including the checks that no shared part names a tool and that the stable walk differs only where `allowed.json` says.

## Assumptions

- "Markdown" means CommonMark with the extensions of FR-002 (as GitHub writes them); other flavours' constructs are kept as text (FR-005).
- The two tools are editors by ADP's terminology. The HTML tool opens in the Designer view because Peter's list of view buttons (2026-12-04) has "Designer (for example for HTML)", and the Markdown tool in Rich text because the same list has "Rich text (Markdown and other formats)".
- The existing kind "Document" becomes the Markdown document rather than a second Markdown kind beside it, because its files already end in `.md` and two kinds for one ending would leave a file's tool to chance. Its type (`adp/document-markdown`) stays, so the `.adp` files that name it stay valid; this is one of the points of Peter's approval.
- The safety of the HTML tool is spec 099's, not a new design: the same closed lists, a box of its own, nothing loaded.
- Collaborate follows spec 102's way of working (a host whose program writes the file, guests through a link, no server that holds the document); what it adds for text is that typing in one block by several people at once is merged, which spec 102's objects alone do not do.
- No export (to PDF or elsewhere), no spelling check, and no inserting of pictures from the computer are part of this feature.
- Full test runs go on the Mac mini, as the project's long runs do; the pull request's checks are the gate.
