# Contract: The Messages of a Collaboration

Version `1`. The messages travel as Trystero actions over the WebRTC data channels between a guest and the host (research R1, R3), JSON, at most 2 MB each. Every message **MUST** carry `v: 1` and its type as `t`, which the tables below give with the other fields; a receiver **MUST** check every message against its schema (`src/common/collaborate/protocol.ts`) before it does anything with it, and **MUST** drop one that fails, counting it. A guest **MUST** take messages from the host's peer alone (its key is in the link) and **MUST NOT** answer any other peer. The host **MUST** take from a guest only the messages marked "guest → host" below, and from a guest that has not been welcomed only `join`.

## The link

`<page>#v1.<room>.<link>.<hostkey>`, each part base64url: `room` 16 bytes, `link` 16 bytes, `hostkey` the host's public key as Trystero names its identity. `<page>` is the shared view (research R11). Nothing after `#` is sent to any server by a browser.

## Guest → host

| `t` | Fields | The host |
| --- | --- | --- |
| `join` | `link`, `name` | checks the link (data-model, Link), answers `welcome` or `refused` |
| `patch` | `id` (the guest's own counter), `patch` (data-model, Patch: `set` as the lines a file holds the objects in, `remove`, `label`) | refuses it where the guest may only look, or a part fails the check of a Scribbles document; otherwise carries it out as a step of the guest, writes the file, and sends `patched` to all |
| `undo`, `redo` | | carries out the guest's own Undo or Redo (data-model, Step), sends `patched` to all, or `refused` with the reason to the guest |
| `presence` | `pointer`, `selection`, `view`, `live`, `follows` (any of them; `live` is the object under way as the line a file holds it in) | sends `presence` with the guest's id to the others; at most 30 a second are taken |
| `again` | | sends `welcome` again (the guest missed a `seq`) |
| `leave` | | removes the guest, sends `roster` |

## Host → guest

| `t` | Fields | The guest |
| --- | --- | --- |
| `welcome` | `you`, `participants`, `document` (the text of the document's file), `trail`, `seq`, `undo`, `redo` (data-model, Welcome) | seeds its world and shows the drawing |
| `refused` | `code` (`link`, `version`, `full`, `look`, `undo`, `check`), `message` | says the message in words; after `link`, `version` or `full` it joins no further |
| `patched` | `seq`, `by`, `patch`, `of` (the guest's `id` where it was its own), `undo`, `redo` (the guest's own labels) | applies the patch; a skipped `seq` asks `again` |
| `presence` | `by`, `pointer`, `selection`, `view`, `live`, `follows` (the guest's `presence`, any of them) | draws the pointer, the selection, the live object; follows the view where it follows `by` |
| `roster` | `participants` (every participant: data-model, Participant, without `link`) | redraws the row and the pointers |
| `access` | `access` | the guest's own access changed (FR-031) |
| `trail` | `trail` (the breadcrumb) | the document was renamed or moved |
| `ended` | `why` (`stopped`, `disconnected`, `deleted`, `unreadable`, `away`) | says why in words, forgets the drawing (FR-013), and joins no further |

## Timing

- A guest that hears nothing from the host for 10 seconds shows the host as away; the host that hears nothing from a guest for 10 seconds shows it as away and, after a minute, as gone (spec, edge cases).
- A guest that cannot reach any signalling relay, or connects to no host within 15 seconds, says so in words (FR-042) and keeps trying.
- A wrong `link` is answered after a delay that doubles with each wrong one of that guest key, from 0.5 s to 60 s (FR-025).
