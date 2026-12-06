# Contract: What a Tool Asks of a Collaboration

One part is added to `ToolHost` in `hosts/_experiments/hosted/src/common/tool/contract.ts` (research R9). It is types alone, like the rest of that file; the IDE page provides it from `src/common/collaborate/`, and the shared view provides it from the guest's side. Only the Scribbles tool uses it; another tool that never asks for it is unchanged.

```ts
/* a participant of a collaboration as a tool draws it */
export interface Collaborator {
  readonly id: string;
  readonly name: string;
  readonly figure: string;   // the avatar's figure, an icon name
  readonly colour: string;   // a colour of the palette, as a class name
  readonly me: boolean;
  readonly away: boolean;
  readonly looks: boolean;                // may only look
  readonly pointer?: Point;              // in the drawing's units
  readonly selection: readonly string[]; // object ids
  readonly live?: unknown;               // a document object under way, of the tool's own form
  readonly view?: { x: number; y: number; zoom: number };
  readonly follows?: string;             // whom this one follows
}

/* what the others are doing in the document an item shows, while it is shared */
export interface Presence {
  readonly others: readonly Collaborator[];
  readonly me: Collaborator;
  /* whom this page follows, and the view it is to take */
  readonly following?: { id: string; view?: { x: number; y: number; zoom: number } };
  /* true where this page may only look */
  readonly looks: boolean;
}

/* what a tool reports of what this page is doing; null takes a thing away */
export interface Doing {
  pointer?: Point | null;
  selection?: readonly string[];
  view?: { x: number; y: number; zoom: number };
  live?: unknown | null;
}

export interface HostCollaborate {
  /* the entry "Collaborate" for the context menu of a document's canvas; null where the page offers none */
  offer(item: Item): MenuEntry | null;
  /* what the others are doing; null where the document is not shared */
  presence(item: Item): Presence | null;
  /* what this page is doing; sent where the document is shared, and nothing otherwise */
  report(item: Item, what: Doing): void;
  /* follows a participant, or stops following */
  follow(item: Item, id: string | null): void;
  /* calls back whenever the presence of an item changes, and when it starts or stops being shared; answers how to stop */
  watch(item: Item, changed: () => void): () => void;
}
```

`ToolHost` gets `readonly collaborate: HostCollaborate`.

## What the tool does with it

- Its context menu adds `offer(item)` where it is not null, at the end, after a separator (FR-001).
- Its view draws, over the drawing, each other participant's `live` object faded in the participant's colour, a frame in that colour around each object of its `selection`, and its `pointer` with its name; and at the bottom the row of avatars, a template of `src/common/tool/kit` (`PresenceRow`) that holds no state (FR-014 to FR-016, FR-026, FR-028, FR-038).
- It reports its pointer while over the canvas (null when it leaves), its selection when it changes, its view after each pan and zoom, and its gesture under way (FR-014, FR-015).
- Where `following` is given, it takes that view; a pan or a zoom of its own calls `follow(item, null)` first (FR-027).
- Where `looks` is true, it offers nothing that changes the drawing (FR-009); the page refuses such a change anyway (FR-031).

The tool's writes are unchanged: it changes its document through `documents.editor` and `documents.edit` as before. The page sends them on where the document is shared.
