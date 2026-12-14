# Contract: a feature's mark, and geo sources

## A feature's mark (`library-geo`)

`GeoFeature` may carry `mark?: { svg: string; width: number; height: number; anchor: { x: number; y: number } }`. The map draws a point with a mark as that picture at its place, the same size at every zoom, instead of a dot; a line or area with `style` draws with it. Picking, selection, dragging and the Toolbox treat it as the point it is.

## GeoSource (`library-geo`, offered by data tools in their `public.ts`)

```ts
export interface GeoSource<D> {
  readonly kind: string;                      // the catalogue name of the kind it reads
  features(doc: D): readonly GeoFeature[];    // with ids that are the source's keys
  attributes(doc: D, id: string): Readonly<Record<string, string | number | boolean>>; // what a filter reads
  apply(doc: D, edit: GeoEdit): { text: string } | { error: string }; // add, move, reshape, delete one feature
}
export type GeoEdit =
  | { add: GeoFeature } | { move: string; to: Position } | { reshape: string; places: readonly Position[] } | { delete: string };
```

`data-gis-geojson` offers one over GeoJSON, `data-gis-nvg` one over NVG (an added point is an NVG `point`, a line a `polyline`, an area a `polygon`; `apply` is a splice). `analysis-map` takes a layer of any item whose kind offers a source, needs `data-gis-geojson` and, optionally, `data-gis-nvg`.
