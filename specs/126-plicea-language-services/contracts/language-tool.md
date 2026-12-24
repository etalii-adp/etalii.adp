# Contract: a language tool

A tool without a kind, in `src/tools/languages/<name>/<version>/`.

## `tool.ts`

```ts
export const serves = ['.py'] as const;              // ToolShared.serves: the endings of the files it serves
export const named = { name: 'languagepython', label: 'Python language service' };
export const io = { commands: ['ty'], hosts: ['github.com', 'objects.githubusercontent.com'] };
export const runsOn = ['local'];                      // ['web', 'local'] for a built-in one
```

A tool that says `serves` answers its calls for any file of the project whose name ends so, asked by its type, without having been added to an item. The call names the file by its address from the project's root; the program refuses an address outside the project.

## `service/service.ts`

```ts
import { languageCalls, languageFunctions, languageFound } from '../../../ide/ide-language/0.0.1/public';

const language: LanguageSaid = {
  name: 'Python',
  endings: serves,
  program: {
    setting: 'program',            // toolOwn.languagepython.program
    installable: ty,               // contracts/installable.md
    command: 'ty',                 // looked for on the PATH where neither is there
    arguments: ['server'],
    start: project => ({ … }),     // what the program is told at the start, beside what ide-language says itself
    runsCode: false,
  },
};

export const service = {
  calls: languageCalls(language),
  functions: languageFunctions(language),
  found: languageFound(language),
} satisfies ToolService;
```

A built-in language says `builtIn: { tool: 'library-language-data', as: 'yaml', schemas: … }` in place of `program`, and its findings are also the `checks` of the kinds whose files it serves.

## Rules

- `ide-language` names no language, ending or program: `tests/words.test.ts` reads every language tool's `tool.ts` and description and fails on one of their words in the shared part.
- A language tool starts only the command it declares, with arguments it wrote itself. Nothing read from a project is an argument or a command.
- A program that reports its use is started with that switched off, in `arguments` or `start`.
- Switching the tool off or taking it away ends its sessions and takes its findings from the Problems (`dispose`).
