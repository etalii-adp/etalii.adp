# Quickstart: Checking the Prompt Queue

What to run and see to know that the feature works. The file form is [contracts/prompt-queue-file.md](contracts/prompt-queue-file.md).

## In etalii.adp

```powershell
python .github/scripts/validate-examples.py
python .github/scripts/atd-grammar.py --check
```

Both pass; the first reads `definitions/designers/examples/next-for-the-agent.md` as a prompt queue, and fails on a copy of it with an entry in no known form.

## In Plicea

```powershell
npm run check
npx vitest run src/tools/adp/ai-prompt-queue
node test/e2e/table-look.mjs
node test/e2e/prompt-queue.mjs
```

Then, in the showcase (`npm run check`, then `npm start` and http://localhost:8080, Atlas Platform):

1. Open **AI › Prompts › Next for the agent**. It opens in the Designer view: title and fields at the top, then rows with a status icon, a type and a prompt, a line between each two rows.
2. Press **Add entry**. A Prepared row appears with the caret in its prompt; type two lines and a type.
3. Click one row, Shift-click another, right-click: the menu has Copy, Copy + Set state to "Processing", Set state, Add entry above and below, Move up and down, Delete.
4. Choose **Copy + Set state to "Processing"**, paste into a text field: the preamble and two numbered prompts under their types, nothing of the file's markup. Both rows show Processing; a toast says two prompts were copied.
4a. In the bar, add Filter › Status is Prepared and Filter › Type is Fix: only those rows show, the bar says how many of how many; Ctrl+A and Copy copy only them. Remove a condition with its cross; close and open the queue: the filter is still there.
5. Press Ctrl+Z: both rows are as before. Ctrl+Y: Processing again.
6. Press **Text**: the Markdown of the contract, the changed entries as written. Press **Designer** to return.
7. In a real workspace, make the same changes and run `git diff`: only the lines of the changed entries differ.
8. As a person new to Plicea, do steps 1 to 4 without reading this page: no error, under a minute (SC-005).

## In the catalogue

- The Notion "Tools" database has a row "Prompt queue", Kind Designer, with the description, and Plicea's column set.
- After the refresh's pull request merged, akmeon.net's tool catalogue lists the Prompt queue under Plicea with the same description.
