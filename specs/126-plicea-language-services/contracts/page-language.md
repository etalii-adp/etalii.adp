# Contract: what the code editor asks of language services

`PagePart.language`, served by `ide-language`'s client; a page given none shows the editor as before.

```ts
interface PageLanguage {
  /* whether a file is served, and what its language service offers now */
  serves: (address: string) => { offers: readonly string[]; state: string; name: string } | undefined;
  /* the text of a file as it shows, at each change */
  shown: (item: Item, address: string, text: string) => void;
  hidden: (address: string) => void;
  /* the findings of a file as the Problems hold them, for the underlines */
  marks: (address: string) => readonly { line; column; endLine; endColumn; severity; message }[];
  describe: (address, line, column) => Promise<{ text: string } | undefined>;
  complete: (address, line, column) => Promise<{ items; more } | undefined>;
  definition: (address, line, column) => Promise<void>;   // opens it; Back returns
  uses: (address, line, column) => Promise<readonly Use[]>;
  rename: (address, line, column, to) => Promise<void>;
}
```

| Act | Key | Also |
| --- | --- | --- |
| Completion | Ctrl+Space, and while typing a name or the language's own characters | Enter or Tab puts it in as one step of the field's undo; Escape closes |
| Describe | the pointer resting 400 ms | Ctrl+Q |
| Go to Definition | Ctrl+B, Ctrl+click | context menu |
| Find Usages | Alt+F7 | context menu |
| Rename | Shift+F6 | context menu |
| Back | Ctrl+Alt+Left | |

- The editor asks nothing on a key's own turn: asks are made after the key was drawn, and an answer for an older text is dropped.
- Underlines are red for an error, yellow for a warning and grey for a remark, from the colours the Problems use.
- The state of the language of the shown file is in the status bar; choosing it shows the language's row: its state, version, memory, Restart, and what is missing with the way to the settings.
- Every key is listed in the keyboard settings (`keyScope`), and no menu item ends in an ellipsis.
