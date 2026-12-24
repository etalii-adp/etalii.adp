# Research: A Quicker New Project Wizard in Plicea

Read and measured in etalii.adp.ide.plicea `develop` at `392c39c`, built in a cloud container and walked on a window of 1280 by 800.

## R1. How the short way and the detailed way stay the same

- **Decision**: The answers are one value that is complete as soon as a kind of solution, an example or an empty project is chosen: the usual choices are in it, no recipe is put aside, the branch is `main` or the remembered one, the remote is none or the remembered one. One function makes the request of the storage from that value. Create Project on any step calls it; a step only changes the value.
- **Rationale**: FR-004 and SC-007 then hold by construction, and are checked by one walk that compares the two requests and the two projects for every kind and example.
- **Alternatives considered**: Having the service fill in what was not asked: two places would know what is usual, and the summary of FR-021 could not be shown before the project is made.

## R2. One rule for a name

- **Decision**: `projectName`, which today lives in `src/core/service/common/wizard-plan.ts`, moves to `src/core/storage/rules.ts`, which the page and the service both read already. The page says its three refusals while the name is typed; the service keeps refusing with the same function.
- **Rationale**: FR-022 asks for the same judgement one press earlier. A second copy in the page would drift.
- **Alternatives considered**: Asking the storage on every key: slower, and the rule needs nothing the page does not have, since the list of projects is loaded.

## R3. An empty project

- **Decision**: `CreateProjectRequest` gets `bool empty = 10`. With it the kind, the choices, the recipes and the example say nothing, and a request that names any of them beside it is refused. The project is the solution alone: no area, no item and no brief, since the wizard was told nothing.
- **Rationale**: The service refuses a project of no kind today ("Choose what kind of solution it is"), so the page cannot do this alone. A flag says what is meant; an absent kind would not tell an empty project from a mistake.
- **Alternatives considered**: A seventh kind of solution (see the plan's Complexity Tracking). A project of a kind with every recipe put aside: possible today, but it still writes a brief of answers nobody gave and takes four steps.

## R4. Where what is kept is kept

- **Decision**: In the browser's local storage, under `plicea-wizard-<person>`, where the person is who the storage says is signed in, and one fixed name where it has no accounts. It holds the kept answers and the remembered preferences ([kept-answers.md](contracts/kept-answers.md)). It is never part of the person's settings that the storage keeps.
- **Rationale**: The spec says nothing of it is sent anywhere, and FR-017 that no other person sees it. The person's settings (`Personal`) are sent to the storage, which on a hosted Plicea is a server.
- **What is never written**: an address that holds a user name, a password or a token; for "Another address" only that it was chosen. A hosting service is remembered by its id and the fields it asks (owner, project), which are public parts of an address.
- **Alternatives considered**: The tab's session storage: lost with the tab, which FR-014 names. The storage's settings: sent to a server.

## R5. What a person chose and what was only usual

- **Decision**: Beside the set of chosen choices the answers hold the set of choices the person touched, in either direction. Another kind of solution starts from what is usual for it and then applies each touched choice it is asked about: chosen if the person chose it, not chosen if they took it out. Recipes put aside are kept by id where still offered. Kept answers are restored through the same function, against what is offered now, which is how FR-016 leaves out what is gone and knows that it did.
- **Rationale**: FR-013 distinguishes the two, and today's `choose` clears everything because it cannot.
- **Alternatives considered**: Keeping every chosen choice across kinds: a console application's usual C# would follow into a web application, where TypeScript is usual, and the person would not know why.

## R6. The search

- **Decision**: A field at the top of the steps on technology, delivery and recipes. It keeps what holds every typed word, in any order and case, in the name or the description. No library.
- **Rationale**: The largest step has 42 choices. Anything cleverer cannot be told from this at that size.

## R7. A step that fits the window

- **Measured**: the step shows 511 pixels of height. Today a platform solution's technology is 1,410 pixels, a web application's 1,146, a console application's 682.
- **Decision**: A question is one line: its title, then what is chosen and what is usual for the kind as small switches side by side, then "N more". "N more" opens the question to today's cards with their descriptions; a choice made there joins the line. Eight questions of about 44 pixels are 352. The description of a switch shows when it is pointed at or has the focus.
- **Rationale**: FR-007 cannot be met with cards: eight headings alone with one row of cards each are about 760 pixels.
- **To be confirmed on the page**: the line for the knowledge tools when a person chooses all eleven. It then wraps; the requirement is about what is usual and chosen, and all of it has to show, so the walk checks this case too.

## R8. Where the summary is

- **Decision**: Under the list of steps at the side, where there is room on every step: the name, the kind, the items and recipes, the place, the repository, and one line in the warning colour for what stops the project, which goes to its step when pressed. On a narrow window, where the side is above the step, it folds to one line.
- **Alternatives considered**: The footer, where today's note is: too narrow beside three buttons.

## R9. The offer to go on

- **Decision**: One line at the top of the first step: what was being made, at which step and when, with "Go on" and "Start again". It is an offer, not applied by itself: opening the wizard always shows the first step empty until it is taken.
- **Rationale**: FR-014 says offers. A wizard that opens in the middle of something from last week would surprise.

## R10. The last project of a kind

- **Decision**: When a project is made, its choices and the recipes put aside are remembered under its kind. Choosing that kind again shows "As last time" beside the kind's usual start, on the first step. It is applied through R5's function.

## R11. A location that is taken

- **Decision**: The storage already answers what repository a name and path would land in (`ReadRepositoryAt`, spec 106), and the page asks it on the last step only. It is asked whenever the name, the path or the workspace changes, after a short pause, and its answer is part of what the summary says. A path a listed project has already is known to the page from the list.
- **Rationale**: FR-023 with no new call.

## R12. The walks that change

- `wizard: a web application is asked ...` presses Next before a name: it types the name first, or the walk is told the name is asked on step one.
- `a wizard that was cancelled is opened with its old answers` asserts today's forgetting: it becomes "offers them, and applies none until asked".
- `a slow storage ...` and `every kind of solution makes a project ...` gain the short way beside the long one.
- New: the short way equals the detailed way; search; another kind keeps what was touched; kept answers with something gone; a second project remembers; forget; keyboard alone.
