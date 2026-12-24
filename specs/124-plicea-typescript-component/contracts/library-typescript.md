# Contract: `library-typescript`

A library tool in `src/tools/libraries/`, without a kind. It holds the compiler and the declarations of the language, the browser and React, and knows no tool that uses it.

```ts
/* checks the TypeScript of a folder; reads what it needs through folder */
export function checkTypeScript(folder: CheckedFolder): Promise<TypeScriptChecked>;

interface TypeScriptChecked {
  readonly findings: readonly FolderFinding[];
  readonly missing: readonly string[];
  readonly version: string;
  /* false where the folder holds no TypeScript file: nothing was checked */
  readonly checked: boolean;
}
```

`CheckedFolder` is what a folder check is handed ([folder-checks.md](folder-checks.md)).

## What it does

1. Reads `tsconfig.json` and what it extends inside the project. Faults in it are findings in that file; the rest of it holds.
2. Without one it checks every `.ts` and `.tsx` file with: `strict`, target and lib ES2022 with the browser, `module` ESNext, `moduleResolution` Bundler, `jsx` react-jsx, `skipLibCheck`, `noEmit`.
3. Always sets `noEmit`, and ignores `plugins`, `incremental` and `outDir`: nothing is run or written. References to other projects inside the project are followed as source.
4. Asks its worker, reads what the worker says it lacks, and asks again until it lacks nothing.
5. Takes the declarations of React it holds only where none are installed.
6. Turns missing packages into one warning and leaves out what follows from them (research R6), and leaves out imports of files that are there and are no code (R7).

A `tsconfig.json` that names no file that is there is no finding while the folder holds no TypeScript file.
