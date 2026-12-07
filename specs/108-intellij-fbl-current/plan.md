# Implementation Plan: IntelliJ's FBL Library at the Current FBL

**Branch**: `features/108-intellij-fbl-current` (cloud sessions: `claude/<name>`) | **Date**: 2026-12-07 | **Spec**: [intellij-fbl-current.spec.md](intellij-fbl-current.spec.md)

**Input**: Feature specification from `specs/108-intellij-fbl-current/intellij-fbl-current.spec.md`, approved by Peter on 2026-12-07 with the target "the current FBL", which is **FBL 0.28** at planning time (`specifications/fbl/FBL-specification.md`, etalii.adp `023a30d4`).

## Summary

The `fbl` module of etalii.adp.ide.intellij reads FBL 0.1 plus the insert constant of 0.8, in the `yaml`, `json`, `xml` and `lines` families. This feature brings it to FBL 0.28 so that etalii.adp's whole FBL conformance corpus, copied once at one commit, passes, and the bindings today's tool definitions name load and round-trip their examples.

The approach (research R1 to R8):

- **One corpus copy and a ratchet.** The corpus is copied once into `fbl/testdata/conformance/`, replacing the 0.1 and 0.8 copies. A ratchet file lists every corpus test that does not pass yet, with the FBL construct it waits on. The build fails when a listed test passes, so that its line must go, and when a test not listed fails. Every pull request is green and the list only shrinks. The feature is done when the list is empty (SC-001).
- **Versions and degradation first.** The loader learns the versions up to 0.28, warns on a newer one (FR-015), and reports a construct it does not read yet while keeping the text it governs (FR-016, FBL 15.1). After this step every corpus binding loads, and every later step turns warnings into readings.
- **Constructs in FBL's own order.** These are grouped by what they touch:
  - the tree families' rules and slots (0.2 to 0.6, 0.8, 0.10, 0.14);
  - the registration (0.7 blocks, 0.12 identities, 0.20, 0.21);
  - YAML writing (0.22, 0.24, 0.25, 0.27, 0.28);
  - folder subjects (0.26);
  - the `bullets` family (0.7, 0.19);
  - links (0.23, section 17);
  - the `grammar` family (0.9, 0.11 to 0.13, 0.15 to 0.18), last.
- **The `grammar` family needs an LALR(1) builder on the JVM.** Peter's rule (2026-10-23) is that every Lark/LALR(1) use goes through his EtAlii.Lark packages, which exist for Rust, TypeScript and .NET but not for the JVM. The plan takes a Java port of EtAlii.Lark as the dependency of that phase (R3). Peter decides this on a decision card, because the port is new work in his own repository.
- **Tool definitions as a second corpus.** The bindings and example documents that etalii.adp's `definitions/` name are copied at the same commit into `fbl/testdata/definitions/`. A test loads every binding and saves every example back without an edit (FR-013, FR-014).

## Technical Context

**Language/Version**: Java at the language level `gradle.properties` sets (`javaVersion=25`), compiled with `-Xlint:all -Werror` (the module's rule of no warnings).

**Primary Dependencies**:
- The module's own YAML, JSON and XML readers and its own CEL subset (`etalii.adp.fbl.expression`). No new dependency for them.
- For the `grammar` family, EtAlii.Lark for the JVM (R3). It is Apache-2.0, Peter's own, and the only new runtime dependency.

**Storage**: Files only. The corpus and definitions copies under `fbl/testdata/` are byte-for-byte blobs of one etalii.adp commit, with `SHA256SUMS`.

**Testing**:
- JUnit 5 in `fbl/src/test/java/etalii/adp/fbl/`. The relevant suites are `conformance/ConformanceFixturesTest`, `conformance/CorpusUnchangedTest`, the new `conformance/PendingRatchetTest` and `definitions/DefinitionBindingsTest`, and the existing `real/` tests.
- The real-IDE tests of the FreeMind and draw.io tools stay as they are (FR-018).

**Target Platform**: The IntelliJ Platform release of `platformVersion` (2026.2.3). The library itself imports nothing from the platform (`HostFreeTest`).

**Project Type**: A library module (`:fbl`) inside the IntelliJ plug-in build.

**Performance Goals**:
- The corpus tests run within the module's current test time plus a few minutes: about 1,150 tests today, and every fixture is small.
- A grammar is built once per loaded binding and cached for the binding's life (R3).

**Constraints**:
- FBL section 16's limits (`LimitsTest`) hold for every new construct.
- No network at runtime.
- Byte-for-byte round trips (FR-008).
- The cloud container cannot build the module: Gradle's IntelliJ repositories answer 403 there. Builds run in the pull request's CI and on Fractal or the Mac mini (R7).

**Scale/Scope**:
- 19 example bindings, 113 round-trip fixtures, 21 refused bindings and the registrations of `specifications/fbl/` at 0.28.
- The bindings and examples of `definitions/`.
- The library has 131 main source files today. Expect roughly that again in new code, the `grammar` family being the largest part.

## Constitution Check

*GATE: checked before Phase 0 and again after Phase 1.*

etalii.adp constitution (`.specify/memory/constitution.md`):

| Principle | Check | Result |
| --- | --- | --- |
| I. One Source of Truth | The library implements FBL as specified. A disagreement with the corpus or with another host is raised in etalii.adp (spec edge case), never settled in the library. Stale fixtures are fixed in etalii.adp first, as PR 1098 did. | Pass |
| II. Implementable from the Document Alone | No change to FBL. The feature tests the document's own examples and fixtures. | Pass |
| III. Precise Normative Language | No change to FBL. The library keeps CEL, as FBL 2.4 requires. | Pass |
| IV. Versioned Specifications | The library states the FBL version it reads (`FblDocumentLoader`) and warns on a newer one (FBL 2.7). | Pass |
| V. Simplicity | Every construct added is one the corpus or a current definition uses. The one new dependency (EtAlii.Lark for the JVM) is required by Peter's Lark rule and by FR-002. | Pass |
| VI. No Rider warnings in C# | No C# is written. | N/A |

etalii.adp.ide.intellij principles (`.specify/memory/repositories/etalii.adp.ide.intellij.md`, 2.2.0):

| Principle | Check | Result |
| --- | --- | --- |
| I. Native IntelliJ Platform Citizenship | No editor, undo or registration behaviour changes. The library stays host-free (`HostFreeTest`). | Pass |
| II. The Text File Is the Source of Truth | This is the feature's core: FR-008, byte-for-byte saves, and text the library does not read is kept (FR-016). | Pass |
| III. One Framework, Many Tools | The families stay separate packages under `family/`. A new family does not change another. The `grammar` family depends on the Lark package, not on another family. | Pass |
| IV. Test-First, Against Real Files | The corpus fixtures are the tests and exist before the code. The ratchet makes each one seen failing before it passes. Real files: the definitions' examples and the standalone host's files (`real/`). | Pass |
| V. Simplicity | See above. The platform offers no LALR(1) builder, so the Lark package is justified. | Pass |
| Platform constraints: Apache-2.0-compatible dependencies | EtAlii.Lark is Apache-2.0. It is not bundled by the platform: the "SHOULD" is departed from, with its reason in Complexity Tracking. | Pass (justified) |

Re-check after Phase 1: the design adds `fbl/testdata/definitions/`, the ratchet file and the `family/bullets` and `family/grammar` packages, and the gates above still hold.

## Project Structure

### Documentation (this feature)

```text
specs/108-intellij-fbl-current/
├── intellij-fbl-current.spec.md   # the specification (approved)
├── plan.md                        # this file
├── research.md                    # Phase 0: decisions R1-R8
├── data-model.md                  # Phase 1: corpus copy, ratchet, constructs, findings
├── quickstart.md                  # Phase 1: how to check the result on Fractal and in CI
├── contracts/
│   ├── corpus-copy.md             # the copies under fbl/testdata/ and how they are made
│   ├── pending-ratchet.md         # the ratchet file and its test
│   ├── version-and-degradation.md # what loading a binding reports, per version
│   └── lark-jvm.md                # what the grammar family needs from EtAlii.Lark for the JVM
├── checklists/requirements.md
└── tasks.md                       # Phase 2 (/speckit-tasks, after Peter approves this plan)
```

### Source Code (etalii.adp.ide.intellij)

```text
fbl/
├── build.gradle.kts                           # + EtAlii.Lark for the JVM (grammar phase only)
├── src/main/java/etalii/adp/fbl/
│   ├── document/                              # loader: versions to 0.28, newer-version warning, new properties
│   ├── family/{yaml,json,xml,lines}/          # constructs 0.2-0.28 of the tree and line families
│   ├── family/bullets/                        # new: FBL 0.7, 0.19
│   ├── family/grammar/                        # new: FBL 0.9, 0.11-0.13, 0.15-0.18, on EtAlii.Lark
│   ├── links/                                 # new: FBL section 17 (0.23)
│   ├── registration/                          # blocks, identities, layoutPoint, newline
│   ├── routing/                               # folder listing (0.26), glob rules
│   ├── plan/, rule/, text/                    # add-position, move, retype, member insert, empty
│   └── ...
├── src/test/java/etalii/adp/fbl/
│   ├── conformance/ConformanceFixturesTest    # reads the one copy
│   ├── conformance/CorpusUnchangedTest        # SHA256SUMS of both copies
│   ├── conformance/PendingRatchetTest         # new
│   ├── definitions/DefinitionBindingsTest     # new: FR-013, FR-014
│   └── real/                                  # unchanged, divergences re-checked (FR-019)
└── testdata/
    ├── conformance/                           # ONE copy of specifications/fbl/ at one commit
    ├── definitions/                           # new: bindings + examples that definitions/ name
    ├── pending.json                           # new: the ratchet, empty at the end
    ├── baseline/, real/, divergences.json     # unchanged
    └── (conformance-0.8/ removed)
scripts/sync-fbl-corpus.sh, .ps1               # new: copies both corpora at a commit, writes SHA256SUMS, --check
```

**Structure Decision**: All code goes into the existing `:fbl` module. New families are sibling packages under `family/`, and links are a package of their own. No other module changes, apart from `build.gradle.kts` for the Lark dependency. The FreeMind and draw.io modules do not use the library and are not touched.

## Delivery

Pull requests to etalii.adp.ide.intellij, each green on the ratchet, in this order:

1. **Corpus, ratchet, versions.**
   - The one copy at the planning commit (or newer), with `definitions/` beside it.
   - `pending.json` lists every failing test with its construct.
   - The loader accepts versions up to 0.28, warns on a newer one, and reports unsupported constructs.
   - PR 42 is closed in favour of this.
2. **Tree families, 0.2 to 0.6:** ids derived from the specification, add-position, move, retype, nested levels, written text and `read`, `fallback`, `quoted`, `empty`.
3. **Tree families, 0.8 to 0.14:** constant (already in), `origins` and `byOrigin`, `refusals`, `secondary`, `{key:lower}`, template fixtures and `expectFiles`, the flow sequences of 0.10, and member inserts (0.14).
4. **Registration and YAML writing:** blocks (0.7), identities and `kind`/`ordinal` (0.12), `layoutPoint` (0.20), `newline` (0.21), `stream` (0.22), `newKeys` (0.24), `keepStyle` (0.25), the one-line literal and in-place retype (0.27), and `leadingComments` (0.28).
5. **Folder subjects (0.26) and the `bullets` family (0.7, 0.19).**
6. **Links (0.23, section 17)** and list-valued header values.
7. **The `grammar` family**, on EtAlii.Lark for the JVM, once its first release exists (R3).
8. **Close-out:**
   - `pending.json` is empty.
   - The corpus is re-copied at the newest etalii.adp commit if FBL moved on.
   - `divergences.json` is re-checked.
   - T029 of spec 104 and this feature's tasks are ticked in etalii.adp.

Each pull request gets auto-merge (merge commit) as soon as it is opened. Its description names this folder and the etalii.adp commit the tasks were taken from.

## Complexity Tracking

| Departure | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| A runtime dependency the platform does not bundle (EtAlii.Lark for the JVM) | FR-002 requires the `grammar` family, which builds an LALR(1) grammar from the binding at load time (FBL 4.9, 14.1). Peter's rule sends every Lark/LALR(1) use through his packages. | An LALR(1) builder written inside the module breaks the Lark rule. Leaving the family out breaks FR-002 and leaves 11 + 18 + 10 + 3 grammar fixtures failing. |
| A ratchet file of failing tests | It keeps every pull request green across about seven deliveries while the corpus is already the full one. | Copying the corpus piece by piece breaks FR-009 (one commit), and a red build for weeks blocks auto-merge. |
