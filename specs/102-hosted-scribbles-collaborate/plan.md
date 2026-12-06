# Implementation Plan: Collaborate, Drawing Together on One Scribbles Canvas of the Solution IDE Concept

**Branch**: `claude/project-thread-s77y6w` (the cloud session's harness names it; in place of `features/102-hosted-scribbles-collaborate`) | **Date**: 2026-12-06 | **Spec**: [hosted-scribbles-collaborate.spec.md](hosted-scribbles-collaborate.spec.md)

**Input**: the specification, approved by Peter on 2026-12-06 (decision card, "Approve as written"), with his two corrections of that morning: each participant undoes their own steps, and there is no server of ADP's own.

## Summary

The host's page is the one place where the shared drawing is changed. Guests open a static page, the shared view, that is the IDE's own shell on a storage of one document; every write there becomes a patch sent to the host, and every patch the host carries out is sent to everyone. The pages find each other through public Nostr relays with Trystero, connect directly with WebRTC through public STUN, and use a TURN server only where one is set. Everything secret is in the link after `#`. Undo is kept per participant by the collaboration at the host, and takes back what the step changed and nothing another participant changed since.

It is delivered in five pull requests, each leaving the concept working.

## Technical Context

- **Language**: TypeScript, as the concept; Preact templates; WebRTC and WebCrypto of the browser.
- **Dependencies**: `trystero` 0.27 (MIT; with `@trystero-p2p/core`, `@trystero-p2p/nostr` and `@noble/secp256k1`), bundled into the pages by esbuild. Dev: `@trystero-p2p/ws-relay` for the tests' signalling relay (research R12).
- **Where it lives**: `hosts/_experiments/hosted/` in etalii.adp; the published shared view at `https://etalii.net/adp/experiment/hosting/collaborate/`, which etalii.adp.site's `deploy` already copies with the rest of `dist/` (no change there).
- **What changes in the concept**:
  - `src/storage/collaborate/` (new; research R14): `protocol.ts` (the messages and their checks, [contracts/protocol.md](contracts/protocol.md)), `link.ts` (making and reading links), `patch.ts` (patches of a Scribbles document, and the steps of Undo, data-model), `channel.ts` (Trystero: the room, the actions, the settings of R11), `host.ts` (the collaboration at the host), `guest.ts` (the guest's side), `avatars.ts`; `src/storage/disk/scribbles.ts`: an object from its line alone.
  - `src/common/collaborate/` (new): `panel.tsx` (the Collaborate panel), `presence.ts` (`HostCollaborate` for both pages).
  - `src/common/tool/contract.ts`: `HostCollaborate` ([contracts/tool-contract.md](contracts/tool-contract.md)); `src/common/tool/kit.ts` and a template: `PresenceRow`, the pointers; `src/common/ide/tool-host.ts` provides it.
  - `src/tools/adp/knowledge-scribbles/tools-view.ts(x)`: the menu entry, the reports, the drawing of presence, following; nothing of the connection.
  - `src/common/ide/tools/shared.ts` (`edit`, `editSeveral`): a write of a shared document goes to the collaboration; `src/common/ide/titlebar.ts` and `keys.ts`: Undo and Redo of a shared document go to it.
  - `src/storage/contract/adp/storage/v1/content.proto`: `bool collaborated = 8` on `WriteContentRequest`; the in-page `Server` (`backends/common/server/content.ts`) and the program (`workspace/stores/content.ts`) write and keep no command for it.
  - `src/storage/backends/guest/` (new): the guest's storage (research R7); `src/storage/backends/index.ts` names it.
  - `src/collaborate/` (new): `index.html`, `main.ts`, the join page and the page of a link that is not valid or has ended; `src/common/ide/portal.ts`: `guest`; the shell: what a guest portal leaves out (Explorer, menus, panels but Toolbox and Properties), the breadcrumb that leads nowhere, the settings menu of the theme, the narrow layout.
  - The Settings dialog: a section "Collaboration" (R11); `workspace/deployment.ts`: `ADP_COLLABORATE_RELAYS`, `ADP_COLLABORATE_STUN`, `ADP_COLLABORATE_TURN`; the program hands them to the page as it hands the rest.
  - `src/common/img/`: sixteen figures (R10).
  - `build.mjs`: the page `collaborate`; `checks.mjs`: nothing under `src/collaborate/` or `backends/guest/` imports a store of the host.
  - `test/unit/`: protocol, link, patch and Undo, guest backend, host's checks; `test/e2e/collaborate.mjs` (new) with `test/support/relay.mjs`; `package.json`: the test in `test:e2e`.
  - `README.md`, `architecture.md`: the collaboration, its parts and the messages.
- **What does not change**: the form of a Scribbles document and its file; every other tool; the account's history for everything that is not a shared document; the program's trust of hosts and origins (a guest never talks to the program).
- **Tests**: written first and seen failing, as in spec 096 (its research R20). `npm run check`, `npm run test:unit` and `node test/e2e/collaborate.mjs` in the cloud; the full suite runs on Peter's Mac mini or on Fractal, and the Build workflow runs it on Linux.
- **Target platform**: the browsers the concept supports; WebRTC data channels in Chromium, Firefox and Safari.
- **Performance**: a change at the others within 0.5 s on one network and 1 s across networks; pointers at 30 a second (SC-003); a guest has a drawing of five thousand objects within ten seconds (edge cases).
- **Constraints**: no server of ADP's own (FR-040); nothing secret in what a browser sends to a server (R4); nothing of the host's but the document and the breadcrumb (FR-045); a tool reaches the page through the contract alone.
- **Unknowns**: none left open; [research.md](research.md) has what was decided.

## Constitution Check

| etalii.adp principle | How this feature meets it |
| --- | --- |
| I. One source of truth | The messages are one contract, [contracts/protocol.md](contracts/protocol.md), and `protocol.ts` is checked against it by a unit test. No ADP specification is changed. |
| II. Implementable from the document alone | The contracts give every message, field and rule; data-model.md gives Undo property by property. |
| III. Precise normative language | The contracts use the RFC 2119 key words. |
| IV. Versioned specifications | The protocol has its version in every message and in the link. |
| V. Simplicity | The guest's page is the shell there is on a storage of one document; one dependency, for what WebRTC cannot do alone. |
| VI. No JetBrains Rider warnings in C# | No C# is written. |

The concept's own rules are held: a tool reaches the page through `contract.ts` alone (the architecture review); a template holds no state; a tool has no bar of its own; a page imports only the storage's modules.

No gate is failed.

## Amendment proposed, and taken

FR-020 said that when a collaboration ends "the host's own steps stay" offered to Undo. The program's history takes a file back whole and refuses once the file changed, so after a collaboration none of its steps could be taken back that way (research R8). Peter chose on 2026-12-06 that when the collaboration ends its steps, the host's included, are no longer offered to Undo; FR-020 says so now.

One limit of the showcase alone: the history in the page takes the whole project back to a picture, which would take a shared document back with it, so a write for a collaboration there seals the steps before it, as a commit does. In a real workspace the history keeps a journal per file, and the host's Undo of every other document stays as it was.

## Project Structure

```text
hosts/_experiments/hosted/
├── src/storage/collaborate/  protocol, link, patch, channel, host, guest, avatars
├── src/common/collaborate/   panel, presence
├── src/common/tool/          contract.ts (HostCollaborate), kit (PresenceRow)
├── src/common/ide/           tool-host.ts, tools/shared.ts, titlebar.ts, keys.ts, portal.ts, shell
├── src/tools/adp/knowledge-scribbles/  tools-view.ts(x)
├── src/storage/backends/guest/         the guest's storage
├── src/storage/contract/…/content.proto  collaborated
├── src/collaborate/          the shared view's page
├── workspace/                deployment.ts, stores/content.ts
└── test/                     unit/, e2e/collaborate.mjs, support/relay.mjs
```

## Pull requests

1. **The collaboration without pages**: Trystero, `protocol.ts`, `link.ts`, `patch.ts` with Undo, `channel.ts`, `avatars.ts`, the `collaborated` write; unit tests (US3's rules, FR-021, FR-025, FR-047).
2. **The host**: `HostCollaborate`, the Collaborate panel, `host.ts`, writes and Undo of a shared document routed to it, the Scribbles view's entry, reports and presence (US1 host's half, US2, US3 at the host).
3. **The shared view**: the guest backend, `src/collaborate/`, the guest portal of the shell, the join and ended pages; `test/e2e/collaborate.mjs` from the first join to drawing together and Undo (US1, US2, US3, US6).
4. **The host's control and following**: access, disconnect, links, stop, away and back, following, the row of avatars (US4, US5, edge cases).
5. **Settings, deployment and the record**: the Settings section, the `ADP_COLLABORATE_*` variables, the README and architecture pages, the across-networks run and the new-user evaluation in `record.md`.
