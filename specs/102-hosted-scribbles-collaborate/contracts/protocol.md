# Contract: The Messages of a Collaboration

Version `1`. The messages travel as Trystero actions over the WebRTC data channels between a guest and the host (research R1, R3), JSON, at most 2 MB each. Every message **MUST** carry `v: 1` and its type as `t`, which the tables below give with the other fields; a receiver **MUST** check every message against its schema (`src/common/collaborate/protocol.ts`) before it does anything with it, and **MUST** drop one that fails, counting it. A guest **MUST** take messages from the host's peer alone (its key is in the link) and **MUST NOT** answer any other peer. The host **MUST** take from a guest only the messages marked "guest → host" below, and from a guest that has not been welcomed only `join`.

## The link

`<page>#v1.<room>.<link>.<hostkey>`, each part base64url: `room` 16 bytes, `link` 16 bytes, `hostkey` the host's public key as Trystero names its identity. `<page>` is the shared view (research R11). Nothing after `#` is sent to any server by a browser.

## Guest → host

| `t` | Fields | The host |
| --- | --- | --- |
| `join` | `link`, `name` | checks the link (data-model, Link), answers `welcome` or `refused` |
| `patch` | `id` (the guest's own counter), `patch` (data-model, Patch: `set` as the lines a file holds the objects in, `remove`, `label`), `doc` (the document it changes, in a shared hierarchy) | refuses it where the guest may only look, or a part fails the check of a Scribbles document; otherwise carries it out as a step of the guest, writes the file, and sends `patched` to all |
| `undo`, `redo` | `doc` (the document whose step it takes back, in a shared hierarchy) | carries out the guest's own Undo or Redo (data-model, Step), sends `patched` to all, or `refused` with the reason to the guest |
| `presence` | `pointer`, `selection`, `view`, `live`, `follows`, `doc` (any of them; `live` is the object under way as the line a file holds it in; `doc` the document the guest shows, in a shared hierarchy) | sends `presence` with the guest's id to the others; at most 30 a second are taken |
| `again` | | sends `welcome` again (the guest missed a `seq`) |
| `leave` | | removes the guest, sends `roster` |

## Host → guest

| `t` | Fields | The guest |
| --- | --- | --- |
| `welcome` | `you`, `participants`, `document` (the text of the document's file; empty in a shared hierarchy), `trail`, `seq`, `undo`, `redo` (data-model, Welcome), `items` (the shared hierarchy, where one is shared) | seeds its world and shows the drawing, or the hierarchy |
| `refused` | `code` (`link`, `version`, `full`, `look`, `undo`, `check`), `message` | says the message in words; after `link`, `version` or `full` it joins no further |
| `patched` | `seq`, `by`, `patch`, `of` (the guest's `id` where it was its own), `undo`, `redo` (the guest's own labels), `doc` (the document it changed, in a shared hierarchy) | applies the patch; a skipped `seq` asks `again` |
| `presence` | `by`, `pointer`, `selection`, `view`, `live`, `follows`, `doc` (the guest's `presence`, any of them) | draws the pointer, the selection, the live object; follows the view where it follows `by` |
| `roster` | `participants` (every participant: data-model, Participant, without `link`) | redraws the row and the pointers |
| `access` | `access` | the guest's own access changed (FR-031) |
| `trail` | `trail` (the breadcrumb) | the document was renamed or moved |
| `items` | `items` (the shared hierarchy, as it is now) | shows the items that were added, renamed or moved, and closes and forgets the ones that are gone |
| `document` | `doc`, `document` (the text a guest is welcomed with, of one document of a shared hierarchy), `undo`, `redo` | holds the document, from the `seq` it last had on |
| `tools` | `tools` (the version of the tool the host's project makes the documents of each shared kind with: each a kind and a version) | leaves, says in words which tool differs, forgets the drawing and joins no further where its page has another version of one of them |
| `ended` | `why` (`stopped`, `disconnected`, `deleted`, `unreadable`, `away`) | says why in words, forgets the drawing (FR-013), and joins no further |

## A shared hierarchy

Collaborate on an area or a group shares a hierarchy (Peter, 2026-12-07): the area or group, the canvas of each area and group under it, and every item under it whose tool collaborates, with the items above each of them that lead to it. `items` lists them, each with its `id`, the id of its `parent` (empty for the first), its `name`, `kind`, `icon` and `colour`, and `open`: false for an item a guest sees and cannot open, as one above the area or group that is shared. The host **MUST** send `items` again whenever an item under the shared one is added, removed, renamed or moved, and a `document` for each one a guest does not hold yet, after the `items` that names it; a `patch`, `undo`, `redo` or `presence` that names a document that is not shared is dropped. `seq` counts the changes of every document of the hierarchy together, and a `document` holds the changes up to the `seq` of the last `patched` before it.

## What a guest looks at

Some of what a document shows is no part of it: the history of a repository, the last analysis of a solution, the pages of a PDF file (Peter, 2026-12-24). A guest asks the host for it, with one more message each way:

| `t` | Fields | Goes |
| --- | --- | --- |
| `ask` | `id` (the guest's own counter), `name` (`bytes` for the bytes of a file the document names, `tool` for the tool of the document, else the call of a tool: the tool's type, a slash and the call's name), `args` (its arguments, as JSON), `doc` (the document it is asked of, in a shared hierarchy) | from a guest to the host |
| `answer` | `id` (that of the `ask`), `part`, `parts` (which part of the answer this is, and how many there are, since a message is at most 2 MB), `text` (the part), `wrong` (why there is no answer, in words, in place of one) | from the host to that guest alone |

The host **MUST** answer only what is asked of a document it shares with the guest: a call that the tool says guests may look at, of the tool of the item or of one that was added to it, the bytes of a file that the document names as it is now, up to 8 MB, and the tool of the document where Plicea does not come with it. It **MUST** refuse every other `ask`, and an `ask` **MUST NOT** change anything at the host. In `items`, an item names the tools that were added to it as `tools`, so that the guest's page shows the ways they add. A host of an earlier version drops an `ask`, as it drops any message it does not know, so the version of the protocol stays `1`.

### A tool the guest does not have

A document of a tool that Plicea does not come with, as one made with the Tool builder, is shown by the host's own tool, which runs in the guest's browser (Peter, 2026-12-28). A guest's page that has no tool for a kind that is shared **MUST** ask the person first, naming the kind and the version the host said in `tools`, and saying that the code of the tool will run in their browser and can reach what Plicea keeps there. Before the person agrees, the page **MUST NOT** ask for the tool nor run any of it. After a yes it asks for `tool`, and the host answers with a list, as JSON, of the packages of the tool and of the tools it needs that Plicea does not come with: what `tool.json` says of each as `package`, and the text of its code for the pages, its code for the service and its styles as `files`, by their names. The page then asks `again`. A tool that Plicea comes with **MUST NOT** be replaced by one the host sends. After a no, one shared document is not shown, and a shared hierarchy is shown without the items of the tool. An item of such a tool that is added to a shared hierarchy after the guest joined is not shown until the guest opens the link again.

A guest **MUST NOT** be offered a change of a document whose tool shares it to be looked at only, as a Spec Kit project, and the host **MUST** refuse a `patch` of one with `look`. Of the plain files under a shared area or group the host **MUST NOT** share one that git ignores, one that is hidden or in a hidden folder, or one that holds a key by its name.

## The findings of the checks

What the checks of the host's project find in a shared document is told to every guest (spec 124, FR-021), so that a guest's Problems list what the host's do. One more message goes from the host to a guest:

| `t` | Fields | The guest |
| --- | --- | --- |
| `findings` | `findings` (at most 500, each an item, a severity of `error`, `warning` or `info`, and a message, with the file, line, column, code and who found it (`by`, at most 64 characters) where it has them), `checks` (each an item, a state of `off`, `waiting`, `checking`, `checked` or `failed`, the counts of errors and warnings, the missing packages, and what checked it) | shows them in place of the ones it was sent before; it checks nothing itself |

The host **MUST** send `findings` after each `welcome`, and to every guest again whenever what was found is another. It **MUST** name only the items a guest opens, and **MUST NOT** send a path of its computer or of its project: the file of a finding is named from the folder of the shared item it is in, and is left out where it is in no shared item; in a message, a path is told as the name of its file. A page of an earlier version drops the message, as it drops any it does not know, so the version of the protocol stays `1`.

## The versions of the tools

A project may run another version of a tool than the one Plicea comes with, and a document one version writes another may not read (Peter, 2026-12-20). The host **MUST** send `tools` to a guest before its `welcome`, and to every guest again whenever the version of one of them is another: it names each kind of document the collaboration shares whose tool's version the host's page knows, with that version. A guest whose page has another version of the tool of one of those kinds **MUST** show nothing of the collaboration: it sends `leave`, forgets what it held and says in words which tool differs and in which versions, as after `refused` with `version`. A guest whose page does not know its own version of a kind is not held to one, and a page that knows no `tools` drops the message as any it does not know.

## Timing

- A guest that hears nothing from the host for 10 seconds shows the host as away; the host that hears nothing from a guest for 10 seconds shows it as away and, after a minute, as gone (spec, edge cases).
- A guest that cannot reach any signalling relay, or connects to no host within 15 seconds, says so in words (FR-042) and keeps trying.
- A wrong `link` is answered after a delay that doubles with each wrong one of that guest key, from 0.5 s to 60 s (FR-025).
