# Contract: What the Browser Keeps of the Wizard

One entry of the browser's local storage per person: `plicea-wizard-<person>`, where `<person>` is the user the storage says is signed in, and `plicea-wizard` where the storage has no accounts. It is read and written only by `src/core/client/wizard/wizard-kept.ts`, and is never sent to the storage.

```json
{
  "version": 1,
  "left": {
    "at": "2026-12-24T12:50:00Z",
    "step": 3,
    "name": "Meter portal",
    "named": "typed",
    "start": { "size": "web" },
    "chosen": ["typescript", "react", "postgres", "paas", "redis"],
    "touched": ["redis"],
    "aside": ["identity-provider"],
    "workspace": "…",
    "path": "",
    "branch": "main",
    "remote": { "host": "github", "fields": { "owner": "etalii-adp" } }
  },
  "last": {
    "remote": { "host": "github", "fields": { "owner": "etalii-adp" } },
    "workspace": "…",
    "branch": "main",
    "kinds": { "web": { "chosen": ["typescript", "vue", "postgres"], "aside": [] } }
  }
}
```

`start` is one of `{ "size": id }`, `{ "example": id }` and `{ "empty": true }`.

## Rules

1. **`left`** is written when the wizard is left with a start chosen, by Cancel, Escape, a reload or a closed tab, and removed when its project is made, when the person starts again, and when it is older than 30 days at the time it is read.
2. **`last`** is written when a project is made: its repository, workspace and branch, and for a kind of solution its choices and the recipes put aside. A copy of an example and an empty project write no `kinds` entry.
3. **No secret.** `remote` holds a hosting service's id and the fields it asks, or `{ "host": "other" }` without an address. An address is never written, since it can hold a user name, a password or a token. Nothing else in the entry comes from a field that can hold one.
4. **Read with suspicion.** An entry that is not JSON, has another `version` or another shape is treated as absent and removed. Ids that are no longer offered (a choice, a recipe, an example, a kind, a workspace, a hosting service) are left out, and the wizard says once that something was.
5. **Offered, not applied.** `left` shows as an offer on the first step; `last.kinds` as "As last time" on its kind. `last.remote`, `last.workspace` and `last.branch` are filled in, and each stays changeable.
6. **Forget** removes the whole entry in one act, from the first step.
7. **Where the browser keeps nothing**, the wizard works as if the entry were absent, and says nothing.

## Held by

- `test/unit/wizard-answers.test.ts`: rules 1 to 4 as functions of plain values, among them an entry with an address in it, which is not accepted.
- Walks of `test/e2e/run.mjs`: leave and go on; leave, take a tool's choice away, go on; a second project; forget; another person signed in on the same browser sees nothing.
