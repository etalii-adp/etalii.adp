# Contract: the library tool `library-xsd`

A tool without a kind (as `library-geo`), added at plan approval (Peter, 2026-12-14 18:19 UTC: "make the XSD validation into its own tool so that it can be reused"). It checks XML against W3C XML Schema 1.0 with `libxml2-wasm` (MIT; libxml2 MIT), on the service and in a page or worker alike, and knows no format of its own. Any tool that keeps XML can need it.

## Shared face (`public.ts`)

```ts
export interface SchemaSet {
  /* what the set is known by, for its cache: the owning tool, the format and its version, as 'data-gis-nvg/nvg@2.0.2' */
  readonly id: string;
  /* the file a document is checked against, by its name in files */
  readonly entry: string;
  /* every schema file of the set by the name its includes and imports use, as text */
  readonly files: Readonly<Record<string, string>>;
}
export interface XmlFinding {
  readonly message: string;            // libxml2's message, in words, without its own prefix
  readonly severity: 'error' | 'warning';
  readonly line: number;               // 1-based
  readonly column: number;             // 1-based, 0 where libxml2 gives none
  readonly kind: 'well-formed' | 'schema';
}
/* the findings of a text against a set; an empty list is a valid document. The first call loads libxml2 and the set
   (kept until the set's id changes), so later calls of the same set check only the text. */
checkXml(text: string, set: SchemaSet): Promise<readonly XmlFinding[]>;
/* whether a text is well-formed only, without a schema */
wellFormed(text: string): Promise<readonly XmlFinding[]>;
```

## Rules

- A set's files are handed by the owning tool from its own folder; `library-xsd` reads no file and fetches nothing, so a schema's `schemaLocation` resolves only within the set.
- A finding of a malformed schema set is one error of kind `schema` naming the schema file, never a thrown error.
- Its loading of WebAssembly needs `'wasm-unsafe-eval'` in the content security policy (research R3).
- `needs: [{ tool: 'ide-symbols', range }]` only for its icon in Settings > Tools; it has no page, disk or service code of its own beyond its faces, as `tools.test.ts` asks of a tool of shared code.
