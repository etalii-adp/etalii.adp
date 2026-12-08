# Contract: What the GitHub Spec Kit designer reads and writes

Key words are to be read as RFC 2119 and RFC 8174 say.

## 1. The item's file

An item is one file whose name ends in `.speckit.yaml`, holding YAML. Its key `root`, where present, **MUST** be a folder relative to the file's folder; without it the root is the file's folder. A new item is written as:

```yaml
# A Spec Kit project, shown by Plicea's GitHub Spec Kit designer: root is the folder that holds .specify/ and specs/.
root: .
```

## 2. The folders

Under the root, `.specify/memory/constitution.md` is the constitution and every other `*.md` under `.specify/memory/` a further principle document. A folder directly under `specs/` whose name begins with digits and a hyphen is a feature; a folder under `specs/` whose name does not, and which holds such folders, is a group of features. A feature's documents are:

| Tab | File |
| --- | --- |
| Specification | `spec.md`, or else the folder's one `*.spec.md` |
| Plan | `plan.md` |
| Research | `research.md` |
| Data model | `data-model.md` |
| Quickstart | `quickstart.md` |
| Contracts | every file under `contracts/` |
| Checklists | every file under `checklists/` |
| Tasks | `tasks.md` |
| Other | every other file of the folder but `.spec-context.json` |

## 3. The stage

- **Done**: `tasks.md` has tasks and every one is ticked.
- **Implementing**: some but not all are ticked.
- **Tasks written**: `tasks.md` exists and nothing is ticked (or it has no tasks).
- **Planned**: `plan.md` exists and `tasks.md` does not.
- **Specified**: otherwise.

## 4. A task and its tick

A task is a line matching `^\s*- \[( |x|X)\] (T\d+)\b(.*)$`. In the rest, `[P]` marks it parallel and `[US\d+]` its user story; back-quoted text holding a `/` or a `.` is a file it names. Its phase is the nearest line above it that begins with `## `. Ticking **MUST** replace the space with `x`; unticking **MUST** replace `x` or `X` with a space; no other character of the file **MUST** change.

## 5. Copy prompt

For one task:

```text
Implement task T012 of the Spec Kit feature specs/111-plicea-prompt-queue/ (see its tasks.md, spec and plan):

T012 [US1] `pq/client/tools-view.ts` ...
```

For several, the first line says "tasks T012, T013 and T017" and each task's line follows as written, without its checkbox, one per line, in the file's order. The text **MUST** end with one newline.
