# Quickstart: Collaborate on a Scribbles Canvas

How to see the feature work, by hand and by the tests. Run from `hosts/_experiments/hosted/` after `npm ci`. Commands for Peter on Fractal are in PowerShell, from `C:\git\adp\etalii.adp\hosts\_experiments\hosted`.

## By the tests

```powershell
npm run check
npm run test:unit
node test/e2e/collaborate.mjs
```

`test/e2e/collaborate.mjs` starts a signalling relay of its own on the loopback (research R12), opens the showcase as the host in one browser context and the link in two others, and goes through the scenarios below. It needs no network.

## By hand, in the showcase

1. `npm run build` then `npm start`, and open `http://localhost:8080/`. Open the Atlas Platform example and one of its Scribbles documents.
2. Right-click the canvas, choose **Collaborate**, keep your name and the hour, choose **Start**. Copy the link.
3. Open the link in a second browser (or a private window), give a short name, choose **Join**. Within five seconds the drawing shows, with your first window's pointer moving over it.
4. Draw in each window and watch the other: strokes grow while drawn, shapes land, texts are typed; each selection shows as a frame in its participant's colour.
5. In the guest window draw a stroke while the host moves a shape, then press Ctrl+Z in the guest window: only the stroke goes. Ctrl+Y brings it back.
6. Click the host's avatar at the bottom of the guest's canvas, then pan and zoom in the host window: the guest follows. Scroll in the guest window: following stops.
7. In the host's panel set the guest to **Can look**: the guest's Toolbox shows its ways as not available, and Ctrl+Z says the guest can only look. Choose **Add link**, then **Disconnect** for the guest: the guest sees that the host ended its part and cannot rejoin by its link, but can by the new one. **Stop collaborating** ends it for all; both links then say the collaboration ended.

## Across networks

The same steps, with the guest on another network (a phone on mobile data, a laptop at home while the host is at work). Without a TURN server some networks allow no direct connection; then both sides say so in words, and setting a TURN server under **Settings… → Collaboration** makes it work.

## In a real workspace

`npm run workspace`, open a project with a Scribbles document, and repeat 2 to 7. After each gesture the document's `.adp` file holds it (`git diff` names only that file), and the account's Undo of every other document is as it was.

## What a new person meets

Count the actions from the canvas to a running collaboration (at most three: Collaborate, Start, Copy link) and from opening a link to drawing (at most two: a name, Join), and note every word, wait or error on the way (SC-001; the project's onboarding rule for host testing).
