# Contract: Faces Made for Every Tool (part A)

## Kind: a second ending

`ToolKind.also?: readonly string[]`: endings beside `stored` that a plain file of a level may have to be opened by the kind's tool and made an item of the kind. `arts-music-engraving` has `stored: '.ly'`, `also: ['.ily']`. The catalogue, the New menu and the wizard offer only `stored`; opening and "make an item of" accept both. A kind with `stored` as a list or `'@'` cannot have `also` (checks.mjs refuses it).

## ide-hierarchy: several files saved as one step

```ts
saveFiles(owner: Item, files: readonly { path: string; text: string; version: string }[]): Promise<readonly string[]>;
```

Saves every file over the version it was read as, as one command and one step of Undo; answers the new versions in the same order. Refused whole, with nothing written, where any file changed meanwhile (`conflict`) or cannot be written. Undo restores all of them; Redo writes all of them again. `saveFile` stays as it is.

## Service: files beside an item for checks

A tool's service check of an item may read files beside the item's level by path from that level's folder (as `ide-hierarchy.file` does on the page), and is run again when any file it read changes. The check says which files it read; the service watches those. A path that leaves the project is not read and answers a problem.
