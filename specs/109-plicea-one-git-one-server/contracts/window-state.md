# Contract: the window's state and the parts that show it

Feature: [plicea-one-git-one-server.spec.md](../plicea-one-git-one-server.spec.md) (FR-017 to FR-022), research R12 to R14. It is a contract inside the IDE page of etalii.adp.ide.plicea (`src/client/common/ide/`); the contract between the page and the tools is not changed by it.

## The state

1. What the window remembers (`State` of `state.ts`) **MUST** be read and changed through `state`, whose members are backed by signals. A member is changed by assigning it or by a function of `state.ts`; a list or a set is replaced, never changed in place.
2. Before `bindState()` has run, every read of `state` **MUST** throw "The window's state is read before the project is open." (FR-021).
3. Several changes of one action **MUST** be made inside `changes(() => …)` (a batch); what follows from them runs once, after it.
4. The window's state is handed to the storage by one effect of `state.ts`; no other code calls for it (FR-019).

## A part

1. A part is registered once, with `part(name, draw)`, by the module that draws it. The names are those of today: `explorer`, `editor`, `properties`, `status`, `title`, `problems`, `commit`, `git`, `agent`, and `marks` for the selection as the document area marks it.
2. `draw` **MUST** read everything it shows from `state` and from the stores of the storage while it runs, so that what it read is known. It is run again when something it read changed, once for a batch, and at no other time (FR-017).
3. `draw` **MUST NOT** change `state`. What a part works out of the state for itself is a computed value.
4. A part draws into its own element through Preact's `render`. A field that has the focus and was changed by the person since it got it keeps its text, its caret and its selection; it takes the state's value when the focus leaves (FR-020).
5. What a store of the storage holds is read through the store; a store's change notice counts as a change of what was read from it, so a part that asked for something that was not there is drawn when it arrives, and only that part.

## Code that changes the state

1. **MUST NOT** name a part, import `parts.ts` or call a function that draws (FR-018).
2. **MUST NOT** ask for the window's state to be kept.

## The tools

`host.window.redraw({ view, sheet })` of `src/client/common/tool/contract.ts` keeps its signature and its meaning: the document area draws the open tool's view again, the Properties its sheet. It is answered by a counter in the state that those two parts read (FR-022).

## What the checks refuse (FR-026)

- `repaint`, `repaintAll` or a part's name as a value outside `src/client/common/ide/parts.ts` and the modules that register a part.
- `keep(` outside `state.ts`.
- A write to `state` inside a function given to `part`.
