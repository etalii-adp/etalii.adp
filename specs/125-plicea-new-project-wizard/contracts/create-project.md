# Contract: Making a Project

The call is `ProjectsService.Create` of `src/core/storage/contract/adp/storage/v1/projects.proto`, as today. One field is added.

```proto
message CreateProjectRequest {
  // 1 to 9 as today
  // True for a project with nothing in it: the solution alone, with no area, no item and no brief. With it,
  // size_id, option_ids, recipe_ids and example_id are empty; a request that names one beside it is refused.
  bool empty = 10;
}
```

## Rules

1. **Empty.** `empty` makes a repository on `branch` with the solution's `.adp` and nothing else that a recipe or a brief would write. `name`, `path`, `workspace_id` and `remote` mean what they mean today. Every backend answers it.
2. **Refusals**, in words, with the code `invalid` as today: `empty` beside a kind, a choice, a recipe or an example; no kind, no example and not `empty` ("Choose what kind of solution it is.", as today).
3. **The name** is judged by `projectName` of `src/core/storage/rules.ts` on both sides. The page says its refusals while the name is typed; the service refuses the same names in the same words.
4. **The short way is no other request.** A request made of a kind and a name alone is the request the detailed way makes when nothing is changed: `option_ids` are the kind's `suggests` that it is asked about, in the order the wizard lists them; `recipe_ids` are every recipe those bring, in the wizard's order; `path` is empty; `branch` is `main`; `remote` is empty. The service does not fill anything in.
5. **Nothing else changes.** `ReadRepositoryAt`, `Clone`, `Add` and what a project is made of from its recipes stay as they are.

## Held by

- `test/unit/wizard.test.ts`: an empty project is made and opens; `empty` beside anything else is refused; the name rule from `rules.ts`.
- `test/unit/wizard-answers.test.ts`: rule 4, for every kind.
- A walk of `test/e2e/run.mjs`: for every kind and example, the project of the short way and of the detailed way have the same hierarchy, brief, branch and remotes.
