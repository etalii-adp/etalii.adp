# Contract: Packages, Versions and Their Checks

## `tool.json`

```json
{
  "tool": "knowledge-mind-map",
  "version": "0.3.0",
  "dependencies": [
    { "tool": "ide-hierarchy", "min": "1.0.0", "max": "1.x" },
    { "tool": "ide-collaboration", "min": "1.0.0", "max": "1.x", "optional": true }
  ],
  "imports": { "src/core/client/common/tool/kit": ["ico", "Leads"], "preact": ["h"] },
  "client": "client.js",
  "style": "style.css",
  "service": "service.js"
}
```

`dependencies` is written from the tool's own dependency declarations (other work); its exact shape follows them.

## At load (`src/core/service/workspace/tool-loading.ts`, `src/tools/loaded.ts`)

A found package is refused, before any of its code is evaluated, when:

1. `dependencies` is missing ("made for no known contract");
2. a required dependency names a system tool or library this Plicea does not have, or a range that excludes its version ("needs ide-hierarchy 2.x; this Plicea has 1.4.0");
3. an entry of `imports` names a module that is not lent, or an export the lent module lacks;
4. anything `packageRefused` refuses today.

An optional dependency that does not fit leaves the package loaded, without that face. Each refusal is listed in Settings › Tools and reported in the Problems panel.

## Typing

The build writes the declaration of every lent module, versioned with the system tools; `tool-package.mjs` typechecks the tool's folder against it, and refuses to package on a type error.

## Build-time index (part I)

`dist/tools/index.json` holds every packaged kind's `tool`, `type`, `version`, `set`, `at`, `label`, `icon`, `accepts`, `settingsSchema` and `package` path; it is all the pages and the program read of a tool before a document of its kind opens.
