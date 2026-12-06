# Record: what was built, run and found

What tasks T027 and T028 of [tasks.md](tasks.md) ask to be noted. Every path is from `hosts/_experiments/hosted/` unless it starts with `specs/`.

## 1. The pull requests

| Phase | Pull request | What it brought |
| --- | --- | --- |
| 1 | 1028 | The parts of a collaboration in the storage: link, protocol, patches and steps, avatars, channel, host and guest |
| 2 | 1029 | The host: "Collaborate…" on the canvas, the panel, edits and Undo routed through the collaboration, presence on the canvas |
| 3 | 1030 | The shared view (`src/collaborate/`) and its guest backend; `test/e2e/collaborate.mjs` and `test/safety/collaborate-guest.mjs` |
| 4 | 1031 | The host's controls: access per guest, Disconnect, Add link, End link; look-only guests; stopping on closing; ten guests |
| 5 | 1032 | The Settings dialog's "Collaboration" section, `ADP_COLLABORATE_RELAYS`, `ADP_COLLABORATE_STUN`, `ADP_COLLABORATE_TURN`, the documents |
| | 1033 | T001 to T026 ticked; the theme button kept in a narrow shared view |

1029 to 1032 were merged before every check had finished; each check of each of them finished green afterwards.

## 2. Across real networks (T027)

Run on 6 December 2026 on Fractal (Windows 11 Pro 10.0.26300, Node.js 26.3.0) against the published page `https://etalii.net/adp/experiment/hosting/`, deployed at 11:43 UTC with everything up to 1033, through the public Nostr relays and the default STUN servers, with no setting changed. Host and guest were two browser contexts of one Chromium on that machine, so the connection crossed the public relays but not two networks.

| What | Seen |
| --- | --- |
| Join to drawing | 0.83 s; the guest held the same objects as the host |
| A guest's stroke | shown at the host |
| A host's stroke | at the guest in 0.21 s |
| Ctrl+Z at the guest | its stroke gone at both sides within about 5 ms; the host's stroke stayed at both |
| Errors | none in the console or the page, at either side, through the run and a fifteen-minute hold |

The host was held open from 12:00 to 12:15 UTC for a guest on a phone on mobile data; none joined, so a guest on another network (SC-002) and a TURN server are not shown yet. SC-008 (nothing readable at the signalling services) rests on the design (research R1, R4: the room's name is the password of its handshakes, everything secret is after `#`) and was not recorded on the wire.

New-user evaluation: starting takes three actions from the canvas (right-click, "Collaborate…", "Start") and joining two (a name, "Join"), as SC-001 asks; `test/e2e/collaborate.mjs` walks both with no setting and no question on the way.

## 3. The full suite on Windows (T028)

On the same machine, at etalii.adp `ab3a55d2` (develop after 1036). Exit codes as the commands gave them.

| Command | Exit | Time | Notes |
| --- | --- | --- | --- |
| `npm ci` | 0 | 3 s | |
| `npm run check` | 0 | 15 s | |
| `npm test` | 1 | 494 s | Stopped at the unit tests: 868 passed, 39 failed, 3 skipped |
| `npm run test:merge` | 0 | 186 s | |
| `npm run test:workspace:1` | 1 | 176 s | `admin.mjs`: commit-list timing ("1 where 2 was expected", "within 2000 ms") |
| `npm run test:workspace:2` | 1 | 1001 s | maps, tables, scribbles (19/19), `collaborate-guest` and pages pass; `git.mjs` fails 10 of 16 on 1000 ms git-status windows |
| `npm run test:e2e` (`run.mjs`) | 1 | 433 s | 84 of 85 pass, "scribbles: collaborate … (spec 102)" among them; the one failure is the level of a key setting ("Project" where "Default" was expected) |
| `npm run test:looks` | 0 | 16 s | |
| `node test/e2e/collaborate.mjs` | 0 | 26 s | 15 of 15 |
| `node test/safety/collaborate-guest.mjs` | 0 | 12 s | 3 of 3 |

Of the 39 unit failures, 37 are "Unreachable: The storage does not answer." under load (the wire's 8 s timeout, eight files at once; `real-tools.test.ts` alone passes 11 of 11) and one a "socket hang up" in "one listener serves both portals". One fails every time on Windows: `real-workspaces.test.ts`, "a link of a project reads no folder of another user of the data folder", where `confinedLink` answers nothing for the test's POSIX paths; it came with the confinement of the architecture review (7ac5ee4c), not with this feature.

So every test of this feature passes on Windows and on Linux (CI), and SC-009 does not hold in full yet: the failures above are of other features and of timing on Windows, and are reported to their threads.
