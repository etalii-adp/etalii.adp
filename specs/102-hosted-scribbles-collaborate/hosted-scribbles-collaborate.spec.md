# Feature Specification: Collaborate, Drawing Together on One Scribbles Canvas of the Solution IDE Concept

**Feature Branch**: `features/102-hosted-scribbles-collaborate`

**Created**: 2026-12-06

**Status**: Approved by Peter on 2026-12-06 (decision card "Approve the Collaborate specification (spec 102), so that I plan and build it?", option "Approve as written"), with the choice of where guests join from made on its own card (see [Amendments](#amendments)). Planned in [plan.md](plan.md), with [tasks.md](tasks.md) in five phases; not built yet.

**Input**: Peter, 2026-12-06: "In the context menu of the scribble document canvas add a "Collaborate" option. When pressed it provides the user with a URL on which someone else can also view the scribble canvas. This view only shows the canvas and on the right the toolbox and property grid, on the top the breadcrumb header (names + icons but not interactable), and the settings dropdown with the light/dark/follow system theme settings. This view is not loading any data from the local system but gets its data + all changes/deltas through a websocket / webrtc P2P connection. When active, the users see each others mouse cursors moving over the canvas + any changes they apply. Undo/redo can be triggered from the connecting clients, but they are handled centrally on the hosting client. A link is time-bound, and can only be used for a limited time. The link codes are also random, so that they cannot be guessed. Just like in mural the users can decide to track each other using buttons in the bottom of the document canvas, which makes them follow the other users view position, panning and zooming. The hosting user has the option to give the users a read-only view or full edit view. The hosting user can also disconnect users. The hosting user can also add additional links, for people that join later. All users need to provide a short name for the collaboration, and they get a simple avatar icon assigned just like how Mural works. Connectivity is arranged using WebSockets and STUN/TURN servers. Use common sense, practical defaults. Only that specific scribble canvas is shared. Nothing else."

## Context

Scribbles (spec 100) is the drawing canvas of the solution IDE concept (`hosts/_experiments/hosted/`): a document of the kind `adp/knowledge-scribbles`, kept whole in one `.adp` file, with pens, erasers, primitives, connection lines and texts, and one step of Undo for every gesture. Spec 100 left out "two people drawing in one document at the same moment": each sees what the other drew once it is saved. This feature adds that moment.

Spec 096 calls the concept on the example data in the page **the showcase**, and the concept on a project in a clone on a person's computer, served by the program, **a real workspace**. Spec 101 added the administration portal, and the architecture review (etalii.adp #1024) the variables that say how the program is deployed (`ADP_PUBLIC_URL` and the rest).

This specification calls the person who has the Scribbles document open in the IDE and starts sharing it **the host**, the people who open a link of the host's **guests**, everyone in it **participants**, the time from the host's start to its end **a collaboration**, and the page a guest sees **the shared view**.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | "Collaborate" in the context menu of the Scribbles canvas, which gives the host a link someone else opens | FR-001 to FR-004 |
| C2 | The shared view: the canvas, the Toolbox and the Properties at the right, the breadcrumb at the top that cannot be used, and a settings menu with the theme alone | FR-005 to FR-009 |
| C3 | The shared view reads nothing of the host's computer: the drawing and every change reach it over the connection | FR-010 to FR-013 |
| C4 | Participants see each other's pointers and changes | FR-014 to FR-017 |
| C5 | Undo and Redo from a guest, carried out at the host, each participant's of their own steps (Peter's correction) | FR-018 to FR-020 |
| C6 | Links that are random and can be used for a limited time | FR-021 to FR-025 |
| C7 | Following another participant's view, by buttons at the bottom of the canvas | FR-026 to FR-029 |
| C8 | The host gives each guest a view that can only look or one that can edit, disconnects guests, and adds links for people who come later | FR-030 to FR-035 |
| C9 | A short name for everyone, and an avatar assigned to each | FR-036 to FR-039 |
| C10 | The connection: WebSockets, STUN and TURN, with practical defaults, and no server of ADP's own (Peter's correction) | FR-040 to FR-044 |
| C11 | Only that one canvas is shared, nothing else | FR-045 to FR-048 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The host shares a drawing, and a guest opens it (Priority: P1)

The host has a Scribbles document open, right-clicks the empty canvas and chooses "Collaborate". A small panel asks for the name the others will see, filled in with the host's own, and for how long the link can be used to join, one hour unless the host chooses otherwise. The host chooses "Start". The panel shows the link with "Copy link", and says until when it can be used and that guests can edit until the host says otherwise. At the bottom of the canvas the host's avatar shows, and the tab of the document shows that it is shared.

A colleague opens the link in a browser on another computer. The page asks for a short name, shows the avatar that comes with it, and has "Join". After "Join" the colleague sees the drawing as the host has it, with the host's pointer moving over it.

**Why this priority**: it is the whole of the feature in its smallest form; everything else builds on a collaboration that runs.

**Independent Test**: on one computer start a collaboration from a Scribbles document, open the link in a browser on a second computer on another network, join, and compare what both show.

**Acceptance Scenarios**:

1. **Given** a Scribbles document open in the IDE, **When** the host opens the context menu of its canvas, **Then** "Collaborate" is offered, whether something is selected or not.
2. **Given** the Collaborate panel, **When** the host chooses "Start", **Then** a link is shown with a way to copy it, with the time until which it can be used to join and the access it gives.
3. **Given** a link, **When** a guest opens it within its time, gives a name and chooses "Join", **Then** the guest sees the drawing as it is at the host within five seconds, and the host sees the guest's avatar join the row at the bottom of the canvas.
4. **Given** a document that is read-only to the host (under a link, or while an error disables its file), **When** the context menu of its canvas opens, **Then** "Collaborate" is offered and every guest can only look, and the panel says why.
5. **Given** a running collaboration, **When** the host opens "Collaborate" again, **Then** the panel shows the collaboration as it is: its links, its participants and their access.

---

### User Story 2 - Drawing together, and seeing each other (Priority: P1)

The host and two guests draw at once. Each sees the others' pointers move over the canvas, each in the colour of its avatar and labelled with its name, and sees a stroke grow while it is drawn, a shape land where it is dropped and a text being typed. A guest who selects a shape sees it selected in the guest's own colour; the others see a thin frame in that colour around it, so that they know someone is working on it.

**Why this priority**: seeing each other and each other's changes is what makes it a collaboration rather than a copy.

**Independent Test**: with a host and two guests, make every gesture of spec 100 from each participant in turn, and check that the others show it and that the file at the host holds it.

**Acceptance Scenarios**:

1. **Given** a running collaboration, **When** a participant moves the pointer over the canvas, **Then** the others see it move, at the place of the drawing it is over, whatever each one's zoom and pan.
2. **Given** a participant who may edit, **When** that participant makes any gesture of spec 100 (a stroke, an erasure, a primitive, a line, a text, a move, a turn, a scaling, a change of look, a paste, a change of order, a deletion), **Then** every other participant sees its result within half a second on one network and within one second across networks, and the host's file holds it as spec 100 has it.
3. **Given** a stroke being drawn by one participant, **When** the others look, **Then** they see it grow while it is drawn, not only when it is ended.
4. **Given** two participants who change the same object at the same moment, **When** both changes reach the host, **Then** the host takes them in the order they arrive, every participant ends with the drawing the host has, and nothing is lost but the earlier of two changes to the same property.
5. **Given** a participant's pointer that leaves the canvas, **When** the others look, **Then** its pointer is no longer shown.

---

### User Story 3 - Undo and Redo, carried out at the host (Priority: P1)

A guest draws a stroke while the host moves a shape. The guest presses Ctrl+Z. The guest's stroke goes, for everyone, and the host's shape stays where the host put it. The guest presses Ctrl+Y, and the stroke is back. Each participant undoes their own steps alone.

**Why this priority**: drawing without Undo is drawing in ink; spec 100 has Undo for every gesture, and a guest must not lose it.

**Independent Test**: let each participant in turn make a gesture and undo and redo it, and check the drawing and the file at every participant after each step.

**Acceptance Scenarios**:

1. **Given** a guest who may edit, **When** the guest presses the key of Undo or Redo or chooses it in the Toolbox's Edit menu of the shared view, **Then** the request goes to the host, the host carries it out on its history, and every participant shows the result.
2. **Given** the host and guests who made steps, **When** a participant undoes, **Then** what is taken back is that participant's own last step in this document, and the steps of the others stay as they are.
3. **Given** a guest's step on an object that another participant has since deleted, **When** the guest undoes it, **Then** nothing changes, the shared view says why in words ("The shape was deleted by Peter"), and the guest's next Undo goes to the step before it.
4. **Given** a guest who may only look, **When** the guest presses Ctrl+Z, **Then** nothing changes, and the shared view says that this guest can only look.

---

### User Story 4 - Following another participant (Priority: P2)

At the bottom of the canvas a row of avatars shows everyone in the collaboration. A guest clicks the host's avatar. From then on the guest's canvas pans and zooms with the host's, and the avatar shows a ring and "Following Peter" with "Stop". The guest scrolls the wheel, and the following stops.

**Why this priority**: it is how one person walks others through a drawing, as on a whiteboard, but a collaboration works without it.

**Independent Test**: let one participant follow another, pan and zoom at the followed one, and compare what both show.

**Acceptance Scenarios**:

1. **Given** a running collaboration, **When** a participant clicks another participant's avatar at the bottom of the canvas, **Then** the participant's view takes the other's place and zoom at once, and follows every pan and zoom of the other from then on, so that the middle of both views shows the same place of the drawing.
2. **Given** a participant who follows, **When** that participant pans, zooms or chooses "Stop", or the followed participant leaves, **Then** the following ends and the view stays where it is.
3. **Given** a participant who is followed, **When** that participant looks at the row, **Then** it shows who follows.
4. **Given** windows of different sizes, **When** one follows the other, **Then** the follower sees the same middle and the same zoom, and more or less around it as its window is larger or smaller.

---

### User Story 5 - The host decides who looks, who edits, who stays, and who comes later (Priority: P2)

The host opens the Collaborate panel. It lists the participants, each with its avatar, its name, its access ("Can edit" or "Can look") and "Disconnect". The host sets one guest to "Can look", and that guest's Toolbox and Properties show what they would do but cannot be used. The host chooses "Disconnect" for another guest, who sees that the host ended the guest's part in the collaboration. A colleague asks to join an hour later, after the link's time ran out; the host chooses "Add link", with a time and an access of its own, and sends the new link. "Stop collaborating" ends it for all.

**Why this priority**: the host keeps the file and the responsibility for it, and needs to say who changes it.

**Independent Test**: start a collaboration with two guests, change their access, disconnect one, add a link, join with it, and stop.

**Acceptance Scenarios**:

1. **Given** a link, **When** the host makes it, **Then** the host chooses its access ("Can edit" or "Can look") and its time, and a guest who joins by it gets that access.
2. **Given** a guest in the collaboration, **When** the host changes the guest's access, **Then** it holds for the guest's next gesture, and a gesture that is under way when access is taken away is not kept.
3. **Given** a guest, **When** the host chooses "Disconnect", **Then** the guest leaves at once, sees that the host ended the guest's part, and cannot come back with the same link unless the host allows it again.
4. **Given** a running collaboration, **When** the host chooses "Add link", **Then** a new link is made with its own time and access, beside the others, and the host can end any link before its time.
5. **Given** a running collaboration, **When** the host chooses "Stop collaborating", closes the document, the tab or the window, or stops the program, **Then** every guest sees that the collaboration ended, keeps no part of the drawing, and every link stops working.

---

### User Story 6 - The shared view shows that one canvas and nothing more (Priority: P1)

A guest looks around the shared view. There is the canvas, the Toolbox and the Properties at the right, the breadcrumb at the top with the names and icons of the project, the level and the document, and a settings menu with Light, Dark and Follow system. There is no Explorer, no other document, no menu of the IDE, no file, no git and no account, and the breadcrumb leads nowhere.

**Why this priority**: the host shares one drawing, not the project; anything more would leak what the host did not mean to show.

**Independent Test**: as a guest, try every element of the shared view, every key of the IDE, and every request the shared view could make for something else than the collaboration, and check that none reaches more than the shared canvas.

**Acceptance Scenarios**:

1. **Given** the shared view, **When** a guest clicks a part of the breadcrumb, **Then** nothing happens, and the pointer does not suggest it would.
2. **Given** the shared view, **When** a guest opens the settings menu, **Then** it offers Light, Dark and Follow system, and nothing else.
3. **Given** a guest's connection, **When** anything but the shared document is asked for over it (another item, a file, the project, the account, git), **Then** it is refused, and the host is not asked.
4. **Given** the shared view, **When** it is opened, **Then** it reads nothing that the host keeps on its computer except through the collaboration, and keeps nothing of the drawing in the guest's browser after the guest leaves.

### Edge Cases

- A link that is opened after its time, after the host ended it, or after the collaboration stopped: the page says which of these is the case in words, and asks for no name.
- A link whose code is wrong: the page says the link is not valid, without saying whether a collaboration exists. Many wrong codes from one guest are answered slower and slower by the host.
- No signalling service answers, as when the guest's network blocks them: the shared view says in words that it cannot reach the services that connect it, and tries again.
- A guest's connection that breaks: the shared view says it is reconnecting, tries again for a minute, and gets the drawing as it is then; the guest's avatar shows as away meanwhile, and leaves after that minute. A gesture that was under way and did not reach the host is not kept.
- The host's connection that breaks, or the host's computer that sleeps: the guests see that the host is away and that they cannot change anything meanwhile; when the host is back within a minute the collaboration goes on, otherwise it ends.
- The document is renamed or moved at the host: the collaboration goes on, and the breadcrumb shows the new name and place. The document is deleted, or its file is changed outside the IDE so that it cannot be read: the collaboration ends, and the guests see why in words.
- A change made outside the IDE that can be read (spec 096, FR-024): it reaches the guests as any other change.
- Two guests who give the same name: both may keep it; their avatars differ.
- A guest who opens the same link in two windows: two participants, each with its own avatar.
- A guest's window that is narrow, as a phone held upright: the Toolbox and the Properties fold into a button, and the canvas keeps most of the window.
- Touch and pen at a guest work as spec 100 has them at the host.
- Copy and paste in the shared view work within the shared document; nothing pasted from outside it is taken.
- The host leaves the document for another tab of the IDE while sharing: the collaboration goes on, and the guests see that the host is not looking.
- A document of five thousand objects with two hundred thousand points (spec 100, SC-005): a guest gets it within ten seconds, and drawing stays as quick as at the host.
- The showcase: Collaborate works as in a real workspace, the drawing being the one in the host's page.

## Requirements *(mandatory)*

### Functional Requirements

**Collaborate, and the link**

- **FR-001** (C1): The context menu of a Scribbles canvas **MUST** offer "Collaborate", on the empty canvas and on a selection alike, in the showcase and in a real workspace.
- **FR-002** (C1): Choosing it **MUST** open a panel of the IDE in which the host gives the name the others see (filled in with the host's own) and the time and access of the first link, starts the collaboration, and gets the link with a way to copy it. Starting **MUST** take no more than two actions after "Collaborate" when the host keeps what is filled in.
- **FR-003** (C1): While a collaboration runs, the document's tab and the canvas **MUST** show that it is shared and by how many, and "Collaborate" **MUST** open the panel of the running collaboration.
- **FR-004** (C1): A host **MUST** have at most one collaboration per document at a time. Collaborations of different documents **MAY** run at once.

**The shared view**

- **FR-005** (C2): A link **MUST** open a page of its own, the shared view, that shows the shared document's canvas with the Toolbox and the Properties at the right, the breadcrumb at the top and a settings menu, in the look and the layout of the IDE, and nothing else of the IDE.
- **FR-006** (C2): The canvas, the Toolbox and the Properties of the shared view **MUST** offer what spec 100 offers a person at the host: every way of the Toolbox, every property, the context menu of a selection without "Collaborate", the keys, zoom and pan, and Undo and Redo, for a guest who may edit.
- **FR-007** (C2): The breadcrumb **MUST** show the names and the icons of the path to the document as the host's IDE shows it, and **MUST NOT** lead anywhere or react to a click.
- **FR-008** (C2): The settings menu **MUST** offer Light, Dark and Follow system, and nothing else. The guest's choice **MAY** be remembered by the guest's browser.
- **FR-009** (C2): For a guest who may only look, the shared view **MUST** show the drawing, the pointers, the Properties of what is selected and following, and **MUST** offer nothing that changes the drawing; the Toolbox's ways that change it **MUST** show as not available, with the reason.

**What the shared view reads**

- **FR-010** (C3): The shared view **MUST** get the drawing and every change to it from the host's page over the collaboration's connection alone. It **MUST NOT** read a file, the storage, the project or the account of the host, and **MUST NOT** be able to.
- **FR-011** (C3): The host's page **MUST** be the one place where the drawing is kept and changed. A guest's gesture **MUST** be sent to the host, carried out there as a command of spec 100 and written to the file as one made at the host, and its result **MUST** reach every participant.
- **FR-012** (C3): A participant who joins or comes back **MUST** get the drawing as it is at the host, and every change from then on, so that every participant shows the same drawing once no change is under way.
- **FR-013** (C3): The shared view **MUST NOT** keep any part of the drawing in the guest's browser after the guest leaves or the collaboration ends.

**Seeing each other**

- **FR-014** (C4): Each participant's pointer **MUST** show to the others while it is over the canvas, at its place in the drawing, in the colour of its avatar and labelled with its short name, and **MUST** move smoothly, with no more than half a second's delay on one network.
- **FR-015** (C4): A stroke, a drag, a scaling, a turn and a text being typed **MUST** show to the others while they are made, and their end result as soon as it is made.
- **FR-016** (C4): What a participant has selected **MUST** show to the others as a frame in that participant's colour. Selecting **MUST NOT** stop anyone else from selecting or changing the same object.
- **FR-017** (C4): Where two changes to the same property of the same object meet, the host **MUST** keep the one that reached it last, and every participant **MUST** end with what the host keeps.

**Undo and Redo**

- **FR-018** (C5): The changes made in a collaboration **MUST** be steps kept at the host, one step a gesture as spec 100 has it, each with the participant who made it.
- **FR-019** (C5): Undo and Redo **MUST** be offered to every participant who may edit, by their keys and in an Edit menu of the shared view. A guest's Undo or Redo **MUST** be sent to the host and carried out there. Each participant's Undo **MUST** take back that participant's own last step in this document, the host's included, and **MUST** leave the steps of the others as they are; Redo **MUST** make again the participant's own last step undone. Taking a step back **MUST** restore what that step changed and nothing else, where another participant has changed the same object since. A step that can no longer be taken back, because what it changed was deleted or changed again by another, **MUST** change nothing, **MUST** say why in words, and **MUST** leave the participant's next Undo to the step before it. The Edit menu **MUST** name the participant's own next step.
- **FR-020** (C5): A guest's Undo **MUST NOT** reach a step of another document, a step of another participant, or a step made before the collaboration started. When the collaboration ends, its steps **MUST NOT** be offered to Undo any longer, the host's own included; the file holds what they did. The host's Undo **MUST** work as before for every other document.

**Links**

- **FR-021** (C6): A link **MUST** hold a code of at least 128 bits drawn at random by a source meant for secrets, and nothing that says which project, document or person it is for.
- **FR-022** (C6): A link **MUST** be usable to join for a time the host chooses when making it: 15 minutes, 1 hour (the default), 8 hours or 24 hours. After that it **MUST** be refused. A guest who joined in time **MUST** stay until the guest leaves, is disconnected, or the collaboration ends.
- **FR-023** (C6): The host **MUST** be able to end a link before its time. Ending a link **MUST NOT** disconnect the guests who joined by it.
- **FR-024** (C6): Every link **MUST** stop working when the collaboration ends, whatever its time.
- **FR-025** (C6): A link **MUST** be refused, with the same answer as a link that never existed, when its code is wrong, and attempts with wrong codes **MUST** be slowed so that guessing a code is not possible within the lifetime of a link.

**Following**

- **FR-026** (C7): The bottom of the canvas, at the host and in the shared view, **MUST** show a row with the avatar of every participant, the participant's own first.
- **FR-027** (C7): Clicking another participant's avatar **MUST** make the participant follow that one's view: the middle and the zoom follow every pan and zoom of the followed one until the follower pans or zooms, chooses "Stop", or the followed one leaves.
- **FR-028** (C7): The row **MUST** show who follows whom.
- **FR-029** (C7): A participant's view (its middle and zoom) **MUST** be known to the others only for following, and **MUST NOT** be written to the document's file.

**The host's control**

- **FR-030** (C8): Each link **MUST** give one access, chosen by the host when making it: "Can edit" (the default) or "Can look".
- **FR-031** (C8): The host **MUST** be able to change the access of every guest while the collaboration runs. The host's page **MUST** refuse a change from a guest who may only look, whatever that guest's page sends.
- **FR-032** (C8): The host **MUST** be able to disconnect a guest at once. A disconnected guest **MUST** see that the host ended the guest's part, and **MUST NOT** come back by the link it joined with.
- **FR-033** (C8): The host **MUST** be able to add a link at any time, with its own time and access, and see every link with its access and until when it can be used.
- **FR-034** (C8): The host **MUST** be able to stop the collaboration for everyone at once. Closing the document, the tab or the window, signing out, or stopping the program **MUST** stop it too.
- **FR-035** (C8): A collaboration **MUST** have room for at least ten guests besides the host.

**Names and avatars**

- **FR-036** (C9): Every participant **MUST** give a short name before taking part: one to twenty characters, not only spaces. The host's **MUST** be filled in with the host's account name, and a guest's **MAY** be remembered by the guest's browser for the next collaboration.
- **FR-037** (C9): Every participant **MUST** be given an avatar when joining: a simple figure from a set of at least sixteen, in a colour of a set of at least twelve that read on the light and the dark theme, so that no two participants of a collaboration have the same figure in the same colour.
- **FR-038** (C9): The avatar and the short name **MUST** show in the row at the bottom of the canvas, at the pointer, in the frame of a selection, and in the host's list of participants.
- **FR-039** (C9): Names and avatars **MUST** hold for one collaboration only and **MUST NOT** be written to the document's file or to any account.

**The connection**

- **FR-040** (C10): A collaboration **MUST** need no server that ADP runs: everything of it **MUST** be done by the participants' pages, which are static pages (the showcase is published on GitHub Pages, which serves no backend). A guest on another network than the host, behind the usual home routers, **MUST** be able to join without the host or the guest setting anything up, from a fresh start of the program and from the showcase alike.
- **FR-041** (C10): The participants' pages **MUST** find each other through public signalling services that are reached over WebSockets and run by others for everyone, and **MUST** exchange the drawing, the changes and the pointers directly with each other, using public STUN servers to find a way through the routers. More than one signalling service **MUST** be asked at once, so that one that is down does not stop a collaboration.
- **FR-042** (C10): Where no direct way can be found, as behind some company firewalls and mobile networks, the exchange **MUST** go through a TURN server where one is set; where none is set, the shared view and the host's panel **MUST** say in words that the networks do not allow a direct connection and that a TURN server can be set, and nothing else **MUST** fail.
- **FR-043** (C10): Everything a collaboration exchanges **MUST** be encrypted between the participants' pages, so that no signalling service, STUN or TURN server it passes can read the drawing, the names or the pointers, or learn which project or document is shared.
- **FR-044** (C10): The signalling services, the STUN servers and a TURN server **MUST** have defaults in the page, **MUST** be replaceable in the settings of the person who hosts, and **MUST** be replaceable by an administrator of a program where it is deployed (spec 101 and the deployment variables), including by servers of the administrator's own.

**Only that canvas**

- **FR-045** (C11): A collaboration **MUST** share the one Scribbles document it was started from and nothing else: no other document, item, file, folder, project, account, setting, history or git of the host.
- **FR-046** (C11): A guest **MUST NOT** need an account of the program, and **MUST NOT** get one, a sign-in or any access to the program by joining.
- **FR-047** (C11): The shared view's connection **MUST** carry only the messages of the collaboration, and the host's page **MUST** check every message it gets from a guest as one of these, refusing anything else.
- **FR-048** (C11): Beside "Collaborate", the shared view and the row of avatars while a collaboration runs, Scribbles and the rest of the concept **MUST** look and work as they do before this feature, and every existing check **MUST** keep passing.

### Key Entities

- **Collaboration**: one host sharing one Scribbles document with guests, from its start to its end: the document, its links and its participants.
- **Participant**: the host or a guest in a collaboration: a short name, an avatar, an access, a pointer, a selection and a view.
- **Link**: an address with a random code, made by the host for a collaboration, with an access and a time until which it can be used to join.
- **Access**: "Can edit" or "Can look", given by a link and changed by the host per guest.
- **Avatar**: a simple figure in a colour, given to a participant for one collaboration.
- **Shared view**: the page a link opens: the canvas, the Toolbox, the Properties, the breadcrumb and the theme.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A person who is new starts a collaboration with no more than three actions from the canvas, and a guest who is new joins with no more than two after opening the link (a name and "Join"), without an error, a setting or a question on the way.
- **SC-002**: A guest on another network than the host, behind ordinary home routers, joins in ten of ten tries, with no setting changed at either side, from a fresh start of the program and from the showcase; with a TURN server set, a guest whose network allows no direct connection joins too.
- **SC-003**: A change by one participant shows at every other participant within half a second on one network and within one second across networks, in nine of ten changes; a pointer follows with no more than half a second's delay.
- **SC-004**: After a session of three participants making every gesture of spec 100 at once for five minutes, every participant shows the drawing the host's file holds.
- **SC-005**: Every gesture of a guest is undone and redone from that guest while another participant makes gestures of their own, the other's work stays, and the host's file holds what each step did.
- **SC-006**: A guest's page that sends every request the IDE's storage knows, and messages of the collaboration that name another document, gets each refused, and the host's files and history are unchanged.
- **SC-007**: A link is refused once its time is over, once the host ended it, and once the collaboration stopped; a disconnected guest is refused by the link it joined with.
- **SC-008**: A recording of what passes the signalling services and the servers of a collaboration holds no name, no drawing, no pointer and no name of a project or document in readable form.
- **SC-009**: Every existing check of the showcase and of a real workspace passes after this feature, on Linux and on Windows.

## Out of Scope

- Sharing any other kind of document than Scribbles, a level, a project or a whole IDE.
- Voice, video, chat and comments.
- Guests who keep a copy of the drawing, export it, or take part after the host left.
- One Undo shared by everyone, which takes back the last step whoever made it (the reading Peter corrected).
- Accounts, invitations by email and sign-in for guests; links that are bound to a person.
- More than one host of one document, and handing the host's part to a guest.
- Two people at two hosts sharing one document that both have open in their own IDE: one of them hosts.
- A history of who changed what in the file beyond the commits the host makes.
- Saving the pointers, the selections or the following in any file.

## Assumptions

- "Use common sense, practical defaults" for WebSockets and STUN/TURN is read as FR-040 to FR-042: whoever gets a link can join from anywhere with nothing set up, wherever the networks allow a direct connection. A program on a person's computer listens only on that computer (the deployment defaults), and the showcase is a static page with no backend, so the pages find each other through public signalling services over WebSockets and public STUN servers, which see nothing of what is shared (FR-043). No free TURN server is dependable enough to be a default, so a TURN server is a setting (FR-042, FR-044). Peter chose this on 2026-12-06 (see [Amendments](#amendments)).
- "Undo/redo can be triggered from the connecting clients, but they are handled centrally on the hosting client", with Peter's correction "make the user undo his own steps only", is read as: the host keeps every participant's steps, and each participant's Undo takes back only that participant's own, as Mural has it.
- "A link is time-bound, and can only be used for a limited time" is read as: a link can be used to join until its time is over; whoever joined stays. The four times and the one hour default are proposals.
- "Gets its data + all changes/deltas through a websocket / webrtc P2P connection" is read as FR-041 and FR-042: direct between the pages where it can be, through a relay where it cannot. Which of WebRTC and WebSockets carries what is for the plan.
- "Not loading any data from the local system" is read as nothing of the host's computer reaching the guest except through the collaboration, and the guest's browser keeping nothing of the drawing; the guest's theme and name may be remembered by the guest's browser.
- "A simple avatar icon assigned just like how Mural works" is read as a figure (Mural uses animals) in a colour, given at joining, which the participant does not choose.
- "Breadcrumb header (names + icons but not interactable)" shows the names of the project and the levels above the document. These names are shown to guests; nothing else of them is.
- Changes of a guest are written to the host's file as the host's changes, and committed by the host as every change is (spec 096); git does not name the guest.
- The numbers (128 bits, ten guests, half a second, one second, five and ten seconds, a minute to reconnect, twenty characters, sixteen figures and twelve colours) are proposals that say what "practical" is held to; nothing has been measured yet.

## Amendments

- **2026-12-06, Peter, on the card** "Where should guests be able to join a Scribbles collaboration from?": he chose "Anywhere, via an ADP relay", whose text was "A small service on the internet (e.g. at etalii.net) connects the pages; it sees nothing (end-to-end encrypted). Works from a fresh program and the showcase." This is what FR-040 to FR-044 and the first assumption already say; nothing else changed.
- **2026-12-06, Peter, on the approval card**: he chose "Approve as written", whose text was "anyone's Undo takes back the last step in the document, whoever made it, carried out at the host". At 09:38 UTC Peter corrected it in the thread: "make the user undo his own steps only". Changed by it: C5, user story 3 (its story, scenario 2 and the new scenario 3), FR-018 to FR-020, SC-005, Out of Scope and the Undo assumption; each participant's Undo takes back that participant's own steps alone, carried out at the host.
- **2026-12-06, Peter, in the thread at 09:40 UTC**: "wrt the adp relay service: it can only be a client-only service as github pages does not allow a backend." Changed by it: C10, FR-040 to FR-044, SC-002, SC-008, the first assumption and two edge cases. There is no server of ADP's own: the pages find each other through public signalling services over WebSockets and public STUN servers, and a TURN server is a setting with no default, since no free one is dependable; where the networks allow no direct connection and no TURN server is set, the pages say so in words. The host enforces the links, their times and the disconnections, since no server does.
- **2026-12-06, Peter, on the card** "When a collaboration ends, may its steps stop being undoable, yours included?": he chose "Yes, stop at the end", whose text was "After a collaboration ends, none of its steps can be undone; the file keeps what was drawn. Undo of other documents is unchanged." Changed by it: FR-020's sentence on the end of a collaboration (research R8; plan, "Amendment proposed").
