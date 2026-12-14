# Contract: findings with a place

## DocumentChecks

```ts
export interface Finding {
  readonly message: string;
  readonly severity?: 'error' | 'warning'; // default warning
  readonly line?: number;   // 1-based
  readonly column?: number; // 1-based
  readonly action?: { readonly label: string; readonly method: string }; // a call of the tool's service that repairs it
}
export type DocumentChecks = (file: { readonly text: string; readonly document?: unknown; readonly entry?: Readonly<Record<string, unknown>> })
  => readonly (string | Finding)[] | Promise<readonly (string | Finding)[]>;
```

A string is a warning without a place, as today. `entry` hands the check the keys of its kind (the NVG version).

## Problem

`status.proto`: `Problem` gains `uint32 line = 8; uint32 column = 9;` (0 for none). `views.ts` `Problem` gains `line?` and `column?`. Choosing a problem with a place opens the item's Text view at that place, through `ide-problems`' page face (`reveal(itemId, line, column)`).

## Findings of data-gis-nvg

| Finding | Severity | Place | Action |
| --- | --- | --- | --- |
| Not well-formed XML | error | where it breaks | — |
| A finding of the XSD | error | libxml2's line and column | — |
| Root is not NVG's `nvg` | error | the root | — |
| Declared version or namespace differs from the chosen | warning | the root | Set the file's version |
| No schema held for the declared version | warning | the root | — |
| Symbol not drawn (scheme, unknown code, unknown modifier) | warning | the element | — |
| Base layer chosen cannot be shown | warning | — | — |
