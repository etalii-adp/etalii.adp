# Tasks: Validating the Editors' Descriptions

**Input**: [plan.md](plan.md), [spec.md](spec.md)

**Tests**: written first and seen to fail, as the desktop's principles require.

## Format: `- [ ] **T###** [P?] [US#] Description · path`

- Every path starts with its repository; the clones sit side by side.

> **Ticking**: when the desktop pull request merges.

> **Merging**: every pull request turns on auto-merge with a merge commit when it is opened.

---

## Phase 1: Setup

- [x] **T001** Cut `features/083-atd-editors-validation` from `origin/develop` in the desktop; note `atd validate`'s result for each editor description ("no runtime") as the baseline · etalii.adp.ide.desktop

## Phase 2: The extension point

- [x] **T002** [US2] Test first, then add `CheckSource` to the capability registry: a source by name, given the document's text, the `check with` settings and the case's files, giving findings with severity, line, column and message · etalii.adp.ide.desktop/crates/adp-atd-runtime/src/capabilities/check_source.rs *2026-11-29*: done in desktop host pull request 184; the trait and its registry are in `crates/adp-atd-runtime/src/capabilities/mod.rs`, not a file of their own.
- [x] **T003** [US1] "An editor's": one article helper for every kind's message · etalii.adp.ide.desktop/crates/adp-atd-validate/src/cases.rs

## Phase 3: User Story 1, the runner (P1)

- [x] **T004** [US1] Test first on `plain-text.atd`'s two cases, then write the editor runner: open with `open`'s settings (refusing above `largestBytes`, binary, other encodings), read the outline, run the checks, compare refusal, outline and findings · etalii.adp.ide.desktop/crates/adp-atd-validate/src/editor.rs
- [x] **T005** [US1] `cases.rs` hands an editor's cases to the runner; `--json` reports them as a diagram's · etalii.adp.ide.desktop/crates/adp-atd-validate/src/cases.rs, lib.rs

## Phase 4: User Story 2, the sources (P1)

- [x] **T006** [P] [US2] The JSON module contributes `json` and `schema`, the schema read from the case's files only · etalii.adp.ide.desktop/modules/editors/json/src/capabilities.rs *2026-11-29*: done in pull request 184, as the new crate `adp-editor-checks`, which hands the JSON, YAML and XML modules' analyses to the registry; the modules have no `capabilities.rs` of their own. One source covers an editor's names (`json` with `schema`), since a module's analysis runs as a whole.
- [x] **T007** [P] [US2] The XML module contributes `xml`, `encoding`, `xsd` and `dtd` (`when: noXsd`) · etalii.adp.ide.desktop/modules/editors/xml/src/capabilities.rs *2026-11-29*: done in pull request 184, in `adp-editor-checks` as T006 says.
- [x] **T008** [P] [US2] The YAML module contributes `yaml`, each document checked in order · etalii.adp.ide.desktop/modules/editors/yaml/src/capabilities.rs *2026-11-29*: done in pull request 184, in `adp-editor-checks` as T006 says.
- [x] **T009** [US2] `adp_shell::capabilities()` assembles them; a missing source is reported once per case (ATD §13.4) · etalii.adp.ide.desktop/crates/adp-shell/src/lib.rs

## Phase 5: User Story 3, the outline (P2)

- [x] **T010** [US3] The Markdown editor's outline through `reader.markdown`; test on `guide-md` · etalii.adp.ide.desktop/crates/adp-atd-validate/src/editor.rs

## Phase 6: Polish

- [x] **T011** A test per editor holding its cases to what is listed, each listed difference with its reason, the list held both ways · etalii.adp.ide.desktop/crates/adp-shell/tests/editors.rs *2026-11-29*: done in pull request 184, as `crates/adp-editor-checks/tests/editors.rs`: all 25 cases pass (plain text 2, Markdown 2, JSON 6, XML 9, YAML 6), so nothing is listed.
- [x] **T012** The WebAssembly `atd/validate` gives the same results (SC-003); what libxml2 keeps out of it is listed by name · etalii.adp.ide.desktop/crates/adp-atd-lsp *2026-11-29*: done in pull request 184: JSON and YAML give the same results in WebAssembly; the XML editor's check sources are missing there, since libxml2 is not built for it, which `validate.mjs` lists by name.
- [x] **T013** Show that validating an editor case opens no file and writes none (SC-004) · etalii.adp.ide.desktop/crates/adp-atd-validate/tests/ *2026-11-29*: done in desktop host pull request 223: a case held in memory only passes as the one on disk, and the files on disk are what they were.
- [x] **T014** Run fmt, clippy, the tests, `atd record --check`; open the pull request naming this folder and the etalii.adp commit; turn on auto-merge · etalii.adp.ide.desktop *2026-11-29*: pull request 184, opened 2026-11-23, merged 2026-11-29 after a merge of `develop`; its macOS check had failed only because no runner took the job.
- [x] **T015** Tick T001 to T014 once T014's pull request merges · etalii.adp/specs/083-atd-editors-validation/tasks.md
