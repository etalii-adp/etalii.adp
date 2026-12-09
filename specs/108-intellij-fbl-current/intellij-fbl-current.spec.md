# Feature Specification: IntelliJ's FBL Library at the Current FBL

**Feature Branch**: a cloud session's branch (the feature's name is `108-intellij-fbl-current`)

**Created**: 2026-12-07

**Status**: Completed (2026-12-08). Every task in [tasks.md](tasks.md) is ticked, and [record.md](record.md) has what was run. Approved by Peter on 2026-12-07 (23:58 Berlin, on a decision card: "Approve, target the current FBL"), so the plan targets FBL as its specification states it when planned (0.28 today)

**Input**: Peter, 2026-12-07, on a decision card of spec 104 (T029), "How should IntelliJ's FBL library catch up with the current FBL?": "Write a spec to bring it to 0.23". In spec 104, the FBL conformance corpus of `etalii.adp.ide.intellij` was copied again at etalii.adp `76c6db5` (IntelliJ pull request 42), and 109 of its 1,152 tests failed, because its bindings now use FBL from 0.2 to 0.23 and the library reads FBL 0.1 and the insert constant of 0.8.

## Context

The IntelliJ host has an FBL library, the module `fbl`: it reads a body through a declared binding, keeps every byte it does not change, and plans an edit as splices. It was built for FBL 0.1 and later learned the insert constant of FBL 0.8 (etalii.adp spec 033). No IntelliJ tool uses it yet. Its tests run it on two copies of etalii.adp's FBL conformance corpus, taken at fixed commits, and on real files of the standalone host.

Since then, FBL has moved on to version 0.28 (2026-11-23), and the bindings of ADP's tool types moved with it. The FBL documents the bindings use declare versions from 0.15 to 0.23. A host that reads only FBL 0.1 cannot read them. That was found when spec 104 moved the schemas to akmeon.net and copied IntelliJ's corpus again: 109 tests failed, for example on attribute bindings with several slots, on ids that the tool type's specification derives, on newer file rules, and on bindings that declare FBL 0.15 or later.

The standalone host's FBL library reads up to FBL 0.9, with parts of later versions, and passes the whole corpus except the Turtle grammar binding at FBL 0.16. The VS Code and Notion hosts carry their own FBL library.

This feature brings IntelliJ's FBL library to the current FBL, so that:

- the whole conformance corpus can be copied at one commit and every fixture passes, the way FBL section 15 asks of a conforming host;
- the bindings that ADP's tool definitions name today load in IntelliJ, so that a future IntelliJ tool can use any of them;
- the corpus moves to the akmeon.net schema address with everything else, which closes spec 104's task T029.

| Id | What is asked | Requirement |
| --- | --- | --- |
| C1 | Read and write every construct of the current FBL | FR-001 to FR-008 |
| C2 | The whole conformance corpus, at one commit, passes | FR-009 to FR-012 |
| C3 | The bindings of today's tool definitions load | FR-013 to FR-014 |
| C4 | What a newer FBL brings is reported, not refused | FR-015 to FR-016 |
| C5 | Nothing the library does today gets worse | FR-017 to FR-019 |

## User Scenarios & Testing *(mandatory)*

The people this serves are the tool engineers who build IntelliJ tools on the library, and the maintainer who keeps the hosts in line with FBL.

### User Story 1 - The conformance corpus passes as a whole (Priority: P1)

A maintainer copies etalii.adp's whole FBL conformance corpus into the IntelliJ repository at one commit, with no file left at an older commit and none left out, and the library passes every fixture: it reads what the fixture says it reads, plans the splices it lists, and gives the bytes it expects, undo included.

**Why this priority**: the corpus is FBL's shared test of a host (FBL section 15.3). A host that passes all of it reads and writes as every other host does. Passing it also closes spec 104's last host task.

**Independent Test**: copy `specifications/fbl/` at one etalii.adp commit (its bindings, fixtures, refused bindings and registrations), replace the copy in the repository, and run the library's tests.

**Acceptance Scenarios**:

1. **Given** the corpus copied at one commit, **When** the library's tests run, **Then** every round-trip fixture passes, every refused binding is refused at the place and for the rule its fixture names, and every example registration reads.
2. **Given** a fixture whose binding declares a family (`yaml`, `json`, `xml`, `lines`, `bullets`, `grammar`), **When** it runs, **Then** it passes in that family.
3. **Given** the copy, **When** its record is read, **Then** it names one commit, and the files are byte for byte those of that commit.

---

### User Story 2 - A tool engineer uses a binding of today's tool definitions (Priority: P1)

A tool engineer building an IntelliJ tool on a tool type of ADP (such as the timeline, the C4 diagrams, the causal loop diagram, the Wardley map, the Knowledge designer or the hierarchical requirement designer) takes the binding that tool type's definition names in etalii.adp. The binding loads in the library without an error, reads the tool type's example files as the definition describes, and writes edits as splices that keep every other byte.

**Why this priority**: this is what the library is for. Without it, no IntelliJ tool can be built on a current tool type.

**Independent Test**: load every binding under etalii.adp's `definitions/` and read the examples beside them.

**Acceptance Scenarios**:

1. **Given** any binding that a definition in etalii.adp names, **When** it is loaded, **Then** it loads without an error.
2. **Given** an example document of that tool type, **When** it is read and saved without an edit, **Then** its bytes are unchanged.
3. **Given** a document with links between documents (FBL section 17), **When** it is read, **Then** each link is read with its document id, document name, element id and name, and an edit that keeps a link writes it in the same text form.

---

### User Story 3 - A binding newer than the library is reported, not refused (Priority: P2)

FBL will keep growing. When a binding declares a version newer than the library knows, or uses a construct the library does not read, the library behaves as FBL section 2.7 and section 15.1 say: it reports each construct it does not read, keeps the text that construct governs byte for byte, and still reads and edits what it can.

**Why this priority**: it keeps IntelliJ usable between FBL versions, and it is what the standalone host already does.

**Independent Test**: load a binding that declares a later FBL version and uses a construct the library does not read, and check that the library reports it and still reads the body.

**Acceptance Scenarios**:

1. **Given** a binding that declares a newer FBL, **When** it is loaded, **Then** the library warns that it reads up to its own version, and loads the binding.
2. **Given** a construct the library does not read, **When** a body is read, **Then** the text that construct governs is kept byte for byte, and the file is read-only, or no element of the rule is changed, as section 15.1 says.

---

### User Story 4 - What works today keeps working (Priority: P2)

The FreeMind and draw.io tools, the real-file tests on the standalone host's files and the copied 0.8 corpus all keep passing. An existing binding written at FBL 0.1 reads as it always did.

**Why this priority**: the library is a foundation. A newer FBL must not change what an older binding reads.

**Independent Test**: run the repository's whole test suite, including the real-IDE tests.

**Acceptance Scenarios**:

1. **Given** a binding at FBL 0.1, **When** it reads a body, **Then** it gives the same reading as before this feature.
2. **Given** the real files of `fbl/testdata/real/`, **When** they are read, **Then** each listed divergence either still occurs as recorded or is removed from the record because it no longer occurs.

### Edge Cases

- A fixture of the corpus that the current etalii.adp itself gets wrong (as three Knowledge fixtures were found stale in spec 104): it is corrected in etalii.adp first and copied again, never edited in the IntelliJ copy.
- A grammar binding whose grammar does not build without a conflict: it is refused when it is loaded, as FBL 0.9 says.
- A binding that uses a family or construct only one other host has implemented so far: the corpus fixture decides what is right, and a disagreement between hosts is raised in etalii.adp, not settled here.
- A body whose line endings differ from what its registration declares (FBL 0.21): the registration's blocks are written with the declared line ending, and the rest of the body keeps its own.
- The legacy identities file of FBL 0.9 (dropped in 0.12): it is not read.

## Requirements *(mandatory)*

### Functional Requirements

**Reading and writing the current FBL (C1)**

- **FR-001**: The library MUST read and validate an FBL document of every version up to the current one (0.28 today, or the version current when the plan is written), against FBL's JSON Schema and the rules of FBL section 14.
- **FR-002**: The library MUST read bodies in every family FBL defines: `yaml`, `json`, `xml`, `lines`, `bullets` (FBL 0.7) and `grammar` (FBL 0.9, with the additions of 0.11, 0.12, 0.13, 0.15, 0.16 and 0.18), including a YAML stream (FBL 0.22).
- **FR-003**: The library MUST support the rule and attribute constructs added since 0.1, including several slots for one attribute and the `or` of slots, the written text of a scalar (0.5), the `empty` rule for new entries (0.6), nested levels created by an insert (0.4), `origins` per reading (0.10), `split` (0.13), `holds` (0.18) and `expand` with the body's `prefixes` (0.15).
- **FR-004**: The library MUST derive the ids that the tool type's specification derives (FBL 0.2 and 0.3), as the host supplies them, rather than only reading ids from the body.
- **FR-005**: The library MUST plan the model changes FBL names: add with a position, move, retype (0.2), insert with a constant (0.8), insert of a member under a captured key (0.14), and the `bullets` places, including `under-heading` (0.19).
- **FR-006**: The library MUST read and write registrations as FBL 0.20 to 0.21 say: the layout point (`corner` or `anchor`) and the line ending of a registration's blocks.
- **FR-007**: The library MUST read and write links between documents (FBL section 17, 0.23), including a binding's `document.id`.
- **FR-008**: The library MUST keep its promise for every new construct: a save without an edit gives back the bytes that were read, and an edit changes only the part of the body it concerns.

**The conformance corpus (C2)**

- **FR-009**: The repository MUST hold one copy of etalii.adp's FBL conformance corpus (`specifications/fbl/`: bindings, grammars, fixtures, refused bindings and registrations), taken byte for byte at one commit and recorded with that commit and a checksum per file, replacing the two copies at separate commits.
- **FR-010**: Every round-trip fixture of that copy MUST pass: the reading, the splices, the resulting bytes and the undo, as FBL section 15.3 describes.
- **FR-011**: Every binding under `refused/` MUST be refused, at the place and for the rule its record names.
- **FR-012**: The copy MUST name the schemas at their akmeon.net address, so that spec 104's task T029 can be ticked when it lands.

**Today's tool definitions (C3)**

- **FR-013**: Every binding that a definition in etalii.adp's `definitions/` names MUST load in the library without an error.
- **FR-014**: The example documents of those definitions MUST read, and a save without an edit MUST give their bytes back.

**A newer FBL (C4)**

- **FR-015**: A binding that declares a newer FBL than the library knows MUST load with a warning that names the library's version (FBL section 2.7).
- **FR-016**: A construct the library does not read MUST be reported, and the text it governs kept byte for byte, as FBL section 15.1 (0.17) says.

**No regression (C5)**

- **FR-017**: A binding at an earlier FBL version MUST read exactly as it reads today.
- **FR-018**: The FreeMind and draw.io tools and the repository's real-IDE tests MUST keep passing.
- **FR-019**: The real-file tests MUST keep running on the standalone host's files, and their record of divergences MUST say only what still occurs.

### Key Entities

- **FBL document**: a `.fbl` file of bindings, with the FBL version it declares.
- **Binding**: how one body format is read as elements, relations and attributes, and how edits are written as splices.
- **Conformance corpus**: etalii.adp's example bindings, fixtures, refused bindings and registrations, the shared test of every host.
- **Round-trip fixture**: a body, a binding, the expected reading, a list of edits with their splices, the bytes they give, and their undo.
- **Registration**: the `.adp` file beside a body, holding its layout and settings.
- **Link between documents**: a reference from one document to an element of another, in FBL section 17's text form.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: With the corpus copied at one etalii.adp commit, every fixture passes: 0 of the corpus's tests fail, against 109 at spec 104.
- **SC-002**: Every binding named by a definition in etalii.adp loads without an error: 100% of them.
- **SC-003**: Every example document of those definitions saves back byte for byte without an edit.
- **SC-004**: Every test that passes on `develop` before this feature still passes after it.
- **SC-005**: The repository holds one corpus copy instead of two, recorded at one commit, and no file in it names the former schema address. Spec 104's T029 is ticked.
- **SC-006**: A binding declaring an FBL version newer than the library's loads with one warning, not an error.

## Assumptions

- "The current FBL" is the version etalii.adp's FBL specification states when the plan is written. Peter's card said 0.23, the highest version a binding in the corpus declared at spec 104. The specification is at 0.28 today, so the plan takes whatever the specification says then, and the corpus at that commit is the measure.
- No IntelliJ tool starts using the library in this feature. Which tool uses it first is a feature of its own.
- The library stays a library of the IntelliJ repository. Sharing code with the standalone, VS Code or Notion hosts is out of scope.
- The IntelliJ build cannot run in a cloud session (its dependencies are not reachable there). The tests run in the pull requests' CI and on Fractal.
- Where the corpus and another host disagree, the corpus is right. Where the corpus is wrong, it is corrected in etalii.adp and copied again.
- The CEL expressions FBL uses are evaluated as the library does today, extended only where a new construct needs it.
