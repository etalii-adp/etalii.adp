# Data Model: IntelliJ's FBL Library at the Current FBL

The things this feature adds or changes. The library's model of a reading (`FblModel`, `FblElement`, `Splice`, `Finding`) keeps its shape. New constructs add fields where FBL's own model has them.

## Corpus copy

One copy of etalii.adp's `specifications/fbl/` at one commit, under `fbl/testdata/conformance/` ([contracts/corpus-copy.md](contracts/corpus-copy.md)).

| Field | Meaning | Rule |
| --- | --- | --- |
| commit | The etalii.adp commit, full SHA | One for the whole copy (FR-009) |
| files | Bindings `*.fbl`, grammars `*.lark`, `fixtures/**`, `refused/**`, `registrations/**`, `links-example/**`, `fbl.schema.json` | Byte for byte the blobs of that commit, no line-ending conversion |
| `SHA256SUMS` | One line per file: hash and relative path | `CorpusUnchangedTest` compares every file with it and fails on a file that is missing or not listed |
| `README.md` | Source, commit, licence and how to copy again | Written by the sync script, not by hand |

It replaces `conformance/` (0.1, `2c873cf`) and `conformance-0.8/` (`76c6db5`). No file names the schema at its former etalii.net address unless the blob does: FR-012 and SC-005 hold because etalii.adp's own files moved to akmeon.net in spec 104, not because the copy is edited.

## Definitions copy

The bindings today's definitions name, with their examples, under `fbl/testdata/definitions/` (research R5).

| Field | Meaning |
| --- | --- |
| etalii.adp commit | The same commit as the corpus copy |
| standalone commit | One etalii.adp.ide.standalone commit |
| bindings | Every binding a definition names. Each has the definition(s) naming it, its source path and its fragment (`#aad`) |
| examples | The example documents and registrations of each binding's module or designer folder |
| `SHA256SUMS`, `README.md` | As for the corpus copy, with both commits and the table of bindings |

## Corpus test

A test generated from the copy. Its identity is stable across copies:

| Kind | Id | Passes when |
| --- | --- | --- |
| example binding | `binding:<file>` | It loads with no error-severity problem and validates against the schema |
| round-trip fixture | `fixture:<folder>` | The reading, splices, resulting bytes, files and undo are as `fixture.json` states (FBL 15.3) |
| refused binding | `refused:<file>` | Loading refuses it with the problem its record names, at the place it names |
| registration | `registration:<file>` | It reads, and is written back byte for byte |

## Pending entry (the ratchet)

`fbl/testdata/pending.json`, a JSON object from corpus test id to entry ([contracts/pending-ratchet.md](contracts/pending-ratchet.md)).

| Field | Meaning |
| --- | --- |
| `construct` | The FBL construct the test waits on, as FBL names it (`body.stream`, `bullets`, `grammar`, `links`) |
| `fbl` | The FBL version that added it |
| `section` | The section of FBL that defines it |

State transitions: an entry exists while its test fails. When the test passes, `PendingRatchetTest` fails until the entry is removed. No entry may be added after the first delivery, except when a newer corpus copy brings new tests (close-out, research R1).

## Construct support

What the library reads, per construct. The FBL version the library reports is the highest version whose constructs it all reads.

| Field | Meaning |
| --- | --- |
| name | The property or family, as FBL spells it |
| fbl | The version that added it |
| state | `read` (read and written as FBL says) or `reported` (a finding, text kept, FR-016) |

At the end every construct the corpus and the definitions use is `read`. The `blocks` family may stay `reported` (research R2).

## Findings added

| Code | Severity | When |
| --- | --- | --- |
| `fbl.newer-version` | warning | A binding's `fbl` is newer than the library's version (FR-015, FBL 2.7). Names both versions |
| `fbl.unsupported-construct` | warning | A property, family or construct the library does not read. Names it and its FBL version. Its text is kept (FR-016, FBL 15.1) |
| `link.malformed`, `link.broken-document`, `link.broken-element`, `link.ambiguous-document` | as FBL 17.6 says | Links between documents (FR-007) |

The other codes the corpus names (`fbl.missing-resource`, `fbl.duplicate-key` and the rest) come with the construct that raises them, as FBL defines them.
