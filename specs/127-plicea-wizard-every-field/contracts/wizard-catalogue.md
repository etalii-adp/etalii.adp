# Contract: what the catalogue hands the wizard, and what a tool says for it

## What a tool says (`tool.ts`)

```ts
export const discovery = {
  purpose: 'science',            // its field, through PURPOSES
  about: 'Write sheet music on the page, and hear it played.',
  keywords: ['music', 'score', 'sheet music', 'notation'],
  usual: true,                   // optional: a project of its field starts with it
} as const satisfies ToolDiscovery;
```

Beside it, as today: its kind, `runsOn`, its starter (`newExampleFile`) and its picture `docs/<name>.png`, with `docs/<name>.small.webp` made by the capture.

## What the catalogue hands out (`ProjectWizard`)

- `fields`: every field a loaded tool is of, in the order of `PURPOSES`, each with its tools.
- `tools`: every loaded tool with a kind a person can add and a `discovery`.
- `recipes`: as today, and one `tool-<id>` per tool, which needs the option `tool-<id>` and holds one item of the tool's kind in the area of its field.
- `sizes`, `questions`, `examples`: as today, each saying the field it is of.

## Rules

1. The wizard's code names no tool, no kind and no field's id but `software`. A unit test reads its files for the names of all loaded tools.
2. A tool without `discovery`, without a kind, or of the purposes `parts` and `together` is not handed out.
3. A tool that is switched off or not loaded is not handed out; a field left without tools is not either.
4. A recipe `tool-<id>` makes the same item as New makes of that kind with the same name.
5. `km-<id>` and `knowledge-<id>` of today name the same option and recipe as `tool-<id>` of that tool; both are accepted in a request and in kept answers.
6. A request with no size and at least one option is a project of no software; `CreateProjectRequest` itself is unchanged.
7. Every field has one to four usual tools.

## Held by

`test/unit/wizard.test.ts` (rules 2 to 7 on the real catalogue and on one with a tool made for the test), `test/unit/tool-discovery.test.ts` (what every tool says, and its small picture), a page walk that adds and takes away a tool made for the test (rule 3, SC-006).
