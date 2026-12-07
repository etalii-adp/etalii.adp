# Research: IntelliJ's FBL Library at the Current FBL

Phase 0 of the plan. Each decision gives what was chosen, why, and what else was weighed. Sources: FBL 0.28 (etalii.adp `023a30d4`), the `fbl` module of etalii.adp.ide.intellij `develop`, IntelliJ PR 42 (the corpus at 76c6db5, 109 failures), and the VS Code and standalone FBL libraries.

## R1. The target version

- **Decision**: FBL 0.28, the version `specifications/fbl/FBL-specification.md` states at planning time. If FBL moves on before the close-out pull request, the corpus is copied again at the newest commit and whatever the newer fixtures need is added in that pull request. The spec approval says "the current FBL".
- **Rationale**: Peter's approval card ("Approve, target the current FBL"). Between 0.23, named in the spec's input, and 0.28 are five small additions, all to YAML writing and folders:
  - `newKeys` (0.24);
  - `text.keepStyle` (0.25);
  - `listing` (0.26);
  - the one-line literal and in-place retype (0.27);
  - `leadingComments` (0.28).
- **Alternatives**: Stopping at 0.23 was the card's second option, not chosen.

## R2. The gap, construct by construct

The library today has these:

| Area | What it has |
| --- | --- |
| Families | `yaml`, `json`, `xml`, `lines` |
| Rules | `place`, `within`, `child` |
| Values | `origins`/`byOrigin` (partial), `constant` (0.8), `newline`, `empty` |
| Other | its own CEL, the registration's `layout:`, routing and markers |

It lacks the rows below. "Fixtures" counts the corpus's round-trip fixtures whose name starts with that prefix and that need the row, as far as PR 42's failures show.

| FBL | Construct | Section | Family | Fixtures that need it |
| --- | --- | --- | --- | --- |
| 0.2 | add with position, move, retype; ids derived by the specification (`typeMap`, DISL id strategy) | 5.1, 6.4, 11.2 | all | insert-*, hierarchical-*, causal-* |
| 0.3 | one binding per family, `by: "id"` references, fixture edits `move`/`add`+`position` | 1.2, 5.2, 15.3 | all | knowledge-*, insert-* |
| 0.4 | nested levels created by an insert, `remove-empty-levels` | 5.2, 6.2 | yaml, json | agent-*, insert-* |
| 0.5 | written text, `read`, `fallback`, `quoted`, `text`/`style` in CEL, fixture `read` | 2.4, 4.1.5, 5.2, 15.3 | all | value-*, yaml-*, sankey, supply |
| 0.6 | `empty` decides a new entry's key | 5.2, 6.2 | yaml, json | insert-* |
| 0.7 | `bullets` family, `continuation`, re-indenting moves, `registration.blocks`, word slots of `many` | 4.8, 5.2, 8.1, 8.4 | bullets, lines | hierarchical-*, bullets-*, registration-* |
| 0.10 | `origins` per rule (complete), `byOrigin`, `refusals`, `secondary`, `{key:lower}`, flow sequences, fixture `template` and `expectFiles` | 5.1, 5.2, 6.2, 8.2, 13, 15.3 | yaml, json | databricks-* |
| 0.12 | identities with `kind` and `ordinal`, `legacyIdentities` array form | 5.3, 8.6, 8.7 | all | wardley-* |
| 0.14 | insert of a member under a captured key | 6.2 | yaml, json | databricks-* |
| 0.19 | `under-heading` place | 6.2 | bullets | behavior |
| 0.20 | `registration.layoutPoint` | 8.3 | all | causal-* |
| 0.21 | `registration.newline` | 8.4 | all | (helm, ansible definitions) |
| 0.22 | `body.stream` | 4.3, 6.2 | yaml | openslo-* |
| 0.23 | links between documents, `document.id`, list-valued header `value` | 5.6, 17 | all | links-*, knowledge-* |
| 0.24-0.28 | `newKeys`, `keepStyle`, `listing`, one-line literal, in-place retype, `leadingComments` | 4.1, 6.2, 6.3, 6.4, 10 | yaml, folders | timeline-*, post-* |
| 0.9, 0.11-0.13, 0.15-0.18 | the `grammar` family: grammar build at load, `{node}` slots, `match`, `recover`, `nested`/`unclosed`, comments, `escape`, `create.after`/`pad`, `gather`, `opens`, view blocks, `split`, `..`/`+` selectors, `or`, `expand`/`prefixes`, `ordinal`, `name`, `sequences`, `body.order`, `holds`, and 0.17's degradation | 4.9, 5.2, 6.3, 14.1, 15.1 | grammar | grammar-*, structurizr-*, wardley-*, w3c-* |

- **Decision**: Implement in the order of the plan's Delivery section: tree families, then registration and YAML writing, then `bullets`, then links, then `grammar`. In that order each step depends only on earlier ones, and the most fixtures turn green earliest.
- **Rationale**: The `grammar` family is the largest piece and has an outside dependency (R3). Putting it last keeps it from holding the rest back.
- **Alternatives**: Version by version (0.2, 0.3, …). Rejected because the versions interleave families: 0.7 alone touches `bullets`, `lines` and the registration.
- **Not needed**: The `blocks` family (FBL 4.7). No corpus binding or definition uses it today: only `structurizr.fbl` mentions blocks, and in the `grammar` family's sense. It is reported as an unsupported family per FR-016 until a binding needs it (Principle V), and recorded so in the library's support notes.

## R3. An LALR(1) builder for the `grammar` family

- **Decision**: The `grammar` family uses **EtAlii.Lark for the JVM**: a Java port of Peter's EtAlii.Lark (today Rust `etalii-lark`, TypeScript `@etalii/lark`, .NET `EtAlii.Lark`), made in vrenken/EtAlii.Lark beside the other three and released from there. The `fbl` module depends on its release. The interface the module needs is in [contracts/lark-jvm.md](contracts/lark-jvm.md). Peter chose this on a decision card on 2026-12-07 ("Port EtAlii.Lark to Java"); the port's pull requests in his repository are his to review and merge. The plan's other phases do not wait for it.
- **Rationale**:
  - FBL 4.9 and 14.1 require that a binding's grammar is built as strict LALR(1) when the binding loads and refused on a conflict.
  - The standalone host does this with EtAlii.Lark (etalii.adp spec 072: "a grammar has one verdict in every host").
  - Peter's rule of 2026-10-23 sends every Lark/LALR(1) use through his packages, one per language.
  - A JVM port gives IntelliJ the same verdicts as the other hosts, and the same grammars.
- **Alternatives**:
  - *An LALR(1) builder written inside the `fbl` module.* Rejected: it breaks the Lark rule, which spec 035 was amended to follow (etalii.adp #504).
  - *Leave the `grammar` family out of this feature* and open grammar bindings with FBL 0.17's degradation (constructs reported, text kept). Rejected as the default because FR-002 names the family, and 42 fixtures (grammar 11, structurizr 18, wardley 10, w3c 3) would stay on the ratchet. It stays the fallback if Peter declines the port.
  - *Call the Rust crate from Java over JNI.* Rejected: it ships a native library per platform in a plug-in that must run in every IntelliJ Platform IDE on every OS, and the JDK's FFM API would still need a native build per target.
  - *A third-party Java LALR generator* (for example CUP or Beaver). Rejected: they generate code at build time from their own notation, not from a Lark grammar at run time, and they break the Lark rule.

## R4. One corpus copy, kept green by a ratchet

- **Decision**:
  - Replace `fbl/testdata/conformance/` (FBL 0.1, at `2c873cf`) and `fbl/testdata/conformance-0.8/` (at `76c6db5`) with one copy of `specifications/fbl/` at one commit (FR-009).
  - The copy covers the bindings, `.lark` grammars, `fixtures/`, `refused/`, `registrations/`, `links-example/` and `fbl.schema.json`.
  - It has `SHA256SUMS` and a README naming the commit, as today.
  - `fbl/testdata/pending.json` lists every corpus test that does not pass yet: its id and the FBL construct and section it waits on.
  - `PendingRatchetTest` fails when a listed test passes, so that its line is removed in the same pull request, and when a test not listed fails.
  - Each delivery removes lines. The feature ends with `{}`.
- **Rationale**:
  - FR-009 wants one copy at one commit, and the whole corpus fails today in 109 places.
  - A red build would block auto-merge for the life of the feature.
  - The ratchet makes every fixture be seen failing before it passes, as the IntelliJ principles' Test-First rule asks. The same pattern worked for Plicea's tool-removal check (`test/tools/removable.json`).
- **Alternatives**:
  - Copy the corpus fixture by fixture as constructs arrive. Rejected: it breaks FR-009 and hides what is left.
  - Mark failing tests `@Disabled`. Rejected: the project never skips a test to get green, and a disabled test does not say when it starts passing.

## R5. The definitions' bindings and examples (FR-013, FR-014)

- **Finding**: The diagram definitions in etalii.adp's `definitions/` name 21 distinct bindings in 31 references. Three of them are files in `definitions/diagrams/`: `agent-activity-diagram.fbl`, `openslo-slo.fbl` and `value-stream-map.fbl`. A fourth, `agent-behavior-modelling.fbl#abm`, is named by file name alone and is the standalone module's file (`src/diagrams/agent-behavior-modelling/backend/.../agent-behavior-modelling.fbl`; `specifications/fbl/behavior-tree.fbl` is its corpus form). The other 17 are addresses of files in etalii.adp.ide.standalone's modules (`raw.githubusercontent.com/.../src/diagrams/<module>/backend/.../<name>.fbl`), whose example documents are in the same modules. The bindings of the designer definitions are files in `definitions/designers/`: `hierarchical-requirement.fbl`, `knowledge.fbl` and `post-incident-review.fbl`, with their examples under `definitions/designers/examples/`.
- **Decision**:
  - Copy into `fbl/testdata/definitions/` every binding a definition names, with the grammars beside it and its module's example documents and registrations:
    - from etalii.adp at the corpus's commit;
    - from etalii.adp.ide.standalone at one recorded commit.
  - Paths are kept, and there is a `SHA256SUMS` and a README with both commits.
  - `DefinitionBindingsTest` loads each binding with no error (FR-013) and saves each example back without an edit, byte for byte (FR-014).
  - The definitions themselves are not copied. The test's list of bindings is the list the copy script reads from `definitions/` at that commit, kept in the README.
- **Rationale**: The test runs offline (no network at runtime or in tests). Standalone's copies are the ones the definitions name, so they are what a tool engineer uses.
- **Alternatives**: Fetch the addresses during the test. Rejected: the build must run offline and the same twice.

## R6. Version handling and degradation (FR-001, FR-015, FR-016, FR-017)

- **Decision**:
  - `FblDocumentLoader` keeps `SUPPORTED_MAJOR = 0` and adds `SUPPORTED = "0.28"`.
  - A binding whose `fbl` is newer loads with one warning, `fbl.newer-version`, naming both versions (FBL 2.7).
  - A property the library does not read yet, a family it lacks, or a construct newer than it reads is reported with `fbl.unsupported-construct`, naming the property and its FBL version. Its text is governed as FBL 15.1 (0.17) says: no splice touches it, and the document opens editable elsewhere.
  - A binding at an earlier version reads exactly as before (FR-017). The existing `baseline/` tests hold that.
- **Rationale**: This is FBL's own rule for hosts behind the specification. It lets every corpus binding load at the first delivery, so the later ones only turn warnings into readings.
- **Alternatives**: Refuse unknown properties, as the 0.1 loader does. Rejected because FR-015 and FR-016 say otherwise.

## R7. Where the build and tests run

- **Finding**: The cloud container cannot run the IntelliJ Gradle build, because the IntelliJ Platform repositories answer 403 through its proxy. CI on GitHub runs `build` and `real-ide-tests` on every pull request. The project's long-runs rule (Peter, 2026-11-25) puts full runs on the Mac mini, and Peter's hand-run steps are given for Windows on Fractal in PowerShell.
- **Decision**:
  - Each pull request's CI is the gate.
  - A developer working in the cloud edits, pushes and reads CI.
  - A session on Fractal or the Mac mini runs `:fbl:test` locally for quick turns.
  - [quickstart.md](quickstart.md) gives the PowerShell steps.
- **Alternatives**: Moving the module's tests to a plain Java build that does not need the platform. It is tempting, because the library is host-free, but it is out of scope: it changes the repository's build, and one test (`platform/`) does run on the platform.

## R8. Where IntelliJ and another host differ

- **Decision**:
  - Where a corpus fixture and the library disagree, the fixture wins, unless the fixture is wrong. Then it is fixed in etalii.adp first, as PR 1098 did for the knowledge-equivalence fixtures, and copied again.
  - Where standalone or VS Code does something FBL does not say, IntelliJ follows FBL, and the difference is raised as an issue in etalii.adp and recorded in `divergences.json` only if it shows in a real file (FR-019).
  - The VS Code library (TypeScript, with `bullets` and `links` but no `grammar`) and the standalone library (C#, everything) may be read for how a construct was understood. No code is shared (spec assumption).
- **Rationale**: Principle I of the constitution: one source of truth.
