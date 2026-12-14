# Contract: the library tool `library-mil-sym`

A tool without a kind (as `library-geo`), `needs: [{ tool: 'ide-symbols', range }]`, wrapping `@armyc2.c5isr.renderer/mil-sym-ts-web` `>=2.11.1 <3.0.0` (Apache-2.0; licence recorded in Plicea's open-source list).

## Client face (`client/public.ts`), all asynchronous: the first call loads the library

```ts
export interface SymbolPicture { readonly svg: string; readonly width: number; readonly height: number; readonly anchor: { x: number; y: number } }
export interface SymbolInfo {
  readonly scheme: string; readonly code: string; readonly name: string; readonly standard: string;
  readonly drawn: boolean; readonly why?: 'scheme' | 'code' | 'modifier';
  readonly points: { readonly min: number; readonly max: number };
  readonly modifiers: readonly string[];
}
symbolInfo(scheme: string, code: string): Promise<SymbolInfo>;
symbolPicture(scheme: string, code: string, modifiers: Readonly<Record<string, string>>, size: number): Promise<SymbolPicture>;
graphicGeometry(scheme: string, code: string, places: readonly Position[], modifiers: Readonly<Record<string, string>>, scale: number): Promise<GeoFeature[]>;
symbolList(scheme: string, search: string): Promise<readonly SymbolInfo[]>; // for a picker
schemes(): readonly { id: string; label: string; drawn: boolean }[];   // 2525d, 2525e, app6d, app6e (icons), and the older ones as not drawn
```

## Shared face (`public.ts`), synchronous, no library loaded

`isSymbolCode(scheme, code): boolean` (form of a code per scheme, for the agent's assertions), `schemes()`.

Nothing outside the tool names a class of mil-sym-ts.
