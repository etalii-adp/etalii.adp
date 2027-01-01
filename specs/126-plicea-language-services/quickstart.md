# Quickstart: trying language services (spec 126)

In etalii.adp.ide.plicea, with etalii.adp cloned beside it.

1. `npm ci`, `npm run check`.
2. Unit tests of a part: `node test/unit/run.mjs src/tools/ide/ide-language` and the `tests/` folder of each language tool; `npm run test:tools` holds that each tool can be taken away.
3. Online, nothing installed: `node test/e2e/serve.mjs dist/pages 8080`, open Atlas, open any `.adp` file with Open as Text, give a setting a wrong value. Expect an underline and a line in the Problems within 2 s, the keys of the tool on Ctrl+Space, and a description under the pointer (US3). Add a JSON file from New and break it (US5).
4. In the program: start it on a clone of the Reading collector example, open a `.py` file. Expect one line that the Python language service is not installed, with the way to its settings; press Download and install there; expect the file to be checked without a restart (US1, US2).
5. With real programs installed, `LANGUAGE_PROGRAMS=1 node test/e2e/language.mjs` walks hover, completion, definition and uses for each language that is found, and skips the others by name.
6. Trust: open the .NET example from a clone. Expect one question before anything of C# starts, and no program in the process list before it is answered (US6, SC-008).

What each call takes and answers is in [contracts/language-calls.md](contracts/language-calls.md); what a language tool says in [contracts/language-tool.md](contracts/language-tool.md).
