# Tasks: IntelliJ's FBL Library at the Current FBL

**Input**: Design documents from `specs/108-intellij-fbl-current/` ([plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)), against FBL 0.28 (etalii.adp `023a30d4`).

**Repositories**:
- Paths start with the repository: `etalii.adp.ide.intellij/...`, `etalii.adp/...`, and `EtAlii.Lark/...` for vrenken/EtAlii.Lark.
- The clones sit side by side.
- A task whose code lands in another repository is ticked here only once that repository's pull request is merged.

**Tests**: The specification's acceptance scenarios are tests (IntelliJ principle IV, test-first). The corpus fixtures are the tests of US1. The ratchet ([contracts/pending-ratchet.md](contracts/pending-ratchet.md)) makes each one be seen failing before it passes, so no separate test task precedes each construct.

**Builds**:
- The cloud container cannot build the IntelliJ module (research R7).
- Each pull request's CI is the gate.
- Full local runs go on the Mac mini, or on Fractal in PowerShell ([quickstart.md](quickstart.md)).

**Delivery**: The plan's eight IntelliJ pull requests, marked **[PR n]**. Every pull request:
- is green on the ratchet;
- gets auto-merge (merge commit) when it is opened;
- names this folder and the etalii.adp commit its tasks were taken from.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an unfinished task).
- **[Story]**: US1 to US4 of the specification.

---

## Phase 1: Setup (shared, [PR 1])

**Purpose**: One corpus copy at one commit, the definitions copy, and the script that makes both.

- [x] T001 Write `etalii.adp.ide.intellij/scripts/sync-fbl-corpus.sh` as [contracts/corpus-copy.md](contracts/corpus-copy.md) says.
  - Options: `--adp`, `--adp-ref`, `--standalone`, `--standalone-ref`, `--check`.
  - Copy from git objects with `core.autocrlf=false`, and empty both target folders first.
  - Write `SHA256SUMS` and `README.md` (source, commit(s), licence, how to copy again).
  - The definitions list is read from `definitions/**/*.dis` and `*.des` at `--adp-ref`. A `raw.githubusercontent.com/etalii-adp/etalii.adp.ide.standalone/develop/<path>` address is copied from `<path>` at `--standalone-ref`. A bare file name is looked up beside the definition, then in the standalone module of that name.
  - `--check` reads no other repository.
- [x] T002 [P] Write `etalii.adp.ide.intellij/scripts/sync-fbl-corpus.ps1`, behaving exactly as T001 (parameters `-Adp`, `-AdpRef`, `-Standalone`, `-StandaloneRef`, `-Check`), for Windows PowerShell 5 and PowerShell 7.
  - Shipped in etalii.adp.ide.intellij PR 43 untested: the cloud session had no PowerShell. Its first run on Fractal is part of quickstart step 1.
- [x] T003 Run T001 at etalii.adp `develop` and etalii.adp.ide.standalone `develop`. This fills:
  - `etalii.adp.ide.intellij/fbl/testdata/conformance/`: bindings, `*.lark`, `fixtures/`, `refused/`, `registrations/`, `links-example/`, `fbl.schema.json`;
  - `etalii.adp.ide.intellij/fbl/testdata/definitions/`: `etalii.adp/definitions/...` and `etalii.adp.ide.standalone/src/...`, paths kept.

  Delete `etalii.adp.ide.intellij/fbl/testdata/conformance-0.8/`. Confirm `.gitattributes` still keeps `fbl/testdata/**` from line-ending conversion.
- [x] T004 Extend `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/conformance/CorpusUnchangedTest.java` to check both `conformance/SHA256SUMS` and `definitions/SHA256SUMS`. It fails on a file that is changed, missing, or not listed.
- [x] T005 Add a step to the `build` job of `etalii.adp.ide.intellij/.github/workflows/build.yml` that runs `scripts/sync-fbl-corpus.sh --check`.

**Checkpoint**: The copies are in place and recorded at one commit each (FR-009, FR-012). Tests that read them may now fail; Phase 2 holds them.

---

## Phase 2: Foundational (blocking, [PR 1])

**Purpose**: The ratchet, and a loader that loads every corpus binding, so that every later pull request is green and only turns warnings into readings.

- [x] T006 Add `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/conformance/CorpusTests.java`. It enumerates the corpus tests with the ids of [data-model.md](data-model.md):
  - `binding:<file>`, `fixture:<folder>`, `refused:<file>` and `registration:<file>` from `testdata/conformance/`;
  - `definition:<binding path>#<fragment>` from `testdata/definitions/`.

  The ids are stable across copies, and each test is runnable on its own.
  - As built (etalii.adp.ide.intellij PR 43): no separate `CorpusTests` class. The existing parameterized tests (`LoadingTest`, `ConformanceFixturesTest`, the reading and writing tests) are the corpus tests, and a JUnit extension, `support/PendingTests.java`, judges them. A test id is `<TestClass>#<method>(<arguments>)`, as JUnit names the invocation, in place of the `binding:`/`fixture:` ids of data-model.md.
- [x] T007 Add `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/conformance/PendingRatchetTest.java`, as [contracts/pending-ratchet.md](contracts/pending-ratchet.md) says:
  - a passing test that is listed fails with "<id> passes now; remove its line from pending.json";
  - a failing test that is not listed fails with its own failure;
  - an unknown id fails;
  - a listed test that fails is reported with its construct.
- [x] T008 Make `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/conformance/ConformanceFixturesTest.java` read the one copy through `CorpusTests` and skip the ids listed in `testdata/pending.json`, so that the ratchet alone judges them. Remove its reading of `conformance-0.8/`.
- [x] T009 In `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/FblDocumentLoader.java`:
  - add `SUPPORTED = "0.28"` beside `SUPPORTED_MAJOR`;
  - accept every 0.x up to 0.28;
  - for a newer 0.x, load with one warning `fbl.newer-version`: "This binding declares FBL 0.x; this library reads FBL 0.28." (FR-015, FBL 2.7, [contracts/version-and-degradation.md](contracts/version-and-degradation.md));
  - keep the error for another major version.

  Add the code to `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/FindingCodes.java`.
  - As built (etalii.adp.ide.intellij PR 43): `SUPPORTED` is `0.1` and is raised as each construct lands, so the warning names what the library reads today. The codes live in `document/Constructs.java` beside the construct table; there is no `FindingCodes.java`.
- [x] T010 Stop refusing unknown properties in `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/BindingReader.java` and `BindingChecker.java`.
  - Report each property, family or construct the library does not read with one warning `fbl.unsupported-construct`, naming the property path, its FBL version and its section (FR-016).
  - Keep refusing what FBL 14.1 refuses.
  - The table of constructs and versions lives in one new class, `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/Constructs.java`, the "Construct support" of data-model.md.
- [ ] T011 Make a reading keep the text an unsupported construct governs:
  - Deferred from PR 1 to a later IntelliJ pull request (with T048).
  - no splice touches it;
  - a save without an edit returns the bytes read;
  - a family the library lacks opens its body as unreadable-but-kept, with the warning.

  Do this in `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/plan/` and `.../family/` (FBL 15.1, 0.17).
- [x] T012 Run the module's tests (CI or Fractal) and write `etalii.adp.ide.intellij/fbl/testdata/pending.json` from every failing corpus and definitions test.
  - etalii.adp.ide.intellij PR 43: 236 entries (grammar 154, bullets 34, the rest spread over FBL 0.2-0.22). The `blocks` family was already read by the library, so research R2 was wrong to list it as missing.
  - Keys are sorted.
  - Each entry has `construct`, `fbl` and `section`, taken from research R2.
  - Then `PendingRatchetTest` passes.
- [x] T013 Close etalii.adp.ide.intellij PR 42 with a comment naming the pull request of T001-T012, which supersedes it.

**Checkpoint**: Every corpus binding loads, the build is green, and `pending.json` lists what is left. **[PR 1] merges here.**

---

## Phase 3: User Story 1 - The conformance corpus passes as a whole (Priority: P1) 🎯 MVP

**Goal**: Every test of the one corpus copy passes (FR-001 to FR-012, SC-001).

**Independent Test**: [quickstart.md](quickstart.md) step 2: `:fbl:test --tests "etalii.adp.fbl.conformance.*"` passes and `pending.json` has no `binding:`, `fixture:`, `refused:` or `registration:` line.

Each task below removes from `pending.json` the lines its construct unblocks, in the same pull request.

### Tree families, FBL 0.2 to 0.6 ([PR 2])

- [x] T014 [US1] Ids derived by the tool type's specification. The library takes them from the host through `IdRequest` (`typeMap`, DISL id strategy, `by: "id"` references; FBL 5.1, 5.3, 5.7; FR-004). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/IdRequest.java` and `.../rule/`. (PR 44: the ids come from the runner's `NaturalIds`, as in standalone.)
- [x] T015 [US1] Add with a position, move and retype, planned as FBL 6.4 and 11.2 say (0.2). Include the fixture edits `move` and `add` with `position` (0.3, FBL 15.3). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/plan/` and the fixture runner in `.../conformance/ConformanceFixturesTest.java`.
- [x] T016 [US1] One binding per format family chosen by the files it claims (0.3, FBL 1.2, 8.1). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/routing/`. Already met by `routing/Router.candidates`, which chooses by the files each binding claims: PR 44 changed nothing for it.
- [x] T017 [US1] Nested levels created by an `at: "end"` insert, attributes written through `child` into a created mapping, and `remove-empty-levels` (0.4, FBL 5.2, 6.2), in `yaml` and `json`. Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/yaml/`, `.../family/json/`, `.../plan/`.
- [x] T018 [US1] Written text (FBL 4.1.5), the slot's `read`, `fallback`, `quoted`, CEL's `text` and `style`, and the fixture's `read` and add `slot` (0.5, FBL 2.4, 5.2, 7.4, 15.3). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/yaml/YamlScalars.java`, `.../rule/`, `.../expression/CelContext.java`.
- [x] T019 [US1] Several slots for one attribute and the `or` of slots (FBL 5.2), the largest group of PR 42's failures. File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/AttributeBinding.java` and `.../rule/`. Done in etalii.adp.ide.intellij PR 44 for several slots; the `or` of slots is FBL 0.15 and stays reported by `Constructs` until the grammar family arrives, where its fixtures use it.
- [x] T020 [US1] The `empty` rule decides a new entry's key: `keep`, `remove`, `refuse` (0.6, FBL 5.2, 6.2, 6.4). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/plan/`.

### Tree families, FBL 0.8 to 0.14 ([PR 3])

- [x] T021 [US1] `origins` per rule and `byOrigin` per resource. One open body keeps one model per origin, sharing one history. A header naming a missing resource opens the reading empty with `fbl.missing-resource` (0.10, FBL 5.1, 7.4, 8.2, 9.1, 9.2). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/rule/`, `.../registration/`, `.../history/`.
- [x] T022 [P] [US1] `refusals`, `secondary` slots, writing through `child` into an add's mapping, and the template placeholder `{key:lower}` (0.10, FBL 5.2, 6.2, 13). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/`, `.../plan/`, `.../routing/`.
- [x] T023 [P] [US1] Flow sequences in `yaml`: an empty one is opened into a block sequence, a one-line one takes and gives up items, and a multi-line one refuses an insert (0.10, FBL 4.3, 6.2). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/yaml/FlowReader.java` and `YamlFamily.java`.
- [x] T024 [US1] Fixture `template` and `expectFiles` in the fixture runner (0.10, FBL 15.3). File: `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/conformance/ConformanceFixturesTest.java`.
- [x] T025 [US1] An insert of a member under a captured key: `at` ending in `{capture}`, `place` among members, `skeleton`, and `refusals.key` / `refusals.duplicate` (0.14, FBL 6.2), in `yaml` and `json`. Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/plan/`, `.../family/yaml/`, `.../family/json/`.

### Registration and YAML writing ([PR 4])

- [x] T026 [US1] `registration.blocks`: their order, keyed or not, and whether writes are history steps (0.7, FBL 8.1, 8.4). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/registration/`.
- [x] T027 [US1] Identities with `kind` and `ordinal`, entries moving with their key, an id first stored being written with the next write and not being a history step, and `legacyIdentities` as a JSON array of `{id, kind, key}` (0.12, FBL 5.3, 8.6, 8.7). The legacy object form is not read. File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/registration/`.
- [x] T028 [P] [US1] `registration.layoutPoint` `corner` / `anchor` (0.20, FBL 8.3), with the anchor taken from the host, and `registration.newline` `crlf` / `lf` (0.21, FBL 8.4) (FR-006). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/registration/RegistrationSettings` usage and its writer.
- [x] T029 [P] [US1] `body.stream` `first` / `documents`: the root is a sequence of documents, a new document is inserted with its own `---` line, a document is removed with its span, and a marker is evaluated on the first document. It is refused outside `yaml` (0.22, FBL 4.3, 6.2, 12.2, 14.1). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/yaml/`, `.../document/BodySettings.java`.
- [x] T030 [US1] YAML writing from FBL 0.24 to 0.28 (FBL 6.2, 6.3, 6.4). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/yaml/` and `.../plan/`.
  - `insert.newKeys` `in-order` / `after-first` (0.24).
  - `text.keepStyle` (0.25).
  - The one-line `literal` written `|-` (0.27).
  - Retype in place when a rule of the new type reads the same entry (0.27).
  - `remove.leadingComments` `remove` / `keep` (0.28).

### Folder subjects and the `bullets` family ([PR 5])

- [x] T031 [P] [US1] Folder subjects: file rules, `ignore`, no following of links, and `listing: true` handing a plugin the folder's listing (0.26, FBL 10). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/routing/` and `.../plugin/`.
- [x] T032 [US1] New package `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/bullets/`: the `bullets` family (0.7, FBL 4.8).
  - `sections` and `within`, and the `{continuation: true}` slot.
  - Word slots of `many` attributes (FBL 4.6).
  - Re-indenting moves (FBL 5.5, 6.3).
  - `emit` with literal brackets, a case-insensitive `map`, and an insert right after the header (FBL 5.2, 6.2).
  - `re-emit-line` on retype (FBL 6.4).
  - A fixture's `read` with a parent (FBL 15.3).
- [x] T033 [US1] The `under-heading` place of `bullets` inserts (0.19, FBL 6.2, 6.3). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/bullets/`.

### Links between documents ([PR 6])

- [x] T034 [US1] New package `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/links/` (0.23, FBL 17, FR-007):
  - the link text form `$<document-id>@<document-name>#<element-id>.<name-prop>=<name>`;
  - `document.id` of a binding;
  - resolution within a workspace that the host supplies;
  - load-time validation;
  - computed backlinks;
  - the findings `link.malformed`, `link.broken-document`, `link.broken-element` and `link.ambiguous-document`.
- [x] T035 [P] [US1] A header's `value` as a list of accepted values (0.23, FBL 5.6). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/document/HeaderSettings.java`.

### EtAlii.Lark for the JVM (Peter's choice, 2026-12-07; vrenken/EtAlii.Lark, Peter reviews and merges)

- [x] T036 [US1] Add `EtAlii.Lark/java/`, a Java port of EtAlii.Lark beside `rust/`, `typescript/` and `dotnet/`, providing what [contracts/lark-jvm.md](contracts/lark-jvm.md) lists:
  - build from Lark text in strict LALR(1);
  - refuse a conflict, naming it;
  - parse with byte ranges, rule and terminal names;
  - error positions with resumption at tokens the caller names;
  - comments and ignored tokens with their ranges;
  - Java only, no native code, Apache-2.0.
- [x] T037 [US1] Add to `EtAlii.Lark/java/` the test suite the other ports share: the same grammars give the same verdicts and trees. Include `structurizr.lark`, `wardley-map.lark`, `w3c-turtle.lark` and etalii.adp's `atd.flat.lark`.
- [x] T038 [US1] Add a release workflow for `EtAlii.Lark/java/`. Where it publishes (Maven Central or GitHub Packages) is decided in that repository. Cut its first release.

### The `grammar` family ([PR 7], after T038)

- [x] T039 [US1] Add the EtAlii.Lark release of T038 as a pinned dependency in `etalii.adp.ide.intellij/fbl/build.gradle.kts`, and keep `HostFreeTest` green.
- [x] T040 [US1] New package `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/grammar/` (0.9, FBL 4.9, 14.1):
  - the grammar, inline or a `.lark` file beside the binding, built at load and cached for the binding's life;
  - a conflict refuses the binding;
  - rules select nodes by name;
  - `{node}` slots with `match`;
  - a node's splice is its byte range;
  - unmapped text is kept;
  - `emit` for new entries, and removal with their lines.
- [x] T041 [US1] `recover`, including `nested` and `unclosed`, with reports at the line. Comments owned by their statement (0.9, 0.11, FBL 4.9, 7.4). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/grammar/`.
- [x] T042 [US1] The Structurizr constructs of 0.11 (FBL 4.9, 5.1, 5.2, 6.2, 6.3, 8.7, 9.3):
  - `escape`;
  - `create.after` and `pad`;
  - `gather`;
  - `opens`;
  - view `block` rules with `at`, `view`, `origins` and `insert`, and `selectedView`;
  - the legacy layout's case-insensitive keys and `fbl.duplicate-key`.

  File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/grammar/`.
- [x] T043 [US1] The Wardley constructs of 0.12 and 0.13, and `holds` (0.18) (FBL 4.9, 5.2, 6.3). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/grammar/`.
  - From 0.12: a block on the next line, segments in any order, and `items` with `separator`.
  - From 0.13: `split`, with sets written as a difference.
  - From 0.18: `holds`.
- [ ] T044 [US1] The Turtle constructs of 0.15 and 0.16 (FBL 4.9, 5.2, 6.3). File: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/family/grammar/`.
  - Selectors `..` and `+`.
  - The `or` of grammar slots.
  - `expand` through `prefixes`.
  - `ordinal` through `ordinals`.
  - `name`.
  - `escape` with `sequences`, `unicode`, `writes` and `requote`.
  - `body.order`.
  - The rest of the Turtle features of 0.16.

**Checkpoint**: `pending.json` holds no corpus line (SC-001).

---

## Phase 4: User Story 2 - A tool engineer uses a binding of today's tool definitions (Priority: P1)

**Goal**: Every binding a definition names loads, and every example round-trips (FR-013, FR-014, SC-002, SC-003).

**Independent Test**: [quickstart.md](quickstart.md) step 3.

- [ ] T045 [US2] Add `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/definitions/DefinitionBindingsTest.java`. It reads the binding table of `testdata/definitions/README.md`, loads each binding with no error-severity problem, and saves each example document and registration back without an edit, byte for byte. Its tests are the `definition:` ids of T006, so pending ones go through the ratchet. Can start right after Phase 2; its lines leave `pending.json` as the US1 constructs land.
- [ ] T046 [US2] Fix what the definitions use beyond the corpus fixtures, found by T045. If a definition's binding and FBL disagree, raise an issue in etalii.adp and do not settle it here (research R8). Files: `etalii.adp.ide.intellij/fbl/src/main/java/etalii/adp/fbl/...` as found.

**Checkpoint**: `pending.json` is `{}`.

---

## Phase 5: User Story 3 - A binding newer than the library is reported, not refused (Priority: P2)

**Goal**: FR-015, FR-016, SC-006. This is built in T009 to T011 and proven here.

**Independent Test**: [quickstart.md](quickstart.md) step 4.

- [x] T047 [P] [US3] Add `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/document/NewerVersionTest.java`:
  - A corpus binding with `fbl` raised to `0.99` loads with exactly one `fbl.newer-version` warning, which names 0.99 and 0.28.
  - A binding with `fbl` `1.0` is refused.
- [ ] T048 [P] [US3] Add `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/document/UnsupportedConstructTest.java`. A binding in the `blocks` family, and one with an unknown property of a newer version:
  - each loads with one `fbl.unsupported-construct` warning naming it;
  - its body saves back byte for byte without an edit;
  - an edit elsewhere leaves the governed text byte for byte.

  Write this test first and see it fail against the 0.1 loader.

---

## Phase 6: User Story 4 - What works today keeps working (Priority: P2)

**Goal**: FR-017 to FR-019, SC-004.

**Independent Test**: [quickstart.md](quickstart.md) step 5.

- [ ] T049 [US4] Keep the baseline tests under `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/` (`BaselineCoverageTest`, `baseline/`, `LimitsTest`) green in every pull request. A 0.1 binding reads exactly as before (FR-017). Each pull request's CI is the check.
- [ ] T050 [US4] Re-check `etalii.adp.ide.intellij/fbl/testdata/divergences.json` against the real-file tests in `etalii.adp.ide.intellij/fbl/src/test/java/etalii/adp/fbl/real/`. Remove each entry that no longer occurs, and keep only those that still do (FR-019).
- [ ] T051 [US4] Run `gradlew build` and `gradlew integrationTest` on the Mac mini or Fractal for the last pull request ([PR 8]). The FreeMind, draw.io and real-IDE tests pass (FR-018).

---

## Phase 7: Polish & close-out ([PR 8])

- [ ] T052 If FBL moved on after `023a30d4`:
  - re-run `etalii.adp.ide.intellij/scripts/sync-fbl-corpus.sh` at the newest etalii.adp and standalone `develop`;
  - implement what the new tests need;
  - leave `pending.json` at `{}` (research R1).
- [ ] T053 [P] Update `etalii.adp.ide.intellij/fbl/testdata/conformance/README.md` (written by the script) and the library's own notes on supported FBL in `etalii.adp.ide.intellij/docs/` to say FBL 0.28 and the `blocks` family's state.
- [ ] T054 [P] Add a line to the `Unreleased` section of `etalii.adp.ide.intellij/CHANGELOG.md` only if a user sees a change. The library is used by no tool yet, so most likely none is needed; say so in the pull request.
- [ ] T055 Tick spec 104's T029 in `etalii.adp/specs/104-akmeon-website/tasks.md` and fill its row in `etalii.adp/specs/104-akmeon-website/record.md`, naming the IntelliJ pull requests (SC-005).
- [ ] T056 Write `etalii.adp/specs/108-intellij-fbl-current/record.md`:
  - the pull requests;
  - the commits copied;
  - the EtAlii.Lark release;
  - departures from the plan;
  - the issues raised in etalii.adp.

  Tick this file's tasks as their pull requests merge.

---

## Dependencies & Execution Order

- **Setup (T001-T005) → Foundational (T006-T013)**: [PR 1]. It blocks everything after it.
- **US1, tree families**: [PR 2] (T014-T020), then [PR 3] (T021-T025).
- **US1, registration and YAML writing ([PR 4], T026-T030)**: after [PR 2]. T028 and T029 need no other task of [PR 4].
- **US1, folders and bullets ([PR 5], T031-T033)**: after [PR 2]. T031 is independent of T032 and T033.
- **US1, links ([PR 6], T034-T035)**: after [PR 2].
- **EtAlii.Lark (T036-T038)**: independent of every IntelliJ task, so it can start at once, in vrenken/EtAlii.Lark.
- **The grammar family ([PR 7], T039-T044)**: after T038 and [PR 2].
- **US2 (T045)**: after Phase 2. T046 after US1.
- **US3 (T047-T048)**: after T009-T011, in [PR 1] or [PR 2].
- **US4 (T049)**: in every pull request. T050-T051 in [PR 8].
- **Close-out (T052-T056)**: after all of the above.

## Parallel Opportunities

- T002 beside T001.
- T036-T038 (EtAlii.Lark) beside all of [PR 1] to [PR 6].
- Within [PR 3]: T022 and T023.
- Within [PR 4]: T028 and T029.
- [PR 5] and [PR 6] in parallel, in different packages, once [PR 2] merged.
- T047 and T048.

## Implementation Strategy

- **MVP**: [PR 1] plus [PR 2].
  - The one corpus copy, the ratchet, the loader at 0.28 with its warnings, and the 0.2 to 0.6 constructs.
  - This already ends the two-copy state of spec 104 and makes the IntelliJ library load every current binding.
- **Then**: one pull request per group, each shrinking `pending.json`.
- **Grammar**: the `grammar` family comes last, when EtAlii.Lark for the JVM is released.
- **Done**: when `pending.json` is `{}`, the full build passes on the Mac mini or Fractal, and spec 104's T029 is ticked.
