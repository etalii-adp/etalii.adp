# Quickstart: Markdown and HTML Documents in Plicea

How to see that the feature works. Windows steps are for PowerShell on Fractal, in `C:\git\adp\etalii.adp.ide.plicea`; full test runs go on the Mac mini, as the project's long runs do.

## Prerequisites

- A clone of `etalii.adp.ide.plicea` with etalii.adp's clone beside it, Node.js 22 or newer.
- `npm ci`, then `npm run check`.

## 1. The showcase

```powershell
npm run check
npm start
```

Open http://localhost:8080, then Atlas Platform:

1. Documentation › Onboarding guide opens in Rich text, formatted; Text shows Markdown. (FR-001 to FR-004)
2. Click in "Who to call", type a sentence, select two words, Ctrl+B. Text shows `**…**` around them; Ctrl+Z takes the bold back. (FR-007 to FR-011)
3. Documentation › Release notes opens in Designer, with its own colours; the script's text and the remote picture do not show; nothing is requested (browser tools, Network). Correct a word, then look at Text. (FR-013 to FR-023)
4. Add a Markdown document and an HTML document from the Toolbox and type in each at once. (FR-024)
5. Press Collaborate on the onboarding guide, open the link in a second browser, and type in one paragraph in both at once. (FR-034 to FR-041)

## 2. A real workspace

```powershell
npm run workspace
```

1. Open a clone of a project in the program, and copy a `README.md` and an `.html` file into a level's folder; both show in the hierarchy and open in their tools. (FR-025)
2. Change a word in each in the rich view; `git diff` shows the lines of that block or element alone. (FR-009, FR-020, SC-002)
3. The folder's `.adp` gained the entries once something else of the level was written, and the files hold no id. (FR-033)

## 3. The tests

```powershell
node test/unit/run.mjs text-documents
node test/e2e/markdown.mjs
node test/e2e/html.mjs
node test/e2e/text-collaborate.mjs
node test/e2e/text-harm.mjs
npm test
```

`npm test` as a whole goes on the Mac mini, or is left to the pull request's checks.
