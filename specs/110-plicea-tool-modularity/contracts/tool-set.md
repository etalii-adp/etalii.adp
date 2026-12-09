# Contract: The Tool Set the Shared Code Is Given

What an entry point hands the shared code (FR-020, FR-021). Declared in `src/tools/set.ts`; each set's gatherers, written by `tools.mjs` into the set's folder, export one `ToolSet` per side.

## Shapes (informative)

```ts
interface ToolSetShared {
  readonly kinds: readonly ToolKind[];                 // in catalogue order
  readonly offered: readonly ToolKind[];
  readonly documents: ReadonlyMap<string, DocumentShape>;
  readonly disk: ReadonlyMap<string, DiskForm>;
  readonly starters: ReadonlyMap<string, Starter>;
  readonly wizard: readonly WizardPart[];
}
interface ToolSetClient extends ToolSetShared {
  readonly views: ToolViews;                           // as in contract.ts today
  readonly properties: ToolProperties;
  readonly reads: ToolReads;
  readonly languages: ReadonlyMap<string, Language>;
}
interface ToolSetService extends ToolSetShared {
  readonly collaborate: readonly SharedForm[];
  readonly insides: ReadonlyMap<string, InsideForm>;
  readonly examples: ReadonlyMap<string, ExampleAsk>;
}
const merged: (...sets: ToolSet[]) => ToolSet;         // one catalogue from several sets; a kind twice is an error
```

## Who gives which

| Entry point | Sets |
| --- | --- |
| `src/client/ide/main.ts` | ADP (with GitHub), client side |
| `src/client/collaborate/main.ts` | ADP (with GitHub), client side |
| `src/client/admin/main.ts` | admin, client side |
| `src/client/worker/main.ts` | ADP (with GitHub) and admin, service side |
| `src/service/workspace/main.ts` (the program) | ADP (with GitHub) and admin, service side |
| tests | the sets they need, plus the test set (`PLICEA_TEST_TOOLS=1`) |

## How it is handed on

- Service side: as a constructor argument of what needs it (the project, the stores, the disk readers, the catalogue, the wizard's plan).
- Page side: `providePage(set)` once, by the entry point; the page's modules read it from there.
- `checks.mjs` refuses an import of a set's gatherers, and a call of `providePage`, outside the entry points.
