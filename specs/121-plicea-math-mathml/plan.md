# Implementation Plan: The MathML Math Notation Designer

**Branch**: `features/121-plicea-math-mathml` (cloud branch `claude/project-thread-jfye4a`) | **Date**: 2026-12-19 | **Spec**: [plicea-math-mathml.spec.md](plicea-math-mathml.spec.md)

## Summary

A new Plicea designer, `science-math-mathml`, keeps a sheet of mathematics as one MathML file (`.mml`, Peter's card "One file per sheet") and shows it as an infinite canvas of formula cards, each a derivation chain whose steps are typed with a keyboard recipe that builds formulas up into two dimensions as they are typed. Everything the OpenMath designer (spec 122) also needs is one library tool, `library-math`: a span-keeping XML reader, the edit tree of a formula and its MathML presentation form, the keyboard engine, linear text, the format-neutral sheet with its operations, and the canvas that draws it. The MathML designer adds its file form, Toolbox, Properties, checks, agent, items and collaboration, as the Chemistry Structural Formula Designer does for CML.

## Technical Context

**Language/Version**: TypeScript (Plicea's), Preact templates (`.tsx` view only, logic in `.ts`)
**Primary Dependencies**: `saxes` (already a dependency, XML with positions); the browser's MathML Core rendering (Chromium in the online version and in the Electron program)
**Storage**: one `.mml` file per sheet (contracts/mml-file.md)
**Testing**: Node test runner through `test/unit/run.mjs`, the tool's own `tests/`; Playwright for the screenshot
**Target Platform**: Plicea's online version and program
**Performance Goals**: SC-002 (200 cards under 2 s, a key under 50 ms)
**Constraints**: no tool-specific code outside the tool folders; shared code only in `library-math`, declared as a dependency; Problems only for findings; typed agent parameters; ids are base36 ShortGuids with a letter in front
**Scale/Scope**: two tool folders, about 5,000 lines with tests

## Constitution Check

- Plicea principles (`.specify/memory/repositories/etalii.adp.ide.plicea.md`): a tool lives in its folder and reaches Plicea through system tools (ide-shell, ide-problems, ide-links, ide-collaboration, ide-agent); a shared library is a tool others depend on; findings show only in the Problems; every agent function has metadata; the shared TabStrip, no ellipsis in menus, icons on every menu command. All met by the structure below.
- No grammar is written (the linear text is an input method read by a small hand-written reader), so the Lark rule does not apply.

## Project Structure

```text
etalii.adp.ide.plicea/
  src/tools/libraries/library-math/
    tool.ts, package.json, public.ts, docs/readme.md
    xml.ts            span-keeping XML elements (saxes), splices, escaping, indentation
    formula.ts        edit tree: rows of tokens and boxes with slots; paths; MathML presentation read and write
    linear.ts         linear text (a LaTeX subset) to and from the edit tree
    keys.ts           the keyboard engine: pure commands on a formula and a caret
    symbols.ts        commands, words, shortcuts, variants, palettes
    sheet.ts          the format-neutral sheet: cards, steps, branches, frames, folds, labels, definitions and uses; operations
    client/public.ts  what pages use: the formula view, caret geometry, the sheet canvas
    client/formula.tsx, client/formula.ts, client/sheet.tsx, client/sheet.ts, client/math.css
    tests/
  src/tools/external/science-math-mathml/
    tool.ts, document.ts, package.json, settings-schema.json, docs/readme.md
    disk/starter.ts   newExampleFile, newEmptyFile
    format/read.ts    .mml to sheet, with the span of every card
    format/write.ts   sheet changes to splices of the card rows they are about
    format/findings.ts
    client/client.ts, view.ts, thumb.tsx, opened.ts, opened.tsx, toolbox.ts, toolbox.tsx, properties.ts, shared.ts
    service/service.ts, collaborate/, checks/, agent/agent.ts + meta.ts, items/
    tests/
  examples/atlas-platform/science/ (.adp and .mml files)
  src/tools/ide/ide-symbols/client/icons.ts (icon 'sigma')
  docs/kinds.md, docs/screenshots/ (capture.mjs entry, image, readme row)
etalii.adp.ide.akmeon/
  catalogue mapping and note for the screenshot, docs page for the tool
```

**Structure Decision**: The designer goes in `src/tools/external/` beside the Chemistry and Music designers (tools of a standard defined outside ADP); the library in `src/tools/libraries/`.

## Phases

- Phase 0, research: [research.md](research.md)
- Phase 1, design: [data-model.md](data-model.md), [contracts/mml-file.md](contracts/mml-file.md)
- Phase 2, tasks: [tasks.md](tasks.md)
