# Contract: what loading a binding reports

Loading is `FblDocumentLoader`. Each row is what a loaded binding gives, with the library at FBL 0.28.

| Binding | Outcome | Problems |
| --- | --- | --- |
| `fbl` 0.1 to 0.28, every construct read | Loaded | None from versioning. Reads exactly as before for 0.1 to 0.8 (FR-017) |
| `fbl` 0.x newer than 0.28 | Loaded | One warning `fbl.newer-version`: "This binding declares FBL 0.x; this library reads FBL 0.28." (FR-015, SC-006) |
| `fbl` 1.x or later major | Refused | One error, as today: "FBL 1.x is not supported; this library reads FBL 0.x." |
| Uses a construct the library does not read yet (during the feature; `blocks` after it) | Loaded | One warning `fbl.unsupported-construct` per construct, naming its property path, its FBL version and its section. A reading of a body keeps the text the construct governs: no splice of an edit touches it, and a save without an edit gives the bytes back (FR-016, FBL 15.1) |
| Breaks a rule of FBL 14.1 (for example a constant whose key a rule also writes, a grammar with a conflict, `stream` outside `yaml`) | Refused | One error at the place and for the rule FBL names. The `refused/` records of the corpus state which |

The schema is FBL's `fbl.schema.json` from the corpus copy. A `$schema` at the former etalii.net address and one at akmeon.net are both accepted (spec 104, FR-033 to FR-038).
