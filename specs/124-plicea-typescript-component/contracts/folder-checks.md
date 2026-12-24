# Contract: checks of an item that is a folder

`service/service.ts` of a tool whose kind is kept as a folder may say `folderChecks`:

```ts
type FolderChecks = (folder: {
  /* every file under the item, by its path from its folder; folders git ignores are left out */
  files: () => Promise<readonly string[]>;
  /* a file as text by its path from the item's folder, `..` allowed, or what kind of thing is there */
  read: (path: string) => Promise<string | 'folder' | undefined>;
  settings: Readonly<Record<string, unknown>>;
  worker: ToolWorkers;
  signal: AbortSignal;
}) => Promise<{
  findings: readonly FolderFinding[];
  state: { errors: number; warnings: number; missing?: readonly string[]; by?: string } | 'off';
}>;
```

- `read` answers undefined for what is outside the project's folders, too large or no text. It does reach folders git ignores, as `node_modules`.
- The service runs it once the project was read, and again 150 ms after the last change of a file it listed or read, of a file added or taken away under the item, or of a setting. `signal` says that a newer run replaces it.
- It is run in the background and holds up neither opening a project nor an answer.
- Its findings replace all it said before. They stand beside those of `checks` of the files themselves.
- A failure is one warning of the item, as with `checks`.
- Watching: files in `node_modules` are not watched one by one; a finished installation or build of the item asks for a new run.

Pages read the state with `host.problems.checked(item)` and are told of a change as of every change of the Problems.
