# Quickstart: checking the web pages of a real workspace

How to see that the feature works, end to end, once its tasks are done. Each scenario names the success criteria it shows. The commands are for PowerShell on Windows, in a clone of etalii.adp at `C:\git\adp\etalii.adp`; on macOS and Linux only the paths differ. The form of the files and their errors are in [contracts/web-page-files.md](contracts/web-page-files.md).

## What is needed

- Node.js 22 or newer, and git 2.38 or newer, on the `PATH`.
- A clone of etalii.adp.

```powershell
cd C:\git\adp\etalii.adp\hosts\_experiments\hosted
npm ci
npm run check
```

## 1. Each example page is its three files (SC-002)

```powershell
node test/unit/run.mjs page-file
```

It reads the `.adp`, `page.html` and `page.css` of each of the six example pages into the page's document and writes them again as the same bytes, finds every section of `page.html` with its line of the `.adp`, and finds no line in either file that says it is a stored form.

By hand: open `examples\atlas-platform\portal\pages\home\page.html` in a browser. It shows the header, the hero, the cards and the footer of "Home". The folder holds `.adp`, `page.html` and `page.css`, and no `page.ded`.

## 2. A page of a clone opens as the page, as in the showcase (SC-001)

```powershell
node test/e2e/pages.mjs "opens"
node test/e2e/page-look.mjs
```

- The first starts the program on a clone of the Atlas Platform example, opens each of the six pages, and finds the sections the showcase shows, in their order, at Desktop, Tablet and Phone; a section that is clicked shows in the Properties, and a section that is a component of the project opens it on a double click.
- The second holds the look of the pages to its record, in the light and in the dark theme and at the three widths.

By hand: `npm run workspace -- examples/atlas-platform`, sign in, and open "Home" under "Portal", "Pages". It opens as the page, and not as text. Choose Tablet and Phone at the right of the breadcrumbs, and click the hero.

## 3. Nothing changes a page (SC-003)

```powershell
node test/e2e/pages.mjs "nothing changes"
```

It opens every page, clicks every section, chooses every width, and then asks git: no file of the project changed. The Toolbox offers nothing for a page, the fields of a section in the Properties are locked, and the reason reads "A web page is shown here, and not changed."

## 4. The page follows its files (SC-004)

```powershell
node test/e2e/pages.mjs "follows"
```

It changes the heading of the hero in `page.html`, and then a colour in `page.css`, on disk while "Home" is open, ten times each, and measures how long the page takes to show the change. The page never shows empty in between.

By hand, with "Home" open in the IDE: open `examples\atlas-platform\portal\pages\home\page.html` in an editor, change "Is the power on in your street?" and save. The heading of the hero changes within two seconds. This puts the file back:

```powershell
git checkout -- examples/atlas-platform/portal/pages/home/page.html
```

## 5. Nothing of a page runs, sends or loads (SC-005)

```powershell
node test/e2e/pages.mjs "runs nothing"
```

It opens a page whose `page.html` holds a script, a frame, a form, a link, a picture from the network and a handler of a click, and whose `page.css` imports a style sheet and names a picture from the network. The test counts the requests of the browser and the scripts that ran, and finds none; the page shows its sections without them, and nothing of the IDE around the page has changed its look.

## 6. A page that cannot be shown is an error (SC-006)

```powershell
node test/unit/run.mjs real-page
node test/e2e/pages.mjs "error"
```

- The first breaks each file of a page in each way of the contract's section 7 and finds the error with its words, no document for the page, and the error gone when the file is repaired.
- The second cuts `page.html` of "Home" short on disk: the page's row is in the error panel within two seconds, the page tool says it cannot read the file, "Open as Text" opens it, and the page shows again within two seconds of its repair.

## 7. Everything else is as it was (SC-007)

```powershell
npm run check
npm test
```

Both end without a failure, on Linux in the Build workflow and on Windows on Peter's computer. The walk through the showcase differs from its record for the six pages alone.
