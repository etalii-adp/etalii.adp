# Contract: the copies under `fbl/testdata/`

## Script

`scripts/sync-fbl-corpus.sh` (bash) and `scripts/sync-fbl-corpus.ps1` (PowerShell, for Fractal), in etalii.adp.ide.intellij. Both behave the same.

```text
sync-fbl-corpus [--adp <path>] [--adp-ref <ref>] [--standalone <path>] [--standalone-ref <ref>] [--check]
```

| Option | Default | Meaning |
| --- | --- | --- |
| `--adp` | `../etalii.adp` | The etalii.adp clone beside this one |
| `--adp-ref` | `origin/develop` | The commit to copy the corpus and the definitions from |
| `--standalone` | `../etalii.adp.ide.standalone` | The standalone clone beside this one |
| `--standalone-ref` | `origin/develop` | The commit to copy the definitions' standalone bindings and examples from |
| `--check` | off | Copy nothing and read no other repository. Exit non-zero when a file under the two copies differs from its `SHA256SUMS` line, or a file is missing or not listed |

What it does:

- Copies from git objects (`git archive` with `core.autocrlf=false`), never from a working tree. The bytes are the blobs.
- Empties `fbl/testdata/conformance/` and `fbl/testdata/definitions/` first, so a file removed upstream goes.
- Writes `SHA256SUMS` and `README.md` in each.
- Reads the bindings to copy for `definitions/` from the definitions at `--adp-ref`. A definition's binding address at `raw.githubusercontent.com/etalii-adp/etalii.adp.ide.standalone/develop/<path>` is copied from `<path>` at `--standalone-ref`. A bare file name is looked up beside the definition, then in the standalone module of the same name.

The Build workflow runs `--check`.

## Layout

```text
fbl/testdata/conformance/
  README.md, SHA256SUMS
  fbl.schema.json, *.fbl, *.lark
  fixtures/<name>/..., refused/..., registrations/..., links-example/...
fbl/testdata/definitions/
  README.md, SHA256SUMS            # both commits; table: binding, fragment, definitions naming it, source path
  etalii.adp/definitions/...       # bindings and examples from etalii.adp, paths kept
  etalii.adp.ide.standalone/src/... # bindings and examples from standalone, paths kept
```

`.gitattributes` keeps `fbl/testdata/**` from line-ending conversion, as today.
