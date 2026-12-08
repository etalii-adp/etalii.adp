# Record: what was built, copied and found

What task T056 of [tasks.md](tasks.md) asks to be noted. Every path is from `etalii.adp.ide.intellij/` unless it names another repository. The library was built and tested on 8 December 2026 in a cloud container with OpenJDK 25 and a JUnit harness (javac with `-Xlint:all -Werror`, as the build compiles), and by the Build workflow of etalii.adp.ide.intellij on every pull request (`build`, `verify-plugin`, `real-ide-tests`, `terminology`).

## 1. The pull requests

| Tasks | Pull request | What it brought |
| --- | --- | --- |
| Spec, plan, tasks | etalii.adp 1100, 1101 | This folder |
| T001-T010, T012, T013 | IntelliJ 43 | One corpus copy (`scripts/sync-fbl-corpus.sh`, `.ps1`), the definitions' bindings, the ratchet `fbl/testdata/pending.json`, newer FBL reported. It superseded IntelliJ 42, which was closed |
| T014-T020 | IntelliJ 44 | FBL 0.2 to 0.6 |
| T021-T025 | IntelliJ 45, 46 | Refusals, member inserts, origins, secondary slots, child keys, YAML flow sequences; every fixture run |
| T026, T028-T030 | IntelliJ 47 | Registration blocks, streams, layout point, newline and the YAML writing settings |
| T015 (moves), T031, T035 | IntelliJ 48 | Folder subjects, header value lists, moves, the knowledge fixtures |
| T032, T033 | IntelliJ 49, 50 | The `bullets` family, many word slots, the stand-ins for the hierarchical requirement and post-incident review designers |
| T034 | IntelliJ 51 | Links between documents and document ids |
| T036, T037 | vrenken/EtAlii.Lark 16 | The Java port of EtAlii.Lark (LALR) and ADP's grammars in its conformance suite |
| T038 | vrenken/EtAlii.Lark 17, 18 | Publication to Maven Central, and the check of the signing key |
| T027, T039-T043 | IntelliJ 52, 53 | The `grammar` family; ids by kind and ordinal; legacy layout keys |
| T044 | IntelliJ 54 | The `grammar` family's constructs of FBL 0.15 and 0.16 |
| T011, T045, T046, T048, T050 | IntelliJ 55 | The definitions' bindings and examples; a newer FBL's properties and families reported and their text kept; the library at FBL 0.28 |
| T052-T054 | IntelliJ 56 | The corpus copied again at the newest etalii.adp; the notes say FBL 0.28 |
| T055, T056 | etalii.adp (this record's pull request) | The ticks, spec 104's T029 and this record |
| FBL 4.3 amendment | etalii.adp 1108 | Key slots read a YAML flow mapping's members, read-only, within FBL 0.28 (Peter's card, 8 December 2026) |

## 2. The commits copied

| Copy | Source | Commit |
| --- | --- | --- |
| `fbl/testdata/conformance/` | etalii.adp `specifications/fbl/` | `93afc64ad5a02074308fea1d1126a02651f857fe` (FBL unchanged since `4b3e4c32`, where the FBL 4.3 amendment landed) |
| `fbl/testdata/definitions/` | etalii.adp `definitions/` and etalii.adp.ide.standalone `src/diagrams/` | etalii.adp `93afc64a`, standalone `967a6866644bfedf93b6a81bae27697e67f05579` |
| `fbl/src/main/resources/etalii/adp/fbl/document/fbl.schema.json` | The corpus's `fbl.schema.json` | Copied with the corpus by the sync scripts |

At the end, 1,760 tests ran. `pending.json` holds one entry, described in section 5: the `value-stream-map-future` fixture. All 26 bindings the definitions name load with no warning. All 177 of their example documents and registrations save back byte for byte.

## 3. The EtAlii.Lark release

`net.etalii:etalii-lark:0.4.0` was published on Maven Central on 8 December 2026 (release workflow run 48114218418), signed with Peter's key. The `grammar` family parses with it, and `gradle/allowed-licences.properties` lists its MIT licence.

## 4. Departures from the plan

- **T006.** Test ids are `Class#method(arguments)`, not `definition:` and `fixture:` ids. The ratchet (`PendingTests`) reads those ids, and `PendingRatchetTest` holds the list to them.
- **T011.** Deferred from PR 1 to PR 8, together with T048, as tasks.md notes.
- **T015.** It was ticked before `move` was built. Moves came in IntelliJ 48, and Peter was told.
- **T027.** Deferred from PR 4 to PR 7b, because only the Wardley binding uses it and that binding is a grammar binding.
- **T044.** The constructs of FBL 0.15 and 0.16 were ported from the desktop host's Rust library (`etalii.adp.ide.desktop`, `crates/adp-fbl/src/families/grammar.rs`). That is the only implementation of them: standalone and VS Code lack them.
- **`(?s:` in a node's `match`.** It is allowed, read as `(?:`. FBL 2's regex subset and the 0.15 fixtures of §5.2 disagree on it, and the fixtures were followed.
- **`NewerVersionTest`.** After T044 left the table of unread constructs empty, its construct report is held to a table the test passes in.
- **T048.** The test uses the family `toml` declared at FBL 0.29 as the family the library lacks. `blocks` was already read: T012 found that research R2 listed it wrongly.
- **Unknown properties of a newer FBL (FR-016).** They are found by walking the binding beside the library's copy of FBL's JSON Schema. A test holds that copy to the corpus's, and another proves that no binding of the corpus or the definitions would be reported falsely.
- **T051.** `gradlew build` and `gradlew integrationTest` ran in the Build workflow of IntelliJ 55 (`build` and `real-ide-tests`, both green), not on the Mac mini or Fractal.

## 5. Issues and amendments in etalii.adp

- **The `value-stream-map-future` fixture.** It stays failing, as it does in VS Code, under etalii.adp issue 810, which was raised earlier (spec 090). Its entry in `pending.json` names that issue.
- **FBL 4.3.** Amended within 0.28 in etalii.adp 1108, on Peter's card, for a YAML flow mapping's members.
- **Not raised yet.** Two small gaps of the conformance runner were noted:
  - a fixture's `read` is compared on ids and types only, not on attributes;
  - a reference written `007` reads as `7` (the `dangling-reference` findings of the sankey and supply-chain fixtures, which no fixture asserts).
