# Contract: The Tool Statement

What a tool's folder declares, typed, so that the type check proves it (FR-022). Replaces the discovery of `export const <name>` by regular expression in `tools.mjs`. The files the statement imports (`disk/tools-kind.ts`, `client/tools-view.ts`, …) stay where they are.

## Files

| File | Read by | Exports |
| --- | --- | --- |
| `src/tools/<set>/<tool>/tool.ts` | both sides | `export const tool = { … } satisfies ToolShared` |
| `src/tools/<set>/<tool>/client/tool.ts` | the pages | `export const tool = { … } satisfies ToolClient` |
| `src/tools/<set>/<tool>/service/tool.ts` | the service | `export const tool = { … } satisfies ToolService` |
| `src/tools/<set>/<tool>/public.ts` | other tools | anything; the only file of a tool another tool may import |

`tool.ts` is required; the other two exist where the tool has something on that side. A tool whose folder has none of them fails `tools.mjs`.

## Shapes (informative)

```ts
interface ToolShared {
  kind: ToolKind;                // with system, takes, holdsFiles, holdsGroups, readsAsText, startsEmpty, lookup
  at: number;                    // place in the catalogue
  offered?: number;              // place among the tools a team thinks with
  needs?: readonly string[];     // tools and libraries of the set it is made of
  document?: DocumentShape;      // tools-document.ts
  disk?: DiskForm;               // form or folder, and a reader where it has one
  starter?: Starter;
  wizard?: WizardPart;           // tools-wizard.ts (data-model.md)
}
interface ToolClient {
  view?: Tool;                   // (area, item, host) => void after part H
  shows?: readonly ShownWay[];
  thumb?: () => VNode;
  kept?: KeptView<unknown>;
  reads?: (document: unknown) => string | undefined;
  properties?: (item: Item, host: ToolHost) => PropGroup | false;
  linked?: (item: Item, host: ToolHost) => PropGroup | false;
  language?: Language;
}
interface ToolService {
  collaborate?: SharedForm;
  inside?: InsideForm;
  example?: ExampleAsk;
}
```

## Designers

A tool that shows a generic designer imports it and gives its configuration; the contract between the page and the tools no longer lists designers:

```ts
// client/tool.ts of data-pipeline
import { flow } from '../../../designers/flow';
export const tool = { view: flow({ types: STEPS }), shows: ['text', 'flow'] } satisfies ToolClient;
```

## Rules

- `tools.mjs` gathers a set from the existence of these files only; it writes nothing into a tool's folder.
- A folder of a set whose name starts with `_` is a library, never a tool.
- `checks.mjs` refuses an import of another tool's file that is not its `public.ts` ([checks.md](checks.md)).
