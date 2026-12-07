# etalii.adp

The specifications for ADP ("A Different Perspective"): the formats and languages that the ADP tools in the `etalii.adp.ide.*` repositories implement. Every tool is a diagram, a designer or an editor, and each kind has a specification language, in which a tool engineer specifies a tool type, and a definition language, in which the tools users create of that type are stored. The six live under `specifications/`: DISL, the Diagram Specification Language (`specifications/disl/`), DID, the Diagram Definition Language (`specifications/did/`), DESL, the Designer Specification Language (`specifications/desl/`), and DED, the Designer Definition Language (`specifications/ded/`), have content; EDSL and EDD (editors) are placeholders. Beside them, FBL, the Format Binding Language (`specifications/fbl/`), serves every kind: it declares how a tool reads and writes a model that lives in another tool's file (Structurizr DSL, YAML, `.mm` and so on), with byte-preserving splices, and defines the `.adp` registration. ATD, the ADP tool language (`specifications/atd/`), serves every kind too: a tool type of any kind is described in it completely, in one `.atd` tool description written in text under one LALR(1) grammar (`specifications/atd/grammar/`); in phase 1 (spec 035) the tool descriptions are written, checked and validated beside the JSON files, which every host still runs.

The vocabulary (tool, diagram, designer, editor, tool engineer, specification, definition, runtime) is defined in [docs/terminology.md](docs/terminology.md). Use its words in every file, name and message, and change a definition there first.

## Creating a new repository

Every repository in the `etalii-adp` organization follows the rules in [docs/new-repository.md](docs/new-repository.md): its name, the `develop` default branch, pull-request-only delivery with merge commits, the GitHub settings, the files it starts with, and access for Claude. Work through that list whenever a repository is created, and update it in the same change that alters one of its rules.

## How work is done here: spec-driven development (GitHub Spec Kit)

Every change starts as a specification. Use the Spec Kit skills in `.claude/skills/` in order:

1. `/speckit-constitution` — project principles, in `.specify/memory/constitution.md`: what this repository is for, the formats a specification uses, and where its files live. Read it before any other step; plans are checked against it.
2. `/speckit-specify` — a feature spec under `specs/NNN-feature-name/`, on its own `features/NNN-feature-name` branch (the `git` extension creates it).
3. `/speckit-clarify` — optional, resolves `[NEEDS CLARIFICATION]` markers before planning.
4. `/speckit-plan` — technical plan, research, data model and contracts.
5. `/speckit-tasks` — ordered, testable tasks.
6. `/speckit-analyze` — optional cross-artifact consistency check.
7. `/speckit-implement` — execute the tasks.

The SpecKit Companion extension (`.specify/extensions/companion/`) records each run in the spec's `.spec-context.json`. `/speckit-companion-status` says where a spec stands and `/speckit-companion-resume specs/NNN-feature-name` continues it from its last completed step.

Specs say *what* and *why*; plans say *how*. Do not put implementation choices in a spec.

The spec graph that ThinkRail reads lives in place: `goal-and-requirements.md` (`adp`) is its root, and the constitution and the language specifications carry their own frontmatter. `thinkrail/` holds a generated copy of every feature's specification in ThinkRail's spec-graph format, under the feature archive (see [thinkrail/README.md](thinkrail/README.md)). Never edit it by hand: after adding or changing a feature's specification, run `python .github/scripts/thinkrail-specs.py`.

### Specifications for every repository live here

This repository holds the Spec Kit features of every `etalii-adp` repository, not only its own: a change to `etalii.adp.ide.standalone`, `etalii.adp.ide.desktop`, `etalii.adp.ide.intellij`, `etalii.adp.ide.vscode`, `etalii.adp.ide.eclipse`, `etalii.adp.ide.thinkrail`, `etalii.adp.ide.notion`, `etalii.adp.ide.claude`, `etalii.adp.ide.plicea`, `etalii.adp.ide.plicea.site`, `etalii.adp.ide.akmeon`, `etalii.adp.ide.akmeon.site`, `etalii.adp.site` or `.github` is specified here too, and those repositories have no Spec Kit setup of their own. `etalii.adp.ide.standalone` planned with spec-workflow until 2026-10-31; its unfinished specifications moved here as `specs/068-standalone-*` to `specs/073-standalone-*`, and it plans here like every other repository since.

- A new feature is `specs/NNN-feature-name/`, in the one sequence, whichever repository its code lands in; put the repository in the name when it is one (`007-intellij-settings-search`).
- Its `tasks.md` names files with their repository as prefix (`etalii.adp.ide.intellij/core/...`). The clones sit side by side (`C:\git\adp\<repository>` on Fractal, `/Volumes/Data/Git/<repository>` on the Mac mini, `/home/user/<repository>` in a cloud session), so the paths resolve from either. Each repository it touches gets a branch of the feature's name and its own pull request; spec 001-ci-and-badges is the model.
- Keep the spec and the code it describes traceable to each other. A pull request in another repository names, in its description, the feature's folder here and the etalii.adp commit its tasks were taken from. A task whose code lands in another repository is ticked in `tasks.md` only once that repository's pull request is merged, never when the code is merely written or pushed: a ticked task is read as shipped.
- A session started in another repository's folder finds no `.specify/`; start it here, or set `SPECIFY_INIT_DIR` to this repository.
- Plans check `.specify/memory/constitution.md` and, for code in another repository, that repository's principles in `.specify/memory/repositories/<repository>.md`.
- Features specified elsewhere before 2026-10-05 are kept under `specs/<repository>/NNN-feature-name/` with their old numbers; see [specs/README.md](specs/README.md). Continue one with the companion's `--feature-dir specs/<repository>/NNN-feature-name`.

## Branches and delivery

- `develop` is the integration branch.
- Feature work happens on its own branch named `features/<name>`, in its own worktree; Spec Kit names them `features/<number>-<name>` (its `branch_prefix` is set to `features`). The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.
- A feature branch is never merged locally into `develop`. When its work is done, push the branch from the worktree it was built in to `origin` and open a pull request into `develop`; nothing reaches `develop` except through a pull request. A ruleset on `develop` refuses direct pushes and requires every job of the `Build` workflow that runs on a pull request, so a pull request set to auto-merge merges once they pass.
- Pull requests are merged with a merge commit, never a squash or a rebase.
- When the pull request is merged or closed, delete the branch locally and on `origin`, and remove the worktree.

## Writing specifications

- Normative text uses the RFC 2119 and RFC 8174 key words in bold capitals, as the DISL specification does.
- Each specification lives in its own folder under `specifications/<name>/`, with its prose `<NAME>-specification.md`, its JSON Schema `<name>.schema.json` and its examples `*.<name>` side by side; `<name>` is the language's acronym in lowercase (`disl`, `did`, `desl`, `ded`, `edsl`, `edd`, `fbl`, `atd`). ATD's authored form is text, so its folder also holds its grammar (`grammar/*.lark`); `python .github/scripts/atd-grammar.py --check` (with `pip install -r .github/scripts/requirements-atd.txt`) builds it as strict LALR(1), lints it, runs the keyword probe and compares the files it generates (`atd.tables.json`, `atd.flat.lark`, `highlighting/`).
- `python .github/scripts/validate-examples.py` validates every `*.dis`, `*.did`, `*.des`, `*.ded` and `*.fbl` example, the `.adp` registrations and round-trip fixtures under `specifications/fbl/`, the legacy fixtures under `specifications/*/legacy/`, the tool definitions under `definitions/`, and the Markdown definitions under `specifications/ded/`, the example documents of designer tool types under `definitions/designers/examples/` (in YAML, JSON, XML or Markdown, against their file's JSON Schema and for what reading them would report), and, for ATD, every `*.atd` example's refused-corpus findings files, the traces (`definitions/**/*.trace.json`), the conformance fixtures (`conformance.json`) and the capability contracts (`specifications/atd/capabilities/*/contract.json`) against `atd.schema.json`; the Build workflow runs it on every pull request.
- Every specification document, placeholders included, ends its header table with the `Licence` row: `` | Licence | [Apache License 2.0](https://github.com/etalii-adp/etalii.adp/blob/develop/LICENSE) (`Apache-2.0`) | ``. `python .github/scripts/licence-check.py` checks that row in every `specifications/<name>/<NAME>-specification.md`, that `LICENSE` is still the Apache License 2.0 with the line `Copyright © Peter Vrenken 2026`, and that no second licence file sits at the root or under `specifications/`; the Build workflow runs it on every pull request.
- When writing markdown files do not split lines to ensure a maximum line length is honored.
