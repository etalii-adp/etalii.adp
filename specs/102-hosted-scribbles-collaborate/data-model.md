# Data Model: Collaborate on a Scribbles Canvas

Nothing of a collaboration is kept in a file (FR-029, FR-039): every entity here lives in the pages while the collaboration runs, at the host unless said otherwise. The Scribbles document and its objects are spec 100's ([data-model.md](../100-hosted-scribbles/data-model.md)).

## Collaboration (host)

| Field | Type | Rule |
| --- | --- | --- |
| `room` | 128 random bits, base64url | the name and password of the Trystero room (research R4); the same in every link |
| `item` | the shared document's item id | one collaboration per document at a time (FR-004) |
| `startedAt` | time | |
| `links` | Link[] | at least one while it runs |
| `participants` | Participant[] | the host first; at most eleven (FR-035) |
| `seq` | number | counts the patches the host carried out; every patch sent carries it |
| `steps` | Step[] per participant | the steps of Undo and Redo (R8) |
| `refused` | per guest key: count, next time | slows wrong codes (FR-025) |
| `banned` | set of guest keys | disconnected guests (FR-032) |

States: `starting` (the room is being joined) → `running` → `ended`. A host away for more than a minute, the document deleted or unreadable, "Stop collaborating", closing the document, the tab or the window, or signing out end it. Ended is final: every link stops (FR-024).

## Link (host)

| Field | Type | Rule |
| --- | --- | --- |
| `code` | 128 random bits from `crypto.getRandomValues` | FR-021; in the link after `#` alone |
| `access` | `edit` \| `look` | chosen when made; default `edit` (FR-030) |
| `until` | time | made + 15 min, 1 h (default), 8 h or 24 h (FR-022) |
| `ended` | boolean | the host ended it (FR-023) |

A join is accepted when the code is one of `links`, the link is not ended, `until` is not past, the guest's key is not in `banned`, and the collaboration has room.

## Participant (host; a copy at every guest)

| Field | Type | Rule |
| --- | --- | --- |
| `id` | Trystero peer id | |
| `key` | the participant's public key | the host's is in the link |
| `name` | 1 to 20 characters, not only spaces | FR-036 |
| `avatar` | `{ figure, colour }` | sixteen figures, twelve colours; no two participants share a pair (FR-037) |
| `access` | `host` \| `edit` \| `look` | the host may change a guest's (FR-031) |
| `link` | the code it joined by | not sent to guests |
| `state` | `here` \| `away` \| `gone` | `away` while its connection is lost, `gone` after a minute |
| `pointer` | `{ x, y }` in drawing units, or none | while over the canvas (FR-014) |
| `selection` | object ids | FR-016 |
| `view` | `{ x, y, zoom }`: the middle of its view | for following alone (FR-029) |
| `live` | a Scribbles object, or none | a gesture under way (R6) |
| `follows` | a participant id, or none | FR-027 |

## Patch

| Field | Type | Rule |
| --- | --- | --- |
| `set` | Scribbles objects, whole | each checked as spec 100 checks an object of the file |
| `remove` | object ids | |
| `label` | text | what the Edit menu calls the step ("Stroke", "Move") |

Applied by replacing each object of `set` by id (adding it where it is new) and removing each id of `remove`; nothing else of the document changes.

A kind **MAY** say how an object of `set` that it receives is merged with the object of the same id that the host holds, where a guest changed it from a state the host no longer holds (amended for etalii.adp spec 107, FR-036: a block of a Markdown or HTML document carries the text it was changed from, `was`, and the host merges the guest's change with its own since then, so that no character either typed is lost). A kind that says nothing is applied as above, the object replaced whole. A merge **MUST** give an object that the host checks as it checks any object of `set`, and the step the host keeps holds the merged object as its `after`.

## Step (host)

| Field | Type | Rule |
| --- | --- | --- |
| `by` | participant id | |
| `label` | text | |
| `before` | per object id: the object, or absent | |
| `after` | per object id: the object, or absent | |
| `undone` | boolean | |

Undo of a step: for each object id, where `after` is absent (the step removed it), put `before` back unless the id is there again; where `before` is absent (the step added it), remove it; otherwise, for each property, set it to its value in `before` where the object's value now is its value in `after`. Refused when an object the step changed or added is gone and the step did not remove it; then the step is marked set aside, and the participant's next Undo goes to the step before. Redo is the same with `before` and `after` exchanged. A participant's new step drops that participant's undone steps. Each participant keeps at most fifty steps, as the program keeps fifty commands.

## Welcome (to a guest that joins)

The protocol's version, the guest's participant, every participant, the document (spec 100's form), the breadcrumb (from the root: name, kind, icon and colour of each item), `seq`, and the guest's Undo and Redo labels.

## Settings of collaboration (the person; R11)

| Setting | Default |
| --- | --- |
| `collaborate.relays` | Trystero's Nostr relays (its own list) |
| `collaborate.stun` | `stun:stun.l.google.com:19302`, `stun:stun.cloudflare.com:3478` |
| `collaborate.turn` | none; `{ urls, username, credential }` |
| `collaborate.page` | the program's `ADP_PUBLIC_URL` + `collaborate/`, or `https://etalii.net/adp/experiment/hosting/collaborate/` |

A program deployed for others sets the first three by `ADP_COLLABORATE_RELAYS`, `ADP_COLLABORATE_STUN` and `ADP_COLLABORATE_TURN`; a person's own settings win over them.

## In the guest's browser (FR-008, FR-013, FR-036)

`localStorage`: the theme and the last short name. Nothing else; the guest backend's world is in memory and goes with the page.
