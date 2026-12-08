# Data Model: GitHub Spec Kit (spec 112)

## SpecKitItem

The `.speckit.yaml` file: `root` (string, a folder from the file's folder, default `.`). Anything else in the file is kept and ignored.

## SpecKitProject

Read from the paths of the files beside the level's elements, under `root`:

- `constitution`: the path of `.specify/memory/constitution.md`, or none.
- `memory`: the other `*.md` under `.specify/memory/`, by path.
- `features`: `Feature[]`, sorted by number.
- `others`: files directly under `specs/` (a `README.md`).

## Feature

- `folder` (path from `root`), `number` (the digits that begin the folder's name), `name` (the rest of the name, or the specification's first `# ` heading without "Feature Specification: "), `group` (the folder between `specs/` and the feature, or none).
- `documents`: `Document[]` in the order Specification, Plan, Research, Data model, Quickstart, Contracts, Checklists, Tasks, Other.
- `status` (the specification's `**Status**:` line, as written), `branch` (its `**Feature Branch**:` value).
- `companion` (`currentStep`, `status` of `.spec-context.json`, when it reads).
- `tasks`: `TaskFile` or none; `stage`: Stage; `changed`: the newest date git or the files give, where the page knows one.

## Document

`kind` (one of the tabs), `path`, `markdown` (boolean).

## TaskFile

`lines` (the text's lines), `phases: Phase[]`, `tasks: Task[]`.

## Phase

`title` (the `## ` heading), `from`/`to` (lines), `tasks` (indexes).

## Task

`line` (its index), `id` (`T\d+`), `done` (`[x]` or `[X]`), `parallel` (`[P]`), `story` (`[USn]`), `text` (the rest of the line), `files` (back-quoted paths in the text).

## Stage

`specified` | `planned` | `tasks` | `implementing` | `done`: contract section 3.

## Look (kept in the browser per item)

`view` (`overview` | `features` | `tasks` | `constitution`), `feature` (folder), `tab`, `search`, `stages` (filter), `hideDone` (boolean), `taskFilter` (`status`, `phase`, `story`, `search`).
