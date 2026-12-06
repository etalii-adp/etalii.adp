# Research: Collaborate on a Scribbles Canvas

Every decision of the plan that the specification leaves open, with why it was taken and what else was weighed. The specification is [hosted-scribbles-collaborate.spec.md](hosted-scribbles-collaborate.spec.md); its amendments of 2026-12-06 (Undo of a participant's own steps, no server of ADP's own) hold throughout.

## R1. Finding each other without a server of our own

- **Decision**: [Trystero](https://github.com/dmotz/trystero) 0.27 (MIT), with its Nostr strategy (`@trystero-p2p/nostr`, the default of the `trystero` package): the pages find each other through public Nostr relays, which are reached over WebSockets (`wss://`) and run by others for everyone. Trystero asks several relays at once (its relay redundancy), encrypts what it publishes there (the offers and answers of WebRTC) with AES-256-GCM under a key derived from the room's password, and checks the peers' keys against the DTLS fingerprint of the connection. The room's name and password are drawn by the host (R4) and are in the link alone, so a relay sees an unreadable topic and unreadable handshakes.
- **Rationale**: Peter, 2026-12-06: "it can only be a client-only service as github pages does not allow a backend." Signalling is the one thing WebRTC cannot do by itself; Trystero does it with public infrastructure and no account, in about 20 KB with its two dependencies, and is maintained. Its other strategies are one import away, which is FR-044.
- **Alternatives**: a Cloudflare Worker of our own, as the Notion add-on has (refused by Peter's correction); our own Nostr client (the same as Trystero, written again); public MQTT brokers (Trystero's `@trystero-p2p/mqtt`: fewer public brokers, and they keep retained messages); BitTorrent trackers (`@trystero-p2p/torrent`: fewer trackers that take WebSockets every year); PeerJS's public broker (one server, run by one person, with no promise).

## R2. STUN and TURN

- **Decision**: STUN by default from two public services, `stun:stun.l.google.com:19302` and `stun:stun.cloudflare.com:3478`, which Trystero passes into `rtcConfig.iceServers`. No TURN server by default; one can be set (R11). Where no candidate pair succeeds within 15 seconds, both sides say in words that the networks allow no direct connection and that a TURN server can be set in the settings (FR-042).
- **Rationale**: a direct connection works through the routers of most homes and many offices. A TURN server relays every byte and costs money to run; the free ones (Metered's Open Relay, 20 GB a month after signing up) need an account and give no promise, so making one the default would put a person's drawing through a service that may stop, or make a key public. A key of a TURN service in a static page is a key for everyone.
- **Alternatives**: Open Relay's shared credentials (published, changed without notice); relaying through the signalling relays (Nostr relays are not made for a stream of changes and drop large or frequent events).

## R3. Who holds the drawing: a star around the host

- **Decision**: every guest is connected to the host alone, and to no other guest. The host's page is the one place where the drawing is changed (FR-011): a guest sends its gestures to the host, the host carries them out and sends the result to everyone, the guest who made it included. Pointers, selections and views go through the host as well. Trystero's room is joined by everyone, and a guest's page ignores and does not answer any peer but the host's, which it knows by the host's key in the link (R4).
- **Rationale**: one place of truth makes the order of changes the order in which they reached the host, which is what FR-017 asks, and lets the host refuse what a guest may not do (FR-031, FR-047) and drop a disconnected guest (FR-032) without a server. Ten guests are ten connections at the host, well within what a browser holds.
- **Alternatives**: a full mesh with a CRDT (every page holds the truth: no one can refuse a change, and Undo carried out "centrally on the hosting client" would no longer mean anything); Trystero's gossip scaling (for rooms far larger than eleven).

## R4. The link, the room and the keys

- **Decision**: the link is the shared view's address with everything secret after `#`, which a browser never sends to any server: `<page>/collaborate/#v1.<room>.<link>.<hostkey>`.
  - `room`: 128 random bits (base64url), the room's name and, through Trystero, the password its handshakes are encrypted with. It is the same in every link of one collaboration, because the guests of every link meet the host in one room.
  - `link`: 128 random bits from `crypto.getRandomValues`, the code of this link (FR-021). The host keeps of each link its time, its access and whether it was ended, and checks the code of every guest who joins (FR-022 to FR-025).
  - `hostkey`: the host's public key (ECDSA P-256, as Trystero's identity is), so that a guest connects to the host and to no one who learned the room's name.
  - The guest sends the link's code to the host in its first message, over the encrypted data channel. A wrong code, an ended link or one past its time gets the same answer, "This link is not valid", and the host answers a guest that sent wrong codes slower each time, doubling from half a second (FR-025). A guest that was disconnected is known by its key and refused (FR-032).
- **Rationale**: the room's name lets the guests find the host; the link's code says which link they came by, so that one link can end while another stays; neither is in a request to any server. 128 bits cannot be guessed in a day at any rate a host answers.
- **Alternatives**: one code for room and link (ending one link would end all); the code in the query (`?`), which servers and logs keep.

## R5. What a guest gets, and how a change travels

- **Decision**: messages are JSON in Trystero actions, each of one of the types of [contracts/protocol.md](contracts/protocol.md), checked by the receiver against its schema before anything is done with it; anything else is dropped and counted (FR-047). A change is a **patch** of the drawing: the objects it adds or changes, whole, and the ids of the objects it removes. A guest that joins gets a **welcome**: the drawing, the breadcrumb (names and kinds of the path), its own participant and the others. Every patch the host carries out goes to everyone with the participant who made it and a number that counts up, and a guest that misses one (a number skipped) asks for the drawing again.
- **Rationale**: the objects of a Scribbles document are already the unit of a change: an added or changed object is one line of the file (spec 100, FR-006). A whole object is small, and a patch of whole objects is applied the same way everywhere, so every page ends with what the host has (FR-012, FR-017).
- **Alternatives**: operations of the tool (a function of the tool's code cannot travel, and each would have to be written twice); a text diff of the `.adp` file (the guest has no file); a CRDT library (R3).

## R6. A stroke while it is drawn

- **Decision**: a gesture that is under way is sent as a **live** message: the object as it is at that moment, at most twenty times a second, which the others draw over the drawing in the colour of the participant and forget when the patch arrives or after two seconds without a word. Pointers go the same way, at most thirty times a second, and are drawn eased between two places.
- **Rationale**: FR-015 asks that a stroke grows while it is drawn; a live message changes nothing of the drawing and no history.

## R7. The guest's page: the IDE's shell on a storage of one document

- **Decision**: the shared view is a page of its own, `src/collaborate/`, built from the shell the IDE and the administration portal share (spec 101, `src/common/ide/portal.ts`), with a portal that says `guest`: one project with one document, no Explorer, no menus of the title bar but a settings menu of the theme, a breadcrumb that does not lead anywhere, and the Toolbox and the Properties docked at the right. Its storage is a backend of its own, `src/storage/backends/guest/`: the in-page `Server` on a world of one project, seeded from the welcome, in which:
  - a write of the shared document is answered at once (the page draws it) and becomes a patch to the host, worked out by comparing the document with what it was;
  - a patch from the host is written into that world, so that the page hears it as it hears any change;
  - `History.Undo`, `History.Redo` and the history's snapshot are answered by the host (R8);
  - every other command is refused with "A shared drawing can only be drawn on."
- **Rationale**: the Scribbles tool, the Toolbox, the Properties, the Edit menu, the keys and the theme are the same code at the host and at the guest, and the tool does not know which it is in (the contract of `src/common/tool/contract.ts` holds). The guest's page has no storage of the host to reach (FR-010): its world holds the one document and is gone when the page closes (FR-013).
- **Alternatives**: a guest that speaks the storage's own protocol to the host (the host would answer a filtered storage, a far larger surface to keep closed); a second page drawn without the shell (Toolbox, Properties and menus written twice).

## R8. Undo of one's own steps, at the host

- **Decision**: while a collaboration runs, the steps of the shared document are kept by the collaboration at the host, per participant, and not in the history of the host's account. A step is a patch with, for each object it touched, the object before and after. Undo of a step makes a new patch that, object by object, puts back each property that is still as the step left it and leaves every property that another participant has changed since; an object the step added is removed, an object it removed comes back. Where an object the step changed was removed since, Undo is refused with who removed it, and the step is set aside so that the next Undo goes to the one before (spec, user story 3, scenario 3). Redo is the same, the other way. The host's own Undo and Redo, by keys and in the Edit menu, go to the collaboration while the shared document shows; elsewhere they go to the account's history as before. The writes a collaboration makes to the document's file carry a flag, `collaborated`, with which the program and the in-page `Server` write the file and keep no command.
- **Rationale**: Peter's correction, "make the user undo his own steps only". The history of the program takes a file back whole and is refused once the file changed (`workspace/stores/history.ts`), which is right for one person and wrong for several: it would take back the guests' work with the host's. Keeping the steps of the collaboration apart leaves the host's Undo of every other document as it was (FR-020).
- **Consequence**: when the collaboration ends, its steps are no longer offered to Undo, the host's own included; what they did is in the file. Peter chose this on 2026-12-06, and FR-020 says so. In the showcase alone a write for a collaboration seals the steps before it too, since the history in the page takes the whole project back to a picture (plan.md).
- **Alternatives**: commands on the account's history with a participant (the program's Undo restores whole files); handing the host's steps back to the account's history at the end (the file has changed under them, so the program would refuse them anyway).

## R9. The tool's side of the contract

- **Decision**: `ToolHost` gets one part more, `collaborate` (`HostCollaborate` in `contract.ts`): an entry for the context menu (`offer(item)`, nothing where the page does not offer it, as in the shared view), what the others are doing (`presence(item)`: participants with pointer, selection, live objects and view, and whom this page follows), and what this page does (`report(item, …)`: its pointer, its selection, its view and a live object). The row of avatars and the pointers are drawn by a template of `src/common/tool/kit` that holds no state, which the Scribbles view places; following sets the view through the tool's own `setView`. The tool asks nothing else and knows nothing of the connection.
- **Rationale**: the architecture review's rule (Peter, 2026-12-06): a tool reaches the page through the contract alone. The pointers must be drawn in the coordinates of the drawing, which only the tool knows.

## R10. Avatars

- **Decision**: sixteen figures of animals drawn as simple icons (cat, dog, fox, owl, bear, rabbit, panda, koala, tiger, lion, penguin, frog, turtle, whale, bee, hedgehog), each in one of twelve colours of the palette that read in both themes (the Scribbles palette less ink and grey, plus four), as "Anonymous Fox" is in Mural. The host gives a figure and a colour to each participant when it joins, the first pair no other participant has, in an order drawn at the start of the collaboration.
- **Rationale**: FR-037. The figures are SVG of our own, in `src/common/img/`, so nothing is loaded from another site.

## R11. Settings and deployment

- **Decision**: the signalling relays, the STUN servers and a TURN server (address, name and credential) are settings of the person, in the Settings dialog under "Collaboration", kept as the other settings of a person are (in the browser in the showcase, in the account's settings in a real workspace), with the defaults of R1 and R2. A program deployed for others reads `ADP_COLLABORATE_RELAYS`, `ADP_COLLABORATE_STUN` and `ADP_COLLABORATE_TURN` (`workspace/deployment.ts`), which take the place of the defaults; the person's own settings still win. The shared view's address is the program's `ADP_PUBLIC_URL` where one is set, and otherwise the published page, `https://etalii.net/adp/experiment/hosting/collaborate/`, since a program on a person's computer cannot be reached by others.
- **Rationale**: FR-044. The shared view needs nothing of the program, so the published page serves the guests of every host.
- **Consequence**: a guest's page can be of another version than the host's. Every message carries the protocol's version; a guest of another version is told "This link was made by another version of ADP" and joins no further.

## R12. Testing without the public network

- **Decision**: the tests connect the pages through a signalling relay of their own, Trystero's `@trystero-p2p/ws-relay` strategy behind a WebSocket server the test starts (a dev dependency), set through the same setting as R11. The pages run in two contexts of one Chromium, whose WebRTC connects over the loopback with host candidates and no STUN. A unit test runs the protocol, the patches and Undo in Node without WebRTC, through a pair of in-memory channels. One test, run by hand and not in CI, joins through the public Nostr relays.
- **Rationale**: CI must not depend on public relays. The setting that replaces the relays is the one FR-044 needs anyway.

## R14. Where the parts live

- **Decision**: everything of a collaboration that is no drawing (the messages, the links, the patches and the steps, the avatars, the channel, the host's and the guest's sides) is under `src/storage/collaborate/`, and a page imports it through `storage/collaborate`, one of the modules of the storage a page may import (`checks.mjs`). What draws (the panel, the presence for the tools) is under `src/common/collaborate/`.
- **Rationale**: `checks.mjs` keeps every way of reaching a network or another tab inside the storage; Trystero opens WebSockets and data channels, and the guest's backend (R7) uses the same sides.

## R13. Security

- **Decision**: in addition to R4 and R5: the host never sends a guest anything but the shared document, the names and kinds of the breadcrumb, and the collaboration's messages (FR-045); a patch from a guest is checked as a Scribbles document is checked when read (spec 100, its schema), with a limit of 2 MB a message and of 200 patches a second per guest, and refused whole where any part fails; a guest that may only look has every patch, Undo and Redo refused at the host, whatever its page shows (FR-031); a text from a guest is drawn as text, never as markup; the guest's page keeps nothing in `localStorage` but its theme and its short name (FR-008, FR-036). The checks of `checks.mjs` get one more: nothing under `src/collaborate/` and `src/storage/backends/guest/` imports a store of the host.
