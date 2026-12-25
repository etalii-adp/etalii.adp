# Research: A New Project Wizard for Every Field of Work in Plicea

Each decision was checked against etalii.adp.ide.plicea `develop` at `fe6aa279` (25 December 2026).

## R1. What a field is

**Decision**: a field is a purpose of `PURPOSES` (`src/core/platform/kind.ts`), which Settings > Tools groups by. Each purpose gains the field it is of: itself, except `code`, `app` and `run`, which are of one field, software, and `parts` and `together`, which are of none. The wizard shows a field only when a loaded tool with a kind is of it.

**Rationale**: Peter chose this grouping for Settings on 2026-12-22, every tool already says its purpose (124 do), and a tool engineer who adds a purpose adds a field. Three groups about software would make software three fields of ten, which is what the spec turns away from.

**Alternatives considered**: a list of fields of the wizard's own (a second grouping to keep in step); domains such as "music" or "chemistry" as fields (a field per tool, and none for a person whose work spans several).

## R2. How a tool reaches the wizard

**Decision**: the catalogue makes a `WizardTool` of every loaded tool that has a kind a person can add and a `discovery`: its kind, name, sentence, keywords, field, icon, where it runs, whether it is usual for its field, and its small picture. Tools of the field of software are offered through the questions and recipes of today, and as tools only to be proposed.

**Rationale**: 106 tools say what they are for and are no libraries; today the wizard reaches the 24 that bring recipes and the 11 offered to think with. Everything needed is said by the tool already.

**Alternatives considered**: each tool writes a `disk/wizard.ts` (80 files of the same shape); the wizard reads Settings > Tools' rows (a page's view, not the catalogue).

## R3. What a project starts with

**Decision**: a kept tool is a recipe of one item, made by the catalogue as the recipes of the tools to think with are today: id `tool-<id>`, offered when the option `tool-<id>` is chosen, in an area named after its field, its item named by the tool's kind and made by the starter New uses (`src/core/service/common/starters.ts`, `newExampleFile`). The options `km-<id>` of today stay as other names for the same, so kept answers and walks still read. `CreateProjectRequest` does not change: a project of no software has no size and the options of its tools.

**Rationale**: one way of making an item, the request and the two-ways comparison of spec 125 stay, and the step Recipes shows a kept tool like any other recipe.

**Alternatives considered**: a new list of kinds in the request (a second way into a project, in every backend).

## R4. How a description becomes proposals

**Decision**: one pure function on the page, `proposalsOf(description, tools, choices)`. It cuts the description into words (lower case, letters and digits, a short list of words that say nothing left out, a plural or "-ing" ending taken off), and scores each tool: a keyword or a word of its name that is typed counts most, a keyword of several words that is typed whole counts more, a word of its sentence or its field counts little, and a word that many tools share counts for less by how many share it. A tool is proposed when a keyword or a word of its name fits, or two words of its sentence. The reason shown is the words that fit. The six best are shown, equal ones in the catalogue's order, so the same text gives the same answer. The choices of the detailed way (a language, a database) are matched the same way and lead to the field of software with that choice made.

**Rationale**: Peter's card. It runs anywhere, costs nothing, sends nothing, and can be tested with a table.

**Alternatives considered**: the agent (his card: not now); a search library with fuzzy matching (a dependency, and reasons a person cannot follow); matching in the service (a request per key, and a description that leaves the page, against FR-016).

## R5. The twenty descriptions

**Decision**: `test/unit/fixtures/wizard-descriptions.json` holds twenty descriptions, two from each of ten kinds of work, each with the tool a person of that work would choose. It is written and merged with the test before the function is written (part C's first commit), and the test asks for the tool among the first three in eighteen. A miss is mended in the tool's keywords.

**Rationale**: SC-003 measures guidance only when the descriptions are not fitted to the matching.

## R6. The questions for a person who is unsure

**Decision**: at most four questions, made of the catalogue: the first asks what the person wants to do and its answers are the fields' sentences (more than one may be chosen); each of at most three chosen fields then asks which of its tools' sentences comes closest, without the tools' names. Each can be passed. The answers are tools, shown as a proposal.

**Rationale**: the questions cannot name tools the wizard does not know, and a tool's own sentence is the plainest question about it. A new tool is asked about by itself.

**Alternatives considered**: a tree of questions written in the wizard (out of date with every tool).

## R7. A tool's picture

**Decision**: every tool has a picture in its `docs/` (1600 by 1000, 20 MB together), which the pages do not hold. `docs/screenshots/capture.mjs` writes a small one beside it (480 wide, WebP), the build copies the small ones to the pages, and the catalogue names it. A unit test holds that a tool with a picture has its small one. The page loads one when a tool is pointed at or focused.

**Alternatives considered**: the large pictures (20 MB in the pages); an image library in the build (a dependency for one resize the capture's browser does already).

## R8. What is usual for a field

**Decision**: `ToolDiscovery` gains an optional `usual: true`. A field that is chosen starts with its usual tools kept; a unit test holds that every field has one to four. For software, what is usual stays what a kind suggests.

**Rationale**: the spec's assumption, and the tool engineer knows best whether a tool is where people start.

## R9. The first step in the window

**Decision**: a field to type in at the top with "Help me choose" beside it, the fields as one grid, the examples under it with their field as a label. Choosing software shows its six kinds in a row under the fields; choosing another field shows its usual tools there. Proposals take the place of that row while a description is typed.

**Rationale**: one place of the step changes with what was chosen, so the step keeps its height (SC of spec 125, 511 pixels at 1280 by 800).

## R10. The detailed way

**Decision**: the steps are: what it is for; Tools (the tools of the chosen fields, kept or not, with the search of spec 125); Technology and Delivery and quality only when software is chosen; Recipes; Name and location; Repository. A question says the fields it is asked for.

## R11. What is remembered

**Decision**: the kept answers of spec 125 gain `fields`; their version goes to 2, and version 1 is read as software with its kind. The last project remembers its fields, which are chosen when the wizard opens. The description and the answers to the questions are page state only.

## R12. Where a tool runs

**Decision**: the catalogue says for each tool whether it runs where it is asked (`runsOn` against the backend's place, as Settings > Tools does). A tool that does not is shown with "Runs in the program on your own computer", is not kept, and is proposed last.

## R13. The walks that change

The nine walks of the wizard choose a kind on the first step (`[data-size]`); they choose software first, through one helper. The walks of the examples and of the empty project stay as they are.
